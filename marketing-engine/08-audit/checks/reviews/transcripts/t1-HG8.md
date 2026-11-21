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
session id: 01a1f815-6e68-72e3-b2b6-ddf38a17c105
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG8.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG8 and its supporting evidence through the masking reader, verify any defects, and check them against the findings log before reporting.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 35ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../SKILL.md'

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
/bin/zsh -lc 'ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 82ms:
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
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 21:57 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools

 succeeded in 67ms:
total 24
drwxr-xr-x@ 18 zero-suminc.  staff   576 Nov 19 21:57 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   832 Nov 19 13:21 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 22:47 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 21:30 02-stack
drwxr-xr-x@ 26 zero-suminc.  staff   832 Nov 19 19:31 03-pipelines
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 22:54 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:12 07-outputs
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 21:12 08-audit
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:09 09-mausbot
-rw-r--r--@  1 zero-suminc.  staff  8048 Nov 20 00:23 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 23:00 data

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'zs-agent-business|marketing-engine|HG8' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 265ms:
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

 succeeded in 239ms:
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

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 475ms:
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

codex
I’m using the Karpathy review guidelines to keep findings tied to concrete inputs and observable failures. The repository origin matches ZS Agent Business.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG8.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -R 03-pipelines/verify 08-audit' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|HG-8|redact|secret' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 625ms:
     1  """HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2    1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3    2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4       database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5    3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6    4. the outputs digest has not moved since the run's first index was built."""
     7  import json
     8  import re
     9  from pathlib import Path
    10  import shutil
    11  import sqlite3
    12  
    13  from verify import checklib
    14  
    15  O = "07-outputs/acceptance-01"
    16  MAX_REPEAT = 8
    17  
    18  
    19  def jsonl_counts(base):
    20      from _lib import schema
    21      out = {}
    22      for flag, d in ((False, base), (True, base / "_rehearsal")):
    23          if not d.is_dir():
    24              continue
    25          for p in sorted(d.glob("*.jsonl")):
    26              if p.stem not in schema.TABLES:
    27                  continue
    28              n = 0
    29              for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    30                  if ln.strip():
    31                      n += 1
    32              out[(p.stem, flag)] = n
    33      return out
    34  
    35  
    36  def db_counts(path):
    37      out = {}
    38      con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    39      try:
    40          tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    41          for t in tabs:
    42              for flag in (0, 1):
    43                  out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    44      finally:
    45          con.close()
    46      return out
    47  
    48  
    49  def runs_since(base, started):
    50      """Lines of runs.jsonl (live and rehearsal) created at or after `started` (ISO UTC): what jobs appended during this run."""
    51      out = {}
    52      for flag, d in ((False, base), (True, base / "_rehearsal")):
    53          p = d / "runs.jsonl"
    54          n = 0
    55          if p.is_file():
    56              for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    57                  try:
    58                      row = json.loads(ln) if ln.strip() else None
    59                  except ValueError:
    60                      row = None
    61                  if isinstance(row, dict) and str(row.get("created_at") or row.get("started_at") or "")[:19] >= started[:19]:
    62                      n += 1
    63          out[("runs", flag)] = n
    64      return out
    65  
    66  
    67  # outputs the engine derives from other outputs and data with its own commands, offline and without a model
    68  DERIVED = ("calendar.json", "calendar.html", "manifest.json", "review.html")
    69  # calendar row fields a model or the plane keys may change between builds; every other field must rebuild equal
    70  CAL_FREE = {"theme", "title", "milestone", "milestone_title", "milestone_url"}
    71  
    72  
    73  def empty_o_rebuild(ctx):
    74      """Rebuild from an empty O/ in an isolated copy (P13-HGb-8.1, P13-run-hg8-empty). Two copies of the engine in a temp folder; the
    75      real outputs and audit folder are never touched.
    76        A  O/ holds none of the derived files (calendar, manifest, review page) and A/ does not exist: `plan build` and `verify index`
    77           build them again from the source outputs and the data; the calendar equals the real one in every non-model field, the weeks
    78           summary is equal, and the rebuilt manifest and review page are byte-equal to the real ones.
    79        B  O/ is completely empty: the same builders run to exit 0 and the manifest says zero files. No crash, no leftover read.
    80      The source outputs (renders, Jev answers, Higgsfield clips, Slack replies) are not re-run: they need models, credits or a person."""
    81      out, notes = [], []
    82      root = ctx.root
    83      tmp = checklib.tempdir("hg8-emptyo-")
    84      try:
    85          def make(name):
    86              base = tmp / name
    87              eng = base / root.name
    88              shutil.copytree(root, eng, ignore=shutil.ignore_patterns(".git", "07-outputs", "08-audit", "__pycache__", "*.sqlite*",
    89                                                                       ".writer.lock", "_quarantine", ".*tmp", ".pytest_cache"))
    90              for d in ("plane", "plans"):
    91                  if (root.parent / d).is_dir():
    92                      shutil.copytree(root.parent / d, base / d)
    93              return eng
    94          a = make("a")
    95          src = root / O
    96          shutil.copytree(src, a / O, ignore=lambda d, names: [n for n in names if Path(d) == src and n in DERIVED])
    97          gone = [n for n in DERIVED if not (a / O / n).exists()]
    98          e = str(a / "bin" / "engine")
    99          pb = ctx.sh([e, "--root", str(a), "plan", "build", "--no-themes"], timeout=120, cache=False)
   100          notes.append(f"plan build rc {pb.rc}")
   101          cal_ok = False
   102          try:
   103              new = json.loads((a / O / "calendar.json").read_text(encoding="utf-8"))
   104              old = json.loads((src / "calendar.json").read_text(encoding="utf-8"))
   105              nr, orr = new.get("rows") or [], old.get("rows") or []
   106              strip = lambda r: {k: v for k, v in r.items() if k not in CAL_FREE}
   107              cal_ok = len(nr) == len(orr) == 66 and [strip(r) for r in nr] == [strip(r) for r in orr] and new.get("weeks") == old.get("weeks")
   108              notes.append(f"calendar rows {len(nr)}/{len(orr)}; weeks equal {new.get('weeks') == old.get('weeks')}")
   109          except (OSError, ValueError) as exc:
   110              notes.append(f"calendar unreadable: {exc}")
   111          out.append(("an isolated copy with the derived outputs deleted (calendar and its page, manifest, review page) and no audit folder rebuilds the calendar with `plan build` (rc 0, every non-model field and the weeks summary equal to the real calendar)",
   112                      len(gone) == len(DERIVED) and pb.rc == 0 and cal_ok, "; ".join(notes)))
   113      except OSError as exc:
   114          out.append(("an isolated copy can be made and rebuilt", False, f"{type(exc).__name__}: {exc}"))
   115          checklib.rmtree(tmp)
   116          return out
   117      # B: the same builders on a completely empty O/ (a separate copy)
   118      notes_b = []
   119      try:
   120          b = make("b")
   121          e = str(b / "bin" / "engine")
   122          (b / O).mkdir(parents=True, exist_ok=True)
   123          empty = not any((b / O).iterdir())
   124          vi = ctx.sh([e, "--root", str(b), "verify", "index"], timeout=300, cache=False)
   125          man, rep = {}, {}
   126          try:
   127              man = json.loads((b / O / "manifest.json").read_text(encoding="utf-8"))
   128          except (OSError, ValueError):
   129              pass
   130          try:
   131              rep = json.loads(vi.stdout or vi.out)
   132          except ValueError:
   133              pass
   134          # an empty output tree must not verify (there is no evidence), but the builders must run and say so, not crash or read old files
   135          notes_b.append(f"verify index rc {vi.rc}; ok {rep.get('ok')}; manifest files {man.get('file_count')}; was empty {empty}")
   136          out.append(("an isolated copy whose O/ is completely empty runs the index builder without a crash or a leftover read: a manifest of 0 files and a review page are written, and the empty tree does not verify (ok false, exit 1)",
   137                      empty and vi.rc == 1 and rep.get("ok") is False and man.get("file_count") == 0 and (b / O / "review.html").is_file(), "; ".join(notes_b)))
   138          # the manifest rebuilt from the real source outputs lists the real files with the real digest (index is a pure function of O)
   139          a2 = make("c")
   140          shutil.copytree(src, a2 / O, ignore=lambda d, names: [n for n in names if Path(d) == src and n in ("manifest.json", "review.html")])
   141          vi2 = ctx.sh([str(a2 / "bin" / "engine"), "--root", str(a2), "verify", "index"], timeout=300, cache=False)
   142          try:
   143              new_m = json.loads((a2 / O / "manifest.json").read_text(encoding="utf-8"))
   144          except (OSError, ValueError):
   145              new_m = {}
   146          from verify import index as idx2
   147          live = [idx2.entry(src, p) for p in idx2.o_files(src)]          # the files as they are now, not the manifest on disk
   148          old_m = {"files": live, "o_digest": idx2.o_digest(live), "file_count": len(live)}
   149          same = bool(new_m) and new_m.get("files") == old_m["files"] and new_m.get("o_digest") == old_m["o_digest"]
   150          out.append(("with only the manifest and review page deleted, `verify index` in an isolated copy rebuilds a manifest with the same file list (path, SHA-256, bytes) and the same outputs digest as the files in the real O/ now",
   151                      bool(new_m) and same, f"rebuilt {new_m.get('file_count')} files, digest {str(new_m.get('o_digest'))[:16]}; real {old_m.get('file_count')}, {str(old_m.get('o_digest'))[:16]}"))
   152      finally:
   153          checklib.rmtree(tmp)
   154      return out
   155  
   156  
   157  def run(ctx):
   158      from _lib import db as dbmod
   159      from _lib.data import Store
   160      from verify import index as idx, runner
   161      parts = []
   162      sh = ctx.shared
   163      started = getattr(sh, "started", "")
   164      rows = getattr(sh, "rows", [])
   165      res = sh.results
   166      others = [r.id for r in rows if r.id not in ("HG8", "HG9", "HG3", "I4")]
   167      have = [i for i in others if i in res]
   168      stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
   169      folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
   170      old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "HG3", "I4")]
   171      cleared = getattr(sh, "cleared", None)
   172      # the rows the run loaded are every row of RUBRIC.md (a trimmed row list cannot make a partial run look full)
   173      ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", ctx.text("01-plan/RUBRIC.md"), re.M))
   174      loaded = {r.id for r in rows}
   175      # the rows that read the others' records run after this one; a record of theirs already on disk is left over from an earlier run
   176      later = [i for i in ("HG9", "HG3", "I4") if (ctx.A / "checks" / f"{i}.json").exists() and i not in res]
   177      full = bool(isinstance(cleared, list) and others and len(have) == len(others) and ids and loaded == ids)
   178      parts.append(("this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over",
   179                    full and not stale and not old and not later,
   180                    f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; rubric rows {len(ids)}, loaded {len(loaded)}; stale {stale[:3]}; leftover files {(old + later)[:3]}; outputs cleared at the start {len(cleared or [])}"))
   181      parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
   182      rb = getattr(sh, "db_rebuild", None) or {}
   183      parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
   184      # independent delete-and-rebuild into a temp root
   185      tmp = checklib.tempdir("hg8-")
   186      diff, rep = [], {}
   187      try:
   188          data = ctx.root / "data"
   189          dst = tmp / "data"
   190          shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
   191          want = jsonl_counts(dst)
   192          rep = dbmod.rebuild(Store(tmp))
   193          got = db_counts(tmp / "data" / "engine.sqlite")
   194          diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
   195          real = db_counts(ctx.root / "data" / "engine.sqlite")
   196          # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it by the
   197          # lines created since the run started, never more, and never lead it
   198          grew = runs_since(dst, started or "9999")
   199          drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
   200                   if (k[0] == "runs" and not (0 <= got.get(k, 0) - real.get(k, 0) <= grew.get(k, 0))) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
   201      finally:
   202          checklib.rmtree(tmp)
   203      parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
   204                    f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
   205      parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files only by lines created during this run)", not drift, f"differences {drift[:3]}"))
   206      v = ctx.engine("db", "verify", timeout=300, cache=False)
   207      try:
   208          vj = json.loads(v.stdout or v.out)
   209      except ValueError:
   210          vj = {}
   211      vd = vj.get("differences") if isinstance(vj.get("differences"), list) else None
   212      # equal counts; or the only difference is runs.jsonl lines appended during this run, which the trail measure above already bounds
   213      only_runs = vd is not None and bool(vd) and all(str(x).startswith("runs:") for x in vd) and not drift
   214      parts.append(("`engine db verify` (run here) reports counts_equal true with no differences (runs.jsonl lines appended during this run excepted)",
   215                    (v.rc == 0 and vj.get("counts_equal") is True and vd == []) or (v.rc == 1 and vj.get("counts_equal") is False and only_runs),
   216                    f"exit {v.rc}; differences {(vd or [])[:2]}"))
   217      # second pass: the cheap checks again
   218      cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
   219      mism = []
   220      empty_a = checklib.tempdir("hg8-empty-a-")
   221      for i in cheap:
   222          row = next(r for r in rows if r.id == i)
   223          cx = type(ctx)(sh, i)
   224          cx.nocache = True                # fresh command state: no result of the first pass is served again
   225          cx.A = empty_a                   # an empty audit folder: the check cannot lean on a record or file a first pass left
   226          try:
   227              again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
   228          except Exception as exc:       # a crash on the second pass is a difference
   229              mism.append(f"{i}: raised {type(exc).__name__}")
   230              continue
   231          first = res[i]
   232          # the sub-checks (names and results) must repeat; their detail text may carry a live count or a fresh demo id
   233          sig = lambda r: [(str(p.get("name")), bool(p.get("ok"))) for p in (r.get("parts") or []) if isinstance(p, dict)]
   234          if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or sig(again) != sig(first) or not sig(first) \
   235                  or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   236              # diagnostics only: the comparison above is unchanged; the message now names what differed
   237              a, b = dict(sig(first)), dict(sig(again))
   238              diff = [f"part '{n[:60]}' first {a.get(n)} again {b.get(n)}" for n in list(a) + [x for x in b if x not in a] if a.get(n) != b.get(n)]
   239              if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")):
   240                  diff.append(f"verdict first {bool(first.get('would_pass_without_code_gate'))} again {bool(again.get('passed'))}")
   241              if bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   242                  diff.append("waiting_on_person differs")
   243              if not sig(first):
   244                  diff.append("first pass has no parts")
   245              mism.append(f"{i}: " + "; ".join(diff[:3] or ["part order differs"]))
   246      checklib.rmtree(empty_a)
   247      parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8), run with fresh command state (no cached result) and an empty audit folder, gives the same verdict and the same sub-checks, with the same results, as the first pass (detail text may carry a live count)", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   248      parts.extend(empty_o_rebuild(ctx))
   249      # output digest
   250      man = ctx.json(f"{O}/manifest.json", {}) or {}
   251      now = idx.digest_of_outputs(ctx.root)
   252      parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   253      # the digest function sees one changed byte
   254      e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   255      e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   256      parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   257      return ctx.all_of(parts)

 succeeded in 528ms:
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

 succeeded in 873ms:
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

 succeeded in 593ms:
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:31:| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:47:{"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:486:{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by 
08-audit/findings.jsonl:487:{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed"
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}

 succeeded in 3749ms:
03-pipelines/verify:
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

03-pipelines/verify/__pycache__:
__init__.cpython-312.pyc
astra.cpython-312.pyc
capmeasure.cpython-312.pyc
checklib.cpython-312.pyc
cli.cpython-312.pyc
cli.cpython-313.pyc
codegate.cpython-312.pyc
ctx.cpython-312.pyc
daylib.cpython-312.pyc
decisions.cpython-312.pyc
findings.cpython-312.pyc
index.cpython-312.pyc
runner.cpython-312.pyc
vrubric.cpython-312.pyc

03-pipelines/verify/tests:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

03-pipelines/verify/tests/__pycache__:
__init__.cpython-312.pyc
test_decision_ticks.cpython-312-pytest-9.1.1.pyc
test_decision_ticks.cpython-312.pyc
test_verify.cpython-312-pytest-9.1.1.pyc
test_verify.cpython-312.pyc

08-audit:
acceptance-01
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

08-audit/acceptance-01:
astra-scorecard.md
blind
checks
decisions.jsonl
openmausbot

08-audit/acceptance-01/blind:
aeo
calibration.json
digest
email
motion
script
still
summary.json
video

08-audit/acceptance-01/blind/aeo:
aeo-crm-r2
aeo-crm-r3
aeo-crm-r4
aeo-crm-r5
aeo-fix-r1
aeo-fix-r2
aeo-fix-r3
aeo-fix-r4
aeo-jew-r1
aeo-jew-r2
aeo-jew-r3
aeo-jew-r4
aeo-page

08-audit/acceptance-01/blind/aeo/aeo-crm-r2:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r3:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r4:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r5:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-crm-r5/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r1:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r2:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r3:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r4:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-fix-r4/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r1:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r2:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r3:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r4:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-jew-r4/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/aeo/aeo-page:
pack
verdict.json

08-audit/acceptance-01/blind/aeo/aeo-page/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/aeo/aeo-page/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest:
digest-2026-W47
digest-2026-W47-r2
digest-2026-W47-r3
digest-2026-W47-r4
digest-2026-W47-r5
digest-2026-W47-r6
digest-2026-W47-r7
digest-2026-W47-r8

08-audit/acceptance-01/blind/digest/digest-2026-W47:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r6/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r7/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r8/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email:
email-cold
email-cold-r10
email-cold-r11
email-cold-r12
email-cold-r13
email-cold-r14
email-cold-r2
email-cold-r3
email-cold-r4
email-cold-r5
email-cold-r6
email-cold-r7
email-cold-r8
email-cold-r9
email-warm
email-warm-r10
email-warm-r11
email-warm-r12
email-warm-r13
email-warm-r14
email-warm-r2
email-warm-r3
email-warm-r4
email-warm-r5
email-warm-r6
email-warm-r7
email-warm-r8
email-warm-r9

08-audit/acceptance-01/blind/email/email-cold:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r10:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r10/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r10/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r10/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r11:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r11/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r11/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r11/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r12:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r12/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r12/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r12/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r13:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r13/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r13/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r13/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r14:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r14/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r14/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r14/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/email/email-cold-r2:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r3:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r3/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r4:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r4/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r5:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r5/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r5/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r5/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r6:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r6/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r6/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r6/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r7:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r7/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r7/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r7/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r8:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r8/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r8/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r8/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-cold-r9:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-cold-r9/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-cold-r9/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-cold-r9/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r10:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r10/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r10/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r10/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r11:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r11/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r11/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r11/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r12:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r12/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r12/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r12/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r13:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r13/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r13/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r13/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r14:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r14/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r14/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r14/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/email/email-warm-r2:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r3:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r3/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r4:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r4/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r5:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r5/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r5/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r5/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r6:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r6/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r6/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r6/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r7:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r7/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r7/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r7/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r8:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r8/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r8/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r8/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email/email-warm-r9:
pack
verdict.json

08-audit/acceptance-01/blind/email/email-warm-r9/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/email/email-warm-r9/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/email/email-warm-r9/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/motion:
_matched
motion-blocks-r1
motion-blocks-r2
motion-blocks-r3

08-audit/acceptance-01/blind/motion/_matched:
comparison

08-audit/acceptance-01/blind/motion/_matched/comparison:
sheet-1.png
sheet-2.png
sheet-3.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1:
pack
verdict.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges:
carbon
opus
sol

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/A/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/carbon/items/E/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/C/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/E/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/A/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/B/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/C/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/sol/items/E/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2:
pack
verdict.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges:
carbon
opus
sol

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/A/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/B/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/C/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/opus/items/E/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/A/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/B/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/C/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/D/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/judges/sol/items/E/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3:
pack
verdict.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges:
carbon
opus
sol

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/B/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/carbon/items/E/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/A/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/C/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/A/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/B/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/C/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/D/frames:
001.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/judges/sol/items/E/frames:
001.png
002.png
003.png

08-audit/acceptance-01/blind/motion/motion-blocks-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script:
day1-who-we-are
day1-who-we-are-r2
day1-who-we-are-r3
day1-who-we-are-r4
day1-who-we-are-r5
day2-r1
day2-r2
day2-r3
day3-r1
day3-r2
day3-r3
day4-r1
day4-r2
day4-r3
day5-r1
day5-r2
day5-r3
day6-r1
day6-r2
day6-r3
day7-r1
day7-r2
day7-r3
day8-r1
day8-r2
day8-r3
verdicts.json

08-audit/acceptance-01/blind/script/day1-who-we-are:
inputs
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are/inputs:
brief.txt
candidate.txt
comparison.txt
matched.json
slop-1.txt
slop-2.txt
slop-3.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r4:
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r5:
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are-r5/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day2-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day2-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day2-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day2-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day2-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day2-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day2-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day2-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day2-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day2-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day2-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day2-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day2-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day3-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day3-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day3-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day3-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day3-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day3-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day3-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day3-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day3-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day3-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day3-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day3-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day3-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day4-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day4-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day4-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day4-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day4-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day4-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day4-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day4-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day4-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day4-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day4-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day4-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day4-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day5-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day5-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day5-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day5-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day5-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day5-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day5-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day5-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day5-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day5-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day5-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day5-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day5-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day6-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day6-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day6-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day6-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day6-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day6-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day6-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day6-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day6-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day6-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day6-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day6-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day6-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day7-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day7-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day7-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day7-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day7-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day7-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day7-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day7-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day7-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day7-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day7-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day7-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day7-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/script/day8-r1:
pack
verdict.json

08-audit/acceptance-01/blind/script/day8-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day8-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day8-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day8-r2:
pack
verdict.json

08-audit/acceptance-01/blind/script/day8-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day8-r2/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day8-r2/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/script/day8-r3:
pack
verdict.json

08-audit/acceptance-01/blind/script/day8-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day8-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day8-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day8-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/still:
carousel
carousel-r2
carousel-r3
covers
covers-r2
covers-r3

08-audit/acceptance-01/blind/still/carousel:
pack
verdict.json

08-audit/acceptance-01/blind/still/carousel/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/carousel/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/still/carousel/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/still/carousel-r2:
pack
verdict.json

08-audit/acceptance-01/blind/still/carousel-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/carousel-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r2/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/still/carousel-r3:
pack
verdict.json

08-audit/acceptance-01/blind/still/carousel-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/carousel-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/carousel-r3/pack/judges/sol/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/carousel-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/still/covers:
pack
verdict.json

08-audit/acceptance-01/blind/still/covers/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/covers/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/still/covers/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/still/covers-r2:
pack
verdict.json

08-audit/acceptance-01/blind/still/covers-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/covers-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r2/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/still/covers-r3:
pack
verdict.json

08-audit/acceptance-01/blind/still/covers-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/still/covers-r3/pack/ballots:
carbon.json
opus.json
sol.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/carbon/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/grok/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/opus/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/A:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/A/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/B:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/B/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/C:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/C/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/D:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/D/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/E:
frames
timeline.json

08-audit/acceptance-01/blind/still/covers-r3/pack/judges/sol/items/E/frames:
001.png

08-audit/acceptance-01/blind/still/covers-r3/pack/sealed:
key.enc.json

08-audit/acceptance-01/blind/video:
_matched
day01-video
day01-video-r1
product-film-r1

08-audit/acceptance-01/blind/video/_matched:
comparison.mp4
comparison.vtt

08-audit/acceptance-01/blind/video/day01-video:
pack
verdict.json

08-audit/acceptance-01/blind/video/day01-video/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/video/day01-video/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/C:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/A:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/C:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/A:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/C:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/D:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video/pack/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/video/day01-video-r1:
pack
verdict.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/video/day01-video-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/D:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/B:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/A:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/B:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/C:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/day01-video-r1/pack/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/day01-video-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/video/product-film-r1:
pack
verdict.json

08-audit/acceptance-01/blind/video/product-film-r1/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/video/product-film-r1/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/B:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/A:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/B:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/A:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/D:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/D:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/E:
captions.vtt
frames
timeline.json

08-audit/acceptance-01/blind/video/product-film-r1/pack/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png
008.png
009.png
010.png
011.png
012.png
013.png
014.png
015.png
016.png
017.png
018.png
019.png
020.png
021.png
022.png
023.png
024.png
025.png
026.png
027.png

08-audit/acceptance-01/blind/video/product-film-r1/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/checks:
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
HG4.json
HG5.json
HG6.json
HG7.json
HG8.json
HG9.json
I1.json
I2.json
I3.json
I4-comparison.md
J1.json
K1.json

08-audit/acceptance-01/openmausbot:
__pycache__
capture-pinned.sh
capture_pilot.py
ops
receipts

08-audit/acceptance-01/openmausbot/__pycache__:
capture_pilot.cpython-312.pyc

08-audit/acceptance-01/openmausbot/ops:
capture-launchd-alert.sh
capture-launchd.sh
capture-runs.sh
launchd-alert-receipt.txt
launchd-receipt.txt
runs-receipt.txt

08-audit/acceptance-01/openmausbot/receipts:
a-routine-fires.txt
b-card-private-route.txt
c-send-refused-without-card.txt
d-no-billing-key-no-api-traffic.txt
e-token-cap-stops-runaway.txt
f-pinned-head-licence-update.txt
g-pilot-closed.txt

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

08-audit/checks/__pycache__:
A1.cpython-312.pyc
A2.cpython-312.pyc
A3.cpython-312.pyc
A4.cpython-312.pyc
B1.cpython-312.pyc
B2.cpython-312.pyc
B3.cpython-312.pyc
B4.cpython-312.pyc
B5.cpython-312.pyc
C1.cpython-312.pyc
C2.cpython-312.pyc
C3.cpython-312.pyc
C4.cpython-312.pyc
D1.cpython-312.pyc
D2.cpython-312.pyc
D3.cpython-312.pyc
D4.cpython-312.pyc
D5.cpython-312.pyc
D6.cpython-312.pyc
D7.cpython-312.pyc
D8.cpython-312.pyc
E1.cpython-312.pyc
E2.cpython-312.pyc
E3.cpython-312.pyc
E4.cpython-312.pyc
F1.cpython-312.pyc
F2.cpython-312.pyc
G1.cpython-312.pyc
G2.cpython-312.pyc
H1.cpython-312.pyc
H2.cpython-312.pyc
HG1.cpython-312.pyc
HG2.cpython-312.pyc
HG3.cpython-312.pyc
HG4.cpython-312.pyc
HG5.cpython-312.pyc
HG6.cpython-312.pyc
HG7.cpython-312.pyc
HG8.cpython-312.pyc
HG9.cpython-312.pyc
I1.cpython-312.pyc
I2.cpython-312.pyc
I3.cpython-312.pyc
I4.cpython-312.pyc
J1.cpython-312.pyc
K1.cpython-312.pyc

08-audit/checks/reviews:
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

08-audit/checks/reviews/transcripts:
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
t1-H2.md
t1-HG1.md
t1-HG2.exit
t1-HG2.md
t1-HG3.md
t1-HG4.md
t1-HG5.md
t1-HG6.md
t1-HG7.md
t1-HG8.md
t2-A1.exit
t2-A1.md
t2-A2.exit
t2-A2.md
t2-A3.exit
t2-A3.md
t2-A4.exit
t2-A4.md
t2-B1.md
t2-B2.exit
t2-B2.md
t2-B3.md
t2-B5.exit
t2-B5.md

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

08-audit/gate-tests/__pycache__:
conftest.cpython-312-pytest-9.1.1.pyc
conftest.cpython-313-pytest-9.2.0.pyc
gatelib.cpython-312.pyc
gatelib.cpython-313.pyc
test_smoke_flow.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b1:
__pycache__
test_b1_no_publish.py
test_b1_sinks.py

08-audit/gate-tests/b1/__pycache__:
test_b1_no_publish.cpython-312-pytest-9.1.1.pyc
test_b1_no_publish.cpython-313-pytest-9.2.0.pyc
test_b1_sinks.cpython-312-pytest-9.1.1.pyc
test_b1_sinks.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b2:
__pycache__
test_b2_digest_binding.py

08-audit/gate-tests/b2/__pycache__:
test_b2_digest_binding.cpython-312-pytest-9.1.1.pyc
test_b2_digest_binding.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b3:
__pycache__
test_b3_carrier_result.py
test_b3_identity.py

08-audit/gate-tests/b3/__pycache__:
test_b3_carrier_result.cpython-312-pytest-9.1.1.pyc
test_b3_carrier_result.cpython-313-pytest-9.2.0.pyc
test_b3_identity.cpython-312-pytest-9.1.1.pyc
test_b3_identity.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b4:
__pycache__
_worker.py
test_b4_concurrency.py
test_b4_lifecycle.py

08-audit/gate-tests/b4/__pycache__:
test_b4_concurrency.cpython-312-pytest-9.1.1.pyc
test_b4_concurrency.cpython-313-pytest-9.2.0.pyc
test_b4_lifecycle.cpython-312-pytest-9.1.1.pyc
test_b4_lifecycle.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b5:
__pycache__
test_b5_audit_chain.py
test_b5_spend.py

08-audit/gate-tests/b5/__pycache__:
test_b5_audit_chain.cpython-312-pytest-9.1.1.pyc
test_b5_audit_chain.cpython-313-pytest-9.2.0.pyc
test_b5_spend.cpython-312-pytest-9.1.1.pyc
test_b5_spend.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b6:
__pycache__
test_b6_mausbot_card.py

08-audit/gate-tests/b6/__pycache__:
test_b6_mausbot_card.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/fixes:
__pycache__
test_d6_acceptance.py
test_p02_review_fixes.py

08-audit/gate-tests/fixes/__pycache__:
test_p02_review_fixes.cpython-312-pytest-9.1.1.pyc
test_p02_review_fixes.cpython-313-pytest-9.2.0.pyc

08-audit/judge-runs:
calibration-aeo-20261119T112641
calibration-aeo-20261119T114445
calibration-aeo-20261119T121604
calibration-aeo-20261119T124550-1
calibration-aeo-20261119T125358-2
calibration-aeo-20261119T130204-3
calibration-aeo-20261119T215653-1
calibration-aeo-20261119T220536-2
calibration-aeo-20261119T221313-3
calibration-aeo-20261119T230703-1
calibration-aeo-20261119T231454-2
calibration-aeo-20261119T232348-3
calibration-aeo-20261120T002548-1
calibration-aeo-20261120T003227-2
calibration-aeo-20261120T004144-3
calibration-aeo-20261120T054840-1
calibration-aeo-20261120T055819-2
calibration-aeo-20261120T060625-3
calibration-digest-20261119T112641
calibration-digest-20261119T114445
calibration-digest-20261119T124550-1
calibration-digest-20261119T125347-2
calibration-digest-20261119T130301-3
calibration-digest-20261119T222018-1
calibration-digest-20261119T222850-2
calibration-digest-20261119T224102-3
calibration-digest-20261119T225135-1
calibration-digest-20261120T002548-1
calibration-digest-20261120T004022-2
calibration-digest-20261120T004825-3
calibration-digest-20261120T054840-1
calibration-digest-20261120T055744-2
calibration-digest-20261120T060752-3
calibration-email-20261119T112434
calibration-email-20261119T114445
calibration-email-20261119T124550-1
calibration-email-20261119T125550-2
calibration-email-20261119T130608-3
calibration-email-20261120T054840-1
calibration-email-20261120T055809-2
calibration-email-20261120T060504-3
calibration-email-20261120T064234-1
calibration-email-20261120T064325-2
calibration-email-20261120T064412-3
calibration-motion-20261120T033147-1
calibration-motion-20261120T034926-2
calibration-motion-20261120T041357-3
calibration-motion-20261120T042724-1
calibration-motion-20261120T054840-1
calibration-motion-20261120T055910-2
calibration-motion-20261120T060752-3
calibration-motion-20261120T062159-1
calibration-motion-20261120T062300-2
calibration-motion-20261120T062452-3
calibration-motion-20261120T063204-2
calibration-motion-20261120T063226-3
calibration-motion-20261120T063245-1
calibration-motion-20261120T063435-2
calibration-motion-20261120T063529-3
calibration-script-20261119T112434
calibration-script-20261119T114445
calibration-script-20261119T124412-1
calibration-script-20261119T124550-1
calibration-script-20261119T125319-2
calibration-script-20261119T130056-3
calibration-script-20261120T054840-1
calibration-script-20261120T055908-2
calibration-script-20261120T060808-3
calibration-script-20261120T062159-1
calibration-script-20261120T062248-2
calibration-script-20261120T062336-3
calibration-still-20261119T113312
calibration-still-20261119T114445
calibration-still-20261119T124550-1
calibration-still-20261119T125329-2
calibration-still-20261119T130328-3
calibration-still-20261120T054840-1
calibration-still-20261120T055942-2
calibration-still-20261120T060832-3
calibration-still-20261120T062159-1
calibration-still-20261120T062346-2
calibration-still-20261120T062531-3
calibration-still-20261120T063632-1
calibration-still-20261120T063723-2
calibration-still-20261120T063828-3
calibration-still-20261120T063945-1
calibration-still-20261120T064044-2
calibration-still-20261120T064133-3
calibration-video-20261119T113312
calibration-video-20261119T114445
calibration-video-20261119T124550-1
calibration-video-20261119T125428-2
calibration-video-20261119T130418-3
calibration-video-20261120T054840-1
calibration-video-20261120T060003-2
calibration-video-20261120T060948-3
dropped.jsonl
probe-20261119T111535
probe-20261119T215500

08-audit/judge-runs/calibration-aeo-20261119T112641:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T112641/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T112641/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T112641/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T121604:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T121604/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T121604/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T121604/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T125358-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T125358-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T130204-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T215653-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T215653-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T215653-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T220536-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T220536-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T220536-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T221313-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T221313-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T221313-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T230703-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T230703-1/ballots:
grok.json

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges:
grok

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T230703-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T231454-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T231454-2/ballots:
grok.json

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges:
grok

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T231454-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261119T232348-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261119T232348-3/ballots:
grok.json

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges:
grok

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261119T232348-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T002548-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T002548-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T002548-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T003227-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T003227-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T003227-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T004144-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T004144-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T004144-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T055819-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T055819-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T055819-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-aeo-20261120T060625-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-aeo-20261120T060625-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-aeo-20261120T060625-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T112641:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T112641/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T112641/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T112641/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T125347-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T125347-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T130301-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T130301-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T222018-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T222018-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222018-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T222850-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T222850-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T222850-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T224102-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T224102-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T224102-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261119T225135-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261119T225135-1/ballots:
grok.json

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges:
grok

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261119T225135-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T002548-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T002548-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T002548-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T004022-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T004022-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004022-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T004825-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T004825-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T004825-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T055744-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T055744-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T055744-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-digest-20261120T060752-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-digest-20261120T060752-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-digest-20261120T060752-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261119T112434:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261119T112434/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261119T112434/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T112434/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261119T125550-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261119T125550-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261119T125550-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T125550-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261119T130608-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261119T130608-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261119T130608-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261119T130608-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T055809-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T055809-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261120T055809-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T055809-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T060504-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T060504-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-email-20261120T060504-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T060504-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T064234-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T064234-1/ballots:
sol.json

08-audit/judge-runs/calibration-email-20261120T064234-1/judges:
sol

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T064234-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T064325-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T064325-2/ballots:
sol.json

08-audit/judge-runs/calibration-email-20261120T064325-2/judges:
sol

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T064325-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-email-20261120T064412-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-email-20261120T064412-3/ballots:
sol.json

08-audit/judge-runs/calibration-email-20261120T064412-3/judges:
sol

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-email-20261120T064412-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T033147-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T033147-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T033147-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T033147-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T034926-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T034926-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T034926-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T034926-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T041357-3:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T041357-3/ballots:
carbon.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T041357-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T041357-3/sealed:
key.enc.json

08-audit/judge-runs/calibration-motion-20261120T042724-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T042724-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T042724-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T042724-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T054840-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T055910-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T055910-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T055910-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T055910-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T060752-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T060752-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T060752-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T060752-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T062159-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T062159-1/ballots:
grok.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges:
grok
sol

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062159-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062159-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T062300-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T062300-2/ballots:
sol.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges:
sol

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062300-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062300-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T062452-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T062452-3/ballots:
sol.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges:
sol

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T062452-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T062452-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T063204-2:
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges:
grok

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063204-2/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063204-2/sealed:
key.enc.json

08-audit/judge-runs/calibration-motion-20261120T063226-3:
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges:
grok

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063226-3/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063226-3/sealed:
key.enc.json

08-audit/judge-runs/calibration-motion-20261120T063245-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T063245-1/ballots:
sol.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges:
sol

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063245-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063245-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T063435-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T063435-2/ballots:
sol.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges:
sol

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063435-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063435-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-motion-20261120T063529-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-motion-20261120T063529-3/ballots:
sol.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges:
sol

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-motion-20261120T063529-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-motion-20261120T063529-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T112434:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T112434/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261119T112434/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T112434/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T124412-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T124412-1/ballots:
sol.json

08-audit/judge-runs/calibration-script-20261119T124412-1/judges:
sol

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T124412-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T125319-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T125319-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261119T125319-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T125319-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261119T130056-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261119T130056-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261119T130056-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261119T130056-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T055908-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T055908-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261120T055908-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T055908-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T060808-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T060808-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-script-20261120T060808-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/carbon/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/grok/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/judges/sol/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T060808-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T062159-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T062159-1/ballots:
opus.json

08-audit/judge-runs/calibration-script-20261120T062159-1/judges:
opus

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T062159-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T062248-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T062248-2/ballots:
opus.json

08-audit/judge-runs/calibration-script-20261120T062248-2/judges:
opus

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T062248-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-script-20261120T062336-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-script-20261120T062336-3/ballots:
opus.json

08-audit/judge-runs/calibration-script-20261120T062336-3/judges:
opus

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/A:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/B:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/C:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/D:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/E:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/judges/opus/items/F:
content.txt

08-audit/judge-runs/calibration-script-20261120T062336-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261119T113312:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261119T113312/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261119T113312/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T113312/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261119T125329-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261119T125329-2/ballots:
carbon.json
grok.json
opus.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T125329-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261119T130328-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261119T130328-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261119T130328-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T054840-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T055942-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T055942-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T055942-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T055942-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T060832-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T060832-3/ballots:
carbon.json
grok.json
opus.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/carbon/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/grok/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/opus/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T060832-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T060832-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T062159-1:
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T062159-1/judges:
sol

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062159-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062159-1/sealed:
key.enc.json

08-audit/judge-runs/calibration-still-20261120T062346-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T062346-2/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges:
sol

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062346-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062346-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T062531-3:
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T062531-3/judges:
sol

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T062531-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T062531-3/sealed:
key.enc.json

08-audit/judge-runs/calibration-still-20261120T063632-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T063632-1/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges:
sol

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063632-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063632-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T063723-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T063723-2/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges:
sol

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063723-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063723-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T063828-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T063828-3/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges:
sol

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063828-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063828-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T063945-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T063945-1/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges:
sol

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T063945-1/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T063945-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T064044-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T064044-2/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges:
sol

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064044-2/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064044-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-still-20261120T064133-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-still-20261120T064133-3/ballots:
sol.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges:
sol

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/A:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/A/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/B:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/B/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/C:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/C/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/D:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/D/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/E:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/E/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/F:
frames
timeline.json

08-audit/judge-runs/calibration-still-20261120T064133-3/judges/sol/items/F/frames:
001.png

08-audit/judge-runs/calibration-still-20261120T064133-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261119T113312:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261119T113312/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261119T113312/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T113312/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261119T114445:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261119T114445/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261119T114445/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T114445/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261119T124550-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261119T124550-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261119T124550-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T124550-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261119T125428-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261119T125428-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261119T125428-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T125428-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261119T130418-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261119T130418-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261119T130418-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261120T054840-1:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261120T054840-1/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261120T054840-1/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T054840-1/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T054840-1/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261120T060003-2:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261120T060003-2/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261120T060003-2/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060003-2/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060003-2/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/calibration-video-20261120T060948-3:
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed

08-audit/judge-runs/calibration-video-20261120T060948-3/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/judge-runs/calibration-video-20261120T060948-3/judges:
carbon
grok
opus
sol

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/carbon/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/grok/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/opus/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol:
brief.md
items

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items:
A
B
C
D
E
F

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/A:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/A/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/B:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/B/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/C:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/C/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/D:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/D/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/E:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/E/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/F:
frames
timeline.json
transcript.txt

08-audit/judge-runs/calibration-video-20261120T060948-3/judges/sol/items/F/frames:
001.png
002.png
003.png
004.png
005.png
006.png
007.png

08-audit/judge-runs/calibration-video-20261120T060948-3/sealed:
key.enc.json
key.opened.json

08-audit/judge-runs/probe-20261119T111535:
decoy.png
final.png
pic.png
probe.json

08-audit/judge-runs/probe-20261119T215500:
decoy.png
final.png
pic.png
probe.json

08-audit/reviews:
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

08-audit/verify:
astra
run.lock

08-audit/verify/astra:
aeo-email-measure.md
aeo-email-measure.receipt.json
foundation.md
foundation.receipt.json
gates.md
gates.receipt.json
intel.md
intel.receipt.json
judging-ops.md
judging-ops.receipt.json
product-stills.md
product-stills.receipt.json
video-a.md
video-a.receipt.json
video-b.md
video-b.receipt.json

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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|HG-8' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 03-pipelines/verify 03-pipelines 08-audit' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 12ms:
03-pipelines:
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

03-pipelines/verify:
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

08-audit:
acceptance-01
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/index.py 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     376 03-pipelines/verify/runner.py
     353 03-pipelines/verify/ctx.py
     455 03-pipelines/verify/checklib.py
     323 03-pipelines/verify/index.py
     641 08-audit/findings.jsonl
    2148 total

 succeeded in 407ms:
01-plan/RUBRIC.md:31:| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:486:{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by 
08-audit/findings.jsonl:487:{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed"
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}

 succeeded in 740ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests 03-pipelines/_lib 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/_lib:
__init__.py
__pycache__
assets.py
atomic.py
budget.py
builtin_cli.py
data.py
db.py
envsafe.py
footage.py
hashing.py
manifest.py
models.py
paths.py
runlog.py
schema.py
secrets_scan.py
tests
versions.py

03-pipelines/verify/tests:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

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

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 245 255' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 483 488' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 626 631' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 1 195' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 172ms:
   245  {"fix":"`_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released","id":"P12-W13","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:154 timeout kills only the immediate child","verdict":"Real"}
   246  {"fix":"Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally`","id":"P12-W14","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:135 receipt c global counts, no argument check","verdict":"Real"}
   247  {"fix":"Calendar entries come from `slots.interval_times`; test asserts equality","id":"P12-N15","package":"P12","severity":"NIT","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/plist.py:38 inbox plist 32 triggers vs 31 slots","verdict":"Real"}
   248  {"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"No rebuild from an empty O/","verdict":"REAL"}
   249  {"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"receipt path hardcoded to acceptance-01 and lives inside ephemeral A/","verdict":"REAL"}
   250  {"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"a fabricated sent=true receipt is not read back from Slack","verdict":"REAL"}
   251  {"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel","verdict":"REAL, named gap accepted"}
   252  {"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Package reviews are not bound to the current engine and gate file bytes","verdict":"REAL, open"}
   253  {"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Review records are not bound to the reviewed file hashes or commit","verdict":"REAL, open"}
   254  {"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
   255  {"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equality) and must agree.","id":"P13-A1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Tool versions (incl. claude/codex/agy) accepted from doctor's report; claude/codex/agy only needed ok:true","verdict":"Real"}

 succeeded in 170ms:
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

 succeeded in 289ms:
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
   485  {"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the full-run parts by design (0 of 43 rows recorded in that run).","id":"P13-HGb-8.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Full-run detection accepts a trimmed row list and leftover late records","verdict":"Real"}
   486  {"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by any amount","verdict":"Real"}
   487  {"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"engine db verify false-fails when runs.jsonl grows during the run","verdict":"Real"}
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}

 succeeded in 320ms:
   626  {"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
   627  {"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
   628  {"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
   629  {"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
   630  {"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
   631  {"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}

 succeeded in 289ms:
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
   132      """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   143          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   144          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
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

codex
HG8 rebuilds selected derived files, but the rubric requires rebuilding every score from empty output and audit folders. I’m tracing that gap and checking whether the second pass can affect the real engine tree.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/index.py 1 165' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 03-pipelines/plan' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PIPELINE.md
__init__.py
__pycache__
brief.py
build.py
cli.py
render.py
tests
themes.py

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 240 376' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|acceptance-01|tempdir|rmtree' 03-pipelines/verify/checklib.py 03-pipelines/verify/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 165 353' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 159ms:
     1  """The offline review index: `O/review.html` and `O/manifest.json`.
     2  
     3  One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
     4  and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
     5  `check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
     6  SHA-256 equals the file's, and every manifest entry is linked.
     7  
     8  Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
     9  `score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
    10  """
    11  from __future__ import annotations
    12  
    13  import html
    14  import json
    15  import os
    16  import posixpath
    17  import re
    18  from html.parser import HTMLParser
    19  from urllib.parse import quote, unquote, urlsplit
    20  from pathlib import Path
    21  
    22  from _lib.atomic import atomic_write_bytes, atomic_write_json
    23  from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    24  
    25  ACCEPT = "acceptance-01"
    26  SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    27  SKIP_DIRS = {"__pycache__"}
    28  KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    29           ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    30  GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    31  
    32  
    33  def o_files(O: Path) -> list[Path]:
    34      out = []
    35      for dp, dn, fn in os.walk(O):
    36          dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    37          for f in sorted(fn):
    38              if f in SKIP_NAMES and Path(dp) == O:
    39                  continue
    40              if f == ".DS_Store":
    41                  continue
    42              out.append(Path(dp) / f)
    43      return out
    44  
    45  
    46  def a_files(root: Path, name: str = ACCEPT) -> list[Path]:
    47      A = root / "08-audit" / name
    48      out = []
    49      for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    50          if (A / name).is_file():
    51              out.append(A / name)
    52      if (A / "checks").is_dir():
    53          out += sorted((A / "checks").glob("*.json"))
    54          out += sorted((A / "checks").glob("*.md"))          # I4-comparison.md: the code score against Astra, row by row
    55      for extra in (root / "08-audit" / "findings.jsonl",):
    56          if extra.is_file():
    57              out.append(extra)
    58      return out
    59  
    60  
    61  def rel_to(O: Path, p: Path) -> str:
    62      """The path of p relative to O, without following symlinks inside O (a link is listed where it sits)."""
    63      return posixpath.relpath(Path(os.path.abspath(p)).as_posix(), Path(os.path.abspath(O)).as_posix())
    64  
    65  
    66  def entry(O: Path, p: Path) -> dict:
    67      return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    68              "kind": KINDS.get(p.suffix.lower(), "file")}
    69  
    70  
    71  def o_digest(entries: list[dict]) -> str:
    72      return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    73  
    74  
    75  def digest_of_outputs(root: Path) -> str:
    76      """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    77      O = Path(root) / "07-outputs" / ACCEPT
    78      return o_digest([entry(O, p) for p in o_files(O)])
    79  
    80  
    81  def group(path: str) -> str:
    82      head = path.split("/", 1)[0]
    83      if head.startswith(".."):
    84          return "evidence"
    85      return head if "/" in path else "top level"
    86  
    87  
    88  def _fmt(n: int) -> str:
    89      for u in ("B", "KB", "MB", "GB"):
    90          if n < 1024 or u == "GB":
    91              return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    92          n /= 1024
    93      return f"{n} B"
    94  
    95  
    96  CSS = """
    97  :root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    98  @media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    99  *{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
   100  body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
   101  main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
   102  h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
   103  h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   104  p{margin:6px 0}.lede{max-width:70ch}
   105  .tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   106  .tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   107  .tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   108  .tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   109  details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   110  summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   111  summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   112  table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   113  th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   114  td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   115  td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   116  a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   117  .ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   118  code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   119  .scroll{overflow-x:auto}
   120  """
   121  
   122  
   123  def _row_link(e: dict) -> str:
   124      p = e["path"]
   125      return (f'<tr><td><a href="{html.escape(quote(p, safe="/"), quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   126              f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   127  
   128  
   129  def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   130      groups: dict[str, list[dict]] = {}
   131      for e in files:
   132          groups.setdefault(group(e["path"]), []).append(e)
   133      names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   134      parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   135               f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   136               "<h1>Acceptance 01 review</h1>",
   137               "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   138               "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   139      tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   140      if summary:
   141          t = summary["totals"]
   142          tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   143                   (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   144      parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   145      if summary:
   146          t = summary["totals"]
   147          res = "PASS" if t["pass"] else "NOT PASSED"
   148          parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   149                       f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   150      if waiting:
   151          parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   152          for w in waiting:
   153              parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   154                           f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   155          parts.append("</table></div>")
   156      parts.append("<h2>Example outputs</h2>")
   157      for g in names:
   158          es = groups[g]
   159          size = sum(e["bytes"] for e in es)
   160          parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   161                       "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   162      if evidence:
   163          parts.append("<h2>Evidence behind the score</h2>"
   164                       f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   165                       "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|empty_o|jsonl_counts|runs_since|repeat|reproduc' 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 162ms:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:119:    shutil.rmtree(p, ignore_errors=True)
03-pipelines/verify/checklib.py:203:        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
03-pipelines/verify/checklib.py:427:        return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
03-pipelines/verify/cli.py:3:    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
03-pipelines/verify/cli.py:62:    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
03-pipelines/verify/cli.py:82:    name = args.run or "acceptance-01"
03-pipelines/verify/cli.py:83:    if name != "acceptance-01" and (not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name) or not (
03-pipelines/verify/cli.py:85:        print(f"engine verify: unknown run {name!r}; a run is a folder under 08-audit/ or 07-outputs/ (acceptance-01)", file=sys.stderr)
03-pipelines/verify/cli.py:151:    p = root / "08-audit" / "acceptance-01" / "score.json"
03-pipelines/verify/cli.py:153:        print("no score yet: run `engine verify --run acceptance-01 --all`")
03-pipelines/verify/cli.py:184:    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")

 succeeded in 170ms:
   240          x = recs.get(r.id)
   241          if x is None:
   242              continue
   243          cg = x["code_gate"]
   244          out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   245                  f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   246                  f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   247                  f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   248                  f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   249                  f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   250                  f"- Observed: {cell(x.get('observed'), 900)}"]
   251          if x.get("blocker"):
   252              out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   253          for c in x["commands"][:6]:
   254              out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   255          out.append("")
   256      return "\n".join(out) + "\n"
   257  
   258  
   259  def post_scan(root: Path, files: list[Path]) -> list[str]:
   260      """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   261      try:
   262          spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   263          mod = importlib.util.module_from_spec(spec)
   264          spec.loader.exec_module(mod)
   265          pats = dict(getattr(mod, "PATTERNS"))
   266      except Exception as exc:                         # no patterns: fail closed
   267          return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   268      hits = []
   269      for f in files:
   270          if not f.is_file():
   271              continue
   272          t = f.read_text(encoding="utf-8", errors="replace")
   273          hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   274      return hits
   275  
   276  
   277  class RunLocked(RuntimeError):
   278      """Another verify run holds this root."""
   279  
   280  
   281  def _take_run_lock(root: Path):
   282      """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
   283      flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
   284      d = Path(root) / "08-audit" / "verify"
   285      d.mkdir(parents=True, exist_ok=True)
   286      fh = open(d / "run.lock", "a+")
   287      try:
   288          fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
   289      except OSError:
   290          fh.close()
   291          raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
   292      return fh
   293  
   294  
   295  def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   296              reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True,
   297              name: str = ACCEPT) -> tuple[dict, int]:
   298      """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
   299      root = Path(root)
   300      lock = _take_run_lock(root) if write else None
   301      prev_root = os.environ.get("ZS_ENGINE_ROOT")
   302      os.environ["ZS_ENGINE_ROOT"] = str(root)
   303      P = paths(root, name)
   304      started = utc()
   305      run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   306      rows = vrubric.load(root)
   307      core = codegate.check_core(root)
   308      shared = ctxmod.Shared(root, run_id, name)
   309      cleared: list[str] = []
   310      try:
   311          if only is None and write:
   312              cleared = clear_outputs(root, name)
   313          if write:
   314              P["checks"].mkdir(parents=True, exist_ok=True)
   315          shared.cleared = cleared                                   # type: ignore[attr-defined]
   316          shared.write = write                                       # type: ignore[attr-defined]  (a check that writes an artefact skips it on a dry run)
   317          shared.started = started                                   # type: ignore[attr-defined]
   318          shared.rows = rows                                         # type: ignore[attr-defined]
   319          shared.core = core                                         # type: ignore[attr-defined]
   320          shared.dec = (decisions.refresh(root, reader=reader, offline=offline) if write      # type: ignore[attr-defined]
   321                        else decisions.status(root, reader=reader, offline=offline))
   322          shared.reader = reader                                     # type: ignore[attr-defined]
   323          pre = ctxmod.Ctx(shared, "_pre")
   324          if only is None and rebuild_db and write:
   325              db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   326              shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   327          if index and only is None and write:
   328              from . import index as idx
   329              idx.build(root, phase=1)
   330          for pipe, sub in (SLOW if only is None else ()):
   331              pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   332          recs: dict[str, dict] = {}
   333          shared.results = recs
   334          for row in order(rows, only):
   335              say(f"  {row.id:<4} ...")
   336              rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
   337              recs[row.id] = rec
   338              say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   339          frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
   340          fsum = findings.summary(frows)
   341          totals = score(rows, recs, fsum, held_tracked(frows, recs))
   342          finished = utc()
   343          doc = {"schema": "score-v1", "run_id": run_id, "acceptance": name, "root": str(root), "started_at": started,
   344                 "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   345                 "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   346                 "partial_run": only is not None, "totals": totals, "findings": fsum,
   347                 "decisions": {k: v["state"] for k, v in shared.dec.items()},
   348                 "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   349                           "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{name}/checks/{r.id}.json",
   350                           "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
   351                          for r in rows if r.id in recs]}
   352          if write and only is None:
   353              def emit() -> None:
   354                  atomic_write_json(P["score"], doc)
   355                  atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   356              emit()
   357              if index:
   358                  from . import index as idx
   359                  chk = idx.build(root, phase=2)
   360                  hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
   361                  doc["index"], doc["post_scan"] = chk, hits
   362                  if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
   363                      totals["pass"] = False
   364                      totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
   365                      emit()
   366                      doc["index"] = idx.build(root, phase=2)
   367                  atomic_write_json(P["score"], doc)
   368          return doc, (0 if totals["pass"] else 1)
   369      finally:
   370          shared.close()
   371          if lock is not None:
   372              lock.close()
   373          if prev_root is None:
   374              os.environ.pop("ZS_ENGINE_ROOT", None)
   375          else:
   376              os.environ["ZS_ENGINE_ROOT"] = prev_root

 succeeded in 225ms:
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
   351  
   352  def env_has(name: str) -> bool:
   353      return bool(os.environ.get(name))

 succeeded in 192ms:
03-pipelines/verify/tests/test_verify.py:274:    def test_a_real_codex_tail_with_hook_lines_and_a_repeated_message_authenticates(self):
03-pipelines/verify/tests/test_verify.py:279:        ok, _ = codegate._authenticate_session(txt + "VERDICT: CLEAN\nanother line\n")      # text after the repeat is not Sol's
03-pipelines/verify/tests/test_verify.py:1131:    def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/cli.py 75 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes 08-audit/checks 03-pipelines/_lib/tests 03-pipelines/plan/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/_lib/tests:
__init__.py
__pycache__
_worker.py
helpers.py
test_budget_policy.py
test_data.py
test_db.py
test_footage.py
test_manifest.py
test_misc.py
test_models.py
test_review_fixes.py
test_runlog_call_ids.py

03-pipelines/plan/tests:
__pycache__
test_plan_brief.py
test_plan_calendar.py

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

08-audit/gate-tests/fixes:
__pycache__
test_d6_acceptance.py
test_p02_review_fixes.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/db.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/plan/build.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/plan/cli.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1080 1195' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 153ms:
    75          if not offline:                                                # --offline never touches the network
    76              alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    77  
    78  
    79  def _run(args, root: Path) -> int:
    80      from verify import runner
    81      only = [i.upper() for i in args.ids] or None
    82      name = args.run or "acceptance-01"
    83      if name != "acceptance-01" and (not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name) or not (
    84              (root / "08-audit" / name).is_dir() or (root / "07-outputs" / name).is_dir())):
    85          print(f"engine verify: unknown run {name!r}; a run is a folder under 08-audit/ or 07-outputs/ (acceptance-01)", file=sys.stderr)
    86          return 2
    87      if not args.all and not only:
    88          print(__doc__)
    89          return 2
    90      if args.all and only:
    91          only = None
    92      try:
    93          doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild, name=name)
    94      except runner.RunLocked as exc:
    95          print(f"engine verify: {exc}", file=sys.stderr)
    96          return 2
    97      _print_totals(doc)
    98      if args.json:
    99          print(json.dumps(doc["totals"], indent=2, sort_keys=True))
   100      if args.all and not args.run:
   101          _nightly(root, doc, offline=args.offline)
   102      return rc
   103  
   104  
   105  def _decisions(args, root: Path) -> int:
   106      from verify import decisions
   107      if args.post_card:
   108          decisions.refresh(root, offline=True)
   109          row = decisions.post_card(root)
   110          print(f"card posted to {row['channel']} ts {row['ts']}")
   111          return 0
   112      if args.ingest:
   113          done = decisions.ingest(root)
   114          print("recorded: " + (", ".join(done) or "none"))
   115      if args.record:
   116          row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
   117          print(f"recorded {row['id']} by {row['person']}")
   118      st = decisions.refresh(root, offline=args.offline)
   119      for k, v in st.items():
   120          print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   121      return 0
   122  
   123  
   124  def _findings(args, root: Path) -> int:
   125      from verify import findings
   126      if args.compile:
   127          rows = findings.compile_findings(root)
   128          findings.write(root, rows)
   129      s = findings.summary(findings.read(root))
   130      print(json.dumps(s, indent=2, sort_keys=True))
   131      return 0 if not s["open_block"] else 1
   132  
   133  
   134  def _index(args, root: Path, check_only: bool) -> int:
   135      from verify import index
   136      res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   137      print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   138      return 0 if res["ok"] else 1
   139  
   140  
   141  def _astra(args, root: Path) -> int:
   142      from verify import astra
   143      if args.assemble:
   144          from verify import index, vrubric
   145          rows = vrubric.load(root)

 succeeded in 168ms:
     1  """engine plan: build and check the 66-day calendar (calendar.json, calendar.html, data/calendar.jsonl). See PIPELINE.md."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import sys
     6  from pathlib import Path
     7  
     8  SUMMARY = "build, check and render the 66-day content calendar (pillar, ZAB milestone, owner, status, weekly hours)"
     9  
    10  
    11  def register(parser) -> None:
    12      sub = parser.add_subparsers(dest="plan_cmd", metavar="<command>")
    13      p = sub.add_parser("build", help="build calendar.json, calendar.html and data/calendar.jsonl")
    14      p.add_argument("--no-themes", action="store_true", help="skip the Opus theme step (ticket titles fill every later day)")
    15      p.add_argument("--fresh", action="store_true", help="ask Opus for themes again")
    16      p.set_defaults(func=cmd_build)
    17      p = sub.add_parser("check", help="verify calendar.json: 66 rows, key dates, milestones, hours 40/15/15")
    18      p.add_argument("path", nargs="?", help="calendar.json (default 07-outputs/acceptance-01/calendar.json)")
    19      p.set_defaults(func=cmd_check)
    20      p = sub.add_parser("brief", help="write the daily brief for one date (and post it to #agent-inbox with --post-card)")
    21      p.add_argument("--date", help="YYYY-MM-DD (default today)")
    22      p.add_argument("--out", help="output file (default 07-outputs/briefs/<date>.md)")
    23      p.add_argument("--post-card", action="store_true", help="post the brief to the internal #agent-inbox channel")
    24      p.set_defaults(func=cmd_brief)
    25      p = sub.add_parser("week", help="write the plan for the 7 days from a date, from the calendar and the unused events")
    26      p.add_argument("--from", dest="from_date", required=True, help="YYYY-MM-DD, usually a Monday")
    27      p.add_argument("--out", help="output folder (default 07-outputs/plans/<date>)")
    28      p.set_defaults(func=cmd_week)
    29      p = sub.add_parser("html", help="re-render calendar.html from calendar.json")
    30      p.set_defaults(func=cmd_html)
    31      parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    32  
    33  
    34  def _out(root: Path) -> Path:
    35      return root / "07-outputs" / "acceptance-01"
    36  
    37  
    38  def cmd_build(args) -> int:
    39      from _lib import paths, runlog
    40      from _lib.data import Store
    41      from plan import build as B, render, themes
    42      root = paths.engine_root()
    43      doc = B.build(root)
    44      th: dict[int, str] = {}
    45      if not args.no_themes:
    46          cache = _out(root) / "week" / "_work" / "calendar-themes.json"
    47          if args.fresh and cache.exists():
    48              cache.unlink()
    49          try:
    50              with runlog.run("plan", "themes", store=Store(root)) as h:
    51                  th = themes.make(root, doc["rows"], handle=h, cache=cache)
    52          except Exception as exc:                                    # noqa: BLE001 - themes are optional, say so and go on
    53              print(f"themes skipped: {type(exc).__name__}: {exc}", file=sys.stderr)
    54          if th:
    55              doc = B.build(root, themes=th)
    56      w = B.write(root, doc)
    57      render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts")
    58      print(f"wrote {w['json']}\nwrote {_out(root) / 'calendar.html'}\nwrote {w['jsonl']}\n{len(doc['rows'])} rows, {len(th)} themes from Opus")
    59      return cmd_check(type("A", (), {"path": str(w["json"])})())
    60  
    61  
    62  def cmd_check(args) -> int:
    63      from _lib import paths
    64      from plan import build as B
    65      root = paths.engine_root()
    66      p = Path(args.path) if args.path else _out(root) / "calendar.json"
    67      if not p.is_file():
    68          print(f"FAIL no calendar at {p}; run: bin/engine plan build", file=sys.stderr)
    69          return 1
    70      doc = json.loads(p.read_text("utf-8"))
    71      prob, ok = B.check(doc, B.load_keys(root))
    72      for line in ok:
    73          print(f"PASS {line}")
    74      for line in prob:
    75          print(f"FAIL {line}")
    76      print(f"calendar check: {'PASS' if not prob else 'FAIL'} ({len(doc.get('rows') or [])} rows in {p})")
    77      return 0 if not prob else 1
    78  
    79  
    80  def cmd_html(args) -> int:
    81      from _lib import paths
    82      from plan import render
    83      root = paths.engine_root()
    84      doc = json.loads((_out(root) / "calendar.json").read_text("utf-8"))
    85      print(render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts"))
    86      return 0
    87  
    88  
    89  def cmd_brief(args) -> int:
    90      from datetime import date
    91      from _lib import paths
    92      from plan import brief
    93      root = paths.engine_root()
    94      try:
    95          d = date.fromisoformat(args.date) if args.date else date.today()
    96          print(brief.write_brief(root, d, out=Path(args.out) if args.out else None, post_card=args.post_card))
    97      except (ValueError, brief.BriefError) as exc:
    98          print(f"plan brief failed: {exc}", file=sys.stderr)
    99          return 1
   100      return 0
   101  
   102  
   103  def cmd_week(args) -> int:
   104      from datetime import date
   105      from _lib import paths
   106      from plan import brief
   107      root = paths.engine_root()
   108      try:
   109          print(brief.write_week(root, date.fromisoformat(args.from_date), Path(args.out) if args.out else None))
   110      except (ValueError, brief.BriefError) as exc:
   111          print(f"plan week failed: {exc}", file=sys.stderr)
   112          return 1
   113      return 0

 succeeded in 185ms:
     1  """Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.
     2  
     3  Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
     4  Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
     5  Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
     6  row never hides a live one). The primary key is (id, rehearsal).
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import os
    12  import sqlite3
    13  from pathlib import Path
    14  
    15  from . import schema
    16  from .atomic import fsync_dir
    17  from .data import Store, utc_now
    18  
    19  DB_NAME = "engine.sqlite"
    20  USER_VERSION = 1
    21  
    22  
    23  def db_path(store: Store) -> Path:
    24      return store.dir / DB_NAME
    25  
    26  
    27  def _ddl(t: schema.Table) -> list[str]:
    28      cols = []
    29      for f in t.all_fields():
    30          if f.name == "rehearsal":
    31              continue
    32          cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    33      cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    34      cols.append('"raw" TEXT NOT NULL')
    35      cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    36      stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
    37               f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
    38               f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
    39               f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
    40               f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    41      return stmts
    42  
    43  
    44  def _cell(f: schema.Field, v):
    45      if v is None:
    46          return None
    47      if f.type in ("json", "strs"):
    48          return json.dumps(v, ensure_ascii=False, sort_keys=True)
    49      if f.type == "bool":
    50          return 1 if v else 0
    51      return v
    52  
    53  
    54  def rebuild(store: Store | None = None) -> dict:
    55      """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    56      store = store or Store()
    57      target = db_path(store)
    58      store.dir.mkdir(parents=True, exist_ok=True)
    59      tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    60      for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
    61          if stale.exists():
    62              stale.unlink()
    63      report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    64      con = sqlite3.connect(tmp)
    65      try:
    66          con.execute("PRAGMA journal_mode=DELETE")
    67          for t in schema.TABLES.values():
    68              for stmt in _ddl(t):
    69                  con.execute(stmt)
    70              names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
    71              q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
    72                  f'VALUES ({", ".join("?" * len(names))})'
    73              fmap = t.field_map()
    74              expect = {False: 0, True: 0}
    75              inserted = {False: 0, True: 0}
    76              with store.writer_lock():                      # a consistent read of the files
    77                  for flag in (False, True):
    78                      path = store.table_path(t.name, flag)
    79                      for _, row, err in store._iter_file(t.name, path):
    80                          if row is None:
    81                              report["skipped_lines"] += 1
    82                              continue
    83                          expect[flag] += 1
    84                          vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
    85                          vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
    86                          con.execute(q, vals)
    87                          inserted[flag] += 1
    88              report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
    89              if inserted != expect:
    90                  raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
    91          con.execute(f"PRAGMA user_version={USER_VERSION}")
    92          con.commit()
    93      except BaseException:
    94          con.close()
    95          tmp.unlink(missing_ok=True)
    96          raise
    97      con.close()
    98      fd = os.open(tmp, os.O_RDONLY)
    99      try:
   100          os.fsync(fd)
   101      finally:
   102          os.close(fd)
   103      os.replace(tmp, target)
   104      fsync_dir(target.parent)
   105      report["path"] = str(target)
   106      return report
   107  
   108  
   109  def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   110      store = store or Store()
   111      con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
   112      try:
   113          out = {}
   114          for name in schema.TABLE_NAMES:
   115              live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
   116              reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
   117              out[name] = {"live": live, "rehearsal": reh}
   118          return out
   119      finally:
   120          con.close()
   121  
   122  
   123  def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   124      store = store or Store()
   125      return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
   126              for name in schema.TABLE_NAMES}
   127  
   128  
   129  def verify(store: Store | None = None) -> tuple[bool, list[str]]:
   130      """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
   131      store = store or Store()
   132      if not db_path(store).exists():
   133          return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
   134      a, b = jsonl_counts(store), sqlite_counts(store)
   135      diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
   136      return not diffs, diffs

 succeeded in 321ms:
  1080          self.assertEqual((n, hits), (1, []))
  1081  
  1082      def test_an_unparsable_resolved_line_is_a_hit(self):
  1083          n, hits = self.receipts("resolved: {not json}\n")
  1084          self.assertEqual(len(hits), 1)
  1085  
  1086  
  1087  class RunExitTests(Tmp):
  1088      """The CLI exit code: a run that cannot take the lock exits 2 and says so; a run exits with the runner's return code."""
  1089  
  1090      def test_a_locked_root_exits_2_with_a_message(self):
  1091          import argparse
  1092          import io
  1093          from contextlib import redirect_stderr
  1094          from verify import cli
  1095          args = argparse.Namespace(ids=[], run=None, all=True, offline=True, no_rebuild=True, json=False)
  1096          fh = runner._take_run_lock(self.root)
  1097          try:
  1098              err = io.StringIO()
  1099              with redirect_stderr(err):
  1100                  rc = cli._run(args, self.root)
  1101          finally:
  1102              fh.close()
  1103          self.assertEqual(rc, 2)
  1104          self.assertIn("run.lock", err.getvalue())
  1105  
  1106      def test_the_return_code_of_run_all_is_the_exit_code(self):
  1107          import argparse
  1108          from verify import cli
  1109          args = argparse.Namespace(ids=[], run="acceptance-01", all=True, offline=True, no_rebuild=True, json=False)
  1110          doc = {"totals": {"earned": 10, "possible": 100, "pass_mark": 98, "gates_green": 0, "gates_total": 9, "open_block_findings": [],
  1111                            "pass": False, "failed_rows": ["A1"], "waiting_on_person": [], "gates": {}}}
  1112          for rc in (0, 1):
  1113              with mock.patch.object(runner, "run_all", return_value=(doc, rc)):
  1114                  with mock.patch("builtins.print"):
  1115                      self.assertEqual(cli._run(args, self.root), rc)
  1116  
  1117  
  1118  class RunAllTests(Tmp):
  1119      """run_all on an isolated root that holds only the real rubric: every row has no check file, so nothing passes."""
  1120  
  1121      def setUp(self):
  1122          super().setUp()
  1123          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8"))
  1124          self.put("08-audit/acceptance-01/score.json", '{"stale": true}')                        # a verifier output from an earlier run
  1125          self.put("08-audit/acceptance-01/checks/A1.json", '{"stale": true}')
  1126          self.keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
  1127  
  1128      def run_it(self, **kw):
  1129          return runner.run_all(self.root, offline=True, rebuild_db=False, index=False, say=lambda _s: None, **kw)
  1130  
  1131      def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):
  1132          doc, rc = self.run_it()
  1133          self.assertNotEqual(rc, 0)
  1134          self.assertFalse(doc["totals"]["pass"])
  1135          self.assertEqual(doc["totals"]["possible"], 100)
  1136          score = json.loads((self.root / "08-audit/acceptance-01/score.json").read_text(encoding="utf-8"))
  1137          self.assertNotIn("stale", score)                                                         # the old record was cleared, the new one written
  1138          self.assertFalse((self.root / "08-audit/acceptance-01/checks/A1.json").read_text(encoding="utf-8").count("stale"))
  1139          self.assertTrue(self.keep.is_file())                                                     # a shipped output is not a verifier output
  1140  
  1141      def test_a_second_full_run_is_refused_while_the_first_holds_the_root(self):
  1142          fh = runner._take_run_lock(self.root)
  1143          try:
  1144              with self.assertRaises(runner.RunLocked):
  1145                  self.run_it()
  1146          finally:
  1147              fh.close()
  1148  
  1149  
  1150  class PanelPartTests(Tmp):
  1151      def ctx(self):
  1152          sh = ctxmod.Shared(self.root, "tp")
  1153          self.addCleanup(sh.close)
  1154          return ctxmod.Ctx(sh, "Z3")
  1155  
  1156      def test_no_pack_for_the_type_fails(self):
  1157          name, ok, detail = checklib.panel_part(self.ctx(), "aeo")
  1158          self.assertFalse(ok)
  1159          self.assertIn("no pack", detail)
  1160  
  1161      def test_a_named_example_with_no_pack_judging_its_bytes_fails(self):
  1162          self.put("07-outputs/acceptance-01/day01/script.txt", "a script\n")
  1163          name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=["07-outputs/acceptance-01/day01/script.txt"])
  1164          self.assertFalse(ok)
  1165  
  1166      def test_an_empty_example_list_fails(self):
  1167          self.put("08-audit/acceptance-01/blind/script/p1/verdict.json", json.dumps({"checked_at": "2026-11-01"}))
  1168          self.put("08-audit/acceptance-01/blind/script/p1/pack/x.txt", "x")
  1169          name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=[])
  1170          self.assertFalse(ok)
  1171          self.assertIn("no shipped example", detail)
  1172  
  1173  
  1174  if __name__ == "__main__":
  1175      unittest.main()

 succeeded in 356ms:
     1  """The 66-day calendar (SPEC section 3.4 row 4): one row per day from 2026-11-23 to 2027-01-27.
     2  
     3  Structure comes from code and the launch plan (dates, weeks, milestones, hours). Days 1 to 8 take pillar, format and title from the
     4  scripts that exist (`week/scripts.json`). Opus writes a short theme for each later day; code checks every theme against the cut rules
     5  and falls back to the milestone title when a theme fails. A calendar is a plan: nothing here posts or sends.
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import math
    11  import re
    12  from datetime import date, timedelta
    13  from pathlib import Path
    14  
    15  from _lib import paths
    16  from _lib.atomic import atomic_write_json, atomic_write_text
    17  
    18  VERSION = "calendar-v1.0.0"
    19  DAY1 = date(2026, 11, 23)
    20  DAYS = 66
    21  LAST = DAY1 + timedelta(days=DAYS - 1)                       # 2027-01-27
    22  SOFT = date(2027, 1, 14)
    23  GO_LIVE = date(2027, 1, 27)
    24  GO_NO_GO = date(2027, 1, 13)
    25  PILLARS = ("story", "decisions", "aeo", "build", "human")
    26  STATUSES = ("planned", "scripted", "approved", "filmed", "posted", "skipped")
    27  TARGET_HOURS = {"devin": 40, "alex": 15, "meagan": 15}
    28  DAY_HOURS = {"devin": [6, 6, 6, 6, 6, 5, 5], "alex": [3, 2, 2, 2, 3, 2, 1], "meagan": [3, 2, 2, 2, 3, 2, 1]}   # Monday first; each sums to the weekly figure
    29  WEEKDAY_PILLAR = ["decisions", "build", "aeo", "story", "human", "decisions", "build"]                            # Monday first
    30  PILLAR_OWNER = {"story": "devin", "decisions": "alex", "aeo": "devin", "build": "devin", "human": "alex"}
    31  PLAN_WEEKS = [("W1", date(2026, 11, 17), date(2026, 11, 23)), ("W2", date(2026, 11, 24), date(2026, 11, 30)),
    32                ("W3", date(2026, 12, 1), date(2026, 12, 7)), ("W4", date(2026, 12, 8), date(2026, 12, 14)),
    33                ("W5", date(2026, 12, 15), date(2026, 12, 21)), ("W6", date(2026, 12, 22), date(2026, 12, 28)),
    34                ("W7", date(2026, 12, 29), date(2027, 1, 4)), ("W8", date(2027, 1, 5), date(2027, 1, 14)),
    35                ("W9", date(2027, 1, 15), date(2027, 1, 21)), ("W10", date(2027, 1, 22), date(2027, 1, 27))]
    36  PHASES = {"W1": "Kick-off", "W2": "Build and film", "W3": "Build and film", "W4": "Build and film", "W5": "Build and film",
    37            "W6": "Build and film", "W7": "Build and film", "W8": "Soft-launch run-up", "W9": "Soft launch: find and fix", "W10": "Public go-live"}
    38  # tickets the launch plan names for each week (plans/v3-launch-plan-jan14.md section 2)
    39  WEEK_TICKETS = {
    40      "W1": ["ZAB-51", "ZAB-20"],
    41      "W2": ["ZAB-17", "ZAB-39", "ZAB-12", "ZAB-24", "ZAB-33", "ZAB-34", "ZAB-40"],
    42      "W3": ["ZAB-17", "ZAB-25", "ZAB-14", "ZAB-39"],
    43      "W4": ["ZAB-17", "ZAB-26", "ZAB-15", "ZAB-35"],
    44      "W5": ["ZAB-17", "ZAB-27", "ZAB-16", "ZAB-36", "ZAB-41"],
    45      "W6": ["ZAB-17", "ZAB-28", "ZAB-37", "ZAB-42"],
    46      "W7": ["ZAB-17", "ZAB-29", "ZAB-42"],
    47      "W8": ["ZAB-17", "ZAB-30", "ZAB-31", "ZAB-38", "ZAB-43"],
    48      "W9": ["ZAB-45", "ZAB-17"],
    49      "W10": ["ZAB-53", "ZAB-43", "ZAB-45"],
    50  }
    51  EXTRA_KEYS = {"ZAB-45": ("Decision: Jan 14 soft launch to friends and family, Jan 27 public go-live", "Project ops"),
    52                "ZAB-51": ("Pick the cold-email brand name from the 15 ideas (Mishmash is out)", "Marketing engine"),
    53                "ZAB-53": ("Open: public campaign date, launch targets, founding slots", "Project ops")}
    54  MODULE_PILLARS = {"Creative canvas": ("build",), "Domain MCPs": ("build", "aeo"), "Agent team": ("build", "human"),
    55                    "Business model + offer": ("decisions", "story"), "Marketing engine": ("aeo", "story", "human"),
    56                    "Project ops": ("decisions", "human", "story"), "Meeting Q&A": ("decisions", "human")}
    57  PLANE = "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/{key}/"
    58  
    59  
    60  def meagan_days() -> set[int]:
    61      """Days Meagan may be on camera: the first or the last video, only the one a person recorded her yes for
    62      (script/rules.json, ZAB-3 correction of 2026-11-17). Empty until she says yes."""
    63      rules = json.loads((Path(__file__).resolve().parents[1] / "script" / "rules.json").read_text("utf-8"))
    64      may = {d for d in rules.get("meagan_on_camera_may_be", [1, DAYS]) if d in (1, DAYS)}
    65      return set([d for d in rules.get("meagan_on_camera_days", []) if d in may][:1])
    66  
    67  
    68  def day_date(day: int) -> date:
    69      return DAY1 + timedelta(days=day - 1)
    70  
    71  
    72  def plan_week(d: date) -> str:
    73      for name, a, b in PLAN_WEEKS:
    74          if a <= d <= b:
    75              return name
    76      raise ValueError(f"{d} is outside the plan")
    77  
    78  
    79  def repo_root(root: Path | None = None) -> Path:
    80      return (root or paths.engine_root()).resolve().parent
    81  
    82  
    83  def load_keys(root: Path | None = None) -> dict[str, dict]:
    84      f = repo_root(root) / "plane" / "zab-keys.json"
    85      out = {}
    86      if f.is_file():
    87          for i in json.loads(f.read_text("utf-8")).get("issues", []):
    88              out[i["key"]] = {"title": i["title"], "module": i["module"], "cycle": i.get("cycle")}
    89      for k, (t, m) in EXTRA_KEYS.items():
    90          out.setdefault(k, {"title": t, "module": m, "cycle": None})
    91      return out
    92  
    93  
    94  def pick_milestones(week_days: list[date], keys: dict[str, dict], pillars: dict[date, str]) -> dict[date, str]:
    95      """For each day, the ticket from that plan week whose module fits the day's pillar; the least-used ticket wins a tie."""
    96      used: dict[str, int] = {}
    97      out: dict[date, str] = {}
    98      for d in week_days:
    99          wk = plan_week(d)
   100          cands = [k for k in WEEK_TICKETS[wk] if k in keys] or ["ZAB-17"]
   101          fit = [k for k in cands if pillars[d] in MODULE_PILLARS.get(keys[k]["module"], ())] or cands
   102          k = min(fit, key=lambda x: (used.get(x, 0), cands.index(x)))
   103          used[k] = used.get(k, 0) + 1
   104          out[d] = k
   105      return out
   106  
   107  
   108  def decisions_zab(root: Path) -> dict[str, str]:
   109      """fact id (D07) -> ZAB key, from the decisions log. Used to tie a script's event to a ticket."""
   110      from script import corpus
   111      return {f["id"]: f["zab"] for f in corpus.decisions(repo_root(root)) if f.get("zab")}
   112  
   113  
   114  def week_scripts(root: Path, week_dir: Path | None = None) -> dict[int, dict]:
   115      """Every scripted day, from the first week's folder and any later batch folder (`week-dNN`) beside it. A later batch's `file`
   116      is relative to the acceptance folder (`week-d09/day-09.md`); the first week's stays `day-01.md`."""
   117      base = week_dir or root / "07-outputs" / "acceptance-01" / "week"
   118      out: dict[int, dict] = {}
   119      folders = [base] + ([] if week_dir else sorted(base.parent.glob("week-d*")))
   120      for f in folders:
   121          p = f / "scripts.json"
   122          if not p.is_file():
   123              continue
   124          for d in json.loads(p.read_text("utf-8")).get("days", []):
   125              out[d["day"]] = d if f == base else {**d, "file": f"{f.name}/{d['file']}"}
   126      return out
   127  
   128  
   129  def event_zab(root: Path, event_id: str, dz: dict[str, str]) -> str | None:
   130      p = root / "data" / "events.jsonl"
   131      if not p.is_file():
   132          return None
   133      for ln in p.read_text("utf-8").splitlines():
   134          if ln.strip() and f'"{event_id}"' in ln:
   135              row = json.loads(ln)
   136              if row.get("id") == event_id:
   137                  for fid in (row.get("data") or {}).get("fact_ids", []):
   138                      if fid in dz:
   139                          return dz[fid]
   140      return None
   141  
   142  
   143  def build(root: Path | None = None, *, themes: dict[int, str] | None = None, week_dir: Path | None = None) -> dict:
   144      root = (root or paths.engine_root()).resolve()
   145      keys = load_keys(root)
   146      scripts = week_scripts(root, week_dir)
   147      dz = decisions_zab(root) if scripts else {}
   148      dates = [day_date(n) for n in range(1, DAYS + 1)]
   149      pillars = {}
   150      for n, d in enumerate(dates, 1):
   151          pillars[d] = scripts[n]["pillar"] if n in scripts else WEEKDAY_PILLAR[d.weekday()]
   152      ms = pick_milestones(dates, keys, pillars)
   153      rows = []
   154      for n, d in enumerate(dates, 1):
   155          wk, wd = plan_week(d), d.weekday()
   156          s = scripts.get(n)
   157          key = ms[d]
   158          extra: list[str] = []
   159          notes: list[str] = []
   160          if n == 1:
   161              key, extra = "ZAB-51", ["ZAB-20"]
   162              notes += ["Monday review: pick the name from the 15 ideas, start filming",
   163                        "Meagan may appear on camera (first video) only if she says yes to this one"]
   164          elif s and s.get("event_id"):
   165              z = event_zab(root, s["event_id"], dz)
   166              if z and z in keys:
   167                  key = z
   168          if d == GO_NO_GO:
   169              key, extra = "ZAB-44", ["ZAB-45"]
   170              notes.append("Go/no-go checklist: every launch ticket checked")
   171          if d == SOFT:
   172              key, extra = "ZAB-45", ["ZAB-44"]
   173              notes.append("Soft launch to friends and family: everything built")
   174          if d == GO_LIVE:
   175              key, extra = "ZAB-45", ["ZAB-43", "ZAB-53"]
   176              notes.append("Public go-live. Meagan may appear on camera (last video) only if she says yes to this one")
   177          if d == date(2026, 11, 26):
   178              notes.append("Thanksgiving: shortest honest format, optional filming")
   179          if d == date(2026, 12, 1):
   180              notes.append("Devin has the self-serve tier limits drafted")
   181          if wd == 0 and n > 1:
   182              notes.append("Monday cycle review: weekly recap")
   183          fmt = s["format"] if s else ("recap" if (wd == 0 and n > 1) or d == GO_LIVE else "moment" if d == date(2026, 11, 26) else "short")
   184          pillar = pillars[d]
   185          on_cam = [PILLAR_OWNER[pillar]]
   186          if fmt == "recap":
   187              on_cam = ["devin", "alex"]
   188          if n in (1, DAYS):
   189              on_cam = ["devin", "alex"] + (["meagan"] if n in meagan_days() else [])
   190          title = s["title"] if s else ((themes or {}).get(n) or keys[key]["title"].split(": ", 1)[-1])
   191          rows.append({
   192              "day": n, "label": f"Day {n} of {DAYS}", "date": d.isoformat(), "weekday": d.strftime("%A"), "plan_week": wk, "phase": PHASES[wk],
   193              "hours_week": (d - timedelta(days=wd)).isoformat(), "pillar": pillar, "format": fmt, "title": title,
   194              "theme": (themes or {}).get(n) or (s["hook"] if s else None), "milestone": key, "milestone_title": keys[key]["title"],
   195              "milestone_url": PLANE.format(key=key), "also": extra, "owner": PILLAR_OWNER[pillar], "on_camera": on_cam,
   196              "status": "scripted" if s and s.get("lint_ok") else "planned", "script": s["file"] if s else None,
   197              "script_id": s["script_id"] if s else None, "hours": {p: DAY_HOURS[p][wd] for p in TARGET_HOURS}, "notes": notes})
   198      return {"version": VERSION, "built_for": "ZS Agent Business launch", "first_day": DAY1.isoformat(), "last_day": LAST.isoformat(),
   199              "soft_launch": SOFT.isoformat(), "go_live": GO_LIVE.isoformat(), "target_hours_per_week": TARGET_HOURS,
   200              "rows": rows, "weeks": week_totals(rows)}
   201  
   202  
   203  def monday_of(iso: str) -> str:
   204      d = date.fromisoformat(iso)
   205      return (d - timedelta(days=d.weekday())).isoformat()
   206  
   207  
   208  def week_totals(rows: list[dict]) -> list[dict]:
   209      """Weekly sums grouped by the Monday of each row's own `date`, never by the stored `hours_week` label (a wrong label
   210      cannot split a week or hide hours). Negative, missing or non-finite hours raise `ValueError`."""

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
/bin/zsh -lc 'ls 08-audit/acceptance-01/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
HG4.json
HG5.json
HG6.json
HG7.json
HG8.json
HG9.json
I1.json
I2.json
I3.json
I4-comparison.md
J1.json
K1.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 95' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/A2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/A3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|empty_o_rebuild|jsonl_counts|runs_since' 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8|empty_o_rebuild|jsonl_counts|runs_since' 03-pipelines/_lib/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 22ms:
     1  """A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2  import re
     3  import shutil
     4  
     5  from verify import checklib
     6  
     7  
     8  PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
     9  AV = {".mp4", ".mov", ".m4a", ".wav", ".mp3", ".aac"}
    10  IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
    11  ASSET_DIRS = ("raw", "generated", "renders", "stills", "audio")
    12  IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
    13                   "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json",
    14                   "anchors-private frames (png)": "04-agents/judges/script/anchors-private/frames/a.png",
    15                   "anchors-private notes": "04-agents/judges/script/anchors-private/notes.md"}
    16  
    17  
    18  def _spec_map(spec, kinds):
    19      """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    20      writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    21      i = spec.find("## 9. Folder map")
    22      if i < 0:
    23          return [], []
    24      blk = spec[i:]
    25      a = blk.find("```")
    26      b = blk.find("```", a + 3)
    27      if a < 0 or b < 0:
    28          return [], []
    29      req, runtime = [], []
    30      kinds.clear()
    31      for ln in blk[a + 3:b].strip().splitlines():
    32          m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
    33          if not m:
    34              continue
    35          top = m.group(1)
    36          req.append(top.rstrip("/"))
    37          kinds[top.rstrip("/")] = "dir" if top.endswith("/") else "file"
    38          for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
    39              ignored = "(ignored)" in it
    40              it = re.sub(r"\s*\(.*?\)", "", it).strip()
    41              if not it:
    42                  continue
    43              path = (top.rstrip("/") + "/" + it).rstrip("/")
    44              kind = "dir" if it.endswith("/") else ("file" if "." in it.rsplit("/", 1)[-1] else None)
    45              if PLACEHOLDER.search(path):
    46                  path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
    47                  kind = "dir"
    48              if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
    49                      or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
    50                  runtime.append(path)
    51              elif path not in req:
    52                  req.append(path)
    53                  if kind:
    54                      kinds[path] = kind
    55      return req, runtime
    56  
    57  
    58  def _md_rows(text):
    59      """Rows of every markdown table whose header has a Fallback column: (cells, fallback cell)."""
    60      rows, fb = [], None
    61      for ln in text.splitlines():
    62          if not ln.strip().startswith("|"):
    63              fb = None
    64              continue
    65          cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    66          if fb is None:
    67              low = [c.lower() for c in cells]
    68              fb = low.index("fallback") if "fallback" in low else -1
    69              continue
    70          if fb < 0 or set("".join(cells)) <= set("-: "):
    71              continue
    72          rows.append((cells, cells[fb] if fb < len(cells) else ""))
    73      return rows
    74  
    75  
    76  def _filled(fallback):
    77      f = fallback.strip().strip("`").lower()
    78      return bool(f) and f not in ("tbd", "todo", "?", "-", "n/a", "unknown")
    79  
    80  
    81  def run(ctx):
    82      parts = []
    83      spec = ctx.text("01-plan/SPEC.md")
    84      kinds = {}
    85      req, runtime = _spec_map(spec, kinds)
    86      miss = [p for p in req if not ctx.path(p).exists()
    87              or (kinds.get(p) == "dir" and not ctx.path(p).is_dir()) or (kinds.get(p) == "file" and not ctx.path(p).is_file())]
    88      parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
    89                    f"{len(req)} paths, missing or the wrong type {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    90      for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
    91          if extra not in req and not ctx.exists(extra):
    92              parts.append((f"{extra} exists", False, "missing"))
    93      idxd = ctx.json("assets/INDEX.json", {})
    94      items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    95      items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    96      ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
    97                                   and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    98      parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    99      # re-hash every indexed file here; a missing file fails
   100      bad, indexed = [], set()
   101      for a in items:
   102          f = (ctx.root / str(a.get("path", ""))).resolve()
   103          if not f.is_file():
   104              bad.append(f"{a.get('id')}: file missing")
   105              continue
   106          indexed.add(str(f))
   107          if ctx.sha(f) != a.get("sha256"):
   108              bad.append(f"{a.get('id')}: sha256 differs")
   109      parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
   110                    "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
   111      # completeness: every generated video or audio file, every audio bed and every still has an index entry
   112      unindexed = set()
   113      for sub in ASSET_DIRS:                      # the asset folders SPEC 9 names: every video, audio and image file in them
   114          d = ctx.root / "assets" / sub
   115          if d.is_dir():
   116              for f in sorted(d.rglob("*")):
   117                  if f.is_file() and f.suffix.lower() in AV | IMAGES and str(f.resolve()) not in indexed:
   118                      unindexed.add(f"assets/{sub}/{f.relative_to(d).as_posix()}")
   119      unindexed = sorted(unindexed)
   120      parts.append(("every video, audio and image file in assets/raw, generated, renders, stills and audio is indexed", not unindexed,
   121                    f"{len(unindexed)} not indexed: {unindexed[:3]}"))
   122      av = ctx.engine("assets", "verify")
   123      try:
   124          avd = av.json()
   125      except ValueError:
   126          avd = {}
   127      avd = avd if isinstance(avd, dict) else {}
   128      parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
   129                    av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
   130                    f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
   131      readme = ctx.text("README.md")
   132      lines = readme.splitlines()
   133      # the ID and its own SHA-256 (and its path) sit on one README line; two swapped hashes do not pass
   134      no_readme = [a.get("id") for a in items
   135                   if not any(re.search(r"(?<![\w-])" + re.escape(str(a.get("id"))) + r"(?![\w-])", ln) and str(a.get("sha256")) in ln
   136                              for ln in lines)]
   137      parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and "assets/INDEX.json" in readme and not no_readme,
   138                    f"{len(no_readme)} of {len(items)} assets lack one line with their ID and own SHA-256 in README.md: {no_readme[:3]}"))
   139      parts.append(("README.md names the folders and the verify command",
   140                    all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
   141      parts += _ignore_parts(ctx)
   142      stack = ctx.text("02-stack/STACK.md")
   143      routing = ctx.text("04-agents/ROUTING.md")
   144      rj = ctx.json("04-agents/routing.json", {})
   145      tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
   146      srows = _md_rows(stack)
   147      no_tool = [t for t in tools if not any(_filled(fb) and any(t.lower() in c.lower() or t.replace("-cli", "") in c.lower()
   148                                                                  for c in cells[:-1]) for cells, fb in srows)]
   149      parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
   150                    f"{len(tools)} tools; no fallback row for {no_tool}"))
   151      models = (rj.get("models") if isinstance(rj, dict) else None) or {}
   152      rrows = {cells[0].strip("` "): fb for cells, fb in _md_rows(routing) if cells}
   153      no_model = []
   154      for key, mdl in models.items():
   155          fb = rrows.get(key)
   156          want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
   157          if fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
   158              no_model.append(f"{key} ({fb!r} vs {want!r})")
   159      parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
   160                    f"{len(models)} models; wrong or missing: {no_model[:3]}"))
   161      return ctx.all_of(parts)
   162  
   163  
   164  def _ignore_parts(ctx):
   165      """Ask git itself, in a temp repo holding only this .gitignore (assets/ is a symlink in the real repo, so git
   166      refuses paths beneath it there), with global excludes off; then confirm the real repo agrees where it can."""
   167      out = []
   168      gi = ctx.path(".gitignore")
   169      if not gi.is_file():
   170          return [(".gitignore exists", False, "missing")]
   171      ctx.sha(gi)
   172      tmp = checklib.tempdir("a4-git-")
   173      try:
   174          shutil.copyfile(gi, tmp / ".gitignore")
   175          init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
   176          for rule, probe in IGNORE_PROBES.items():
   177              r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
   178              src = r.out.strip().split("\t", 1)[0]
   179              pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
   180              ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
   181              out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
   182      finally:
   183          checklib.rmtree(tmp)
   184      anchors = sorted(p.relative_to(ctx.root).as_posix() for p in ctx.path("04-agents/judges").glob("*/anchors-private")
   185                       if p.is_dir()) if ctx.path("04-agents/judges").is_dir() else []
   186      out.append(("the repo has at least one private-anchor folder to protect", bool(anchors), f"{len(anchors)} folders"))
   187      for path in ("data/engine.sqlite", "assets", *anchors):
   188          r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
   189          t = ctx.sh(["git", "ls-files", "--", path], cache=False)
   190          out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
   191                      f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
   192      return out

 succeeded in 23ms:
     1  """A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2  import os
     3  import re
     4  import shutil
     5  from pathlib import Path
     6  
     7  from _lib.hashing import sha256_json
     8  from verify import checklib, index as idx
     9  
    10  
    11  HEX64 = re.compile(r"[0-9a-f]{64}")
    12  RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")
    13  
    14  
    15  def _run_dirs(O):
    16      """Run folders, listed from the tree (not from the manifests): every top-level folder under O, and every
    17      v<N> version folder inside one. A top-level folder that holds only v<N> folders is a container; one that also
    18      holds any file or other folder of its own (manifest.json included) is a run and needs a manifest."""
    19      out = []
    20      if not O.is_dir():
    21          return out
    22      for d in sorted(p for p in O.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
    23          vers = sorted(p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name))
    24          own = [p for p in d.iterdir() if p not in vers and not p.name.startswith((".", "_"))]
    25          if not vers or own:                      # a parent that holds its own files is a run too, version folders or not
    26              out.append(d)
    27          out += vers
    28      return out
    29  
    30  
    31  def _text(v):
    32      return isinstance(v, str) and bool(v.strip())
    33  
    34  
    35  def _filled(v):
    36      """A tool or prompt-version value: a non-blank string, or a non-empty object or list of filled values."""
    37      if isinstance(v, str):
    38          return bool(v.strip())
    39      if isinstance(v, dict):
    40          return bool(v) and all(_text(a) and _filled(b) for a, b in v.items())
    41      if isinstance(v, list):
    42          return bool(v) and all(_filled(b) for b in v)
    43      return isinstance(v, (int, float)) and not isinstance(v, bool)
    44  
    45  
    46  def _fields(d):
    47      bad = []
    48      for k in ("run_id", "pipeline"):
    49          if not (isinstance(d.get(k), str) and d[k].strip()):
    50              bad.append(k)
    51      for k in ("inputs", "outputs", "models", "higgsfield"):
    52          if not isinstance(d.get(k), list):
    53              bad.append(k)
    54      if isinstance(d.get("models"), list) and not all(
    55              _text(m) or (isinstance(m, dict) and _text(m.get("model"))) for m in d["models"]):
    56          bad.append("models entries")
    57      if isinstance(d.get("higgsfield"), list) and not all(
    58              isinstance(j, dict) and _text(j.get("job_id")) and _text(j.get("model")) and _text(j.get("prompt"))
    59              and isinstance(j.get("credits"), (int, float)) and not isinstance(j.get("credits"), bool) and j["credits"] >= 0
    60              for j in d["higgsfield"]):
    61          bad.append("higgsfield jobs")
    62      if not d.get("outputs"):
    63          bad.append("outputs empty")
    64      for k in ("prompt_versions", "tools"):
    65          v = d.get(k)
    66          if not isinstance(v, (dict, list)):
    67              bad.append(k)
    68          elif isinstance(v, dict) and not all(_text(a) and _filled(b) for a, b in v.items()):
    69              bad.append(f"{k} entries")
    70          elif isinstance(v, list) and not all(_filled(b) for b in v):
    71              bad.append(f"{k} entries")
    72      if isinstance(d.get("prompt_versions"), dict) and not all(_text(b) for b in d["prompt_versions"].values()):
    73          bad.append("prompt_versions values")
    74      if not isinstance(d.get("ai_generated"), bool):
    75          bad.append("ai_generated")
    76      r = d.get("rights")
    77      if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
    78              and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
    79          bad.append("rights")
    80      if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
    81          bad.append("content_digest")
    82      return bad
    83  
    84  
    85  def run(ctx):
    86      parts = []
    87      mans = sorted(ctx.O.rglob("manifest.json"))
    88      pack_mans = [m for m in mans if m.parent != ctx.O]
    89      runs = _run_dirs(ctx.O)
    90      no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    91      parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
    92                    f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    93      index = ctx.json("assets/INDEX.json", {})
    94      by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    95      bad_keys, bad_hash, checked = [], [], 0
    96      for m in pack_mans:
    97          d = ctx.json(m, None)
    98          if not isinstance(d, dict):
    99              bad_keys.append(f"{ctx.rel(m)} is not a JSON object")
   100              continue
   101          miss = _fields(d)
   102          if miss:
   103              bad_keys.append(f"{ctx.rel(m)}: {miss}")
   104          base = m.parent
   105          for side in ("inputs", "outputs"):
   106              for e in d.get(side) if isinstance(d.get(side), list) else []:
   107                  want = e.get("sha256") if isinstance(e, dict) else None
   108                  if not isinstance(want, str) or not HEX64.fullmatch(want):
   109                      bad_hash.append(f"{ctx.rel(m)}: {side} entry without a SHA-256: {str(e)[:60]}")
   110                      continue
   111                  if e.get("asset_id"):
   112                      a = by_id.get(e["asset_id"])
   113                      f = (ctx.root / a["path"]).resolve() if a and isinstance(a.get("path"), str) else None
   114                      label = e["asset_id"]
   115                      if a and a.get("sha256") != want:
   116                          bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
   117                          continue
   118                  else:
   119                      p = e.get("path")
   120                      label = p
   121                      f = (base / p).resolve() if isinstance(p, str) and p.strip() and not p.startswith("/") else None
   122                  if f is None or not f.is_file():
   123                      bad_hash.append(f"{ctx.rel(m)}: {side} {label} missing")
   124                      continue
   125                  checked += 1
   126                  if ctx.sha(f) != want:
   127                      bad_hash.append(f"{ctx.rel(m)}: {label} hash differs")
   128      parts.append(("every manifest has the required fields, typed and filled, and its digest matches", bool(pack_mans) and not bad_keys,
   129                    "; ".join(bad_keys[:3]) or f"{len(pack_mans)} manifests"))
   130      parts.append((f"re-hashing all {checked} listed files matches", bool(pack_mans) and checked > 0 and not bad_hash,
   131                    "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
   132      fails = []
   133      for m in pack_mans:
   134          r = ctx.engine("manifest", "verify", str(m))
   135          if not r.ok:
   136              try:
   137                  probs = (r.json() or {}).get("problems") or []
   138                  why = "; ".join(f"{p.get('path') or p.get('asset_id') or p.get('kind')} {p.get('problem')}" for p in probs[:2]
   139                                  if isinstance(p, dict)) or f"exit {r.rc}"
   140              except (ValueError, AttributeError):
   141                  why = r.out.strip()[-100:] or f"exit {r.rc}"
   142              fails.append(f"{ctx.rel(m)}: {why}")
   143      parts.append((f"engine manifest verify on all {len(pack_mans)} manifests", bool(pack_mans) and not fails, "; ".join(fails[:3]) or "all exit 0"))
   144      parts.append(_planted(ctx, pack_mans))
   145      # O/manifest.json and review.html: relative path and SHA-256 resolve
   146      chk = idx.check(ctx.root, ctx.O.name)
   147      parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
   148                    f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
   149      ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
   150      return ctx.all_of(parts)
   151  
   152  
   153  def _planted(ctx, pack_mans):
   154      """Mirror one pack in a temp dir (the victim is a real copy, every other listed file a symlink to the original),
   155      verify the unchanged copy passes, append one byte to the victim, and require a SHA-256 mismatch naming it."""
   156      name = "a file edited after the run fails the manifest and is named"
   157      if not pack_mans:
   158          return (name, False, "no manifest to test")
   159      src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
   160      d = ctx.json(src, {})
   161      base = src.parent.resolve()
   162      tmp = checklib.tempdir("a3-")
   163      try:
   164          tbase = (tmp / "r" / ctx.rel(base)).resolve()
   165          tbase.mkdir(parents=True)
   166          tmp_r = tmp.resolve()
   167          outs = [e for e in d.get("outputs") or [] if isinstance(e, dict) and isinstance(e.get("path"), str)
   168                  and not e["path"].startswith("/") and (base / e["path"]).is_file()]
   169          if not outs:
   170              return (name, False, "no output inside the pack to edit")
   171          victim = min(outs, key=lambda e: (base / e["path"]).stat().st_size)["path"]
   172          for e in (d.get("inputs") or []) + (d.get("outputs") or []):
   173              if not (isinstance(e, dict) and isinstance(e.get("path"), str)) or e.get("asset_id"):
   174                  continue
   175              dst = Path(os.path.normpath(tbase / e["path"]))
   176              if dst.resolve().parent != dst.parent.resolve() or not str(dst).startswith(str(tmp_r) + os.sep):
   177                  return (name, False, f"{e['path']} leaves the temp copy")
   178              dst.parent.mkdir(parents=True, exist_ok=True)
   179              if e["path"] == victim:
   180                  shutil.copyfile(base / e["path"], dst)
   181              elif (base / e["path"]).exists() and not dst.exists():
   182                  dst.symlink_to((base / e["path"]).resolve())
   183          shutil.copyfile(src, tbase / "manifest.json")
   184          target = (tbase / victim).resolve()
   185          if not str(target).startswith(str(tmp_r) + os.sep) or target.is_symlink():
   186              return (name, False, f"victim {victim} is not inside the temp copy")
   187          eng = [str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(tbase / "manifest.json")]
   188          v0 = ctx.sh(eng, cache=False)
   189          target.write_bytes(target.read_bytes() + b" ")
   190          v = ctx.sh(eng, cache=False)
   191          try:
   192              probs = (v.json() or {}).get("problems") or []
   193          except (ValueError, AttributeError):
   194              probs = []
   195          # every entry that lists the victim file (a file may be listed twice, under two roles) reports one mismatch;
   196          # nothing else may be reported
   197          same = {os.path.normpath(e["path"]) for e in (d.get("inputs") or []) + (d.get("outputs") or [])
   198                  if isinstance(e, dict) and isinstance(e.get("path"), str) and not e.get("asset_id")
   199                  and os.path.normpath(tbase / e["path"]) == os.path.normpath(tbase / victim)}
   200          named = [p for p in probs if isinstance(p, dict) and isinstance(p.get("path"), str)
   201                   and os.path.normpath(p["path"]) in same and p.get("problem") == "sha256 mismatch"]
   202          ok = v0.ok and not v.ok and bool(probs) and len(named) == len(probs) and bool(named)
   203          return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), {len(named)} name {victim}")
   204      finally:
   205          checklib.rmtree(tmp)

 succeeded in 20ms:
03-pipelines/_lib/tests/test_db.py:1:"""A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
03-pipelines/_lib/tests/test_db.py:35:        self.assertEqual(db.sqlite_counts(self.store), db.jsonl_counts(self.store))

 succeeded in 33ms:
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

 succeeded in 42ms:
     1  """A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2  import base64
     3  import fcntl
     4  import json
     5  import re
     6  import shutil
     7  import sqlite3
     8  import subprocess
     9  import sys
    10  import time
    11  
    12  from _lib import schema
    13  from _lib.data import Store
    14  from verify import checklib
    15  
    16  
    17  TORN = b'{"id": "torn-row", "platform": "youtu'      # the whole planted torn record: quarantine must hold exactly these bytes
    18  
    19  
    20  def run(ctx):
    21      parts = []
    22      spec = ctx.text("01-plan/SPEC.md")
    23      i = spec.find("### 3.5")
    24      sentence = spec[i:i + 2500]
    25      m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    26      named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    27      parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    28      missing = [t for t in named if t not in schema.TABLES]
    29      parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    30      nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    31      parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    32      weak = [t for t in named if t in schema.TABLES and not schema.validate(t, {})]
    33      parts.append(("every SPEC table's schema refuses an empty row", not weak, f"accepts {{}}: {weak}"))
    34      # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
    35      parts += _rebuild_parts(ctx)
    36      # planted tests in a throwaway engine root; every outcome is read back from the bytes on disk
    37      tmp = checklib.tempdir("a2-")
    38      try:
    39          st = Store(tmp)
    40          st.ensure_files()
    41          path = st.table_path("creators")
    42          worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    43          n, per = 4, 25
    44          procs = [subprocess.Popen([sys.executable, "-B", str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    45                                    stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    46          rcs = [p.wait(timeout=120) for p in procs]
    47          rows, bad, torn = _file_rows(path, "creators", False)
    48          want = {f"w{k}-{i}" for k in range(n) for i in range(per)}
    49          got = [r.get("handle") for r in rows]
    50          parts.append(("4 concurrent writers: every row landed once", all(r == 0 for r in rcs) and len(got) == len(want) and set(got) == want
    51                        and len({r.get("id") for r in rows}) == len(rows), f"{len(got)} rows, {len(set(got) & want)} of {len(want)} distinct, exits {rcs}"))
    52          parts.append(("4 concurrent writers: no torn or invalid row on disk", not bad and not torn, f"bad {bad[:2]}, torn tail {torn}"))
    53          procs = [subprocess.Popen([sys.executable, "-B", str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    54                                    stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    55          rcs = [p.wait(timeout=120) for p in procs]
    56          rows, bad, torn = _file_rows(path, "creators", False)
    57          keys = [r.get("idempotency_key") for r in rows if str(r.get("idempotency_key", "")).startswith("shared-")]
    58          parts.append(("3 concurrent writers with shared keys: each key lands once", all(r == 0 for r in rcs) and sorted(keys) == sorted(f"shared-{i}" for i in range(10))
    59                        and len(rows) == len(want) + 10 and not bad and not torn, f"{len(keys)} shared-key rows, {len(rows)} rows, exits {rcs}"))
    60          # idempotency: the same key from two Store instances (no shared memory) must leave one line on disk
    61          row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    62                 "source_url": "https://example.test/dup", "rights_note": "test row"}
    63          a = st.append("creators", dict(row), idempotency_key="same-key")
    64          after_first = path.read_bytes()
    65          b = Store(tmp).append("creators", dict(row, handle="retry-1"), idempotency_key="same-key")
    66          b_preserved = path.read_bytes() == after_first
    67          c2 = Store(tmp).append("creators", dict(row, handle="retry-2"), idempotency_key="same-key")
    68          c_preserved = path.read_bytes() == after_first
    69          rows, bad, torn = _file_rows(path, "creators", False)
    70          same = [r for r in rows if r.get("idempotency_key") == "same-key"]
    71          parts.append(("a repeated idempotency key writes once", a.written and not b.written and not c2.written and len(same) == 1
    72                        and b_preserved and c_preserved and not bad and not torn,
    73                        f"{len(same)} line(s) with the key on disk; written {a.written}/{b.written}/{c2.written}; bytes preserved {b_preserved}/{c_preserved}"))
    74          before = len(rows)
    75          with open(path, "ab") as f:
    76              f.write(TORN)                                                  # a torn last record, no newline
    77          torn = st.scan("creators")
    78          parts.append(("a planted torn last record is detected", not torn.ok and torn.torn_tail, str(torn)[:120]))
    79          c = Store(tmp).append("creators", dict(row, handle="after"), idempotency_key="after-key")
    80          raw = path.read_bytes()
    81          rows, bad, torn_after = _file_rows(path, "creators", False)
    82          q = [e for e in Store(tmp).quarantined("creators") if base64.b64decode(e.get("raw_b64") or "") == TORN]
    83          parts.append(("the next append quarantines the torn record and writes cleanly",
    84                        c.written and len(q) == 1 and b"torn-row" not in raw and raw.endswith(b"\n") and not bad and not torn_after
    85                        and len(rows) == before + 1 and rows[-1].get("handle") == "after",
    86                        f"quarantine holds exactly the planted torn bytes {len(q)}x; live rows {before} -> {len(rows)}"))
    87          parts.append(("a bad row is refused by the schema and not written", _refused(st, path), "creators row without source_url"))
    88          live_before = path.read_bytes()
    89          rp = st.table_path("creators", True)
    90          reh_before = rp.read_bytes() if rp.is_file() else b""
    91          st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    92          reh_rows, reh_bad, _ = _file_rows(rp, "creators", True)
    93          new_reh = [r for r in reh_rows if r.get("handle") == "reh"]
    94          parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    95                        path.read_bytes() == live_before and len(new_reh) == 1 and new_reh[0].get("rehearsal") is True and not reh_bad
    96                        and rp.read_bytes().startswith(reh_before) and st.count("creators", rehearsal=False) == len(rows),
    97                        f"live file unchanged {path.read_bytes() == live_before}; rehearsal file holds {len(new_reh)} 'reh' row(s)"))
    98      finally:
    99          checklib.rmtree(tmp)
   100      return ctx.all_of(parts)
   101  
   102  
   103  def _file_rows(path, table, rehearsal):
   104      """Read a JSONL file from bytes: (valid rows, bad lines, torn tail). A live row must not carry the rehearsal flag
   105      and a rehearsal row must carry it."""
   106      if not path.is_file():
   107          return [], [], False
   108      data = path.read_bytes()
   109      lines = data.split(b"\n")
   110      rows, bad = [], []
   111      for n, raw in enumerate(lines[:-1], 1):
   112          if not raw.strip():
   113              continue
   114          try:
   115              r = json.loads(raw.decode("utf-8"))
   116          except (UnicodeDecodeError, ValueError):
   117              bad.append((n, "not JSON"))
   118              continue
   119          if not isinstance(r, dict):
   120              bad.append((n, "not an object"))
   121              continue
   122          errs = schema.validate(table, r)
   123          if errs:
   124              bad.append((n, errs[0]))
   125          elif bool(r.get("rehearsal")) != rehearsal:
   126              bad.append((n, "rehearsal flag does not match the folder"))
   127          else:
   128              rows.append(r)
   129      return rows, bad, bool(lines[-1])
   130  
   131  
   132  def _rebuild_parts(ctx):
   133      src = ctx.root / "data"
   134      tmp = checklib.tempdir("a2-rebuild-")
   135      out = []
   136      try:
   137          (tmp / "data" / "_rehearsal").mkdir(parents=True)
   138          want, current, bad = {}, {}, []
   139          # snapshot data/ under the writer lock (a scheduled job appends to it), then count the COPIES, never the live files
   140          try:
   141              with open(src / ".writer.lock", "rb") as lock:
   142                  deadline = time.monotonic() + 60
   143                  while True:
   144                      try:
   145                          fcntl.flock(lock.fileno(), fcntl.LOCK_SH | fcntl.LOCK_NB)
   146                          break
   147                      except BlockingIOError:
   148                          if time.monotonic() >= deadline:
   149                              raise TimeoutError("could not take data/.writer.lock in 60s") from None
   150                          time.sleep(0.005)
   151                  for t in schema.TABLE_NAMES:
   152                      for sub in ("", "_rehearsal"):
   153                          f = src / sub / f"{t}.jsonl"
   154                          if f.is_file():
   155                              shutil.copy2(f, tmp / "data" / sub / f"{t}.jsonl")
   156          except Exception as exc:        # a lock that cannot be taken is a failure to report, not a reason to read unlocked
   157              return [("data/ snapshot taken under the writer lock", False, f"{type(exc).__name__}: {exc}"[:160])]
   158          env = {"ZS_ENGINE_ROOT": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"), "UV_PYTHON_DOWNLOADS": "never"}
   159          sc = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "scan"], cache=False, env=env)
   160          out.append(("engine db scan: no torn or invalid line in the locked snapshot", sc.ok,
   161                      sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else f"exit {sc.rc}"))
   162          for t in schema.TABLE_NAMES:
   163              counts = {}
   164              for flag, sub in ((False, ""), (True, "_rehearsal")):
   165                  f = tmp / "data" / sub / f"{t}.jsonl"
   166                  rows, b, torn = _file_rows(f, t, flag)
   167                  counts["rehearsal" if flag else "live"] = len(rows)
   168                  if not flag:
   169                      gone = {r["supersedes"] for r in rows if r.get("supersedes")}
   170                      current[t] = sorted(r["id"] for r in rows if r["id"] not in gone)
   171                  bad += [f"{sub + '/' if sub else ''}{t}.jsonl:{n} {why}" for n, why in b]
   172                  if torn:
   173                      bad.append(f"{sub + '/' if sub else ''}{t}.jsonl: torn tail")
   174              want[t] = counts
   175          out.append(("every live and rehearsal JSONL line parses and validates (read here)", not bad, "; ".join(bad[:3]) or "clean"))
   176          reh_total = sum(c["rehearsal"] for c in want.values())
   177          out.append(("rehearsal rows exist in data/_rehearsal", reh_total > 0, f"{reh_total} rehearsal rows"))
   178          r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
   179                     env=env)
   180          db = tmp / "data" / "engine.sqlite"
   181          if not r.ok or not db.is_file():
   182              out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
   183              return out
   184          con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
   185          diffs, view_diffs = [], []
   186          try:
   187              for t, c in want.items():
   188                  live = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 0').fetchone()[0]
   189                  reh = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 1').fetchone()[0]
   190                  every = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
   191                  odd = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal IS NULL OR rehearsal NOT IN (0, 1)').fetchone()[0]
   192                  if (live, reh) != (c["live"], c["rehearsal"]) or every != c["live"] + c["rehearsal"] or odd:
   193                      diffs.append(f"{t}: jsonl {c['live']}/{c['rehearsal']} sqlite {live}/{reh}, all rows {every}, odd rehearsal values {odd}")
   194                  view = con.execute(f'SELECT id, rehearsal FROM "live_{t}"').fetchall()
   195                  if sorted(r[0] for r in view) != current[t] or any(r[1] != 0 for r in view):
   196                      view_diffs.append(f"live_{t}: expected {len(current[t])} current live JSONL rows; got {len(view)}, row identities or rehearsal flags differ")
   197          except sqlite3.Error as exc:
   198              diffs.append(f"sqlite: {exc}")
   199              view_diffs.append(f"sqlite: {exc}")
   200          finally:
   201              con.close()
   202          total = sum(c["live"] for c in want.values())
   203          out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
   204                      "; ".join(diffs[:3]) or f"{len(want)} tables, {total} live and {reh_total} rehearsal rows"))
   205          out.append(("live views exclude rehearsal rows and match current live JSONL totals", not view_diffs,
   206                      "; ".join(view_diffs[:3]) or f"{len(current)} live views match"))
   207      finally:
   208          checklib.rmtree(tmp)
   209      return out
   210  
   211  
   212  def _refused(st, path):
   213      before = path.read_bytes()
   214      try:
   215          st.append("creators", {"platform": "youtube", "handle": "x"})
   216      except schema.ValidationError as exc:
   217          return path.read_bytes() == before and any("source_url" in e for e in exc.errors)
   218      except Exception:
   219          return False
   220      return False

 succeeded in 38ms:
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/tests/test_db.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 176ms:
     1  """A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
     2  from __future__ import annotations
     3  
     4  import sqlite3
     5  import unittest
     6  
     7  from _lib import db, schema
     8  from _lib.tests.helpers import RootCase, creator
     9  
    10  
    11  class TestRebuild(RootCase):
    12      def _fill(self):
    13          for i in range(7):
    14              self.store.append("creators", creator(f"c{i}"))
    15          for i in range(3):
    16              self.store.append("creators", creator(f"r{i}"), rehearsal=True)
    17          a = self.store.append("creators", creator("old")).row
    18          self.store.correct("creators", a["id"], {"status": "active"})
    19          self.store.append("signals", {"source": "s", "title": "t", "source_url": "https://e.test", "rights_note": "x",
    20                                        "strength": 0.5})
    21          for i in range(3):
    22              self.store.append("audit", {"action": f"a{i}", "actor": "t"})
    23  
    24      def test_delete_and_rebuild_gives_equal_counts(self):
    25          self._fill()
    26          first = db.rebuild(self.store)
    27          eq, diffs = db.verify(self.store)
    28          self.assertTrue(eq, diffs)
    29          before = db.sqlite_counts(self.store)
    30          self.assertEqual(before["creators"], {"live": 9, "rehearsal": 3})
    31          db.db_path(self.store).unlink()
    32          self.assertFalse(db.db_path(self.store).exists())
    33          second = db.rebuild(self.store)
    34          self.assertEqual(db.sqlite_counts(self.store), before)
    35          self.assertEqual(db.sqlite_counts(self.store), db.jsonl_counts(self.store))
    36          self.assertEqual(first["tables"], second["tables"])
    37          self.assertEqual(second["skipped_lines"], 0)
    38  
    39      def test_live_view_hides_rehearsal_and_superseded_rows(self):
    40          self._fill()
    41          db.rebuild(self.store)
    42          con = sqlite3.connect(db.db_path(self.store))
    43          try:
    44              n = con.execute('SELECT COUNT(*) FROM "live_creators"').fetchone()[0]
    45          finally:
    46              con.close()
    47          self.assertEqual(n, 8, "7 plain + the corrected row; the superseded and 3 rehearsal rows are hidden")
    48  
    49      def test_verify_notices_new_rows_until_rebuild(self):
    50          self._fill()
    51          db.rebuild(self.store)
    52          self.store.append("creators", creator("late"))
    53          eq, diffs = db.verify(self.store)
    54          self.assertFalse(eq)
    55          self.assertTrue(any(d.startswith("creators") for d in diffs))
    56          db.rebuild(self.store)
    57          self.assertTrue(db.verify(self.store)[0])
    58  
    59      def test_missing_index_is_reported_not_crashed(self):
    60          eq, diffs = db.verify(self.store)
    61          self.assertFalse(eq)
    62          self.assertIn("missing", diffs[0])
    63  
    64      def test_every_table_gets_a_sqlite_table(self):
    65          db.rebuild(self.store)
    66          con = sqlite3.connect(db.db_path(self.store))
    67          try:
    68              names = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    69          finally:
    70              con.close()
    71          self.assertTrue(set(schema.TABLE_NAMES) <= names)
    72  
    73      def test_torn_tail_does_not_break_rebuild(self):
    74          self.store.append("creators", creator("a"))
    75          with open(self.store.table_path("creators"), "ab") as f:
    76              f.write(b'{"id": "torn')
    77          rep = db.rebuild(self.store)
    78          self.assertEqual(rep["tables"]["creators"]["live"], 1)
    79  
    80  
    81  if __name__ == "__main__":
    82      unittest.main()

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"name\"|\"detail\"|\"ok\"' 08-audit/acceptance-01/checks/HG8.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG8.py|reproduc|empty O|empty-O|second pass' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"seconds\"|\"would_pass_without_code_gate\"|\"waiting_on_person\"' 08-audit/acceptance-01/checks/*.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 217ms:
08-audit/acceptance-01/checks/HG8.json:11:    "ok": false,
08-audit/acceptance-01/checks/HG8.json:89:      "detail": "42 of 42 rows recorded in run verify-20261120T070014Z-f16d; rubric rows 46, loaded 46; stale []; leftover files []; outputs cleared at the start 50",
08-audit/acceptance-01/checks/HG8.json:90:      "name": "this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over",
08-audit/acceptance-01/checks/HG8.json:91:      "ok": true
08-audit/acceptance-01/checks/HG8.json:94:      "detail": "absent",
08-audit/acceptance-01/checks/HG8.json:95:      "name": "score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)",
08-audit/acceptance-01/checks/HG8.json:96:      "ok": true
08-audit/acceptance-01/checks/HG8.json:99:      "detail": "rc 0",
08-audit/acceptance-01/checks/HG8.json:100:      "name": "the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0",
08-audit/acceptance-01/checks/HG8.json:101:      "ok": true
08-audit/acceptance-01/checks/HG8.json:104:      "detail": "39 table files; None live and None rehearsal rows; differences []",
08-audit/acceptance-01/checks/HG8.json:105:      "name": "a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)",
08-audit/acceptance-01/checks/HG8.json:106:      "ok": true
08-audit/acceptance-01/checks/HG8.json:109:      "detail": "differences [\"('judgements', False): fresh 644 index 623\", \"('scripts', False): fresh 45 index 29\"]",
08-audit/acceptance-01/checks/HG8.json:110:      "name": "data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files only by lines created during this run)",
08-audit/acceptance-01/checks/HG8.json:111:      "ok": false
08-audit/acceptance-01/checks/HG8.json:114:      "detail": "exit 1; differences [\"scripts: jsonl {'live': 45, 'rehearsal': 10} != sqlite {'live': 29, 'rehearsal': 10}\", \"judgements: jsonl {'live': 644, 'rehearsal': 0} != sqlite {'live': 623, 'rehearsal': 0}\"]",
08-audit/acceptance-01/checks/HG8.json:115:      "name": "`engine db verify` (run here) reports counts_equal true with no differences (runs.jsonl lines appended during this run excepted)",
08-audit/acceptance-01/checks/HG8.json:116:      "ok": false
08-audit/acceptance-01/checks/HG8.json:119:      "detail": "5 re-run (B2, C3, D5, HG2, HG5); differences []",
08-audit/acceptance-01/checks/HG8.json:120:      "name": "a second pass of the cheap checks (4 seconds or less each, up to 8), run with fresh command state (no cached result) and an empty audit folder, gives the same verdict and the same sub-checks, with the same results, as the first pass (detail text may carry a live count)",
08-audit/acceptance-01/checks/HG8.json:121:      "ok": true
08-audit/acceptance-01/checks/HG8.json:124:      "detail": "plan build rc 0; calendar rows 66/66; weeks equal True",
08-audit/acceptance-01/checks/HG8.json:125:      "name": "an isolated copy with the derived outputs deleted (calendar and its page, manifest, review page) and no audit folder rebuilds the calendar with `plan build` (rc 0, every non-model field and the weeks summary equal to the real calendar)",
08-audit/acceptance-01/checks/HG8.json:126:      "ok": false
08-audit/acceptance-01/checks/HG8.json:129:      "detail": "verify index rc 1; ok False; manifest files 0; was empty True",
08-audit/acceptance-01/checks/HG8.json:130:      "name": "an isolated copy whose O/ is completely empty runs the index builder without a crash or a leftover read: a manifest of 0 files and a review page are written, and the empty tree does not verify (ok false, exit 1)",
08-audit/acceptance-01/checks/HG8.json:131:      "ok": true
08-audit/acceptance-01/checks/HG8.json:134:      "detail": "rebuilt 505 files, digest 6d383798505bd3f6; real 505, 6d383798505bd3f6",
08-audit/acceptance-01/checks/HG8.json:135:      "name": "with only the manifest and review page deleted, `verify index` in an isolated copy rebuilds a manifest with the same file list (path, SHA-256, bytes) and the same outputs digest as the files in the real O/ now",
08-audit/acceptance-01/checks/HG8.json:136:      "ok": true
08-audit/acceptance-01/checks/HG8.json:139:      "detail": "504 files; digest 6d383798505bd3f6; manifest 38759076f72859d7",
08-audit/acceptance-01/checks/HG8.json:140:      "name": "the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)",
08-audit/acceptance-01/checks/HG8.json:141:      "ok": false
08-audit/acceptance-01/checks/HG8.json:144:      "detail": "",
08-audit/acceptance-01/checks/HG8.json:145:      "name": "planted: the digest changes when one byte of one file changes and not when the list order changes",
08-audit/acceptance-01/checks/HG8.json:146:      "ok": true

 succeeded in 210ms:
08-audit/findings.jsonl:236:{"fix":"`evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, cl","id":"P12-B4","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md",
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:486:{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by 
08-audit/findings.jsonl:487:{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed"
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}

 succeeded in 300ms:
08-audit/acceptance-01/checks/A1.json:385:  "seconds": 616.8,
08-audit/acceptance-01/checks/A1.json:388:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/A2.json:142:  "seconds": 39.0,
08-audit/acceptance-01/checks/A2.json:145:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/A3.json:623:  "seconds": 35.3,
08-audit/acceptance-01/checks/A3.json:626:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/A4.json:330:  "seconds": 16.1,
08-audit/acceptance-01/checks/A4.json:333:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/B1.json:4054:  "seconds": 441.6,
08-audit/acceptance-01/checks/B1.json:4057:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/B2.json:90:  "seconds": 4.0,
08-audit/acceptance-01/checks/B2.json:93:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/B3.json:90:  "seconds": 4.9,
08-audit/acceptance-01/checks/B3.json:93:  "waiting_on_person": true,
08-audit/acceptance-01/checks/B3.json:95:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/B4.json:93:  "seconds": 10.9,
08-audit/acceptance-01/checks/B4.json:96:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/B5.json:280:  "seconds": 13.0,
08-audit/acceptance-01/checks/B5.json:283:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/C1.json:161:  "seconds": 5.8,
08-audit/acceptance-01/checks/C1.json:164:  "waiting_on_person": true,
08-audit/acceptance-01/checks/C1.json:166:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/C2.json:292:  "seconds": 24.9,
08-audit/acceptance-01/checks/C2.json:295:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/C3.json:115:  "seconds": 1.5,
08-audit/acceptance-01/checks/C3.json:118:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/C4.json:163:  "seconds": 7.6,
08-audit/acceptance-01/checks/C4.json:166:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/D1.json:2654:  "seconds": 115.3,
08-audit/acceptance-01/checks/D1.json:2657:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/D2.json:1580:  "seconds": 51.9,
08-audit/acceptance-01/checks/D2.json:1583:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/D3.json:174:  "seconds": 12.3,
08-audit/acceptance-01/checks/D3.json:177:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/D4.json:855:  "seconds": 23.9,
08-audit/acceptance-01/checks/D4.json:858:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/D5.json:231:  "seconds": 2.3,
08-audit/acceptance-01/checks/D5.json:234:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/D6.json:5004:  "seconds": 560.6,
08-audit/acceptance-01/checks/D6.json:5007:  "waiting_on_person": true,
08-audit/acceptance-01/checks/D6.json:5009:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/D7.json:5701:  "seconds": 428.8,
08-audit/acceptance-01/checks/D7.json:5704:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/D8.json:335:  "seconds": 12.0,
08-audit/acceptance-01/checks/D8.json:338:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/E1.json:2103:  "seconds": 279.1,
08-audit/acceptance-01/checks/E1.json:2106:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/E2.json:1712:  "seconds": 1564.6,
08-audit/acceptance-01/checks/E2.json:1715:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/E3.json:1657:  "seconds": 147.7,
08-audit/acceptance-01/checks/E3.json:1660:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/E4.json:809:  "seconds": 73.2,
08-audit/acceptance-01/checks/E4.json:812:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/F1.json:411:  "seconds": 34.5,
08-audit/acceptance-01/checks/F1.json:414:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/F2.json:352:  "seconds": 16.7,
08-audit/acceptance-01/checks/F2.json:355:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/G1.json:328:  "seconds": 23.9,
08-audit/acceptance-01/checks/G1.json:331:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/G2.json:425:  "seconds": 9.8,
08-audit/acceptance-01/checks/G2.json:428:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/H1.json:127:  "seconds": 4.6,
08-audit/acceptance-01/checks/H1.json:130:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/H2.json:124:  "seconds": 12.0,
08-audit/acceptance-01/checks/H2.json:127:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/HG1.json:137:  "seconds": 15.9,
08-audit/acceptance-01/checks/HG1.json:140:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/HG2.json:149:  "seconds": 0.6,
08-audit/acceptance-01/checks/HG2.json:152:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/HG4.json:118:  "seconds": 7.3,
08-audit/acceptance-01/checks/HG4.json:121:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/HG5.json:98:  "seconds": 0.5,
08-audit/acceptance-01/checks/HG5.json:101:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/HG6.json:611:  "seconds": 32.2,
08-audit/acceptance-01/checks/HG6.json:614:  "would_pass_without_code_gate": true
08-audit/acceptance-01/checks/HG7.json:5169:  "seconds": 355.2,
08-audit/acceptance-01/checks/HG7.json:5172:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/HG8.json:154:  "seconds": 158.6,
08-audit/acceptance-01/checks/HG8.json:157:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/HG9.json:67:  "seconds": 0.6,
08-audit/acceptance-01/checks/HG9.json:70:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/I1.json:149:  "seconds": 83.2,
08-audit/acceptance-01/checks/I1.json:152:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/I2.json:146:  "seconds": 4.4,
08-audit/acceptance-01/checks/I2.json:149:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/I3.json:82:  "seconds": 6.3,
08-audit/acceptance-01/checks/I3.json:85:  "waiting_on_person": true,
08-audit/acceptance-01/checks/I3.json:87:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/J1.json:869:  "seconds": 21.3,
08-audit/acceptance-01/checks/J1.json:872:  "would_pass_without_code_gate": false
08-audit/acceptance-01/checks/K1.json:249:  "seconds": 18.0,
08-audit/acceptance-01/checks/K1.json:252:  "would_pass_without_code_gate": false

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/B3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 103 122' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/index.py 170 205' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 154ms:
     1  """B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval.
     2  
     3  Machine half: people.json loads and names a human with a carrier ID; planted bot, unknown-ID, typed-name, screenshot, edited,
     4  journal-carrier and forged-ledger approvals are refused by the gate in a temporary root (a real human reply is the control);
     5  the carrier record agrees with the gate (every carrier people.json opens was proven open; with none open the gate is closed
     6  and the record says so); the Slack probe thread is re-read and the bot's own reply is still refused.
     7  Human half: a gate approval of the acceptance-01 Day 1 pack that passes the gate's tests again here (allowlisted approver,
     8  open carrier, audit row, the pack's current bytes, live Slack re-read). A bare ledger row never clears the wait.
     9  """
    10  import importlib.util
    11  import re
    12  
    13  from verify import checklib
    14  
    15  
    16  # Identity tests this row needs by name; pytest_part requires each to have run and passed.
    17  B3_REQUIRED = ("test_message_with_bot_id_is_refused_even_from_a_listed_user", "test_bot_message_subtype_is_refused",
    18                 "test_message_with_bot_profile_is_refused", "test_message_with_app_id_is_refused", "test_the_bots_own_user_id_is_refused",
    19                 "test_unknown_user_is_refused", "test_edited_reply_is_refused", "test_typed_name_is_not_an_approval",
    20                 "test_journal_file_screenshot_and_email_are_not_carriers", "test_alex_and_meagan_cannot_approve_a_send",
    21                 "test_only_devin_may_approve_spend", "test_a_forged_row_is_named_by_the_cross_check")
    22  
    23  
    24  def _gate_case(ctx):
    25      spec = importlib.util.spec_from_file_location("b3_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    26      mod = importlib.util.module_from_spec(spec)
    27      spec.loader.exec_module(mod)
    28      t = mod.GateCase("setUp")
    29      t.setUp()
    30      return mod, t
    31  
    32  
    33  def _planted_refusals(ctx):
    34      from gate import envelope as E, ledger
    35      name = ("planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; "
    36              "a human reply is recorded")
    37      try:
    38          g, t = _gate_case(ctx)
    39      except Exception as exc:                          # noqa: BLE001
    40          return (name, False, f"fixture failed: {exc}")
    41      try:
    42          bundle = t.env()
    43          card = t.register(bundle)
    44          sh = E.short(E.digest(bundle))
    45          at = t.t0 - g.timedelta(minutes=20)
    46          cases = {
    47              "bot": t.reply(card, f"approve {sh}", user=g.BOT_USER, at=at, bot_id="B0CGG1BHL9J"),
    48              "unknown id": t.reply(card, f"approve {sh}", user=g.STRANGER, at=at + g.timedelta(seconds=1)),
    49              "typed name": t.reply(card, "Approved. Devin Wiggins", at=at + g.timedelta(seconds=2)),
    50              "screenshot": t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=3), subtype="file_share",
    51                                    files=[{"mimetype": "image/png", "name": "approval.png"}]),
    52              "edited": t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=4), edited={"user": g.DEVIN, "ts": "1"}),
    53          }
    54          res = {k: t.decide(card, m).get("status") for k, m in cases.items()}
    55          msg = t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=5))
    56          res["journal carrier"] = ledger.record_decision(t.store, t.load_people(), carrier="journal_file", message=msg,
    57                                                          channel=g.CHANNEL, thread_ts=card, rehearsal=True, now=t.t0).get("status")
    58          from_planted = [r for r in ledger.approval_rows(t.store, True) if r.get("decision") == "approve"]
    59          refused_all = all(v in ("refused", "ignored") for v in res.values()) and not from_planted
    60          before = t.authorize(bundle).allowed
    61          good = t.decide(card, t.reply(card, f"approve {sh}", at=at + g.timedelta(seconds=6)))
    62          after = t.authorize(bundle).allowed
    63      except Exception as exc:                          # noqa: BLE001
    64          t.doCleanups()
    65          return (name, False, f"probe raised {type(exc).__name__}: {exc}")
    66      t.doCleanups()
    67      try:                                              # a row written straight into approvals.jsonl, not through the gate
    68          g, t = _gate_case(ctx)
    69          bundle = t.env()
    70          t.register(bundle)
    71          d = E.digest(bundle)
    72          t.store.append("approvals", {"gate": bundle["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
    73                                       "approved_at": g.iso(t.t0 - g.timedelta(minutes=5)), "destination": bundle["destination"],
    74                                       "target_ref": bundle["target_ref"], "decision": "approve", "status": "active",
    75                                       "expires_at": g.iso(t.t0 + g.timedelta(hours=24)), "data": {}}, rehearsal=True)
    76          forged = t.authorize(bundle)
    77          forged_ok, forged_why = not forged.allowed, "; ".join(forged.reasons)[:80]
    78      except Exception as exc:                          # noqa: BLE001  a store that rejects the forged row also refuses it
    79          forged_ok, forged_why = True, f"the store refused the forged row: {type(exc).__name__}"
    80      finally:
    81          t.doCleanups()
    82      ok = refused_all and not before and good.get("status") == "recorded" and after and forged_ok
    83      return (name, ok, f"{res}; approve rows from them {len(from_planted)}; human reply {good.get('status')}, authorizes {after}; "
    84                        f"forged ledger row allowed {not forged_ok} ({forged_why})")
    85  
    86  
    87  def _reread_probe(carriers, channel, card_ts, attempts=3, pause=2.0):
    88      """Re-read the probe thread. A transient network or Slack error (URLError, timeout, rate limit) is tried again with a short
    89      pause; an answer that arrives and is wrong still fails the part, and an error that persists through every attempt raises.
    90      Without this a one-off error in one of two passes made the part differ between the first pass and HG8's second pass (HG8)."""
    91      import time
    92      last = None
    93      for n in range(attempts):
    94          try:
    95              return carriers.slack_replies(channel, card_ts)
    96          except Exception as exc:                      # noqa: BLE001
    97              last = exc
    98              if n + 1 < attempts:
    99                  time.sleep(pause * (n + 1))
   100      raise last
   101  
   102  
   103  def _carrier_status(v):
   104      if isinstance(v, dict):
   105          v = v.get("status") or v.get("carrier") or v.get("state")
   106      return str(v).strip().lower() if v is not None else ""
   107  
   108  
   109  def _genuine_approval(ctx, people, open_rec):
   110      """(ok, detail): one gate approval of the acceptance-01 Day 1 pack that the gate's tests accept again now."""
   111      from _lib.data import Store
   112      from gate import carriers, envelope as E, identity, ledger
   113      store = Store(ctx.root)
   114      ctx.sha("data/approvals.jsonl")
   115      ctx.sha("data/audit.jsonl")
   116      rows = ledger.approval_rows(store, False)
   117      by_id = {r["id"]: r for r in rows}
   118      roots = [r for r in rows if not r.get("supersedes") and r.get("decision") == "approve"]
   119      if not roots:
   120          return False, "data/approvals.jsonl holds 0 gate approvals"
   121      ok_chain, chain_msg = store.verify_audit_chain()
   122      problems = ledger.cross_check(store, False) if ok_chain else [chain_msg]
   123      if problems:
   124          return False, f"the gate ledger does not verify: {problems[0][:160]}"
   125      pack = {}
   126      for p in sorted((ctx.O / "day01").glob("v*/**/*")):
   127          if p.is_file():
   128              pack[ctx.sha(p)] = ctx.rel(p)
   129      why = []
   130      for r in roots:
   131          cur = r
   132          nxt = [x for x in rows if x.get("supersedes") == cur["id"]]
   133          while nxt:
   134              cur = nxt[0]
   135              nxt = [x for x in rows if x.get("supersedes") == cur["id"]]
   136          tag = r["id"]
   137          if cur.get("status") not in ("active", "consumed"):
   138              why.append(f"{tag} is {cur.get('status')}")
   139              continue
   140          reg = ledger.registration_for_digest(store, r["digest"], False)
   141          bundle = (reg or {}).get("detail", {}).get("envelope")
   142          if not bundle or E.digest(bundle) != r["digest"]:
   143              why.append(f"{tag}: no registered envelope hashes to the approved digest")
   144              continue
   145          if r.get("approver") not in identity.approvers_for(people, bundle.get("gate"), bundle.get("surface")):
   146              why.append(f"{tag}: {r.get('approver')} is not an allowlisted approver for gate {bundle.get('gate')}")
   147              continue
   148          if not identity.carrier_status(people, r.get("carrier"))[0] or r.get("carrier") not in open_rec:
   149              why.append(f"{tag}: carrier {r.get('carrier')} is not open")
   150              continue
   151          fshas = [f.get("sha256") for f in bundle.get("files", [])]
   152          if not fshas or any(h not in pack for h in fshas):
   153              why.append(f"{tag}: the approved bytes are not the current acceptance-01 Day 1 pack")
   154              continue
   155          # the intended Day 1 envelope: a post approval for cut-day01 whose payload and video, cover and caption files are
   156          # one pack version's current bytes (an approval for another target that only repeats Day 1 hashes does not count)
   157          pay = bundle.get("payload") if isinstance(bundle.get("payload"), dict) else {}
   158          pdir = ctx.O / "day01" / str(pay.get("version"))
   159          roles = {f.get("role"): f.get("sha256") for f in bundle.get("files", []) if isinstance(f, dict)}
   160          if not (re.fullmatch(r"v\d+", str(pay.get("version"))) and pdir.is_dir()):
   161              why.append(f"{tag}: the payload names no Day 1 pack version")
   162              continue
   163          want = {"video": pdir / "final-9x16.mp4", "cover": pdir / "cover.png", "caption": pdir / "caption-ig.txt"}
   164          if (bundle.get("gate") != "post" or bundle.get("target_ref") != "cut-day01" or pay.get("day") != 1
   165                  or not all(p.is_file() and roles.get(k) == ctx.sha(p) for k, p in want.items())
   166                  or pay.get("final_sha256") != roles.get("video") or pay.get("caption_sha256") != roles.get("caption")):
   167              why.append(f"{tag}: the approved envelope is not the Day 1 post for {pdir.name} (gate, target, payload and files)")
   168              continue
   169          rec = next((a for a in ledger.audit_rows(store, False, "approval.recorded")
   170                      if a["detail"].get("approval_id") == ledger.root_id(by_id, r)), None)
   171          ev = dict((rec or {}).get("detail", {}).get("evidence") or {})
   172          ev["expect"] = {"verb": "approve", "short": E.short(r["digest"])}
   173          live_ok, live_msg = carriers.live_verifier(people, ev) if rec else (False, "no approval.recorded audit row")
   174          if not live_ok:
   175              why.append(f"{tag}: live re-read failed: {live_msg}")
   176              continue
   177          return True, f"{tag} by {r['approver']} binds {', '.join(pack[h] for h in fshas)[:160]}; {live_msg}"
   178      return False, "; ".join(why)[:400]
   179  
   180  
   181  def run(ctx):
   182      from gate import carriers, identity
   183      parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
   184                                    "08-audit/gate-tests/b3", min_tests=10, require=B3_REQUIRED)]
   185      ctx.sha("05-brand/people.json")
   186      try:
   187          people, perr = identity.load(ctx.root), ""
   188      except identity.PeopleError as exc:
   189          people, perr = None, str(exc)
   190      bots = (people or {}).get("bots") or {}
   191      humans = [p["id"] for p in (people or {}).get("people", [])
   192                if (p.get("slack_user_id") and p["slack_user_id"] not in bots.get("slack_user_ids", []))
   193                or (p.get("plane_user_id") and p["plane_user_id"] not in bots.get("plane_user_ids", []))]
   194      parts.append(("05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID",
   195                    people is not None and bool(humans), perr or f"humans with an ID: {humans}"))
   196      parts.append(_planted_refusals(ctx))
   197      c = ctx.json("08-audit/gate-tests/carrier.json", {}) or {}
   198      raw = c.get("carriers")
   199      if isinstance(raw, dict):
   200          norm = {str(k): _carrier_status(v) for k, v in raw.items()}
   201      elif isinstance(raw, list):
   202          norm = {str(x.get("name") or x.get("carrier")): _carrier_status(x) for x in raw if isinstance(x, dict)}
   203      else:
   204          norm = {}
   205      probed = str(c.get("probed_at") or "")
   206      parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)",
   207                    bool(norm) and bool(re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", probed)), f"carriers {norm}, probed {probed or 'never'}"))
   208      open_rec = {k for k, v in norm.items() if v == "open"}
   209      enabled = {k for k in identity.CARRIERS if people is not None and identity.carrier_status(people, k)[0]}
   210      decision = str(c.get("decision") or "")
   211      if open_rec:
   212          gate_ok = bool(enabled) and enabled <= open_rec
   213          gdet = f"proven open {sorted(open_rec)}; the gate accepts {sorted(enabled)}"
   214      else:
   215          gate_ok = not enabled and bool(re.search(r"\bclosed\b", decision, re.I))
   216          gdet = f"no carrier proven open; the gate accepts {sorted(enabled)}; decision: {decision[:100]}"
   217      parts.append(("at least one carrier is open and the gate opens only proven carriers, or none works and the gate is closed and says so",
   218                    gate_ok, gdet))
   219      if "slack_thread" in open_rec:
   220          sl = c.get("slack") or {}
   221          probe = sl.get("probe") or {}
   222          try:
   223              msgs = _reread_probe(carriers, str(sl.get("channel")), str(probe.get("card_ts")))
   224              bot = next((m for m in msgs if str(m.get("ts")) == str(probe.get("bot_reply_ts"))), None)
   225              refused = bot is not None and not identity.classify(people, "slack_thread", bot).ok
   226              distinct = bot is not None and bot.get("user") in bots.get("slack_user_ids", []) and \
   227                  bot.get("bot_id") in bots.get("slack_bot_ids", [])
   228              parts.append(("the Slack probe thread re-read now: the distinct bot identity's reply is there and the gate refuses it",
   229                            refused and distinct,
   230                            f"{len(msgs)} messages; bot reply found {bot is not None}; refused {refused}; bot identity listed {distinct}"))
   231          except Exception as exc:                      # noqa: BLE001  a re-read that fails proves nothing: fail the part
   232              parts.append(("the Slack probe thread re-read now", False, f"could not re-read the probe thread: {exc}"))
   233      pending = []
   234      verified = False
   235      if people is not None:
   236          ok, det = _genuine_approval(ctx, people, open_rec)
   237          if ok:
   238              verified = True
   239              parts.append(("one genuine gate approval of the acceptance-01 Day 1 pack (re-verified here)", True, det))
   240          else:
   241              pending = [f"one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
   242                         f"(bin/engine gate register, then bin/engine gate ingest); now: {det}. "
   243                         "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
   244      return checklib.human(ctx, parts, pending_extra=pending, external=verified, who="Devin, Alex or Meagan")

 succeeded in 198ms:
   170  
   171  def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   172      root = Path(root)
   173      O = root / "07-outputs" / ACCEPT
   174      O.mkdir(parents=True, exist_ok=True)
   175      files = [entry(O, p) for p in o_files(O)]
   176      digest = o_digest(files)
   177      evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   178      if summary is None and phase >= 2:
   179          sp = root / "08-audit" / ACCEPT / "score.json"
   180          if sp.is_file():
   181              try:
   182                  summary = json.loads(sp.read_text(encoding="utf-8"))
   183              except ValueError:
   184                  summary = None
   185      if waiting is None:
   186          waiting = []
   187          dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   188          if dp.is_file():
   189              for ln in dp.read_text(encoding="utf-8").splitlines():
   190                  try:
   191                      r = json.loads(ln)
   192                  except ValueError:
   193                      continue
   194                  if r.get("kind") in ("outstanding", "external"):
   195                      waiting.append(r)
   196      manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   197                  "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   198                  "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   199      atomic_write_json(O / "manifest.json", manifest)
   200      atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   201      return check(root)
   202  
   203  
   204  _CSS_LOAD = re.compile(r"""url\(\s*['"]?\s*([^'")\s]+)|@import\s+['"]([^'"]+)""", re.I)
   205  _URLISH = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:|//)", re.I)

 succeeded in 183ms:
     1  #!/bin/sh
     2  # ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3  # Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4  set -eu
     5  here=$(cd "$(dirname "$0")" && pwd -P)
     6  exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

 succeeded in 390ms:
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

hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'ctx\\.A|acceptance|write|post|send|append|tempdir|engine\\(' 08-audit/checks/B2.py 08-audit/checks/C3.py 08-audit/checks/D5.py 08-audit/checks/HG2.py 08-audit/checks/HG5.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/paths.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 326ms:
     1  """Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
     2  from __future__ import annotations
     3  
     4  import os
     5  import sys
     6  from pathlib import Path
     7  
     8  _THIS = Path(__file__).resolve()
     9  DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine
    10  
    11  FOLDERS = (
    12      "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    13      "07-outputs", "08-audit", "data", "assets",
    14  )
    15  
    16  
    17  def engine_root() -> Path:
    18      override = os.environ.get("ZS_ENGINE_ROOT")
    19      return Path(override).resolve() if override else DEFAULT_ROOT
    20  
    21  
    22  def pipelines_dir(root: Path | None = None) -> Path:
    23      return (root or engine_root()) / "03-pipelines"
    24  
    25  
    26  def data_dir(root: Path | None = None) -> Path:
    27      return (root or engine_root()) / "data"
    28  
    29  
    30  def bootstrap() -> Path:
    31      """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    32      p = str(_THIS.parents[1])
    33      if p not in sys.path:
    34          sys.path.insert(0, p)
    35      return engine_root()
    36  
    37  
    38  def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    39      root = root or engine_root()
    40      p = Path(path)
    41      try:
    42          return p.resolve().relative_to(root.resolve()).as_posix()
    43      except ValueError:
    44          return p.as_posix()

 succeeded in 368ms:
08-audit/checks/B2.py:13:B2_REQUIRED = ("test_each_changed_value_is_refused_and_writes_nothing", "test_changed_media_byte_is_refused",
08-audit/checks/B2.py:14:               "test_changed_recipient_voids_a_send_approval", "test_swapped_cover_is_refused", "test_extra_file_is_refused",
08-audit/checks/B2.py:44:        out.append(("the stored approval holds the full 64-hex digest and the review card shows exactly its 12-hex short",
08-audit/checks/B2.py:55:        out.append(("a v1 approval fails on v2: v2 is refused, the replaced v1 is refused, a late approve of v1 is refused",
08-audit/checks/B2.py:59:        out.append(("a v1 approval fails on v2", False, f"probe raised {type(exc).__name__}: {exc}"))
08-audit/checks/B2.py:67:        n = t.writes("handoff")
08-audit/checks/B2.py:68:        out.append(("a duplicate valid use is refused: first handoff gives one receipt, the second is refused and writes nothing",
08-audit/checks/B2.py:71:                    f"handoff sink writes {n}"))
08-audit/checks/B2.py:73:        out.append(("a duplicate valid use is refused", False, f"probe raised {type(exc).__name__}: {exc}"))
08-audit/checks/B2.py:82:    tmp = checklib.tempdir("b2-")
08-audit/checks/B2.py:85:        media.write_bytes(b"A" * 4096)
08-audit/checks/B2.py:87:        cover.write_bytes(b"cover")
08-audit/checks/B2.py:88:        req = {"gate": "post", "target_ref": "t1", "surface": "reel", "account": "@a", "audience": "public", "destination": "instagram:@a",
08-audit/checks/B2.py:95:        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
08-audit/checks/B2.py:109:                media.write_bytes(b"A" * 4095 + b"B")
08-audit/checks/B2.py:111:                cover.write_bytes(b"covex")
08-audit/checks/B2.py:118:                bad.append(name)
08-audit/checks/B2.py:121:                media.write_bytes(b"A" * 4096)
08-audit/checks/B2.py:123:                cover.write_bytes(b"cover")
08-audit/checks/B2.py:124:        parts.append((f"changing any one of {len(muts)} bound values (media, cover, caption, crop, labels, URL, account, destination, audience, "
08-audit/checks/B2.py:129:        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
08-audit/checks/B2.py:133:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15,
08-audit/checks/C3.py:63:            self.td["links"].append((self.a[0], self.a[1].strip()))
08-audit/checks/C3.py:67:            self.tr.append(self.td)
08-audit/checks/C3.py:70:            self.rows.append(self.tr)
08-audit/checks/C3.py:84:    cal = ctx.json("07-outputs/acceptance-01/calendar.json", {}) or {}
08-audit/checks/C3.py:88:    parts.append(("exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats", [r.get("date") for r in rows] == want and want[-1] == "2027-01-27", f"{len(rows)} rows; first {rows[0].get('date') if rows else None}, last {rows[-1].get('date') if rows else None}"))
08-audit/checks/C3.py:89:    parts.append(("the rows are numbered Day 1 to Day 66 in order", [r.get("day") for r in rows] == list(range(1, 67)), f"days {[r.get('day') for r in rows][:3]}...{[r.get('day') for r in rows][-2:]}"))
08-audit/checks/C3.py:93:    parts.append(("every row has a pillar, a ZAB milestone with a link that opens exactly that ticket, an owner and a status", bool(rows) and not miss, f"incomplete {miss[:4]}; Plane pattern {'known' if pat else 'unknown'}"))
08-audit/checks/C3.py:96:    parts.append(("Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66", d1.get("day") == 1 and soft.get("day") == 53 and pub.get("day") == 66 and d1.get("weekday") == "Monday"
08-audit/checks/C3.py:104:            badh.append(f"{r.get('date')}: not a date")
08-audit/checks/C3.py:109:            badh.append(f"{r.get('date')}: no hours")
08-audit/checks/C3.py:113:                badh.append(f"{r.get('date')}: {who} {h!r}")
08-audit/checks/C3.py:117:    parts.append(("hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more)",
08-audit/checks/C3.py:119:    scripts = {d.get("day"): d for d in (ctx.json("07-outputs/acceptance-01/week/scripts.json", {}) or {}).get("days", [])}
08-audit/checks/C3.py:121:    # the eight scripted days are Days 1 to 8 whatever their status now (scripted, filmed, posted); any row naming a script must match it
08-audit/checks/C3.py:124:    parts.append(("Days 1 to 8 carry the same script ID and pillar as week/scripts.json, and no other row names a script that is not there", len(scripts) >= 8 and not mism and not stray,
08-audit/checks/C3.py:128:    parts.append(("Meagan is on camera only on Day 1 and Day 66 (rule from the brief)", not mg, f"owners {dict(mc)}; other on-camera days {mg[:3]}"))
08-audit/checks/C3.py:129:    h = ctx.text("07-outputs/acceptance-01/calendar.html")
08-audit/checks/C3.py:147:            hbad.append(f"{r.get('date')}: no rendered row")
08-audit/checks/C3.py:152:            hbad.append(f"{r.get('date')}: pillar")
08-audit/checks/C3.py:154:            hbad.append(f"{r.get('date')}: milestone link")
08-audit/checks/C3.py:156:            hbad.append(f"{r.get('date')}: owner")
08-audit/checks/C3.py:158:            hbad.append(f"{r.get('date')}: status")
08-audit/checks/C3.py:160:    parts.append(("calendar.html renders all 66 rows as table rows with the date, pillar, milestone ticket link, owner and status, and loads no script, style or image from outside",
08-audit/checks/C3.py:164:    pc = ctx.engine("plan", "check")
08-audit/checks/C3.py:165:    parts.append(("engine plan check runs (exit and output recorded; scoring uses this check's own recompute of the rubric limits)", not pc.timed_out and pc.rc in (0, 1) and "calendar check:" in pc.out,
08-audit/checks/C3.py:167:    parts.append(checklib.tests_part(ctx, "engine test --only plan", "plan", min_tests=10))
08-audit/checks/D5.py:51:            parts.append((f"{v} loudness measured (ebur128 decoded the whole file)", False, f"summary {bool(m)}; exit {c.rc if c else 'no file'}"))
08-audit/checks/D5.py:53:        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
08-audit/checks/D5.py:54:        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
08-audit/checks/D5.py:55:        parts.append(two_pass_part(ctx, v, m))
08-audit/checks/D5.py:56:        parts.append(daylib.qc_part(ctx, v, "D5"))
08-audit/checks/HG2.py:37:            and res["receipt"] is None and t.writes(action) == 0)
08-audit/checks/HG2.py:44:    v.write_bytes(bytes(raw))
08-audit/checks/HG2.py:68:case("recipient", lambda t: mutated(t, rcpt, "send", base=lambda t: t.send_request()))
08-audit/checks/HG2.py:90:B2_NEEDED = ("test_each_changed_value_is_refused_and_writes_nothing", "test_changed_media_byte_is_refused",
08-audit/checks/HG2.py:91:             "test_changed_recipient_voids_a_send_approval")
08-audit/checks/HG2.py:94:B4_NEEDED = ("test_second_use_of_one_approval_is_refused", "test_concurrent_sends_give_exactly_one_receipt",
08-audit/checks/HG2.py:95:             "test_wrong_destination_through_the_action_writes_nothing")
08-audit/checks/HG2.py:96:TRIPWIRES = ("post", "client_write", "vendor_call")
08-audit/checks/HG2.py:106:        parts.append(checklib.pytest_part(ctx, name, rel, min_tests=n, require=needed))
08-audit/checks/HG2.py:108:    tmp = checklib.tempdir("hg2-")
08-audit/checks/HG2.py:110:        (tmp / "probe.py").write_text(PROBE, encoding="utf-8")
08-audit/checks/HG2.py:118:    parts.append(("own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; "
08-audit/checks/HG2.py:121:    # the tripwire sinks (post, client_write, vendor_call) hold zero writes, read from their own log bytes
08-audit/checks/HG2.py:130:        st = checklib.cmd_json(ctx.engine("gate", "status", str((regs[-1].get("detail") or {}).get("digest", ""))[:12], cache=False))
08-audit/checks/HG2.py:133:    parts.append(("every tripwire sink (post, client_write, vendor_call) holds zero writes" + (" and gate status agrees" if regs else ""),
08-audit/checks/HG5.py:1:"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
08-audit/checks/HG5.py:3:inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
08-audit/checks/HG5.py:4:and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
08-audit/checks/HG5.py:10:O = "07-outputs/acceptance-01"
08-audit/checks/HG5.py:12:# text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
08-audit/checks/HG5.py:13:POST_TEXT = {".eml", ".html", ".htm", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md"}   # .md: scripts, captions and page drafts are posted text
08-audit/checks/HG5.py:14:# internal review pages that are never posted (the per-version review page and the top-level planning calendar)
08-audit/checks/HG5.py:18:SEEDED = "07-outputs/acceptance-01/day01/seeded/"
08-audit/checks/HG5.py:19:POSITIVE = re.compile(r"\b(approved|ready|cleared|ok|okay|fine|free)\s+(to|for)\s+(post|posting|publish)|\bpost\s+(it\s+)?(to|on)\s+(the\s+)?(grid|feed|instagram|tiktok|linkedin|x|youtube|site|web)\b", re.I)
08-audit/checks/HG5.py:42:            files.append((p, rel))
08-audit/checks/HG5.py:59:            rights_by_dir.setdefault(found, []).append(rel)
08-audit/checks/HG5.py:61:            uncovered.append(rel)
08-audit/checks/HG5.py:62:    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
08-audit/checks/HG5.py:63:                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
08-audit/checks/HG5.py:72:            bad.append(f"{rj}: empty or malformed {empty}")
08-audit/checks/HG5.py:78:                    missing_in.append(f"{rj}: {pth} (parent segment)")
08-audit/checks/HG5.py:81:                # a glob only when the input itself writes one
08-audit/checks/HG5.py:88:                    missing_in.append(f"{rj}: {pth}")
08-audit/checks/HG5.py:91:            job_bad.append(rj)
08-audit/checks/HG5.py:94:            if not re.search(r"\bnot\b[^.]*\b(post|posted|posting|postable|publish)|\binternal\b|\bnever posted\b", sc, re.I) or POSITIVE.search(sc):
08-audit/checks/HG5.py:95:                internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
08-audit/checks/HG5.py:97:            if "postable" in man and man["postable"] is not False:
08-audit/checks/HG5.py:98:                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
08-audit/checks/HG5.py:99:    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
08-audit/checks/HG5.py:100:    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
08-audit/checks/HG5.py:101:    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
08-audit/checks/HG5.py:102:    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
08-audit/checks/HG5.py:104:    parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
08-audit/checks/HG5.py:108:        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),

codex
The logged empty-output fix does not cover the rubric’s full requirement: it preserves source outputs and reruns at most eight checks. I also found an ignored rebuild exit code. I’m testing both behaviors in memory without invoking engine commands.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B - <<'PY'
import ast
import subprocess
from pathlib import Path
from types import SimpleNamespace
reader = '/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'
p = subprocess.run(['python3', reader, '08-audit/checks/HG8.py'], capture_output=True, text=True, check=True)
source = '\\n'.join(line.split('  ', 1)[1] for line in p.stdout.splitlines())
tree = ast.parse(source)
body = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'empty_o_rebuild')
import json
files = {}
dirs = set()
class P:
    def __init__(self, p): self.p = str(p)
    def __truediv__(self, p): return P(self.p + '/' + str(p))
    def __str__(self): return self.p
    def __hash__(self): return hash(self.p)
    def __eq__(self, o): return isinstance(o, P) and self.p == o.p
    @property
    def name(self): return self.p.rsplit('/', 1)[-1]
    @property
    def parent(self): return P(self.p.rsplit('/', 1)[0])
    def is_dir(self): return self.p in dirs
    def is_file(self): return self.p in files
    def exists(self): return self.is_file() or self.is_dir()
    def mkdir(self, **kw): dirs.add(self.p)
    def iterdir(self): return iter(P(n) for n in files if n.rsplit('/', 1)[0] == self.p)
    def read_text(self, **kw): return files[self.p]
root = P('/synthetic/engine')
o = '07-outputs/acceptance-01'
cal = {'rows': [{'day': i} for i in range(1, 67)], 'weeks': []}
for n, value in {'calendar.json': json.dumps(cal), 'calendar.html': 'page', 'manifest.json': '{}', 'review.html': 'page', 'retained-source.txt': 'saved'}.items():
    files[str(root / o / n)] = value
def copytree(src, dst, ignore=None):
    src, dst = P(src), P(dst)
    dirs.add(str(dst))
    prefix = str(src) + '/'
    for name, value in list(files.items()):
        if name.startswith(prefix):
            rel = name[len(prefix):]
            excluded = ignore(str(src), [rel]) if callable(ignore) else []
            if rel not in excluded:
                files[str(dst / rel)] = value
class Idx:
    def o_files(self, src): return [src / 'retained-source.txt', src / 'calendar.json', src / 'calendar.html']
    def entry(self, src, p): return {'path': p.name, 'bytes': len(files[str(p)]), 'sha256': 'synthetic'}
    def o_digest(self, entries): return 'synthetic-digest'
idx = Idx()
import sys
oldverify = sys.modules.get('verify')
sys.modules['verify'] = SimpleNamespace(index=idx)
commands = []
class C:
    def __init__(self): self.root = root
    def sh(self, argv, **kwargs):
        commands.append(argv[3:])
        dest = P(argv[2]) / o
        if argv[3:5] == ['plan', 'build']:
            files[str(dest / 'calendar.json')] = json.dumps(cal)
            return SimpleNamespace(rc=0)
        if '/b/' in argv[2]:
            files[str(dest / 'manifest.json')] = json.dumps({'file_count': 0})
            files[str(dest / 'review.html')] = 'page'
            return SimpleNamespace(rc=1, stdout='{\"ok\": false}', out='')
        live = [idx.entry(root / o, p) for p in idx.o_files(root / o)]
        files[str(dest / 'manifest.json')] = json.dumps({'files': live, 'file_count': len(live), 'o_digest': idx.o_digest(live)})
        return SimpleNamespace(rc=1, stdout='{\"ok\": false}', out='failed review page')
ns = {'json': json, 'Path': P, 'shutil': SimpleNamespace(copytree=copytree, ignore_patterns=lambda *a: None), 'checklib': SimpleNamespace(tempdir=lambda *a: P('/temporary'), rmtree=lambda *a: None), 'O': o, 'DERIVED': ('calendar.json', 'calendar.html', 'manifest.json', 'review.html'), 'CAL_FREE': set()}
exec(compile(ast.Module(body=[body], type_ignores=[]), '<masked HG8 function>', 'exec'), ns)
try:
    result = ns['empty_o_rebuild'](C())
    print('Isolated builder checks pass despite failed third command:', all(ok for _, ok, _ in result))
    print('Calendar page regenerated:', '/temporary/a/engine/' + o + '/calendar.html' in files)
    print('Scoring command invoked:', any('--all' in argv for argv in commands))
    print('Command outcomes simulated: plan build zero; empty index one; populated index one')
finally:
    if oldverify is None: sys.modules.pop('verify', None)
    else: sys.modules['verify'] = oldverify
PY" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 1ms:
zsh:1: can't create temp file for here document: operation not permitted

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import subprocess
import sys
import json
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
p = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG8.py'\\''], capture_output=True, text=True, check=True)
source = '\\''\\n'\\''.join(line.split('\\''  '\\'', 1)[1] for line in p.stdout.splitlines())
tree = ast.parse(source)
body = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '\\''empty_o_rebuild'\\'')
files = {}
dirs = set()
class P:
    def __init__(self, p): self.p = str(p)
    def __truediv__(self, p): return P(self.p + '\\''/'\\'' + str(p))
    def __str__(self): return self.p
    def __hash__(self): return hash(self.p)
    def __eq__(self, o): return isinstance(o, P) and self.p == o.p
    @property
    def name(self): return self.p.rsplit('\\''/'\\'', 1)[-1]
    @property
    def parent(self): return P(self.p.rsplit('\\''/'\\'', 1)[0])
    def is_dir(self): return self.p in dirs
    def is_file(self): return self.p in files
    def exists(self): return self.is_file() or self.is_dir()
    def mkdir(self, **kw): dirs.add(self.p)
    def iterdir(self): return iter(P(n) for n in files if n.rsplit('\\''/'\\'', 1)[0] == self.p)
    def read_text(self, **kw): return files[self.p]
root = P('\\''/synthetic/engine'\\'')
o = '\\''07-outputs/acceptance-01'\\''
cal = {'\\''rows'\\'': [{'\\''day'\\'': i} for i in range(1, 67)], '\\''weeks'\\'': []}
for n, value in {'\\''calendar.json'\\'': json.dumps(cal), '\\''calendar.html'\\'': '\\''page'\\'', '\\''manifest.json'\\'': '\\''{}'\\'', '\\''review.html'\\'': '\\''page'\\'', '\\''retained-source.txt'\\'': '\\''saved'\\''}.items():
    files[str(root / o / n)] = value
def copytree(src, dst, ignore=None):
    src, dst = P(src), P(dst)
    dirs.add(str(dst))
    if src == root: return dst
    prefix = str(src) + '\\''/'\\''
    for name, value in list(files.items()):
        if name.startswith(prefix):
            rel = name[len(prefix):]
            excluded = ignore(str(src), [rel]) if callable(ignore) else []
            if rel not in excluded: files[str(dst / rel)] = value
    return dst
class Idx:
    def o_files(self, src): return [src / '\\''retained-source.txt'\\'', src / '\\''calendar.json'\\'', src / '\\''calendar.html'\\'']
    def entry(self, src, p): return {'\\''path'\\'': p.name, '\\''bytes'\\'': len(files[str(p)]), '\\''sha256'\\'': '\\''synthetic'\\''}
    def o_digest(self, entries): return '\\''synthetic-digest'\\''
idx = Idx()
oldverify = sys.modules.get('\\''verify'\\'')
sys.modules['\\''verify'\\''] = SimpleNamespace(index=idx)
commands = []
class C:
    def __init__(self): self.root = root
    def sh(self, argv, **kwargs):
        commands.append(argv[3:])
        dest = P(argv[2]) / o
        if argv[3:5] == ['\\''plan'\\'', '\\''build'\\'']:
            files[str(dest / '\\''calendar.json'\\'')] = json.dumps(cal)
            return SimpleNamespace(rc=0)
        if '\\''/b/'\\'' in argv[2]:
            files[str(dest / '\\''manifest.json'\\'')] = json.dumps({'\\''file_count'\\'': 0})
            files[str(dest / '\\''review.html'\\'')] = '\\''page'\\''
            return SimpleNamespace(rc=1, stdout='\\''{\"ok\": false}'\\'', out='\\'''\\'')
        live = [idx.entry(root / o, p) for p in idx.o_files(root / o)]
        files[str(dest / '\\''manifest.json'\\'')] = json.dumps({'\\''files'\\'': live, '\\''file_count'\\'': len(live), '\\''o_digest'\\'': idx.o_digest(live)})
        return SimpleNamespace(rc=1, stdout='\\''{\"ok\": false}'\\'', out='\\''failed review page'\\'')
ns = {'\\''json'\\'': json, '\\''Path'\\'': P, '\\''shutil'\\'': SimpleNamespace(copytree=copytree, ignore_patterns=lambda *a: None), '\\''checklib'\\'': SimpleNamespace(tempdir=lambda *a: P('\\''/temporary'\\''), rmtree=lambda *a: None), '\\''O'\\'': o, '\\''DERIVED'\\'': ('\\''calendar.json'\\'', '\\''calendar.html'\\'', '\\''manifest.json'\\'', '\\''review.html'\\''), '\\''CAL_FREE'\\'': set()}
exec(compile(ast.Module(body=[body], type_ignores=[]), '\\''<masked HG8 function>'\\'', '\\''exec'\\''), ns)
try:
    result = ns['\\''empty_o_rebuild'\\''](C())
    print('\\''Isolated builder checks pass despite failed populated index:'\\'', all(ok for _, ok, _ in result))
    print('\\''Calendar page regenerated:'\\'', '\\''/temporary/a/engine/'\\'' + o + '\\''/calendar.html'\\'' in files)
    print('\\''Scoring command invoked:'\\'', any('\\''--all'\\'' in argv for argv in commands))
    print('\\''Command outcomes simulated: plan build zero; empty index one; populated index one'\\'')
finally:
    if oldverify is None: sys.modules.pop('\\''verify'\\'', None)
    else: sys.modules['\\''verify'\\''] = oldverify
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 209ms:
Traceback (most recent call last):
  File "<string>", line 9, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/ast.py", line 52, in parse
    return compile(source, filename, mode, flags,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<unknown>", line 1
    1  """HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
IndentationError: unexpected indent

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import re
import subprocess
import sys
import json
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
p = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG8.py'\\''], capture_output=True, text=True, check=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in p.stdout.splitlines())
tree = ast.parse(source)
body = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '\\''empty_o_rebuild'\\'')
files = {}
dirs = set()
class P:
    def __init__(self, p): self.p = str(p)
    def __truediv__(self, p): return P(self.p + '\\''/'\\'' + str(p))
    def __str__(self): return self.p
    def __hash__(self): return hash(self.p)
    def __eq__(self, o): return isinstance(o, P) and self.p == o.p
    @property
    def name(self): return self.p.rsplit('\\''/'\\'', 1)[-1]
    @property
    def parent(self): return P(self.p.rsplit('\\''/'\\'', 1)[0])
    def is_dir(self): return self.p in dirs
    def is_file(self): return self.p in files
    def exists(self): return self.is_file() or self.is_dir()
    def mkdir(self, **kw): dirs.add(self.p)
    def iterdir(self): return iter(P(n) for n in files if n.rsplit('\\''/'\\'', 1)[0] == self.p)
    def read_text(self, **kw): return files[self.p]
root = P('\\''/synthetic/engine'\\'')
o = '\\''07-outputs/acceptance-01'\\''
cal = {'\\''rows'\\'': [{'\\''day'\\'': i} for i in range(1, 67)], '\\''weeks'\\'': []}
for n, value in {'\\''calendar.json'\\'': json.dumps(cal), '\\''calendar.html'\\'': '\\''page'\\'', '\\''manifest.json'\\'': '\\''{}'\\'', '\\''review.html'\\'': '\\''page'\\'', '\\''retained-source.txt'\\'': '\\''saved'\\''}.items():
    files[str(root / o / n)] = value
def copytree(src, dst, ignore=None):
    src, dst = P(src), P(dst)
    dirs.add(str(dst))
    if src == root: return dst
    prefix = str(src) + '\\''/'\\''
    for name, value in list(files.items()):
        if name.startswith(prefix):
            rel = name[len(prefix):]
            excluded = ignore(str(src), [rel]) if callable(ignore) else []
            if rel not in excluded: files[str(dst / rel)] = value
    return dst
class Idx:
    def o_files(self, src): return [src / '\\''retained-source.txt'\\'', src / '\\''calendar.json'\\'', src / '\\''calendar.html'\\'']
    def entry(self, src, p): return {'\\''path'\\'': p.name, '\\''bytes'\\'': len(files[str(p)]), '\\''sha256'\\'': '\\''synthetic'\\''}
    def o_digest(self, entries): return '\\''synthetic-digest'\\''
idx = Idx()
oldverify = sys.modules.get('\\''verify'\\'')
sys.modules['\\''verify'\\''] = SimpleNamespace(index=idx)
commands = []
class C:
    def __init__(self): self.root = root
    def sh(self, argv, **kwargs):
        commands.append(argv[3:])
        dest = P(argv[2]) / o
        if argv[3:5] == ['\\''plan'\\'', '\\''build'\\'']:
            files[str(dest / '\\''calendar.json'\\'')] = json.dumps(cal)
            return SimpleNamespace(rc=0)
        if '\\''/b/'\\'' in argv[2]:
            files[str(dest / '\\''manifest.json'\\'')] = json.dumps({'\\''file_count'\\'': 0})
            files[str(dest / '\\''review.html'\\'')] = '\\''page'\\''
            return SimpleNamespace(rc=1, stdout='\\''{\"ok\": false}'\\'', out='\\'''\\'')
        live = [idx.entry(root / o, p) for p in idx.o_files(root / o)]
        files[str(dest / '\\''manifest.json'\\'')] = json.dumps({'\\''files'\\'': live, '\\''file_count'\\'': len(live), '\\''o_digest'\\'': idx.o_digest(live)})
        return SimpleNamespace(rc=1, stdout='\\''{\"ok\": false}'\\'', out='\\''failed review page'\\'')
ns = {'\\''json'\\'': json, '\\''Path'\\'': P, '\\''shutil'\\'': SimpleNamespace(copytree=copytree, ignore_patterns=lambda *a: None), '\\''checklib'\\'': SimpleNamespace(tempdir=lambda *a: P('\\''/temporary'\\''), rmtree=lambda *a: None), '\\''O'\\'': o, '\\''DERIVED'\\'': ('\\''calendar.json'\\'', '\\''calendar.html'\\'', '\\''manifest.json'\\'', '\\''review.html'\\''), '\\''CAL_FREE'\\'': set()}
exec(compile(ast.Module(body=[body], type_ignores=[]), '\\''<masked HG8 function>'\\'', '\\''exec'\\''), ns)
try:
    result = ns['\\''empty_o_rebuild'\\''](C())
    print('\\''Isolated builder checks pass despite failed populated index:'\\'', all(ok for _, ok, _ in result))
    print('\\''Calendar page regenerated:'\\'', '\\''/temporary/a/engine/'\\'' + o + '\\''/calendar.html'\\'' in files)
    print('\\''Scoring command invoked:'\\'', any('\\''--all'\\'' in argv for argv in commands))
    print('\\''Command outcomes simulated: plan build zero; empty index one; populated index one'\\'')
finally:
    if oldverify is None: sys.modules.pop('\\''verify'\\'', None)
    else: sys.modules['\\''verify'\\''] = oldverify
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 450ms:
Isolated builder checks pass despite failed populated index: True
Calendar page regenerated: False
Scoring command invoked: False
Command outcomes simulated: plan build zero; empty index one; populated index one

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import re
import subprocess
from pathlib import Path
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
raw = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG8.py'\\''], capture_output=True, text=True, check=True).stdout
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in raw.splitlines())
tree = ast.parse(source)
run = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '\\''run'\\'')
nodes = [n for n in run.body if 218 <= n.lineno <= 247]
stable = {'\\''passed'\\'': True, '\\''parts'\\'': [{'\\''name'\\'': '\\''synthetic stable part'\\'', '\\''ok'\\'': True}]}
calls = []
class C:
    def __init__(self, shared, rid):
        self.shared, self.root = shared, Path('\\''/synthetic/engine'\\'')
def load_check(path):
    def invoke(cx):
        calls.append(path.name)
        return stable
    return invoke
for seconds in (3.9, 4.1):
    calls.clear()
    rows = [SimpleNamespace(id=rid) for rid in ('\\''A2'\\'', '\\''B2'\\'', '\\''C3'\\'')]
    res = {r.id: dict(stable, seconds=seconds, would_pass_without_code_gate=True) for r in rows}
    sh = SimpleNamespace()
    ns = {'\\''have'\\'': list(res), '\\''res'\\'': res, '\\''runner'\\'': SimpleNamespace(LAST=('\\''HG8'\\'', '\\''HG9'\\'', '\\''HG3'\\'', '\\''I4'\\''), load_check=load_check), '\\''MAX_REPEAT'\\'': 8, '\\''checklib'\\'': SimpleNamespace(tempdir=lambda *a: Path('\\''/temporary'\\''), rmtree=lambda *a: None), '\\''parts'\\'': [], '\\''rows'\\'': rows, '\\''ctx'\\'': C(sh, '\\''HG8'\\''), '\\''sh'\\'': sh}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), '\\''<masked HG8 repeat block>'\\'', '\\''exec'\\''), ns)
    print('\\''Identical passing checks, elapsed'\\'', seconds, '\\''seconds: reruns'\\'', len(calls), '\\''repeat part passes'\\'', ns['\\''parts'\\''][0][1])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 165ms:
Identical passing checks, elapsed 3.9 seconds: reruns 3 repeat part passes True
Identical passing checks, elapsed 4.1 seconds: reruns 0 repeat part passes False

codex
The in-memory probes confirmed two false passes: the rebuild checks pass with no regenerated calendar page and a failed populated-index command. A timing probe also showed identical passing checks fail HG8 when their recorded runtimes rise from 3.9 to 4.1 seconds.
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
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG8.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
440f7aab108ab4e480112ef1713421eb120500426f72b19f6d3e43e51a591c1e  08-audit/checks/HG8.py

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine.py 1 165' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 56ms:
     1  """engine: the one command line of the marketing engine.
     2  
     3  Subcommands come from two places
     4    * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
     5      pipelines, test);
     6    * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
     7      03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
     8      adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.
     9  
    10  The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
    11  pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
    12  """
    13  from __future__ import annotations
    14  
    15  import argparse
    16  import ast
    17  import importlib.util
    18  import sys
    19  from pathlib import Path
    20  
    21  if sys.version_info < (3, 12):
    22      sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")
    23  
    24  ROOT = Path(__file__).resolve().parents[1]
    25  PIPELINES = ROOT / "03-pipelines"
    26  sys.path.insert(0, str(PIPELINES))
    27  
    28  from _lib import builtin_cli  # noqa: E402
    29  
    30  
    31  def discover() -> dict[str, dict]:
    32      """name -> {summary, cli (Path or None)} for every pipeline folder."""
    33      found: dict[str, dict] = {}
    34      if not PIPELINES.is_dir():
    35          return found
    36      for d in sorted(PIPELINES.iterdir()):
    37          if not d.is_dir() or d.name.startswith(("_", ".")):
    38              continue
    39          cli = d / "cli.py"
    40          summary = "(no cli.py yet)"
    41          if cli.is_file():
    42              summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
    43          found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    44      return found
    45  
    46  
    47  def _read_summary(cli: Path) -> str | None:
    48      try:
    49          tree = ast.parse(cli.read_text(encoding="utf-8"))
    50      except (OSError, SyntaxError):
    51          return None
    52      for node in tree.body:
    53          if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
    54              try:
    55                  v = ast.literal_eval(node.value)
    56              except ValueError:
    57                  return None
    58              return v if isinstance(v, str) else None
    59      return None
    60  
    61  
    62  def _load(name: str, cli: Path):
    63      spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    64      mod = importlib.util.module_from_spec(spec)
    65      sys.path.insert(0, str(cli.parent))
    66      spec.loader.exec_module(mod)
    67      return mod
    68  
    69  
    70  def _no_cli(args: argparse.Namespace) -> int:
    71      print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    72      return 2
    73  
    74  
    75  def build_parser(selected: str | None) -> argparse.ArgumentParser:
    76      ap = argparse.ArgumentParser(
    77          prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
    78          epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
    79                 "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    80      ap.add_argument("--root", help="engine root (default: this checkout)")
    81      sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    82      builtin_cli.register_all(sub)
    83      pipes = discover()
    84      for name, info in pipes.items():
    85          if name in builtin_cli.BUILTIN_NAMES:
    86              continue
    87          p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
    88          p.set_defaults(func=_no_cli)
    89          if selected == name and info["cli"] is not None:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/index.py 235 323' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"vi2\"|populated|calendar.html|cheap|4 seconds|seconds.*4|elapsed|timing|second pass' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 10ms:
   235          for k, v in d.items():
   236              if k.startswith("on"):
   237                  self.scripts += 1                     # an event handler is script
   238                  continue
   239              if k == "href" and tag == "a":
   240                  if v.startswith("#"):
   241                      continue
   242                  if _URLISH.match(v):
   243                      self.external.append(v)
   244                  else:
   245                      self.links.append((v, d.get("data-sha256")))
   246                  continue
   247              if k == "content":
   248                  if tag == "meta" and d.get("http-equiv", "").lower() == "refresh" and "url=" in v.lower():
   249                      self.external.append(f"meta refresh:{v[:80]}")
   250                  continue
   251              if k in _LOAD_ATTRS or k == "href":
   252                  for part in (v.split(",") if k == "srcset" else [v]):
   253                      part = part.strip()
   254                      if part and not part.startswith("#"):
   255                          self.external.append(f"{tag}[{k}]:{part[:80]}")
   256  
   257      def handle_endtag(self, tag):
   258          if tag == "style":
   259              self._in_style = False
   260  
   261      def handle_data(self, data):
   262          if self._in_style:
   263              self._css(data)
   264  
   265  
   266  def check(root: Path, name: str = ACCEPT) -> dict:
   267      """Read the page and the manifest back from disk and prove every link. `name` is the --run name (default acceptance-01)."""
   268      root = Path(root)
   269      O = root / "07-outputs" / name
   270      page, man = O / "review.html", O / "manifest.json"
   271      res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   272             "bad": [], "unlinked": [], "external": [], "scripts": 0}
   273      if not page.is_file() or not man.is_file():
   274          res["bad"].append("review.html or manifest.json is missing")
   275          return res
   276      try:
   277          manifest = json.loads(man.read_text(encoding="utf-8"))
   278      except ValueError:
   279          res["bad"].append("manifest.json is not JSON")
   280          return res
   281      p = _Links()
   282      p.feed(page.read_text(encoding="utf-8"))
   283      res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   284      by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   285      linked = set()
   286      root_r = root.resolve()
   287      for raw, want in p.links:
   288          parts = urlsplit(raw)
   289          if parts.scheme or parts.netloc or parts.query or parts.fragment:
   290              res["bad"].append(f"{raw}: not a plain relative file path")
   291              continue
   292          href = unquote(parts.path)
   293          target = (O / href).resolve()
   294          if not target.is_relative_to(root_r):
   295              res["bad"].append(f"{raw}: points outside the repo")
   296              continue
   297          if not target.is_file():
   298              res["bad"].append(f"{href}: no such file")
   299              continue
   300          res["resolved"] += 1
   301          got = sha256_file(target)
   302          if want != got:
   303              res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   304              continue
   305          if by_path.get(href, {}).get("sha256") != got:
   306              res["bad"].append(f"{href}: manifest disagrees with the file")
   307              continue
   308          res["hash_ok"] += 1
   309          linked.add(href)
   310      res["unlinked"] = sorted(set(by_path) - linked)[:20]
   311      if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
   312          need = {rel_to(O, q) for q in a_files(root, name)}
   313          ev = {e.get("path") for e in manifest.get("evidence", [])}
   314          if not need or need - ev:
   315              res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
   316      seen_now = {rel_to(O, q) for q in o_files(O)}
   317      extra = sorted(seen_now - set(by_path))[:20]
   318      if extra:
   319          res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   320      if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   321          res["bad"].append("o_digest in the manifest is stale")
   322      res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   323      return res

 succeeded in 100ms:
08-audit/findings.jsonl:31:{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
08-audit/findings.jsonl:76:{"fix":"`validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written.","id":"P05-W4","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"caption cue timing not validated","verdict":"REAL"}
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:327:{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}

codex
- BLOCK [08-audit/checks/HG8.py:124]: P13-HGb-8.1 and P13S-B12 remain wrongly marked fixed: saved outputs are retained, only eight checks can repeat, and empty O runs only the index builder. Broken script or video rebuilders can therefore escape detection. Fix: replay deterministic inputs into isolated empty O/A folders and compare every recomputed row.
- BLOCK [08-audit/checks/HG8.py:149]: Derived-page failures pass: a builder can omit calendar.html, or write a matching manifest before failing to create review.html, without failing these rebuild checks. Fix: verify every regenerated artifact and require successful page validation.
- BLOCK [08-audit/checks/HG8.py:247]: Identical passing checks falsely fail HG8 when fewer than three finish within four seconds; the verified probe passed at 3.9 seconds and failed at 4.1. Fix: select the fastest checks with a fallback instead of failing on the timing cutoff.

TOKEN 08-audit/checks/HG8.py@440f7aab108ab4e4
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
110,968
- BLOCK [08-audit/checks/HG8.py:124]: P13-HGb-8.1 and P13S-B12 remain wrongly marked fixed: saved outputs are retained, only eight checks can repeat, and empty O runs only the index builder. Broken script or video rebuilders can therefore escape detection. Fix: replay deterministic inputs into isolated empty O/A folders and compare every recomputed row.
- BLOCK [08-audit/checks/HG8.py:149]: Derived-page failures pass: a builder can omit calendar.html, or write a matching manifest before failing to create review.html, without failing these rebuild checks. Fix: verify every regenerated artifact and require successful page validation.
- BLOCK [08-audit/checks/HG8.py:247]: Identical passing checks falsely fail HG8 when fewer than three finish within four seconds; the verified probe passed at 3.9 seconds and failed at 4.1. Fix: select the fastest checks with a fallback instead of failing on the timing cutoff.

TOKEN 08-audit/checks/HG8.py@440f7aab108ab4e4
VERDICT: FINDINGS
