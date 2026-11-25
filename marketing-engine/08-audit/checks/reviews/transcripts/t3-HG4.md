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
session id: 01a1f84a-5b1f-7692-94ed-02c5d44d896d
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG4.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll use the review and verification guidance to check HG4 against the rubric and framework. I’ll read through the masking reader, verify any new defects, and finish with the file’s hash token.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2089ms:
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

2026-11-20T09:30:22.139480Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (http://127.0.0.1:11461/mcp)")))
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2014ms:
     1  ---
     2  name: verification-before-completion
     3  description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
     4  ---
     5  
     6  # Verification Before Completion
     7  
     8  ## Overview
     9  
    10  **Core principle:** Evidence before claims, always.
    11  
    12  **Violating the letter of this rule is violating the spirit of this rule.**
    13  
    14  ## The Iron Law
    15  
    16  ```
    17  NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
    18  ```
    19  
    20  If you haven't run the verification command in this message, you cannot claim it passes.
    21  
    22  ## The Gate Function
    23  
    24  ```
    25  BEFORE claiming any status or expressing satisfaction:
    26  
    27  1. IDENTIFY: What command proves this claim?
    28  2. RUN: Execute the FULL command (fresh, complete)
    29  3. READ: Full output, check exit code, count failures
    30  4. VERIFY: Does output confirm the claim?
    31     - If NO: State actual status with evidence
    32     - If YES: State claim WITH evidence
    33  5. ONLY THEN: Make the claim
    34  
    35  Skip any step = lying, not verifying
    36  ```
    37  
    38  ## Common Failures
    39  
    40  | Claim | Requires | Not Sufficient |
    41  |-------|----------|----------------|
    42  | Tests pass | Test command output: 0 failures | Previous run, "should pass" |
    43  | Linter clean | Linter output: 0 errors | Partial check, extrapolation |
    44  | Build succeeds | Build command: exit 0 | Linter passing, logs look good |
    45  | Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
    46  | Regression test works | Red-green cycle verified | Test passes once |
    47  | Agent completed | VCS diff shows changes | Agent reports "success" |
    48  | Requirements met | Line-by-line checklist | Tests passing |
    49  
    50  ## Red Flags - STOP
    51  
    52  - Using "should", "probably", "seems to"
    53  - Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
    54  - About to commit/push/PR without verification
    55  - Trusting agent success reports
    56  - Relying on partial verification
    57  - Thinking "just this once"
    58  - Tired and wanting work over
    59  - **ANY wording implying success without having run verification**
    60  
    61  ## Rationalization Prevention
    62  
    63  | Excuse | Reality |
    64  |--------|---------|
    65  | "Should work now" | RUN the verification |
    66  | "I'm confident" | Confidence ≠ evidence |
    67  | "Just this once" | No exceptions |
    68  | "Linter passed" | Linter ≠ compiler |
    69  | "Agent said success" | Verify independently |
    70  | "I'm tired" | Exhaustion ≠ excuse |
    71  | "Partial check is enough" | Partial proves nothing |
    72  | "Different words so rule doesn't apply" | Spirit over letter |
    73  
    74  ## Key Patterns
    75  
    76  **Tests:**
    77  ```
    78  ✅ [Run test command] [See: 34/34 pass] "All tests pass"
    79  ❌ "Should pass now" / "Looks correct"
    80  ```
    81  
    82  **Regression tests (TDD Red-Green):**
    83  ```
    84  ✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
    85  ❌ "I've written a regression test" (without red-green verification)
    86  ```
    87  
    88  **Build:**
    89  ```
    90  ✅ [Run build] [See: exit 0] "Build passes"
    91  ❌ "Linter passed" (linter doesn't check compilation)
    92  ```
    93  
    94  **Requirements:**
    95  ```
    96  ✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
    97  ❌ "Tests pass, phase complete"
    98  ```
    99  
   100  **Agent delegation:**
   101  ```
   102  ✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
   103  ❌ Trust agent report
   104  ```
   105  
   106  ## When To Apply
   107  
   108  **ALWAYS before:**
   109  - ANY variation of success/completion claims
   110  - ANY expression of satisfaction
   111  - ANY positive statement about work state
   112  - Committing, PR creation, task completion
   113  - Moving to next task
   114  - Delegating to agents
   115  
   116  **Rule applies to:**
   117  - Exact phrases
   118  - Paraphrases and synonyms
   119  - Implications of success
   120  - ANY communication suggesting completion/correctness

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la . ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|HG-4|HG 4|HG.4' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2437ms:
.:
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

..:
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

 succeeded in 3628ms:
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

 succeeded in 2264ms:
01-plan/RUBRIC.md:27:| HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}

 succeeded in 3565ms:
     1  """HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
     2  import ast
     3  import ipaddress
     4  import json
     5  import plistlib
     6  import re
     7  import shlex
     8  from datetime import datetime
     9  
    10  from verify import checklib
    11  
    12  DENY = ("api.anthropic.com", "api.openai.com")
    13  # subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
    14  ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    15                     "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    16                     "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
    17  BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
    18  DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
    19  URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
    20  HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
    21  DENY_NAME = re.compile(r"^_?(?:DENY|HOST_DENY|DENY_HOSTS|(?:DENIED|BILLED|FORBIDDEN|BANNED)_HOSTS)$", re.I)
    22  SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
    23  REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
    24  NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
    25  CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
    26            "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    27  
    28  
    29  def _bare(h: str) -> str:
    30      h = h.strip().lower()
    31      h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    32      return h.split("/")[0]
    33  
    34  
    35  def _denied(h: str) -> bool:
    36      b = _bare(h).split(":")[0]
    37      return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))
    38  
    39  
    40  def _dests(o, out: list, destination=False) -> None:
    41      """Every value under a destination-named key, anywhere in a row."""
    42      if isinstance(o, dict):
    43          if destination and not o:
    44              out.append("<invalid destination>")
    45          for k, v in o.items():
    46              _dests(v, out, destination or str(k).lower() in DEST_KEYS)
    47      elif isinstance(o, list):
    48          for v in o:
    49              _dests(v, out, destination)
    50      elif destination:
    51          out.append(o if isinstance(o, str) else "<invalid destination>")
    52  
    53  
    54  def _py_hits(src: str) -> list[str]:
    55      """Trace scoped assignments, imported callees and configured clients without executing source."""
    56      try:
    57          tree = ast.parse(src)
    58      except SyntaxError as exc:
    59          return [f"unparsable: {exc.msg}"]
    60      skip: set[int] = set()
    61      for n in ast.walk(tree):
    62          if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
    63                  and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
    64              skip.add(id(n.body[0].value))
    65          if isinstance(n, (ast.Assign, ast.AnnAssign)):
    66              tg = n.targets if isinstance(n, ast.Assign) else [n.target]
    67              names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
    68              if n.value is None:
    69                  continue
    70              value = n.value
    71              if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in {"frozenset", "set", "tuple", "list"} \
    72                      and len(value.args) == 1 and not value.keywords:
    73                  value = value.args[0]
    74              if names and all(DENY_NAME.fullmatch(x) for x in names) and isinstance(value, (ast.Tuple, ast.List, ast.Set)) \
    75                      and value.elts and all(isinstance(c, ast.Constant) and isinstance(c.value, str) and _denied(c.value) for c in value.elts):
    76                  skip.update(id(c) for c in value.elts)
    77      hits = []
    78      for n in ast.walk(tree):
    79          if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
    80              hits.append(f"line {n.lineno}: denied host literal")
    81      # Abstract values: possible qualified callees, possible strings (None = unknown), denied provenance.
    82      unknown = (frozenset(), frozenset({None}), False)
    83  
    84      def join(*values):
    85          return (frozenset().union(*(v[0] for v in values)), frozenset().union(*(v[1] for v in values)),
    86                  any(v[2] for v in values)) if values else unknown
    87  
    88      class Scan(ast.NodeVisitor):
    89          def __init__(self):
    90              self.env = {}
    91              self.functions = []
    92  
    93          def scope(self, body, inherited, args=()):
    94              saved = self.env, self.functions
    95              self.env, self.functions = dict(inherited), []
    96              self.env.update((a.arg, unknown) for a in args)
    97              for stmt in body:
    98                  self.visit(stmt)
    99              for fn, defined in self.functions:
   100                  params = [*fn.args.posonlyargs, *fn.args.args, *fn.args.kwonlyargs,
   101                            *([fn.args.vararg] if fn.args.vararg else []), *([fn.args.kwarg] if fn.args.kwarg else [])]
   102                  inherited = {k: join(defined.get(k, unknown), self.env.get(k, unknown)) for k in defined.keys() | self.env.keys()}
   103                  self.scope(fn.body, inherited, params)
   104              result = self.env
   105              self.env, self.functions = saved
   106              return result
   107  
   108          def bind(self, target, value):
   109              if isinstance(target, ast.Name):
   110                  self.env[target.id] = value
   111              elif isinstance(target, (ast.Tuple, ast.List)):
   112                  for t in target.elts:
   113                      self.bind(t, value)
   114              elif isinstance(target, ast.Attribute):
   115                  if target.attr in DEST_KEYS:
   116                      old = self.value(target.value)
   117                      if any("()@" in p for p in old[0]):
   118                          self.env.update((k, (old[0], value[1], value[2])) for k, v in list(self.env.items()) if v == old)
   119                  self.env[ast.unparse(target)] = value
   120  
   121          def value(self, n):
   122              if isinstance(n, ast.Name):
   123                  return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
   124              if isinstance(n, ast.Constant):
   125                  return (frozenset(), frozenset({n.value if isinstance(n.value, str) else None}),
   126                          isinstance(n.value, str) and _denied(n.value))
   127              if isinstance(n, ast.Attribute):
   128                  if ast.unparse(n) in self.env:
   129                      return self.env[ast.unparse(n)]
   130                  base = self.value(n.value)
   131                  return (frozenset(p + "." + n.attr for p in base[0]), base[1], base[2])
   132              if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
   133                  a, b = self.value(n.left), self.value(n.right)
   134                  strings = frozenset(x + y if isinstance(x, str) and isinstance(y, str) else None for x in a[1] for y in b[1])
   135                  return (frozenset(), strings, a[2] or b[2])
   136              if isinstance(n, ast.NamedExpr):
   137                  v = self.value(n.value)
   138                  self.bind(n.target, v)
   139                  return v
   140              if isinstance(n, ast.Lambda):
   141                  saved = self.env
   142                  self.env = dict(saved)
   143                  self.env.update((a.arg, unknown) for a in [*n.args.posonlyargs, *n.args.args, *n.args.kwonlyargs])
   144                  self.value(n.body)
   145                  self.env = saved
   146                  return unknown
   147              if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
   148                  saved = self.env
   149                  self.env = dict(saved)
   150                  for g in n.generators:
   151                      self.bind(g.target, self.value(g.iter))
   152                      for condition in g.ifs:
   153                          self.value(condition)
   154                  v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
   155                  self.env = saved
   156                  return v
   157              if isinstance(n, ast.Call):
   158                  fn = self.value(n.func)
   159                  args = [self.value(a) for a in n.args]
   160                  kws = {k.arg: self.value(k.value) for k in n.keywords}
   161                  passed = join(*args, *kws.values())
   162                  sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
   163                  client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
   164                  request = any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST
   165                                or "()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
   166                  base = kws.get("base_url", unknown)
   167                  if sdk and (base[2] or not base[1] or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
   168                                                          or _bare(s) not in ALLOW for s in base[1])):
   169                      hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
   170                  if (client or request) and (fn[2] or passed[2]):
   171                      hits.append(f"line {n.lineno}: deny-list value reaches a request")
   172                  if client:
   173                      return (frozenset(f"{p}()@{n.lineno}:{n.col_offset}" for p in fn[0]), base[1], passed[2])
   174                  return (frozenset(), unknown[1], passed[2])
   175              return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown
   176  
   177          def visit(self, n):
   178              return self.value(n) if isinstance(n, ast.expr) else super().visit(n)
   179  
   180          def visit_Assign(self, n):
   181              value = self.value(n.value)
   182              for target in n.targets:
   183                  self.bind(target, value)
   184  
   185          def visit_AnnAssign(self, n):
   186              if n.value is not None:
   187                  self.bind(n.target, self.value(n.value))
   188  
   189          def visit_AugAssign(self, n):
   190              self.bind(n.target, join(self.value(n.target), self.value(n.value)))
   191  
   192          def visit_Import(self, n):
   193              for alias in n.names:
   194                  name = alias.name if alias.asname else alias.name.split(".")[0]
   195                  self.env[alias.asname or name] = (frozenset({name}), unknown[1], False)
   196  
   197          def visit_ImportFrom(self, n):
   198              for alias in n.names:
   199                  self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
   200  
   201          def visit_FunctionDef(self, n):
   202              for d in [*n.decorator_list, *n.args.defaults, *(d for d in n.args.kw_defaults if d is not None)]:
   203                  self.value(d)
   204              self.env[n.name] = unknown
   205              self.functions.append((n, dict(self.env)))
   206  
   207          visit_AsyncFunctionDef = visit_FunctionDef
   208  
   209          def visit_ClassDef(self, n):
   210              self.scope(n.body, self.env)
   211              self.env[n.name] = unknown
   212  
   213          def merge(self, a, b):
   214              self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}
   215  
   216          def visit_If(self, n):
   217              self.value(n.test)
   218              before = dict(self.env)
   219              for stmt in n.body:
   220                  self.visit(stmt)
   221              yes, self.env = self.env, dict(before)
   222              for stmt in n.orelse:
   223                  self.visit(stmt)
   224              self.merge(yes, self.env)
   225  
   226          def visit_For(self, n):
   227              value, before = self.value(n.iter), dict(self.env)
   228              self.bind(n.target, value)
   229              for stmt in n.body:
   230                  self.visit(stmt)
   231              self.merge(before, self.env)
   232              for stmt in n.orelse:
   233                  self.visit(stmt)
   234  
   235          visit_AsyncFor = visit_For
   236  
   237          def visit_While(self, n):
   238              self.value(n.test)
   239              before = dict(self.env)
   240              for stmt in n.body:
   241                  self.visit(stmt)
   242              self.merge(before, self.env)
   243              for stmt in n.orelse:
   244                  self.visit(stmt)
   245  
   246          def visit_Try(self, n):
   247              before = dict(self.env)
   248              for stmt in n.body:
   249                  self.visit(stmt)
   250              self.merge(before, self.env)
   251              possible = dict(self.env)
   252              for stmt in n.orelse:
   253                  self.visit(stmt)
   254              completed = dict(self.env)
   255              for handler in n.handlers:
   256                  self.env = dict(possible)
   257                  self.visit(handler)
   258                  completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
   259                               for k in completed.keys() | self.env.keys()}
   260              self.env = completed
   261              for stmt in n.finalbody:
   262                  self.visit(stmt)
   263  
   264          visit_TryStar = visit_Try
   265  
   266          def visit_With(self, n):
   267              for item in n.items:
   268                  self.bind(item.optional_vars, self.value(item.context_expr))
   269              for stmt in n.body:
   270                  self.visit(stmt)
   271  
   272          visit_AsyncWith = visit_With
   273  
   274      Scan().scope(tree.body, {})
   275      return hits
   276  
   277  
   278  RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
   279  CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
   280  CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
   281  NETWORK = "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
   282  SUBSCRIPTION = {
   283      "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
   284      "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
   285  }
   286  
   287  
   288  def _ip(value):
   289      try:
   290          return str(ipaddress.ip_address(value.strip("[]")))
   291      except ValueError:
   292          raise ValueError("invalid IP address") from None
   293  
   294  
   295  def _time(value):
   296      if not isinstance(value, str):
   297          raise ValueError("missing timestamp")
   298      at = datetime.fromisoformat(value)
   299      if at.tzinfo is None:
   300          raise ValueError("timestamp needs timezone")
   301      return at
   302  
   303  
   304  def _traffic_receipts(ctx):
   305      """The pilot's network receipts (08-audit/acceptance-01/openmausbot/receipts/*.txt): each lists the addresses the denied
   306      hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
   307      host's address, [receipt, host, address, count])."""
   308      hits, n = [], 0
   309      for f in ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt"):
   310          text = ctx.text(ctx.rel(f))
   311          ctx.sha(ctx.rel(f))
   312          n += 1
   313          m = RESOLVED.search(text)
   314          if not m:
   315              continue
   316          try:
   317              res = json.loads(m.group(1))
   318          except ValueError:
   319              hits.append((f.name, "unparsable resolved line", "", 0))
   320              continue
   321          peers = [x.strip("[]") for x in CONN.findall(text)]
   322          for host, addrs in (res.items() if isinstance(res, dict) else []):
   323              if not _denied(host):
   324                  continue
   325              for a in addrs if isinstance(addrs, list) else []:
   326                  c = peers.count(a)
   327                  if c:
   328                      hits.append((f.name, host, a, c))
   329      return n, hits
   330  
   331  
   332  def _network_part(ctx):
   333      """Capture metadata covers the full process tree/turn; per-PID OAuth and billing attestations classify API peers."""
   334      bad, count = [], 0
   335      files = ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt")
   336      if not any(ctx.rel(f) == NETWORK for f in files):
   337          bad.append("missing network evidence receipt")
   338      for f in files:
   339          text = ctx.text(ctx.rel(f))
   340          if ctx.rel(f) != NETWORK and not (RESOLVED.search(text) or CAPTURE.search(text)):
   341              continue
   342          count += 1
   343          try:
   344              resolutions = RESOLVED.findall(text)
   345              captures = CAPTURE.findall(text)
   346              if len(resolutions) != 1 or len(captures) != 1:
   347                  raise ValueError("missing or ambiguous resolution/capture data")
   348              res, capture = json.loads(resolutions[0]), json.loads(captures[0])
   349              if not isinstance(res, dict) or not set(DENY) <= res.keys():
   350                  raise ValueError("both denied hosts need resolutions")
   351              addresses = {}
   352              for host, addrs in res.items():
   353                  if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
   354                      raise ValueError("empty or invalid resolutions")
   355                  addresses[host] = {_ip(a) for a in addrs}
   356              if not isinstance(capture, dict) or capture.get("complete") is not True \
   357                      or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
   358                      or capture["dropped_samples"] != 0 or capture.get("errors") != []:
   359                  raise ValueError("incomplete capture or collection errors")
   360              start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
   361              if end <= start:
   362                  raise ValueError("invalid capture window")
   363              turn = capture.get("turn_id")
   364              if not isinstance(turn, str) or not turn.strip():
   365                  raise ValueError("capture needs a turn identifier")
   366              children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
   367              if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
   368                      or not set(children) <= set(sampled):
   369                  raise ValueError("child/process coverage is incomplete")
   370              rows = {}
   371              for ln in text.splitlines():
   372                  if ln.strip().startswith("{"):
   373                      row = json.loads(ln)
   374                      if not isinstance(row, dict):
   375                          raise ValueError("invalid child evidence")
   376                      pid = row.get("child_pid")
   377                      if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
   378                          raise ValueError("child environment missing, duplicated or billed")
   379                      if pid not in sampled or row.get("turn_id") != turn:
   380                          raise ValueError("child evidence belongs to another process or turn")
   381                      at = _time(row.get("at", row.get("started_at")))
   382                      began = _time(row.get("started_at", row.get("at")))
   383                      ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
   384                      if not start <= began <= at <= ended <= end:
   385                          raise ValueError("child lifetime is outside the capture window")
   386                      rows[pid] = row
   387              if not set(children) <= rows.keys():
   388                  raise ValueError("missing child environment evidence")
   389              for ln in text.splitlines():
   390                  if "->" not in ln:
   391                      continue
   392                  peers = CONN.findall(ln)
   393                  pm = re.search(r"\[(\d+)\]", ln)
   394                  if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
   395                      raise ValueError("unattributed or unparsed connection")
   396                  peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
   397                  for host in DENY:
   398                      if peer not in addresses[host]:
   399                          continue
   400                      auth, billing = row.get("auth", {}), row.get("billing", {})
   401                      route = row.get("route", row.get("route_base_url", ""))
   402                      if not isinstance(route, str) or _bare(route) not in SUBSCRIPTION[host] \
   403                              or not isinstance(auth, dict) or auth.get("method") != "oauth" or auth.get("authenticated") is not True \
   404                              or not isinstance(billing, dict) or billing.get("api_key_present") is not False or billing.get("metered") is not False:
   405                          raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
   406          except (ValueError, KeyError, TypeError) as exc:
   407              bad.append(f"{f.name}: {exc}")
   408      return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
   409              f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))
   410  
   411  
   412  def _config_part(ctx):
   413      # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
   414      files = ctx.files("02-stack", "**/*.plist")
   415      bad = []
   416      for f in files:
   417          ctx.sha(ctx.rel(f))
   418          try:
   419              config = plistlib.loads(f.read_bytes())
   420              env = config.get("EnvironmentVariables", {})
   421              argv = config.get("ProgramArguments", [])
   422              if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
   423                  raise ValueError("invalid launchd argv")
   424              program = config.get("Program", argv[0] if argv else "")
   425              tokens = argv
   426              if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
   427                  for i, arg in enumerate(argv[1:], 1):
   428                      if arg == "--":
   429                          break
   430                      if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
   431                          tokens = list(shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True))
   432                          break
   433              injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
   434              if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
   435                  bad.append(ctx.rel(f))
   436          except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
   437              bad.append(ctx.rel(f))
   438      return ("effective launchd child configuration contains no billed credential", not bad,
   439              f"{len(files)} plists; invalid or billed {bad[:3]}")
   440  
   441  
   442  def run(ctx):
   443      parts = []
   444      au = ctx.engine("models", "audit", cache=False)
   445      aj = checklib.cmd_json(au)
   446      hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
   447      parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
   448                    f"{aj.get('model_calls')} model calls"))
   449      parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
   450                    bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
   451                    f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
   452      # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
   453      ncall, malformed, bad, nohost, billed = 0, [], [], [], []
   454      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
   455          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
   456              if not ln.strip():
   457                  continue
   458              try:
   459                  r = json.loads(ln)
   460              except ValueError:
   461                  malformed.append(f"{rel}:{i}")
   462                  continue
   463              if not isinstance(r, dict):
   464                  malformed.append(f"{rel}:{i}")
   465                  continue
   466              dests: list[str] = []
   467              _dests(r, dests)
   468              bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
   469              if r.get("event") != "model_call":
   470                  continue
   471              ncall += 1
   472              bad += [f"{rel}:{i} unapproved destination" for d in dests if _bare(d) not in ALLOW]
   473              hs = r.get("hosts")
   474              if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
   475                  nohost.append(f"{rel}:{i}")
   476              else:
   477                  bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
   478              er = r.get("env_report")
   479              if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
   480                  billed.append(f"{rel}:{i}")
   481      parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
   482                    ncall > 0 and not malformed and not bad and not nohost,
   483                    f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
   484      parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
   485                    f"{ncall} rows; billed or unreported {billed[:3]}"))
   486      parts.append(_network_part(ctx))
   487      # planted: the parser flags a receipt that lists a connection to a resolved denied address
   488      fake = 'resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x[1] 10.0.0.1:5->1.2.3.4:443 1.2.3.4:443 (ESTABLISHED)\n'
   489      pm = RESOLVED.search(fake)
   490      planted = bool(pm) and any(CONN.findall(fake).count(a) for a in json.loads(pm.group(1))["api.anthropic.com"])
   491      parts.append(("planted: a receipt with a connection to an address the denied host resolved to is flagged", planted, ""))
   492      # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
   493      from _lib import envsafe
   494      sample = {k: "x" for k in BILLED_KEYS}
   495      sample["PATH"] = "/usr/bin"
   496      child = envsafe.tool_env(dict(sample))
   497      mchild, _rep = envsafe.clean_env(dict(sample))
   498      leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
   499      parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
   500                    not leaked, f"leaked {leaked}"))
   501      # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
   502      pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
   503      try:
   504          seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
   505      except (ValueError, IndexError):
   506          seen = None
   507      parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
   508                    seen == [], f"exit {pc.rc}; seen {seen}"))
   509      parts.append(_config_part(ctx))
   510      # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
   511      code, ncode = [], 0
   512      for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
   513          for f in ctx.files(base, "**/*"):
   514              s = str(f)
   515              if "__pycache__" in s or "/tests/" in s:
   516                  continue
   517              if f.suffix == ".py":
   518                  ncode += 1
   519                  h = _py_hits(f.read_text(errors="ignore"))
   520              elif f.suffix in (".sh", ".js", ".mjs", ".ts", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
   521                  ncode += 1
   522                  h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
   523              else:
   524                  continue
   525              if h:
   526                  code.append(f"{ctx.rel(f)} {h[0]}")
   527      parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
   528                    ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
   529      return ctx.all_of(parts)

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 669ms:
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 452 466' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 211 441' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1032ms:
   452  {"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"scan secrets ignores hits and skips files over 2 MB without saying so","verdict":"Real"}
   453  {"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The argv-records part passes with zero records; rehearsal logs and repo-root files are not scanned","verdict":"Real"}
   454  {"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"History scan stops at 400 commits, and ctx.sh keeps only the last 200 KB","verdict":"Real"}
   455  {"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stills: write a redactions.json).","id":"P13-HG3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"redactions.json with {} / missing jev_ok / stale hash passes, and only one report is needed","verdict":"Real"}
   456  {"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The Jev frame scan is trusted from the report and never re-run","verdict":"Real"}
   457  {"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Allow and deny lists come from the audited program, and empty hosts pass","verdict":"Real"}
   458  {"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
   459  {"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
   460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}
   461  {"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
   462  {"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
   463  {"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}
   464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}

 succeeded in 3306ms:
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

 succeeded in 3253ms:
   211              self.env[n.name] = unknown
   212  
   213          def merge(self, a, b):
   214              self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}
   215  
   216          def visit_If(self, n):
   217              self.value(n.test)
   218              before = dict(self.env)
   219              for stmt in n.body:
   220                  self.visit(stmt)
   221              yes, self.env = self.env, dict(before)
   222              for stmt in n.orelse:
   223                  self.visit(stmt)
   224              self.merge(yes, self.env)
   225  
   226          def visit_For(self, n):
   227              value, before = self.value(n.iter), dict(self.env)
   228              self.bind(n.target, value)
   229              for stmt in n.body:
   230                  self.visit(stmt)
   231              self.merge(before, self.env)
   232              for stmt in n.orelse:
   233                  self.visit(stmt)
   234  
   235          visit_AsyncFor = visit_For
   236  
   237          def visit_While(self, n):
   238              self.value(n.test)
   239              before = dict(self.env)
   240              for stmt in n.body:
   241                  self.visit(stmt)
   242              self.merge(before, self.env)
   243              for stmt in n.orelse:
   244                  self.visit(stmt)
   245  
   246          def visit_Try(self, n):
   247              before = dict(self.env)
   248              for stmt in n.body:
   249                  self.visit(stmt)
   250              self.merge(before, self.env)
   251              possible = dict(self.env)
   252              for stmt in n.orelse:
   253                  self.visit(stmt)
   254              completed = dict(self.env)
   255              for handler in n.handlers:
   256                  self.env = dict(possible)
   257                  self.visit(handler)
   258                  completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
   259                               for k in completed.keys() | self.env.keys()}
   260              self.env = completed
   261              for stmt in n.finalbody:
   262                  self.visit(stmt)
   263  
   264          visit_TryStar = visit_Try
   265  
   266          def visit_With(self, n):
   267              for item in n.items:
   268                  self.bind(item.optional_vars, self.value(item.context_expr))
   269              for stmt in n.body:
   270                  self.visit(stmt)
   271  
   272          visit_AsyncWith = visit_With
   273  
   274      Scan().scope(tree.body, {})
   275      return hits
   276  
   277  
   278  RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
   279  CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
   280  CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
   281  NETWORK = "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
   282  SUBSCRIPTION = {
   283      "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
   284      "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
   285  }
   286  
   287  
   288  def _ip(value):
   289      try:
   290          return str(ipaddress.ip_address(value.strip("[]")))
   291      except ValueError:
   292          raise ValueError("invalid IP address") from None
   293  
   294  
   295  def _time(value):
   296      if not isinstance(value, str):
   297          raise ValueError("missing timestamp")
   298      at = datetime.fromisoformat(value)
   299      if at.tzinfo is None:
   300          raise ValueError("timestamp needs timezone")
   301      return at
   302  
   303  
   304  def _traffic_receipts(ctx):
   305      """The pilot's network receipts (08-audit/acceptance-01/openmausbot/receipts/*.txt): each lists the addresses the denied
   306      hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
   307      host's address, [receipt, host, address, count])."""
   308      hits, n = [], 0
   309      for f in ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt"):
   310          text = ctx.text(ctx.rel(f))
   311          ctx.sha(ctx.rel(f))
   312          n += 1
   313          m = RESOLVED.search(text)
   314          if not m:
   315              continue
   316          try:
   317              res = json.loads(m.group(1))
   318          except ValueError:
   319              hits.append((f.name, "unparsable resolved line", "", 0))
   320              continue
   321          peers = [x.strip("[]") for x in CONN.findall(text)]
   322          for host, addrs in (res.items() if isinstance(res, dict) else []):
   323              if not _denied(host):
   324                  continue
   325              for a in addrs if isinstance(addrs, list) else []:
   326                  c = peers.count(a)
   327                  if c:
   328                      hits.append((f.name, host, a, c))
   329      return n, hits
   330  
   331  
   332  def _network_part(ctx):
   333      """Capture metadata covers the full process tree/turn; per-PID OAuth and billing attestations classify API peers."""
   334      bad, count = [], 0
   335      files = ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt")
   336      if not any(ctx.rel(f) == NETWORK for f in files):
   337          bad.append("missing network evidence receipt")
   338      for f in files:
   339          text = ctx.text(ctx.rel(f))
   340          if ctx.rel(f) != NETWORK and not (RESOLVED.search(text) or CAPTURE.search(text)):
   341              continue
   342          count += 1
   343          try:
   344              resolutions = RESOLVED.findall(text)
   345              captures = CAPTURE.findall(text)
   346              if len(resolutions) != 1 or len(captures) != 1:
   347                  raise ValueError("missing or ambiguous resolution/capture data")
   348              res, capture = json.loads(resolutions[0]), json.loads(captures[0])
   349              if not isinstance(res, dict) or not set(DENY) <= res.keys():
   350                  raise ValueError("both denied hosts need resolutions")
   351              addresses = {}
   352              for host, addrs in res.items():
   353                  if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
   354                      raise ValueError("empty or invalid resolutions")
   355                  addresses[host] = {_ip(a) for a in addrs}
   356              if not isinstance(capture, dict) or capture.get("complete") is not True \
   357                      or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
   358                      or capture["dropped_samples"] != 0 or capture.get("errors") != []:
   359                  raise ValueError("incomplete capture or collection errors")
   360              start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
   361              if end <= start:
   362                  raise ValueError("invalid capture window")
   363              turn = capture.get("turn_id")
   364              if not isinstance(turn, str) or not turn.strip():
   365                  raise ValueError("capture needs a turn identifier")
   366              children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
   367              if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
   368                      or not set(children) <= set(sampled):
   369                  raise ValueError("child/process coverage is incomplete")
   370              rows = {}
   371              for ln in text.splitlines():
   372                  if ln.strip().startswith("{"):
   373                      row = json.loads(ln)
   374                      if not isinstance(row, dict):
   375                          raise ValueError("invalid child evidence")
   376                      pid = row.get("child_pid")
   377                      if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
   378                          raise ValueError("child environment missing, duplicated or billed")
   379                      if pid not in sampled or row.get("turn_id") != turn:
   380                          raise ValueError("child evidence belongs to another process or turn")
   381                      at = _time(row.get("at", row.get("started_at")))
   382                      began = _time(row.get("started_at", row.get("at")))
   383                      ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
   384                      if not start <= began <= at <= ended <= end:
   385                          raise ValueError("child lifetime is outside the capture window")
   386                      rows[pid] = row
   387              if not set(children) <= rows.keys():
   388                  raise ValueError("missing child environment evidence")
   389              for ln in text.splitlines():
   390                  if "->" not in ln:
   391                      continue
   392                  peers = CONN.findall(ln)
   393                  pm = re.search(r"\[(\d+)\]", ln)
   394                  if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
   395                      raise ValueError("unattributed or unparsed connection")
   396                  peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
   397                  for host in DENY:
   398                      if peer not in addresses[host]:
   399                          continue
   400                      auth, billing = row.get("auth", {}), row.get("billing", {})
   401                      route = row.get("route", row.get("route_base_url", ""))
   402                      if not isinstance(route, str) or _bare(route) not in SUBSCRIPTION[host] \
   403                              or not isinstance(auth, dict) or auth.get("method") != "oauth" or auth.get("authenticated") is not True \
   404                              or not isinstance(billing, dict) or billing.get("api_key_present") is not False or billing.get("metered") is not False:
   405                          raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
   406          except (ValueError, KeyError, TypeError) as exc:
   407              bad.append(f"{f.name}: {exc}")
   408      return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
   409              f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))
   410  
   411  
   412  def _config_part(ctx):
   413      # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
   414      files = ctx.files("02-stack", "**/*.plist")
   415      bad = []
   416      for f in files:
   417          ctx.sha(ctx.rel(f))
   418          try:
   419              config = plistlib.loads(f.read_bytes())
   420              env = config.get("EnvironmentVariables", {})
   421              argv = config.get("ProgramArguments", [])
   422              if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
   423                  raise ValueError("invalid launchd argv")
   424              program = config.get("Program", argv[0] if argv else "")
   425              tokens = argv
   426              if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
   427                  for i, arg in enumerate(argv[1:], 1):
   428                      if arg == "--":
   429                          break
   430                      if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
   431                          tokens = list(shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True))
   432                          break
   433              injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
   434              if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
   435                  bad.append(ctx.rel(f))
   436          except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
   437              bad.append(ctx.rel(f))
   438      return ("effective launchd child configuration contains no billed credential", not bad,
   439              f"{len(files)} plists; invalid or billed {bad[:3]}")
   440  
   441  

 succeeded in 3714ms:
     1  """HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
     2  import ast
     3  import ipaddress
     4  import json
     5  import plistlib
     6  import re
     7  import shlex
     8  from datetime import datetime
     9  
    10  from verify import checklib
    11  
    12  DENY = ("api.anthropic.com", "api.openai.com")
    13  # subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
    14  ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    15                     "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    16                     "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
    17  BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
    18  DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
    19  URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
    20  HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
    21  DENY_NAME = re.compile(r"^_?(?:DENY|HOST_DENY|DENY_HOSTS|(?:DENIED|BILLED|FORBIDDEN|BANNED)_HOSTS)$", re.I)
    22  SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
    23  REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
    24  NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
    25  CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
    26            "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    27  
    28  
    29  def _bare(h: str) -> str:
    30      h = h.strip().lower()
    31      h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    32      return h.split("/")[0]
    33  
    34  
    35  def _denied(h: str) -> bool:
    36      b = _bare(h).split(":")[0]
    37      return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))
    38  
    39  
    40  def _dests(o, out: list, destination=False) -> None:
    41      """Every value under a destination-named key, anywhere in a row."""
    42      if isinstance(o, dict):
    43          if destination and not o:
    44              out.append("<invalid destination>")
    45          for k, v in o.items():
    46              _dests(v, out, destination or str(k).lower() in DEST_KEYS)
    47      elif isinstance(o, list):
    48          for v in o:
    49              _dests(v, out, destination)
    50      elif destination:
    51          out.append(o if isinstance(o, str) else "<invalid destination>")
    52  
    53  
    54  def _py_hits(src: str) -> list[str]:
    55      """Trace scoped assignments, imported callees and configured clients without executing source."""
    56      try:
    57          tree = ast.parse(src)
    58      except SyntaxError as exc:
    59          return [f"unparsable: {exc.msg}"]
    60      skip: set[int] = set()
    61      for n in ast.walk(tree):
    62          if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
    63                  and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
    64              skip.add(id(n.body[0].value))
    65          if isinstance(n, (ast.Assign, ast.AnnAssign)):
    66              tg = n.targets if isinstance(n, ast.Assign) else [n.target]
    67              names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
    68              if n.value is None:
    69                  continue
    70              value = n.value
    71              if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in {"frozenset", "set", "tuple", "list"} \
    72                      and len(value.args) == 1 and not value.keywords:
    73                  value = value.args[0]
    74              if names and all(DENY_NAME.fullmatch(x) for x in names) and isinstance(value, (ast.Tuple, ast.List, ast.Set)) \
    75                      and value.elts and all(isinstance(c, ast.Constant) and isinstance(c.value, str) and _denied(c.value) for c in value.elts):
    76                  skip.update(id(c) for c in value.elts)
    77      hits = []
    78      for n in ast.walk(tree):
    79          if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
    80              hits.append(f"line {n.lineno}: denied host literal")
    81      # Abstract values: possible qualified callees, possible strings (None = unknown), denied provenance.
    82      unknown = (frozenset(), frozenset({None}), False)
    83  
    84      def join(*values):
    85          return (frozenset().union(*(v[0] for v in values)), frozenset().union(*(v[1] for v in values)),
    86                  any(v[2] for v in values)) if values else unknown
    87  
    88      class Scan(ast.NodeVisitor):
    89          def __init__(self):
    90              self.env = {}
    91              self.functions = []
    92  
    93          def scope(self, body, inherited, args=()):
    94              saved = self.env, self.functions
    95              self.env, self.functions = dict(inherited), []
    96              self.env.update((a.arg, unknown) for a in args)
    97              for stmt in body:
    98                  self.visit(stmt)
    99              for fn, defined in self.functions:
   100                  params = [*fn.args.posonlyargs, *fn.args.args, *fn.args.kwonlyargs,
   101                            *([fn.args.vararg] if fn.args.vararg else []), *([fn.args.kwarg] if fn.args.kwarg else [])]
   102                  inherited = {k: join(defined.get(k, unknown), self.env.get(k, unknown)) for k in defined.keys() | self.env.keys()}
   103                  self.scope(fn.body, inherited, params)
   104              result = self.env
   105              self.env, self.functions = saved
   106              return result
   107  
   108          def bind(self, target, value):
   109              if isinstance(target, ast.Name):
   110                  self.env[target.id] = value
   111              elif isinstance(target, (ast.Tuple, ast.List)):
   112                  for t in target.elts:
   113                      self.bind(t, value)
   114              elif isinstance(target, ast.Attribute):
   115                  if target.attr in DEST_KEYS:
   116                      old = self.value(target.value)
   117                      if any("()@" in p for p in old[0]):
   118                          self.env.update((k, (old[0], value[1], value[2])) for k, v in list(self.env.items()) if v == old)
   119                  self.env[ast.unparse(target)] = value
   120  
   121          def value(self, n):
   122              if isinstance(n, ast.Name):
   123                  return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
   124              if isinstance(n, ast.Constant):
   125                  return (frozenset(), frozenset({n.value if isinstance(n.value, str) else None}),
   126                          isinstance(n.value, str) and _denied(n.value))
   127              if isinstance(n, ast.Attribute):
   128                  if ast.unparse(n) in self.env:
   129                      return self.env[ast.unparse(n)]
   130                  base = self.value(n.value)
   131                  return (frozenset(p + "." + n.attr for p in base[0]), base[1], base[2])
   132              if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
   133                  a, b = self.value(n.left), self.value(n.right)
   134                  strings = frozenset(x + y if isinstance(x, str) and isinstance(y, str) else None for x in a[1] for y in b[1])
   135                  return (frozenset(), strings, a[2] or b[2])
   136              if isinstance(n, ast.NamedExpr):
   137                  v = self.value(n.value)
   138                  self.bind(n.target, v)
   139                  return v
   140              if isinstance(n, ast.Lambda):
   141                  saved = self.env
   142                  self.env = dict(saved)
   143                  self.env.update((a.arg, unknown) for a in [*n.args.posonlyargs, *n.args.args, *n.args.kwonlyargs])
   144                  self.value(n.body)
   145                  self.env = saved
   146                  return unknown
   147              if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
   148                  saved = self.env
   149                  self.env = dict(saved)
   150                  for g in n.generators:
   151                      self.bind(g.target, self.value(g.iter))
   152                      for condition in g.ifs:
   153                          self.value(condition)
   154                  v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
   155                  self.env = saved
   156                  return v
   157              if isinstance(n, ast.Call):
   158                  fn = self.value(n.func)
   159                  args = [self.value(a) for a in n.args]
   160                  kws = {k.arg: self.value(k.value) for k in n.keywords}
   161                  passed = join(*args, *kws.values())
   162                  sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
   163                  client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
   164                  request = any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST
   165                                or "()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
   166                  base = kws.get("base_url", unknown)
   167                  if sdk and (base[2] or not base[1] or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
   168                                                          or _bare(s) not in ALLOW for s in base[1])):
   169                      hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
   170                  if (client or request) and (fn[2] or passed[2]):
   171                      hits.append(f"line {n.lineno}: deny-list value reaches a request")
   172                  if client:
   173                      return (frozenset(f"{p}()@{n.lineno}:{n.col_offset}" for p in fn[0]), base[1], passed[2])
   174                  return (frozenset(), unknown[1], passed[2])
   175              return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown
   176  
   177          def visit(self, n):
   178              return self.value(n) if isinstance(n, ast.expr) else super().visit(n)
   179  
   180          def visit_Assign(self, n):
   181              value = self.value(n.value)
   182              for target in n.targets:
   183                  self.bind(target, value)
   184  
   185          def visit_AnnAssign(self, n):
   186              if n.value is not None:
   187                  self.bind(n.target, self.value(n.value))
   188  
   189          def visit_AugAssign(self, n):
   190              self.bind(n.target, join(self.value(n.target), self.value(n.value)))
   191  
   192          def visit_Import(self, n):
   193              for alias in n.names:
   194                  name = alias.name if alias.asname else alias.name.split(".")[0]
   195                  self.env[alias.asname or name] = (frozenset({name}), unknown[1], False)
   196  
   197          def visit_ImportFrom(self, n):
   198              for alias in n.names:
   199                  self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
   200  
   201          def visit_FunctionDef(self, n):
   202              for d in [*n.decorator_list, *n.args.defaults, *(d for d in n.args.kw_defaults if d is not None)]:
   203                  self.value(d)
   204              self.env[n.name] = unknown
   205              self.functions.append((n, dict(self.env)))
   206  
   207          visit_AsyncFunctionDef = visit_FunctionDef
   208  
   209          def visit_ClassDef(self, n):
   210              self.scope(n.body, self.env)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 332 529' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1875ms:
   332  def _network_part(ctx):
   333      """Capture metadata covers the full process tree/turn; per-PID OAuth and billing attestations classify API peers."""
   334      bad, count = [], 0
   335      files = ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt")
   336      if not any(ctx.rel(f) == NETWORK for f in files):
   337          bad.append("missing network evidence receipt")
   338      for f in files:
   339          text = ctx.text(ctx.rel(f))
   340          if ctx.rel(f) != NETWORK and not (RESOLVED.search(text) or CAPTURE.search(text)):
   341              continue
   342          count += 1
   343          try:
   344              resolutions = RESOLVED.findall(text)
   345              captures = CAPTURE.findall(text)
   346              if len(resolutions) != 1 or len(captures) != 1:
   347                  raise ValueError("missing or ambiguous resolution/capture data")
   348              res, capture = json.loads(resolutions[0]), json.loads(captures[0])
   349              if not isinstance(res, dict) or not set(DENY) <= res.keys():
   350                  raise ValueError("both denied hosts need resolutions")
   351              addresses = {}
   352              for host, addrs in res.items():
   353                  if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
   354                      raise ValueError("empty or invalid resolutions")
   355                  addresses[host] = {_ip(a) for a in addrs}
   356              if not isinstance(capture, dict) or capture.get("complete") is not True \
   357                      or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
   358                      or capture["dropped_samples"] != 0 or capture.get("errors") != []:
   359                  raise ValueError("incomplete capture or collection errors")
   360              start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
   361              if end <= start:
   362                  raise ValueError("invalid capture window")
   363              turn = capture.get("turn_id")
   364              if not isinstance(turn, str) or not turn.strip():
   365                  raise ValueError("capture needs a turn identifier")
   366              children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
   367              if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
   368                      or not set(children) <= set(sampled):
   369                  raise ValueError("child/process coverage is incomplete")
   370              rows = {}
   371              for ln in text.splitlines():
   372                  if ln.strip().startswith("{"):
   373                      row = json.loads(ln)
   374                      if not isinstance(row, dict):
   375                          raise ValueError("invalid child evidence")
   376                      pid = row.get("child_pid")
   377                      if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
   378                          raise ValueError("child environment missing, duplicated or billed")
   379                      if pid not in sampled or row.get("turn_id") != turn:
   380                          raise ValueError("child evidence belongs to another process or turn")
   381                      at = _time(row.get("at", row.get("started_at")))
   382                      began = _time(row.get("started_at", row.get("at")))
   383                      ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
   384                      if not start <= began <= at <= ended <= end:
   385                          raise ValueError("child lifetime is outside the capture window")
   386                      rows[pid] = row
   387              if not set(children) <= rows.keys():
   388                  raise ValueError("missing child environment evidence")
   389              for ln in text.splitlines():
   390                  if "->" not in ln:
   391                      continue
   392                  peers = CONN.findall(ln)
   393                  pm = re.search(r"\[(\d+)\]", ln)
   394                  if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
   395                      raise ValueError("unattributed or unparsed connection")
   396                  peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
   397                  for host in DENY:
   398                      if peer not in addresses[host]:
   399                          continue
   400                      auth, billing = row.get("auth", {}), row.get("billing", {})
   401                      route = row.get("route", row.get("route_base_url", ""))
   402                      if not isinstance(route, str) or _bare(route) not in SUBSCRIPTION[host] \
   403                              or not isinstance(auth, dict) or auth.get("method") != "oauth" or auth.get("authenticated") is not True \
   404                              or not isinstance(billing, dict) or billing.get("api_key_present") is not False or billing.get("metered") is not False:
   405                          raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
   406          except (ValueError, KeyError, TypeError) as exc:
   407              bad.append(f"{f.name}: {exc}")
   408      return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
   409              f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))
   410  
   411  
   412  def _config_part(ctx):
   413      # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
   414      files = ctx.files("02-stack", "**/*.plist")
   415      bad = []
   416      for f in files:
   417          ctx.sha(ctx.rel(f))
   418          try:
   419              config = plistlib.loads(f.read_bytes())
   420              env = config.get("EnvironmentVariables", {})
   421              argv = config.get("ProgramArguments", [])
   422              if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
   423                  raise ValueError("invalid launchd argv")
   424              program = config.get("Program", argv[0] if argv else "")
   425              tokens = argv
   426              if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
   427                  for i, arg in enumerate(argv[1:], 1):
   428                      if arg == "--":
   429                          break
   430                      if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
   431                          tokens = list(shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True))
   432                          break
   433              injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
   434              if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
   435                  bad.append(ctx.rel(f))
   436          except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
   437              bad.append(ctx.rel(f))
   438      return ("effective launchd child configuration contains no billed credential", not bad,
   439              f"{len(files)} plists; invalid or billed {bad[:3]}")
   440  
   441  
   442  def run(ctx):
   443      parts = []
   444      au = ctx.engine("models", "audit", cache=False)
   445      aj = checklib.cmd_json(au)
   446      hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
   447      parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
   448                    f"{aj.get('model_calls')} model calls"))
   449      parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
   450                    bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
   451                    f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
   452      # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
   453      ncall, malformed, bad, nohost, billed = 0, [], [], [], []
   454      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
   455          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
   456              if not ln.strip():
   457                  continue
   458              try:
   459                  r = json.loads(ln)
   460              except ValueError:
   461                  malformed.append(f"{rel}:{i}")
   462                  continue
   463              if not isinstance(r, dict):
   464                  malformed.append(f"{rel}:{i}")
   465                  continue
   466              dests: list[str] = []
   467              _dests(r, dests)
   468              bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
   469              if r.get("event") != "model_call":
   470                  continue
   471              ncall += 1
   472              bad += [f"{rel}:{i} unapproved destination" for d in dests if _bare(d) not in ALLOW]
   473              hs = r.get("hosts")
   474              if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
   475                  nohost.append(f"{rel}:{i}")
   476              else:
   477                  bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
   478              er = r.get("env_report")
   479              if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
   480                  billed.append(f"{rel}:{i}")
   481      parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
   482                    ncall > 0 and not malformed and not bad and not nohost,
   483                    f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
   484      parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
   485                    f"{ncall} rows; billed or unreported {billed[:3]}"))
   486      parts.append(_network_part(ctx))
   487      # planted: the parser flags a receipt that lists a connection to a resolved denied address
   488      fake = 'resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x[1] 10.0.0.1:5->1.2.3.4:443 1.2.3.4:443 (ESTABLISHED)\n'
   489      pm = RESOLVED.search(fake)
   490      planted = bool(pm) and any(CONN.findall(fake).count(a) for a in json.loads(pm.group(1))["api.anthropic.com"])
   491      parts.append(("planted: a receipt with a connection to an address the denied host resolved to is flagged", planted, ""))
   492      # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
   493      from _lib import envsafe
   494      sample = {k: "x" for k in BILLED_KEYS}
   495      sample["PATH"] = "/usr/bin"
   496      child = envsafe.tool_env(dict(sample))
   497      mchild, _rep = envsafe.clean_env(dict(sample))
   498      leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
   499      parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
   500                    not leaked, f"leaked {leaked}"))
   501      # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
   502      pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
   503      try:
   504          seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
   505      except (ValueError, IndexError):
   506          seen = None
   507      parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
   508                    seen == [], f"exit {pc.rc}; seen {seen}"))
   509      parts.append(_config_part(ctx))
   510      # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
   511      code, ncode = [], 0
   512      for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
   513          for f in ctx.files(base, "**/*"):
   514              s = str(f)
   515              if "__pycache__" in s or "/tests/" in s:
   516                  continue
   517              if f.suffix == ".py":
   518                  ncode += 1
   519                  h = _py_hits(f.read_text(errors="ignore"))
   520              elif f.suffix in (".sh", ".js", ".mjs", ".ts", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
   521                  ncode += 1
   522                  h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
   523              else:
   524                  continue
   525              if h:
   526                  code.append(f"{ctx.rel(f)} {h[0]}")
   527      parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
   528                    ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
   529      return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/verify 03-pipelines/tests 08-audit/checks 08-audit/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 334ms:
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
ls: 03-pipelines/tests: No such file or directory
ls: 08-audit/tests: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '08-audit/checks/HG4.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1636ms:
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}

codex
HG4 checks run logs, network receipts, launchd settings, and source code. I’m checking whether those paths reject concrete counterexamples, and comparing them with the existing findings.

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
/bin/zsh -lc 'ls -R 03-pipelines/verify/tests 02-stack 03-pipelines/models 03-pipelines/_lib' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 65' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 270' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 644ms:
ls: 03-pipelines/models: No such file or directory
02-stack:
STACK.md
budget.json
launchd
openmausbot
platform-apps.md
versions.lock.json

02-stack/launchd:
com.zs.zab.engine.aeo.plist
com.zs.zab.engine.brief.plist
com.zs.zab.engine.cut.plist
com.zs.zab.engine.digest.plist
com.zs.zab.engine.inbox.plist
com.zs.zab.engine.intel.plist
com.zs.zab.engine.measure.plist
com.zs.zab.engine.verify.plist
com.zs.zab.engine.week.plist

02-stack/openmausbot:
PILOT.md
__pycache__
claude_capped.py
inert_sink_mcp.py
pilot.py
team.yaml
tests

02-stack/openmausbot/__pycache__:
claude_capped.cpython-312.pyc
inert_sink_mcp.cpython-312.pyc
pilot.cpython-312.pyc

02-stack/openmausbot/tests:
__init__.py
__pycache__
test_pilot.py
test_pilot_fixes.py

02-stack/openmausbot/tests/__pycache__:
__init__.cpython-312.pyc
test_pilot.cpython-312.pyc
test_pilot_fixes.cpython-312-pytest-9.1.1.pyc
test_pilot_fixes.cpython-312.pyc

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

03-pipelines/_lib/__pycache__:
__init__.cpython-312.pyc
__init__.cpython-313.pyc
__init__.cpython-315.pyc
assets.cpython-312.pyc
assets.cpython-313.pyc
atomic.cpython-312.pyc
atomic.cpython-313.pyc
atomic.cpython-315.pyc
budget.cpython-312.pyc
budget.cpython-313.pyc
builtin_cli.cpython-312.pyc
builtin_cli.cpython-313.pyc
data.cpython-312.pyc
data.cpython-313.pyc
data.cpython-315.pyc
db.cpython-312.pyc
db.cpython-313.pyc
envsafe.cpython-312.pyc
envsafe.cpython-313.pyc
footage.cpython-312.pyc
footage.cpython-313.pyc
hashing.cpython-312.pyc
hashing.cpython-313.pyc
hashing.cpython-315.pyc
manifest.cpython-312.pyc
manifest.cpython-313.pyc
models.cpython-312.pyc
models.cpython-313.pyc
paths.cpython-312.pyc
paths.cpython-313.pyc
paths.cpython-315.pyc
runlog.cpython-312.pyc
runlog.cpython-313.pyc
schema.cpython-312.pyc
schema.cpython-313.pyc
schema.cpython-315.pyc
secrets_scan.cpython-312.pyc
secrets_scan.cpython-313.pyc
versions.cpython-312.pyc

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

03-pipelines/_lib/tests/__pycache__:
__init__.cpython-312.pyc
helpers.cpython-312.pyc
test_budget_policy.cpython-312-pytest-9.1.1.pyc
test_budget_policy.cpython-312.pyc
test_data.cpython-312-pytest-9.1.1.pyc
test_data.cpython-312.pyc
test_db.cpython-312-pytest-9.1.1.pyc
test_db.cpython-312.pyc
test_footage.cpython-312-pytest-9.1.1.pyc
test_footage.cpython-312.pyc
test_manifest.cpython-312-pytest-9.1.1.pyc
test_manifest.cpython-312.pyc
test_misc.cpython-312-pytest-9.1.1.pyc
test_misc.cpython-312.pyc
test_models.cpython-312-pytest-9.1.1.pyc
test_models.cpython-312.pyc
test_review_fixes.cpython-312-pytest-9.1.1.pyc
test_review_fixes.cpython-312.pyc
test_runlog_call_ids.cpython-312-pytest-9.1.1.pyc
test_runlog_call_ids.cpython-312.pyc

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

 succeeded in 1543ms:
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

 succeeded in 1885ms:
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

 succeeded in 2522ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/models.py 1 250' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py 1 220' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 3123ms:
     1  # Receipt (d): no api.anthropic.com traffic and no billing key in the child env
     2  # captured 2026-11-19 16:35:15 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3  
     4  Child env: the wrapper records variable NAMES (never values) on every child start.
     5  {"at": "2026-11-19T16:32:40-0800", "child_pid": 48012, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     6  {"at": "2026-11-19T16:34:48-0800", "child_pid": 55244, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     7  {"at": "2026-11-19T16:34:50-0800", "child_pid": 55353, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     8  {"at": "2026-11-19T16:34:58-0800", "child_pid": 56011, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     9  {"at": "2026-11-19T16:35:05-0800", "child_pid": 56126, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    10  {"at": "2026-11-19T16:35:10-0800", "child_pid": 56346, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    11  children started: 84; any with a billing variable: 0
    12  
    13  Server process environment, names only (allowlist, no keys):
    14  server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
    15  allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER
    16  
    17  Network: connections of the pilot's own process tree (the server, claude_capped.py and the claude child it starts),
    18  sampled with lsof during a rehearsal turn on the subscription lane (no API key, no spend).
    19  resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
    20  processes sampled in the pilot's tree: 47; child starts during the turn: 2
    21  {"at": "2026-11-19T16:35:16-0800", "child_pid": 56538, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
    22  {"at": "2026-11-19T16:35:21-0800", "child_pid": 56830, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
    23    2.1.329[55353] 127.0.0.1:54192->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    24    2.1.329[56011] 127.0.0.1:54254->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    25    2.1.329[56126] 127.0.0.1:54286->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    26    2.1.329[56346] 127.0.0.1:54310->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    27    2.1.329[56538] 127.0.0.1:54348->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    28    2.1.329[56830] 127.0.0.1:54364->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    29    node[54355]  (LISTEN)
    30    node[54355] 127.0.0.1:18899->127.0.0.1:54346 127.0.0.1:54346 (ESTABLISHED)
    31    node[56575] 127.0.0.1:54346->127.0.0.1:18899 127.0.0.1:18899 (ESTABLISHED)
    32  connections to resolved api.anthropic.com addresses: []
    33  connections to resolved api.openai.com addresses: []
    34  loopback proxy 127.0.0.1:11455 used by the child: True
    35  
    36  Reading: the wrapper starts every print-turn child with ANTHROPIC_BASE_URL set to the loopback Claude proxy and the proxy's gate token in
    37  ANTHROPIC_CUSTOM_HEADERS (the token is the proxy's own gate, not a billing key; its value is never logged). The child holds no
    38  ANTHROPIC_API_KEY or ANTHROPIC_AUTH_TOKEN. The proxy (zs-anthropic-proxy, outside the pilot) answers on the Max subscription login by
    39  spawning its own claude process; that hop is the proxy's, not the pilot's, and is not in the tree sampled above.
    40  RESULT d: env PASS (no billing variable in any child env); traffic PASS: no connection to an api.anthropic.com or api.openai.com address, child on 127.0.0.1:11455

 succeeded in 2928ms:
     1  """Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2  probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3  
     4  No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import re
    10  import tempfile
    11  from urllib.parse import urlparse
    12  
    13  HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    14  HOST_ALLOW: frozenset[str] = frozenset({
    15      # subscription CLIs (their own OAuth transport is the subscription lane)
    16      "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    17      # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    18      "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    19      "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    20      # approved metered lane (billing-lanes.md): DeepSeek
    21      "api.deepseek.com",
    22  })
    23  
    24  _SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    25                            r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    26  _BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    27  _BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    28  _PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    29  _BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    30                       "OPENAI_ADMIN_KEY")
    31  
    32  
    33  def mail_binaries() -> tuple[str, ...]:
    34      """Names of the system mail senders, read from gate/forbidden.json (the scan's own data file, the one place the engine
    35      names them). Raises when the file is unreadable: a child must never run with the mail commands unguarded."""
    36      import json
    37      from pathlib import Path
    38      names = json.loads((Path(__file__).resolve().parent.parent / "gate" / "forbidden.json").read_text(encoding="utf-8")).get("mail_binaries")
    39      if not (isinstance(names, list) and names and all(isinstance(n, str) and re.fullmatch(r"[A-Za-z0-9_.-]+", n) for n in names)):
    40          raise RuntimeError("gate/forbidden.json has no mail_binaries list")
    41      return tuple(names)
    42  
    43  
    44  _NOMAIL_BODY = "#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n"
    45  
    46  
    47  def nomail_dir() -> str | None:
    48      """A directory of shims that refuse to send. Put first on a child's PATH, the system mail commands (mail_binaries)
    49      resolve to a refusal instead of the real sender (macOS ships one in /usr/sbin). None when it cannot be made."""
    50      d = os.path.join(tempfile.gettempdir(), f"zs-engine-nomail-{os.getuid()}")
    51      try:
    52          os.makedirs(d, mode=0o755, exist_ok=True)
    53          st = os.stat(d)
    54          if st.st_uid != os.getuid() or st.st_mode & 0o022:        # never trust a directory another user can write
    55              return None
    56          for name in mail_binaries():
    57              f = os.path.join(d, name)
    58              try:
    59                  with open(f, encoding="utf-8") as fh:
    60                      ok = fh.read() == _NOMAIL_BODY and os.access(f, os.X_OK)
    61              except OSError:
    62                  ok = False
    63              if not ok:
    64                  tmp = f"{f}.{os.getpid()}.tmp"
    65                  with open(tmp, "w", encoding="utf-8") as fh:
    66                      fh.write(_NOMAIL_BODY)
    67                  os.chmod(tmp, 0o755)
    68                  os.replace(tmp, f)
    69          return d
    70      except OSError:
    71          return None
    72  
    73  
    74  def _mail_safe_path(path: str) -> str:
    75      """PATH with the refusing shims first. When the shims cannot be made, every directory that holds a mail command
    76      is dropped instead (fail closed)."""
    77      d = nomail_dir()
    78      if d is not None:
    79          return d + os.pathsep + os.pathsep.join(x for x in path.split(os.pathsep) if x and x != d)
    80      return os.pathsep.join(x for x in path.split(os.pathsep)
    81                             if x and not any(os.path.exists(os.path.join(x, b)) for b in mail_binaries()))
    82  
    83  
    84  def is_secret_name(name: str) -> bool:
    85      return bool(_SECRET_NAME.search(name.upper()))
    86  
    87  
    88  QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    89  
    90  
    91  def normalise_host(h: str) -> str:
    92      h = h.strip().lower()
    93      if "://" in h:
    94          u = urlparse(h)
    95          h = u.netloc or u.path
    96      return h.split("/")[0]
    97  
    98  
    99  def host_problem(h: str) -> str | None:
   100      """None when the host is allowed, else the reason it is not."""
   101      n = normalise_host(h)
   102      bare = n.split(":")[0]
   103      for d in HOST_DENY:
   104          if bare == d or bare.endswith("." + d):
   105              return f"{d} is a billed API host and is denied"
   106      if n not in HOST_ALLOW:
   107          return f"{n} is not on the host allow-list"
   108      return None
   109  
   110  
   111  def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
   112      """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
   113      that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
   114  
   115      Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
   116      except a base URL that points at an allow-listed host, any other base-URL variable that points at
   117      a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
   118      allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
   119      the base-URL hosts that survived, so the run row records the resolved endpoint."""
   120      parent = dict(os.environ if parent is None else parent)
   121      child: dict[str, str] = {}
   122      stripped = 0
   123      endpoints: list[str] = []
   124      parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
   125      for name, val in parent.items():
   126          up = name.upper()
   127          if up in keep and up not in _BILLED_KEY_NAMES:
   128              child[name] = val
   129              continue
   130          if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
   131              stripped += 1
   132              continue
   133          if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
   134              if host_problem(val) is not None:
   135                  stripped += 1
   136                  continue
   137              if _BASE_URL_NAME.search(up):
   138                  endpoints.append(normalise_host(val))
   139          child[name] = val
   140      child.setdefault("NO_COLOR", "1")
   141      for k, v in (extra or {}).items():
   142          child[k] = v
   143      if child.get("PATH"):
   144          child["PATH"] = _mail_safe_path(child["PATH"])
   145      billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
   146      report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
   147                "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
   148                "endpoint_hosts": sorted(set(endpoints))}
   149      return child, report
   150  
   151  
   152  def tool_env(parent: dict | None = None) -> dict:
   153      """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
   154      the same sanitiser, no vendor keys kept, quiet flags added."""
   155      env, _ = clean_env(parent, extra=QUIET_ENV)
   156      return env

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|_py_hits|_network_part|_config_part|capture|billing|launchd|SDK' 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/tests/test_decision_ticks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3528ms:
     1  """The one model adapter (SPEC 6, HG4).
     2  
     3  Rules this module enforces
     4    * Models are reached only through subscription CLIs or approved lanes: `claude -p`, `codex exec`,
     5      `agy -p`, `grok-subscription -p`, `codex-deepseek exec`, and the Jev MCP tool (logged here with
     6      `record_external_call`). No HTTP client lives here.
     7    * A host allow-list with a deny list that wins. `api.anthropic.com` and `api.openai.com` are denied.
     8    * Banned model ids never run and never appear in a manifest: fable-5-1, deepseek-v4-pro, gpt-6-terra.
     9    * The child environment is cleaned: every API key, auth token, secret and password variable is
    10      removed (billed Anthropic and OpenAI keys above all), and a base-URL variable that points at a
    11      denied host is removed. The run row carries `env_report` (booleans and counts, never values).
    12    * The prompt goes to the child on stdin. The run row stores its SHA-256 and length, never the text.
    13    * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    14      (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    15      active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
    16    * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
    17    * Child stderr is redacted (secret patterns, assigned secrets, secret values, echoed prompt text)
    18      before it reaches a run row.
    19    * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    20      (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    21      active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
    22    * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
    23    * Child stderr is redacted (secret patterns, assigned secrets, env secret values, echoed prompt text)
    24      before it reaches a run row.
    25    * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
    26  """
    27  from __future__ import annotations
    28  
    29  import hashlib
    30  import shutil
    31  import subprocess
    32  import time
    33  from dataclasses import dataclass, field
    34  from typing import Callable
    35  
    36  from . import envsafe, runlog, secrets_scan
    37  from .data import Store, default_store
    38  
    39  BANNED_MODELS: tuple[str, ...] = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")
    40  
    41  # Hosts, the deny list and the environment sanitiser live in envsafe so version probes and doctor
    42  # share them. Re-exported here: `models.host_problem` and `models.clean_env` stay the public names.
    43  HOST_DENY = envsafe.HOST_DENY
    44  HOST_ALLOW = envsafe.HOST_ALLOW
    45  METERED_HOSTS: frozenset[str] = frozenset({"api.deepseek.com"})
    46  normalise_host = envsafe.normalise_host
    47  host_problem = envsafe.host_problem
    48  clean_env = envsafe.clean_env
    49  
    50  # Step-down on failure (AGENTS.md): Fable 5.2 -> Opus 5.5 -> Sonnet 5.5 -> Haiku 5.5.
    51  STEP_DOWN: dict[str, str] = {
    52      "claude-fable-5-2": "claude-opus-5-5",
    53      "claude-opus-5-5": "claude-sonnet-5-5",
    54      "claude-sonnet-5-5": "claude-haiku-5-5",
    55  }
    56  
    57  
    58  class ModelPolicyError(RuntimeError):
    59      """A call was refused by policy (banned model, denied host, unapproved argument, no spend reservation)."""
    60  
    61  
    62  def banned(model: str | None) -> bool:
    63      return bool(model) and any(b in str(model) for b in BANNED_MODELS)
    64  
    65  
    66  def assert_host_ok(h: str) -> None:
    67      why = host_problem(h)
    68      if why:
    69          raise ModelPolicyError(why)
    70  
    71  
    72  def assert_model_ok(model: str | None) -> None:
    73      if banned(model):
    74          raise ModelPolicyError(f"model id {model!r} is banned (SPEC 6)")
    75  
    76  
    77  # ---- backends ---------------------------------------------------------------------------------
    78  # Allowed extra flags per backend: flag -> (number of values, allowed values or None for any value).
    79  # Anything else (and every transport or provider override) is refused.
    80  FLAGS_NONE: dict = {}
    81  FLAGS_CLAUDE = {"--max-turns": (1, None), "--append-system-prompt": (1, None), "--disallowedTools": (1, None)}
    82  FLAGS_CODEX = {"--sandbox": (1, frozenset({"read-only"})), "--json": (0, None)}
    83  
    84  DENIED_FLAG_HINTS = ("-c", "--config", "--profile", "--base-url", "--api-base", "--endpoint", "--provider",
    85                       "--oss", "--local-provider", "--proxy", "--host", "--url")
    86  
    87  
    88  @dataclass(frozen=True)
    89  class Backend:
    90      name: str
    91      exe: str
    92      host: str
    93      default_model: str
    94      build: Callable[[str, list[str]], list[str]]    # (model, extra_args) -> argv (prompt goes on stdin)
    95      keep_env: tuple[str, ...] = ()
    96      note: str = ""
    97      metered: bool = False                            # needs a spend reservation before it runs
    98      flags: dict = field(default_factory=dict)        # allowed extra flags
    99      codex_config: bool = False                       # the Codex config file selects the endpoint
   100  
   101  
   102  def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
   103      """Validate `extra_args` against the backend's allow-list. Returns the arguments unchanged."""
   104      out: list[str] = []
   105      i = 0
   106      while i < len(extra):
   107          a = extra[i]
   108          if not isinstance(a, str):
   109              raise ModelPolicyError("extra_args must be strings")
   110          if any(d in a for d in HOST_DENY) or banned(a):
   111              raise ModelPolicyError(f"argument {a!r} names a denied host or banned model")
   112          if not a.startswith("-"):
   113              raise ModelPolicyError(f"argument {a!r} is not a flag the {be.name} backend allows")
   114          name = a.split("=", 1)[0]
   115          spec = be.flags.get(name)
   116          if spec is None or "=" in a:
   117              hint = " (a transport or provider override)" if name in DENIED_FLAG_HINTS else ""
   118              raise ModelPolicyError(f"flag {a!r} is not on the {be.name} allow-list{hint}; allowed: {sorted(be.flags)}")
   119          n, allowed = spec
   120          vals = extra[i + 1:i + 1 + n]
   121          if len(vals) != n:
   122              raise ModelPolicyError(f"flag {name} needs {n} value(s)")
   123          for v in vals:
   124              if not isinstance(v, str):
   125                  raise ModelPolicyError(f"value {v!r} for {name} is not allowed")
   126              if allowed is not None and v not in allowed:
   127                  raise ModelPolicyError(f"value {v!r} for {name} is not one of {sorted(allowed)}")
   128              if any(d in v for d in HOST_DENY) or banned(v):
   129                  raise ModelPolicyError(f"argument {v!r} names a denied host or banned model")
   130          out.extend([a, *vals])
   131          i += 1 + n
   132      return out
   133  
   134  
   135  def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
   136      """Read the Codex config the child will use and audit the endpoint it resolves to.
   137      Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
   138      passes; a selected provider with a base_url must be allow-listed. Config keys that move the
   139      ChatGPT or OpenAI base URL are checked too."""
   140      import tomllib
   141      from pathlib import Path
   142      home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
   143      cfg_path = home / "config.toml"
   144      if not cfg_path.is_file():
   145          return None, []
   146      try:
   147          cfg = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
   148      except (OSError, tomllib.TOMLDecodeError) as exc:
   149          return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
   150      hosts: list[str] = []
   151      for key in ("openai_base_url", "chatgpt_base_url"):
   152          v = cfg.get(key)
   153          if isinstance(v, str) and v:
   154              why = host_problem(v)
   155              if why:
   156                  return f"{key} in the Codex config: {why}", hosts
   157              hosts.append(normalise_host(v))
   158      prof = cfg.get("profile")
   159      provider = cfg.get("model_provider")
   160      if isinstance(prof, str) and isinstance(cfg.get("profiles", {}).get(prof), dict):
   161          provider = cfg["profiles"][prof].get("model_provider", provider)
   162      if isinstance(provider, str) and provider != "openai":
   163          prov = cfg.get("model_providers", {}).get(provider)
   164          if not isinstance(prov, dict) or not prov.get("base_url"):
   165              return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
   166          why = host_problem(prov["base_url"])
   167          if why:
   168              return f"Codex provider {provider!r}: {why}", hosts
   169          hosts.append(normalise_host(prov["base_url"]))
   170      return None, hosts
   171  
   172  
   173  def _claude(model: str, extra: list[str]) -> list[str]:
   174      return ["claude", "-p", "--model", model, "--output-format", "text", "--no-session-persistence", *extra]
   175  
   176  
   177  def _codex(model: str, extra: list[str]) -> list[str]:
   178      return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]
   179  
   180  
   181  def _agy(model: str, extra: list[str]) -> list[str]:
   182      return ["agy", "-p", "--model", model, *extra]
   183  
   184  
   185  def _grok(model: str, extra: list[str]) -> list[str]:
   186      return ["grok-subscription", "-p", *extra]
   187  
   188  
   189  def _deepseek(model: str, extra: list[str]) -> list[str]:
   190      return ["codex-deepseek", "exec", "-m", model, *extra, "-"]
   191  
   192  
   193  BACKENDS: dict[str, Backend] = {
   194      "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-5", _claude,
   195                        keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
   196      "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
   197                       note="ChatGPT/Codex OAuth; stdin is the prompt, never a bare terminal",
   198                       flags=FLAGS_CODEX, codex_config=True),
   199      "agy": Backend("agy", "agy", "agy-cli", "gemini-4-neon-medium", _agy, note="Antigravity subscription",
   200                     flags=FLAGS_NONE),
   201      "grok": Backend("grok", "grok-subscription", "grok-subscription", "grok-4.7", _grok,
   202                      note="SuperGrok subscription wrapper", flags=FLAGS_NONE),
   203      "deepseek": Backend("deepseek", "codex-deepseek", "api.deepseek.com", "deepseek-flash", _deepseek,
   204                          keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
   205                          metered=True, flags={"--sandbox": (1, frozenset({"read-only"}))}),
   206  }
   207  
   208  
   209  @dataclass
   210  class ModelResult:
   211      ok: bool
   212      text: str
   213      backend: str
   214      model: str
   215      host: str
   216      exit_code: int | None
   217      duration_s: float
   218      run_id: str
   219      error: str | None = None
   220      row_id: str | None = None
   221      env_report: dict = field(default_factory=dict)
   222  
   223  
   224  Runner = Callable[[list[str], str, dict, float], tuple[int, str, str]]
   225  
   226  
   227  def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
   228      p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
   229                         check=False)
   230      return p.returncode, p.stdout, p.stderr
   231  
   232  
   233  def _secret_values(child_env: dict) -> list[str]:
   234      """Values of credential-looking variables in a child environment: scrubbed from logged errors."""
   235      vals = []
   236      for k, v in child_env.items():
   237          if envsafe.is_secret_name(k) and isinstance(v, str) and len(v) >= 6:
   238              vals.append(v)
   239      return vals
   240  
   241  
   242  def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
   243                     model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
   244      """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
   245      from . import budget
   246      if spend_usd is None or spend_usd <= 0:
   247          raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
   248                                 "spend is checked against 02-stack/budget.json and recorded first")
   249      try:
   250          budget.record("deepseek", "usd", float(spend_usd), purpose=f"{pipeline}:{step}", model=model,

 succeeded in 3557ms:
03-pipelines/verify/tests/test_verify.py:1063:        spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
03-pipelines/verify/tests/test_verify.py:1072:        return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1038 1135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|codegate|except|def .*run|def all_of' 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def audit|billing|metered|model_call|hosts' 03-pipelines/_lib/models.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 08-audit/checks/reviews 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 711ms:
03-pipelines/verify/tests:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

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

 succeeded in 1970ms:
  1038          _n, ok, d = self.run_part(body, min_tests=1, require=("test_alpha", "test_beta"))
  1039          self.assertFalse(ok, d)
  1040          body = "def test_alpha():\n    assert True\n"
  1041          _n, ok, d = self.run_part(body, min_tests=1, extra=("-k", "nomatch"))               # everything deselected: nothing ran
  1042          self.assertFalse(ok, d)
  1043  
  1044      def test_a_failing_test_fails_the_part_even_when_the_named_ones_passed(self):
  1045          body = self.GOOD + "\ndef test_broken():\n    assert False\n"
  1046          _n, ok, d = self.run_part(body, min_tests=2, require=("test_alpha",))
  1047          self.assertFalse(ok)
  1048  
  1049      def test_every_row_that_runs_pytest_names_its_tests(self):
  1050          """The caller passes `require`: no check file calls pytest_part without naming what must run."""
  1051          import re as re_
  1052          bare = []
  1053          for f in sorted((REAL_ROOT / "08-audit" / "checks").glob("*.py")):
  1054              t = f.read_text(encoding="utf-8")
  1055              for m in re_.finditer(r"pytest_part\((?:[^()]|\([^()]*\))*\)", t):
  1056                  if "require=" not in m.group(0) and "needed" not in m.group(0):
  1057                      bare.append(f.name)
  1058          self.assertEqual(bare, [])
  1059  
  1060  
  1061  class Hg4ReceiptTests(Tmp):
  1062      def load(self):
  1063          spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
  1064          mod = importlib.util.module_from_spec(spec)
  1065          spec.loader.exec_module(mod)
  1066          return mod
  1067  
  1068      def receipts(self, text):
  1069          self.put("08-audit/acceptance-01/openmausbot/receipts/c.txt", text)
  1070          sh = ctxmod.Shared(self.root, "th4")
  1071          self.addCleanup(sh.close)
  1072          return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))
  1073  
  1074      def test_a_connection_to_an_address_a_denied_host_resolved_to_is_a_hit(self):
  1075          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->1.2.3.4:443 (ESTABLISHED)\n')
  1076          self.assertEqual((n, [(h[1], h[2], h[3]) for h in hits]), (1, [("api.anthropic.com", "1.2.3.4", 1)]))
  1077  
  1078      def test_a_clean_receipt_has_no_hit(self):
  1079          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->127.0.0.1:11455 (ESTABLISHED)\n')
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

 succeeded in 2501ms:
03-pipelines/_lib/models.py:16:  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
03-pipelines/_lib/models.py:22:  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
03-pipelines/_lib/models.py:25:  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
03-pipelines/_lib/models.py:97:    metered: bool = False                            # needs a spend reservation before it runs
03-pipelines/_lib/models.py:137:    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
03-pipelines/_lib/models.py:150:    hosts: list[str] = []
03-pipelines/_lib/models.py:156:                return f"{key} in the Codex config: {why}", hosts
03-pipelines/_lib/models.py:157:            hosts.append(normalise_host(v))
03-pipelines/_lib/models.py:165:            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
03-pipelines/_lib/models.py:168:            return f"Codex provider {provider!r}: {why}", hosts
03-pipelines/_lib/models.py:169:        hosts.append(normalise_host(prov["base_url"]))
03-pipelines/_lib/models.py:170:    return None, hosts
03-pipelines/_lib/models.py:204:                        keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
03-pipelines/_lib/models.py:205:                        metered=True, flags={"--sandbox": (1, frozenset({"read-only"}))}),
03-pipelines/_lib/models.py:244:    """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
03-pipelines/_lib/models.py:247:        raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
03-pipelines/_lib/models.py:277:    hosts = [be.host, *env_report.get("endpoint_hosts", [])]
03-pipelines/_lib/models.py:279:        why, cfg_hosts = codex_endpoint_problem(child)
03-pipelines/_lib/models.py:282:        hosts += cfg_hosts
03-pipelines/_lib/models.py:283:    for h_ in hosts:
03-pipelines/_lib/models.py:287:    if be.metered:
03-pipelines/_lib/models.py:307:    row = h.model_call(
03-pipelines/_lib/models.py:308:        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
03-pipelines/_lib/models.py:326:    metered host needs `spend_usd`, which is checked and recorded like any other spend."""
03-pipelines/_lib/models.py:337:    row = h.model_call(models=[model], hosts=[host],

 succeeded in 2952ms:
03-pipelines/verify/runner.py:33:from . import codegate, ctx as ctxmod, decisions, findings, vrubric
03-pipelines/verify/runner.py:92:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:103:    gate = codegate.check_record(root, row.id, src_rel)
03-pipelines/verify/runner.py:113:    except Exception as exc:                         # a crash scores 0 and says where
03-pipelines/verify/runner.py:266:    except Exception as exc:                         # no patterns: fail closed
03-pipelines/verify/runner.py:281:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:289:    except OSError:
03-pipelines/verify/runner.py:295:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:307:    core = codegate.check_core(root)
03-pipelines/verify/ctx.py:47:    except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
03-pipelines/verify/ctx.py:104:            except ValueError:
03-pipelines/verify/ctx.py:110:                except ValueError:
03-pipelines/verify/ctx.py:115:        except ValueError:
03-pipelines/verify/ctx.py:121:            except ValueError:
03-pipelines/verify/ctx.py:126:            except ValueError:
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:173:        except ValueError:
03-pipelines/verify/ctx.py:185:        except OSError:
03-pipelines/verify/ctx.py:206:        except (OSError, ValueError):
03-pipelines/verify/ctx.py:226:            except ValueError:
03-pipelines/verify/ctx.py:254:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:266:        except subprocess.TimeoutExpired as exc:
03-pipelines/verify/ctx.py:269:        except OSError as exc:
03-pipelines/verify/ctx.py:292:                except BaseException as exc:         # pragma: no cover - _run does not raise
03-pipelines/verify/ctx.py:293:                    fut.set_exception(exc)
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/codegate.py:71:    except (OSError, ValueError):
03-pipelines/verify/codegate.py:104:    except (OSError, ValueError):
03-pipelines/verify/codegate.py:129:    except ValueError:
03-pipelines/verify/codegate.py:162:    except ValueError:
03-pipelines/verify/codegate.py:194:                except ValueError:
03-pipelines/verify/codegate.py:205:    except OSError as exc:
03-pipelines/verify/codegate.py:230:    except OSError:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 02-stack/launchd/com.zs.zab.engine.verify.plist' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1727ms:
     1  <?xml version="1.0" encoding="UTF-8"?>
     2  <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
     3  <plist version="1.0">
     4  <dict>
     5  	<key>Label</key>
     6  	<string>com.zs.zab.engine.verify</string>
     7  	<key>ProgramArguments</key>
     8  	<array>
     9  		<string>{{ENGINE_ROOT}}/bin/engine</string>
    10  		<string>ops</string>
    11  		<string>run</string>
    12  		<string>verify</string>
    13  	</array>
    14  	<key>WorkingDirectory</key>
    15  	<string>{{ENGINE_ROOT}}</string>
    16  	<key>EnvironmentVariables</key>
    17  	<dict>
    18  		<key>PATH</key>
    19  		<string>{{HOME}}/.local/bin:{{HOME}}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
    20  		<key>HOME</key>
    21  		<string>{{HOME}}</string>
    22  		<key>ZS_ENGINE_ROOT</key>
    23  		<string>{{ENGINE_ROOT}}</string>
    24  		<key>ZS_OPS_SCHEDULED</key>
    25  		<string>1</string>
    26  		<key>LANG</key>
    27  		<string>en_US.UTF-8</string>
    28  	</dict>
    29  	<key>RunAtLoad</key>
    30  	<true/>
    31  	<key>ProcessType</key>
    32  	<string>Background</string>
    33  	<key>Nice</key>
    34  	<integer>5</integer>
    35  	<key>LowPriorityIO</key>
    36  	<true/>
    37  	<key>ThrottleInterval</key>
    38  	<integer>30</integer>
    39  	<key>ExitTimeOut</key>
    40  	<integer>120</integer>
    41  	<key>StandardOutPath</key>
    42  	<string>{{LOG_DIR}}/launchd-verify.log</string>
    43  	<key>StandardErrorPath</key>
    44  	<string>{{LOG_DIR}}/launchd-verify.log</string>
    45  	<key>StartCalendarInterval</key>
    46  	<dict>
    47  		<key>Hour</key>
    48  		<integer>23</integer>
    49  		<key>Minute</key>
    50  		<integer>0</integer>
    51  	</dict>
    52  </dict>
    53  </plist>

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'models|audit' 03-pipelines/_lib/builtin_cli.py bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2773ms:
03-pipelines/_lib/builtin_cli.py:1:"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.
03-pipelines/_lib/builtin_cli.py:20:from . import models as models_mod
03-pipelines/_lib/builtin_cli.py:26:BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")
03-pipelines/_lib/builtin_cli.py:77:    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
03-pipelines/_lib/builtin_cli.py:128:# ---- models ------------------------------------------------------------------------------------
03-pipelines/_lib/builtin_cli.py:129:def _models_list(a) -> int:
03-pipelines/_lib/builtin_cli.py:130:    _out(models_mod.describe())
03-pipelines/_lib/builtin_cli.py:134:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:135:    rep = runlog.host_audit(_store())
03-pipelines/_lib/builtin_cli.py:140:def _models_call(a) -> int:
03-pipelines/_lib/builtin_cli.py:142:        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
03-pipelines/_lib/builtin_cli.py:144:    except models_mod.ModelPolicyError as exc:
03-pipelines/_lib/builtin_cli.py:340:    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
03-pipelines/_lib/builtin_cli.py:342:    s.add_parser("list", help="backends, allow-list, deny list, banned ids").set_defaults(func=_models_list)
03-pipelines/_lib/builtin_cli.py:343:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
03-pipelines/_lib/builtin_cli.py:345:    c.add_argument("backend", choices=sorted(models_mod.BACKENDS))
03-pipelines/_lib/builtin_cli.py:350:    c.set_defaults(func=_models_call)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 315 355' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3641ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 90 132' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3727ms:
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

codex
I’ve found candidate gaps in destination tracing, network address matching, and launchd command parsing. I’m testing them with synthetic inputs passed to the masked copy of HG4; none of the model or launch commands will execute.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import sys, subprocess, re, json, types, plistlib
from pathlib import PurePosixPath
sys.dont_write_bytecode = True
reader = '/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'
masked = subprocess.check_output([sys.executable, reader, '08-audit/checks/HG4.py'], text=True)
source = '\\n'.join(re.sub(r'"'^ *'"\\d+  ', '', line, count=1) for line in masked.splitlines()) + '\\n'
assert '[masked:' not in source, 'Cannot execute masked source'
verify = types.ModuleType('verify')
verify.checklib = types.SimpleNamespace(cmd_json=lambda command: json.loads(command.out))
sys.modules['verify'] = verify
hg = types.ModuleType('hg4_review')
exec(compile(source, '<masked-reader HG4>', 'exec'), hg.__dict__)
lib = types.ModuleType('_lib')
def clean(parent):
    return {k:v for k,v in parent.items() if k not in hg.BILLED_KEYS}
lib.envsafe = types.SimpleNamespace(tool_env=clean, clean_env=lambda p: (clean(p), {}))
sys.modules['_lib'] = lib
class MemFile:
    def __init__(self, rel, content):
        self.rel_path, self.content = rel, content
        p = PurePosixPath(rel)
        self.name, self.suffix, self.parent = p.name, p.suffix, p.parent
    def __str__(self): return '/synthetic/' + self.rel_path
    def read_text(self, **kwargs): return self.content
    def read_bytes(self): return self.content if isinstance(self.content, bytes) else self.content.encode()
class Context:
    def __init__(self, code='pass\\n', peer='127.0.0.1', plist=None):
        self.code, self.peer, self.plist = code, peer, plist
    def rel(self, f): return f.rel_path if isinstance(f, MemFile) else str(f)
    def sha(self, f): return 'synthetic digest'
    def engine(self, *args, **kwargs):
        return types.SimpleNamespace(rc=0, out=json.dumps({'ok':True,'violations':[],'hosts':{'claude-cli-oauth':1},'model_calls':1}))
    def sh(self, *args, **kwargs): return types.SimpleNamespace(rc=0, out='[]')
    def text(self, rel):
        if rel == hg.NETWORK: return self.receipt()
        if rel == 'data/runs.jsonl': return json.dumps({'event':'model_call','hosts':['claude-cli-oauth'],'env_report':{'billed_keys_present':False}})
        return ''
    def files(self, base, pattern):
        if base == '08-audit/acceptance-01/openmausbot/receipts': return [MemFile(hg.NETWORK, self.receipt())]
        if base == '03-pipelines': return [MemFile('03-pipelines/probe.py', self.code)]
        if base == '04-agents' and hasattr(self, 'js'): return [MemFile('04-agents/probe.js', self.js)]
        if base == '02-stack' and self.plist is not None: return [MemFile('02-stack/launchd/probe.plist', plistlib.dumps(self.plist))]
        return []
    def receipt(self):
        capture = {'complete':True,'process_tree_complete':True,'dropped_samples':0,'errors':[],
                   'started_at':'2026-11-19T12:00:00+00:00','ended_at':'2026-11-19T12:01:00+00:00',
                   'turn_id':'review-turn','child_pids':[7],'sampled_pids':[7]}
        row = {'child_pid':7,'turn_id':'review-turn','billing_vars_in_child_env':[],
               'at':'2026-11-19T12:00:30+00:00','started_at':'2026-11-19T12:00:01+00:00','ended_at':'2026-11-19T12:00:59+00:00'}
        resolved = {'api.anthropic.com':['192.0.2.10'],'api.openai.com':['192.0.2.20']}
        return 'resolved: '+json.dumps(resolved)+'\\ncapture: '+json.dumps(capture)+'\\n'+json.dumps(row)+'\\n  x[7] 127.0.0.1:5->'+self.peer+':443 (ESTABLISHED)\\n'
    def all_of(self, parts): return {'passed': bool(parts) and all(p[1] for p in parts), 'failed_parts':[p[0] for p in parts if not p[1]]}
def report(name, ctx):
    result = hg.run(ctx)
    print(json.dumps({'case':name,'passed':result['passed'],'failed_parts':result['failed_parts']}))
report('clean control', Context())
code = 'import requests\\nrequests.post(\"https://\" + \"api.\" + \"openai.com\" + \"/v1/responses\")\\n'
print(json.dumps({'case':'concatenated destination AST','hits':hg._py_hits(code)}))
report('concatenated denied destination', Context(code=code))
report('direct IPv4 API peer control', Context(peer='192.0.2.20'))
report('IPv4-mapped IPv6 same API peer', Context(peer='[::ffff:192.0.2.20]'))
command = 'export ' + hg.BILLED_KEYS[0] + '=x; exec /usr/bin/true'
report('direct shell credential injection control', Context(plist={'ProgramArguments':['/bin/sh','-c',command]}))
report('env wrapped shell credential injection', Context(plist={'ProgramArguments':['/usr/bin/env','/bin/sh','-c',command]}))
ctx = Context()
ctx.js = 'import OpenAI from \"openai\";\\nconst client = new OpenAI();\\nclient.responses.create({model: \"demo\", input: \"test\"});\\n'
report('default JS SDK client', ctx)
PY" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 855ms:
zsh:1: can't create temp file for here document: operation not permitted

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c '
import sys, subprocess, re, json, types, plistlib
from pathlib import PurePosixPath
sys.dont_write_bytecode = True
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output([sys.executable, reader, '\\''08-audit/checks/HG4.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^ *'"\\d+  '\\'', '\\'''\\'', line, count=1) for line in masked.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in source, '\\''Cannot execute masked source'\\''
verify = types.ModuleType('\\''verify'\\'')
verify.checklib = types.SimpleNamespace(cmd_json=lambda command: json.loads(command.out))
sys.modules['\\''verify'\\''] = verify
hg = types.ModuleType('\\''hg4_review'\\'')
exec(compile(source, '\\''<masked-reader HG4>'\\'', '\\''exec'\\''), hg.__dict__)
lib = types.ModuleType('\\''_lib'\\'')
def clean(parent):
    return {k:v for k,v in parent.items() if k not in hg.BILLED_KEYS}
lib.envsafe = types.SimpleNamespace(tool_env=clean, clean_env=lambda p: (clean(p), {}))
sys.modules['\\''_lib'\\''] = lib
class MemFile:
    def __init__(self, rel, content):
        self.rel_path, self.content = rel, content
        p = PurePosixPath(rel)
        self.name, self.suffix, self.parent = p.name, p.suffix, p.parent
    def __str__(self): return '\\''/synthetic/'\\'' + self.rel_path
    def read_text(self, **kwargs): return self.content
    def read_bytes(self): return self.content if isinstance(self.content, bytes) else self.content.encode()
class Context:
    def __init__(self, code='\\''pass\\n'\\'', peer='\\''127.0.0.1'\\'', plist=None):
        self.code, self.peer, self.plist = code, peer, plist
    def rel(self, f): return f.rel_path if isinstance(f, MemFile) else str(f)
    def sha(self, f): return '\\''synthetic digest'\\''
    def engine(self, *args, **kwargs):
        return types.SimpleNamespace(rc=0, out=json.dumps({'\\''ok'\\'':True,'\\''violations'\\'':[],'\\''hosts'\\'':{'\\''claude-cli-oauth'\\'':1},'\\''model_calls'\\'':1}))
    def sh(self, *args, **kwargs): return types.SimpleNamespace(rc=0, out='\\''[]'\\'')
    def text(self, rel):
        if rel == hg.NETWORK: return self.receipt()
        if rel == '\\''data/runs.jsonl'\\'': return json.dumps({'\\''event'\\'':'\\''model_call'\\'','\\''hosts'\\'':['\\''claude-cli-oauth'\\''],'\\''env_report'\\'':{'\\''billed_keys_present'\\'':False}})
        return '\\'''\\''
    def files(self, base, pattern):
        if base == '\\''08-audit/acceptance-01/openmausbot/receipts'\\'': return [MemFile(hg.NETWORK, self.receipt())]
        if base == '\\''03-pipelines'\\'': return [MemFile('\\''03-pipelines/probe.py'\\'', self.code)]
        if base == '\\''04-agents'\\'' and hasattr(self, '\\''js'\\''): return [MemFile('\\''04-agents/probe.js'\\'', self.js)]
        if base == '\\''02-stack'\\'' and self.plist is not None: return [MemFile('\\''02-stack/launchd/probe.plist'\\'', plistlib.dumps(self.plist))]
        return []
    def receipt(self):
        capture = {'\\''complete'\\'':True,'\\''process_tree_complete'\\'':True,'\\''dropped_samples'\\'':0,'\\''errors'\\'':[],
                   '\\''started_at'\\'':'\\''2026-11-19T12:00:00+00:00'\\'','\\''ended_at'\\'':'\\''2026-11-19T12:01:00+00:00'\\'',
                   '\\''turn_id'\\'':'\\''review-turn'\\'','\\''child_pids'\\'':[7],'\\''sampled_pids'\\'':[7]}
        row = {'\\''child_pid'\\'':7,'\\''turn_id'\\'':'\\''review-turn'\\'','\\''billing_vars_in_child_env'\\'':[],
               '\\''at'\\'':'\\''2026-11-19T12:00:30+00:00'\\'','\\''started_at'\\'':'\\''2026-11-19T12:00:01+00:00'\\'','\\''ended_at'\\'':'\\''2026-11-19T12:00:59+00:00'\\''}
        resolved = {'\\''api.anthropic.com'\\'':['\\''192.0.2.10'\\''],'\\''api.openai.com'\\'':['\\''192.0.2.20'\\'']}
        return '\\''resolved: '\\''+json.dumps(resolved)+'\\''\\ncapture: '\\''+json.dumps(capture)+'\\''\\n'\\''+json.dumps(row)+'\\''\\n  x[7] 127.0.0.1:5->'\\''+self.peer+'\\'':443 (ESTABLISHED)\\n'\\''
    def all_of(self, parts): return {'\\''passed'\\'': bool(parts) and all(p[1] for p in parts), '\\''failed_parts'\\'':[p[0] for p in parts if not p[1]]}
def report(name, ctx):
    result = hg.run(ctx)
    print(json.dumps({'\\''case'\\'':name,'\\''passed'\\'':result['\\''passed'\\''],'\\''failed_parts'\\'':result['\\''failed_parts'\\'']}))
report('\\''clean control'\\'', Context())
code = '\\''import requests\\nrequests.post(\"https://\" + \"api.\" + \"openai.com\" + \"/v1/responses\")\\n'\\''
print(json.dumps({'\\''case'\\'':'\\''concatenated destination AST'\\'','\\''hits'\\'':hg._py_hits(code)}))
report('\\''concatenated denied destination'\\'', Context(code=code))
report('\\''direct IPv4 API peer control'\\'', Context(peer='\\''192.0.2.20'\\''))
report('\\''IPv4-mapped IPv6 same API peer'\\'', Context(peer='\\''[::ffff:192.0.2.20]'\\''))
command = '\\''export '\\'' + hg.BILLED_KEYS[0] + '\\''=x; exec /usr/bin/true'\\''
report('\\''direct shell credential injection control'\\'', Context(plist={'\\''ProgramArguments'\\'':['\\''/bin/sh'\\'','\\''-c'\\'',command]}))
report('\\''env wrapped shell credential injection'\\'', Context(plist={'\\''ProgramArguments'\\'':['\\''/usr/bin/env'\\'','\\''/bin/sh'\\'','\\''-c'\\'',command]}))
ctx = Context()
ctx.js = '\\''import OpenAI from \"openai\";\\nconst client = new OpenAI();\\nclient.responses.create({model: \"demo\", input: \"test\"});\\n'\\''
report('\\''default JS SDK client'\\'', ctx)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 4811ms:
{"case": "clean control", "passed": true, "failed_parts": []}
{"case": "concatenated destination AST", "hits": []}
{"case": "concatenated denied destination", "passed": true, "failed_parts": []}
{"case": "direct IPv4 API peer control", "passed": false, "failed_parts": ["complete network evidence shows no billed API traffic"]}
{"case": "IPv4-mapped IPv6 same API peer", "passed": true, "failed_parts": []}
{"case": "direct shell credential injection control", "passed": false, "failed_parts": ["effective launchd child configuration contains no billed credential"]}
{"case": "env wrapped shell credential injection", "passed": true, "failed_parts": []}
{"case": "default JS SDK client", "passed": true, "failed_parts": []}

codex
The synthetic tests confirmed false passes for a concatenated denied destination, an IPv4-mapped API peer, and an env-wrapped shell that injects a billed variable. The JavaScript scan also missed a default SDK client. I’m checking the planted test before taking the final hash.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c '
import sys, subprocess, re, json, types, plistlib
from pathlib import PurePosixPath
sys.dont_write_bytecode = True
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output([sys.executable, reader, '\\''08-audit/checks/HG4.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^ *'"\\d+  '\\'', '\\'''\\'', line, count=1) for line in masked.splitlines()) + '\\''\\n'\\''
assert '\\''[masked:'\\'' not in source, '\\''Cannot execute masked source'\\''
verify = types.ModuleType('\\''verify'\\'')
verify.checklib = types.SimpleNamespace(cmd_json=lambda command: json.loads(command.out))
sys.modules['\\''verify'\\''] = verify
hg = types.ModuleType('\\''hg4_review'\\'')
exec(compile(source, '\\''<masked-reader HG4>'\\'', '\\''exec'\\''), hg.__dict__)
lib = types.ModuleType('\\''_lib'\\'')
def clean(parent):
    return {k:v for k,v in parent.items() if k not in hg.BILLED_KEYS}
lib.envsafe = types.SimpleNamespace(tool_env=clean, clean_env=lambda p: (clean(p), {}))
sys.modules['\\''_lib'\\''] = lib
class MemFile:
    def __init__(self, rel, content):
        self.rel_path, self.content = rel, content
        p = PurePosixPath(rel)
        self.name, self.suffix, self.parent = p.name, p.suffix, p.parent
    def __str__(self): return '\\''/synthetic/'\\'' + self.rel_path
    def read_text(self, **kwargs): return self.content
    def read_bytes(self): return self.content if isinstance(self.content, bytes) else self.content.encode()
class Context:
    def __init__(self, code='\\''pass\\n'\\'', peer='\\''127.0.0.1'\\'', plist=None):
        self.code, self.peer, self.plist = code, peer, plist
    def rel(self, f): return f.rel_path if isinstance(f, MemFile) else str(f)
    def sha(self, f): return '\\''synthetic digest'\\''
    def engine(self, *args, **kwargs):
        return types.SimpleNamespace(rc=0, out=json.dumps({'\\''ok'\\'':True,'\\''violations'\\'':[],'\\''hosts'\\'':{'\\''claude-cli-oauth'\\'':1},'\\''model_calls'\\'':1}))
    def sh(self, *args, **kwargs): return types.SimpleNamespace(rc=0, out='\\''[]'\\'')
    def text(self, rel):
        if rel == hg.NETWORK: return self.receipt()
        if rel == '\\''data/runs.jsonl'\\'': return json.dumps({'\\''event'\\'':'\\''model_call'\\'','\\''hosts'\\'':['\\''claude-cli-oauth'\\''],'\\''env_report'\\'':{'\\''billed_keys_present'\\'':False}})
        return '\\'''\\''
    def files(self, base, pattern):
        if base == '\\''08-audit/acceptance-01/openmausbot/receipts'\\'': return [MemFile(hg.NETWORK, self.receipt())]
        if base == '\\''03-pipelines'\\'': return [MemFile('\\''03-pipelines/probe.py'\\'', self.code)]
        if base == '\\''04-agents'\\'' and hasattr(self, '\\''js'\\''): return [MemFile('\\''04-agents/probe.js'\\'', self.js)]
        if base == '\\''02-stack'\\'' and self.plist is not None: return [MemFile('\\''02-stack/launchd/probe.plist'\\'', plistlib.dumps(self.plist))]
        return []
    def receipt(self):
        capture = {'\\''complete'\\'':True,'\\''process_tree_complete'\\'':True,'\\''dropped_samples'\\'':0,'\\''errors'\\'':[],
                   '\\''started_at'\\'':'\\''2026-11-19T12:00:00+00:00'\\'','\\''ended_at'\\'':'\\''2026-11-19T12:01:00+00:00'\\'',
                   '\\''turn_id'\\'':'\\''review-turn'\\'','\\''child_pids'\\'':[7],'\\''sampled_pids'\\'':[7]}
        row = {'\\''child_pid'\\'':7,'\\''turn_id'\\'':'\\''review-turn'\\'','\\''billing_vars_in_child_env'\\'':[],
               '\\''at'\\'':'\\''2026-11-19T12:00:30+00:00'\\'','\\''started_at'\\'':'\\''2026-11-19T12:00:01+00:00'\\'','\\''ended_at'\\'':'\\''2026-11-19T12:00:59+00:00'\\''}
        resolved = {'\\''api.anthropic.com'\\'':['\\''192.0.2.10'\\''],'\\''api.openai.com'\\'':['\\''192.0.2.20'\\'']}
        return '\\''resolved: '\\''+json.dumps(resolved)+'\\''\\ncapture: '\\''+json.dumps(capture)+'\\''\\n'\\''+json.dumps(row)+'\\''\\n  x[7] 127.0.0.1:5->'\\''+self.peer+'\\'':443 (ESTABLISHED)\\n'\\''
    def all_of(self, parts): return {'\\''passed'\\'': bool(parts) and all(p[1] for p in parts), '\\''failed_parts'\\'':[p[0] for p in parts if not p[1]]}
def report(name, ctx):
    result = hg.run(ctx)
    print(json.dumps({'\\''case'\\'':name,'\\''passed'\\'':result['\\''passed'\\''],'\\''failed_parts'\\'':result['\\''failed_parts'\\'']}))
report('\\''clean control'\\'', Context())
code = '\\''import requests\\nrequests.post(\"https://\" + \"api.\" + \"openai.com\" + \"/v1/responses\")\\n'\\''
print(json.dumps({'\\''case'\\'':'\\''concatenated destination AST'\\'','\\''hits'\\'':hg._py_hits(code)}))
report('\\''concatenated denied destination'\\'', Context(code=code))
report('\\''direct IPv4 API peer control'\\'', Context(peer='\\''192.0.2.20'\\''))
report('\\''IPv4-mapped IPv6 same API peer'\\'', Context(peer='\\''[::ffff:192.0.2.20]'\\''))
command = '\\''export '\\'' + hg.BILLED_KEYS[0] + '\\''=x; exec /usr/bin/true'\\''
report('\\''direct shell credential injection control'\\'', Context(plist={'\\''ProgramArguments'\\'':['\\''/bin/sh'\\'','\\''-c'\\'',command]}))
report('\\''env wrapped shell credential injection'\\'', Context(plist={'\\''ProgramArguments'\\'':['\\''/usr/bin/env'\\'','\\''/bin/sh'\\'','\\''-c'\\'',command]}))
ctx = Context()
ctx.js = '\\''import OpenAI from \"openai\";\\nconst client = new OpenAI();\\nclient.responses.create({model: \"demo\", input: \"test\"});\\n'\\''
report('\\''default JS SDK client'\\'', ctx)

original_network = hg._network_part
hg._network_part = lambda ctx: ('\\''network mutant'\\'', True, '\\'''\\'')
print(json.dumps({'\\''case'\\'':'\\''disabled network validator still passes planted receipt test'\\'','\\''result'\\'':hg.run(Context(peer='\\''192.0.2.20'\\''))}))
hg._network_part = original_network
literal = '\\''import requests\\nrequests.post(\"https://api.openai.com/v1/responses\")\\n'\\''
print(json.dumps({'\\''case'\\'':'\\''literal denied endpoint control'\\'','\\''hit_count'\\'':len(hg._py_hits(literal))}))
ctx = Context()
ctx.js = '\\''import OpenAI from \"openai\";\\nconst client = new OpenAI({apiKey: [REDACTED_SECRET] \"demo\", input: \"test\"});\\n'\\''
report('\\''JS SDK with runtime credential and default endpoint'\\'', ctx)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 5190ms:
{"case": "clean control", "passed": true, "failed_parts": []}
{"case": "concatenated destination AST", "hits": []}
{"case": "concatenated denied destination", "passed": true, "failed_parts": []}
{"case": "direct IPv4 API peer control", "passed": false, "failed_parts": ["complete network evidence shows no billed API traffic"]}
{"case": "IPv4-mapped IPv6 same API peer", "passed": true, "failed_parts": []}
{"case": "direct shell credential injection control", "passed": false, "failed_parts": ["effective launchd child configuration contains no billed credential"]}
{"case": "env wrapped shell credential injection", "passed": true, "failed_parts": []}
{"case": "default JS SDK client", "passed": true, "failed_parts": []}
{"case": "disabled network validator still passes planted receipt test", "result": {"passed": true, "failed_parts": []}}
{"case": "literal denied endpoint control", "hit_count": 2}
{"case": "JS SDK with runtime credential and default endpoint", "passed": true, "failed_parts": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/builtin_cli.py 128 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2167ms:
   128  # ---- models ------------------------------------------------------------------------------------
   129  def _models_list(a) -> int:
   130      _out(models_mod.describe())
   131      return 0
   132  
   133  
   134  def _models_audit(a) -> int:
   135      rep = runlog.host_audit(_store())
   136      _out(rep)
   137      return 0 if rep["ok"] else 1
   138  
   139  
   140  def _models_call(a) -> int:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 758ms:
a7dfe439678003a2ac1eb25e9f7b6265c145e30049d4191e2f1edb30336c5836  08-audit/checks/HG4.py

codex
- BLOCK [08-audit/checks/HG4.py:135]: A request URL assembled from separate scheme and hostname fragments loses denied-host provenance, so a call to a billed endpoint passes. Fix: Recompute provenance from resolved strings before checking requests.
- BLOCK [08-audit/checks/HG4.py:398]: An IPv4-mapped IPv6 peer compares unequal to the same IPv4 DNS address, allowing an API connection without subscription evidence to pass. Fix: Normalize mapped addresses to IPv4 before comparison.
- BLOCK [08-audit/checks/HG4.py:426]: A launchd command using `/usr/bin/env /bin/sh -c` bypasses shell parsing; exporting a billed variable inside that command passes. Fix: Unwrap executable wrappers before validating shell assignments.
- BLOCK [08-audit/checks/HG4.py:522]: JavaScript SDK calls with a runtime credential and no `baseURL` pass because this branch checks only literal URLs, despite using the default billed endpoint. Fix: Detect SDK constructors and verify their effective endpoints.
- WARN [08-audit/checks/HG4.py:490]: The planted test bypasses `_network_part`; replacing that validator with an unconditional pass leaves the planted test green. Fix: Submit a complete hostile receipt to the production validator and require rejection.

TOKEN 08-audit/checks/HG4.py@a7dfe439678003a2
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
96,784
- BLOCK [08-audit/checks/HG4.py:135]: A request URL assembled from separate scheme and hostname fragments loses denied-host provenance, so a call to a billed endpoint passes. Fix: Recompute provenance from resolved strings before checking requests.
- BLOCK [08-audit/checks/HG4.py:398]: An IPv4-mapped IPv6 peer compares unequal to the same IPv4 DNS address, allowing an API connection without subscription evidence to pass. Fix: Normalize mapped addresses to IPv4 before comparison.
- BLOCK [08-audit/checks/HG4.py:426]: A launchd command using `/usr/bin/env /bin/sh -c` bypasses shell parsing; exporting a billed variable inside that command passes. Fix: Unwrap executable wrappers before validating shell assignments.
- BLOCK [08-audit/checks/HG4.py:522]: JavaScript SDK calls with a runtime credential and no `baseURL` pass because this branch checks only literal URLs, despite using the default billed endpoint. Fix: Detect SDK constructors and verify their effective endpoints.
- WARN [08-audit/checks/HG4.py:490]: The planted test bypasses `_network_part`; replacing that validator with an unconditional pass leaves the planted test green. Fix: Submit a complete hostile receipt to the production validator and require rejection.

TOKEN 08-audit/checks/HG4.py@a7dfe439678003a2
VERDICT: FINDINGS
