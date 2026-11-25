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
session id: 01a1f90f-e8a4-70e0-8bf7-457a92188f81
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 03-pipelines/verify/__init__.py
- 03-pipelines/verify/astra.py
- 03-pipelines/verify/capmeasure.py
- 03-pipelines/verify/checklib.py
- 03-pipelines/verify/cli.py
- 03-pipelines/verify/codegate.py
- 03-pipelines/verify/ctx.py
- 03-pipelines/verify/daylib.py
- 03-pipelines/verify/decisions.py
- 03-pipelines/verify/disposition_migrations.py
- 03-pipelines/verify/findings.py
- 03-pipelines/verify/index.py
- 03-pipelines/verify/runner.py
- 03-pipelines/verify/vrubric.py
- 01-plan/RUBRIC.md
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read the verifier, rubric, tests, and tracked findings through the masking reader, verify any new defects against the code, and hash all 15 listed files.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../../../plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 9ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../../../plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'zs-agent-business|Marketing Engine|marketing-engine' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la . .. ../.. 03-pipelines/verify 08-audit 01-plan' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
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
 succeeded in 58ms:
.:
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
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 20 03:27 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools

../..:
total 0
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 02:42 .
drwxr-xr-x@ 59 zero-suminc.  staff  1888 Nov 20 01:06 ..
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 zab68-marketing-engine

01-plan:
total 680
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 20 03:07 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 20 03:27 ..
-rw-r--r--@  1 zero-suminc.  staff   5732 Nov 20 03:08 ACCEPTANCE-v2.md
-rw-r--r--@  1 zero-suminc.  staff  23161 Nov 20 03:44 RUBRIC.md
-rw-r--r--@  1 zero-suminc.  staff  59053 Nov 19 22:58 SPEC.md
-rw-r--r--@  1 zero-suminc.  staff  30516 Nov 19 02:25 WORKLIST.json
-rw-r--r--@  1 zero-suminc.  staff  39185 Nov 19 02:25 brief-astra.md
-rw-r--r--@  1 zero-suminc.  staff  39185 Nov 19 02:25 brief-fable.md
-rw-r--r--@  1 zero-suminc.  staff  59699 Nov 19 02:25 spec-astra.md
-rw-r--r--@  1 zero-suminc.  staff  75082 Nov 19 02:25 spec-fable.md

03-pipelines/verify:
total 472
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 20 05:02 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   3701 Nov 20 05:04 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 17 zero-suminc.  staff    544 Nov 20 05:05 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23669 Nov 20 04:29 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9505 Nov 20 05:03 cli.py
-rw-r--r--@  1 zero-suminc.  staff  18122 Nov 20 05:01 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  23018 Nov 20 05:04 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  24211 Nov 20 05:02 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16916 Nov 20 04:45 index.py
-rw-r--r--@  1 zero-suminc.  staff  21693 Nov 20 05:03 runner.py
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 05:01 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

08-audit:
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

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

exec
/bin/zsh -lc 'git status --short' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 10ms:
 M 03-pipelines/verify/PIPELINE.md
 M 03-pipelines/verify/astra.py
 M 03-pipelines/verify/cli.py
 M 03-pipelines/verify/ctx.py
 M 03-pipelines/verify/decisions.py
 M 03-pipelines/verify/runner.py
 M 03-pipelines/verify/tests/test_verifier_boundaries.py
 M 08-audit/checks/C4.py
 M 08-audit/checks/D8.py
 M 08-audit/checks/H2.py
 M 08-audit/checks/reviews/transcripts/t3-D1.md
?? 08-audit/checks/reviews/transcripts/core-t4.md
?? 08-audit/checks/reviews/transcripts/t3-D1.exit
?? 08-audit/checks/reviews/transcripts/t4-D5.md
?? 08-audit/checks/reviews/transcripts/t4-D6.md
?? 08-audit/checks/reviews/transcripts/t5-HG7.md
?? 08-audit/checks/reviews/transcripts/t6-C3.md
?? 08-audit/gate-tests/fixes/test_c4_idna_and_destinations.py
?? 08-audit/gate-tests/fixes/test_d8_indirect_and_masks.py

codex
I’m using the verification-before-completion skill to keep conclusions tied to code evidence. The worktree has active edits; I’ll leave them untouched and review the bytes currently on disk.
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
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests 08-audit/gate-tests 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 38ms:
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

 succeeded in 39ms:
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
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no billed `api.anthropic.com`/`api.openai.com` use and no billing key (subscription CLI traffic is allowed); (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine (bin, pipelines, agents, brand, templates, launchd, `09-mausbot`) depends on the pilot: no file names its state folder, ports 18899/18900, inert sink or `02-stack/openmausbot`. Production MausBot use (`09-mausbot`, `gate/mausbot.py`) is not the pilot; it is scored by its own rows and never counts toward K1. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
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
   146  | K OpenMausBot pilot | 2 | K1 2 |
   147  | **Total** | **100** | **Pass 98** |
   148  
   149  ## Where a human is the only way to score
   150  
   151  Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152  
   153  ## Mapping to the source specs
   154  
   155  | Merged row | Fable | Astra |
   156  |---|---|---|
   157  | A1-A4 | foundation criteria in A | R01 |
   158  | B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159  | C1-C4 | intel, plan, script criteria | R05, R06 |
   160  | D1-D8 | founder video criteria | R07-R09 |
   161  | E1-E4 | product film criteria | R10 |
   162  | F1-F2 | stills criteria | R10 |
   163  | G1-G2 | AEO and email criteria | R11, R12 |
   164  | H1-H2 | measure and learn criteria | R13 |
   165  | I1-I4 | judge and audit criteria | R14, R15 |
   166  | J1, K1 | ops criteria | optional experiment |

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'verify/|RUBRIC.md' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 71ms:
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

 succeeded in 91ms:
08-audit/findings.jsonl:249:{"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","sev
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:424:{"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","sour
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:523:{"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (com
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
08-audit/findings.jsonl:623:{"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
08-audit/findings.jsonl:624:{"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
08-audit/findings.jsonl:625:{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
08-audit/findings.jsonl:626:{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
08-audit/findings.jsonl:627:{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
08-audit/findings.jsonl:631:{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
08-audit/findings.jsonl:633:{"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
08-audit/findings.jsonl:634:{"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
08-audit/findings.jsonl:636:{"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
08-audit/findings.jsonl:641:{"file":"08-audit/checks/G1.py","fix":"G1 accepts only ticks that name Meagan. `verify/decisions.py` binds each claims.md with its tick column blank (`tickless`, `blank_tick_cells`, `file_hash`) for records G1-claims-aeo and I3-aeo, so the signed digest covers the claim text, evidence and agent verdict while her later ticks do not void it. 7 tests in `verify/tests/test_decision_ticks.py`.","id":"P

 succeeded in 261ms:
03-pipelines/verify/tests:
total 232
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 05:01 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 20 05:02 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 20 05:05 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15075 Nov 20 04:35 test_acceptance_core.py
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  16285 Nov 20 04:50 test_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff  13616 Nov 20 05:04 test_verifier_boundaries.py
-rw-r--r--@  1 zero-suminc.  staff  65161 Nov 20 04:31 test_verify.py

08-audit/gate-tests:
total 40
drwxr-xr-x@  14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@  11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 04:54 b1
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 20 02:12 b3
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@   1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@   1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 139 zero-suminc.  staff  4448 Nov 20 05:03 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

08-audit/gate-tests/fixes:
total 2896
drwxr-xr-x@ 139 zero-suminc.  staff   4448 Nov 20 05:03 .
drwxr-xr-x@  14 zero-suminc.  staff    448 Nov 20 03:25 ..
drwxr-xr-x@ 146 zero-suminc.  staff   4672 Nov 20 04:47 __pycache__
-rw-r--r--@   1 zero-suminc.  staff   3955 Nov 20 02:08 test_a3_discovery.py
-rw-r--r--@   1 zero-suminc.  staff  17994 Nov 20 04:50 test_a4_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5962 Nov 20 05:02 test_a4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   8857 Nov 20 00:57 test_b1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8994 Nov 20 03:54 test_b1_http_findings.py
-rw-r--r--@   1 zero-suminc.  staff   7543 Nov 20 03:37 test_b1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   2245 Nov 20 01:07 test_b5_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  15394 Nov 20 02:51 test_c1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5776 Nov 20 04:24 test_c1_graph_idna_xml.py
-rw-r--r--@   1 zero-suminc.  staff   7703 Nov 20 04:10 test_c1_keyword_and_fetch_regressions.py
-rw-r--r--@   1 zero-suminc.  staff  10238 Nov 20 03:20 test_c1_retained_evidence.py
-rw-r--r--@   1 zero-suminc.  staff   8861 Nov 20 03:08 test_c1_source_provenance.py
-rw-r--r--@   1 zero-suminc.  staff   9186 Nov 20 01:02 test_c2_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8226 Nov 20 03:48 test_c2_content_and_reviews.py
-rw-r--r--@   1 zero-suminc.  staff   5366 Nov 20 03:19 test_c2_spoken_and_cuts.py
-rw-r--r--@   1 zero-suminc.  staff   3191 Nov 20 02:58 test_c2_suite_isolation.py
-rw-r--r--@   1 zero-suminc.  staff   4753 Nov 20 04:05 test_c2_visible_text_and_evidence.py
-rw-r--r--@   1 zero-suminc.  staff   6187 Nov 20 02:44 test_c3_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   6823 Nov 20 04:35 test_c3_obscuration_columns_weekdays.py
-rw-r--r--@   1 zero-suminc.  staff   6000 Nov 20 04:21 test_c3_paint_consent_hours.py
-rw-r--r--@   1 zero-suminc.  staff   8371 Nov 20 04:09 test_c3_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   9542 Nov 20 04:05 test_c4_followup_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   6104 Nov 20 05:05 test_c4_idna_and_destinations.py
-rw-r--r--@   1 zero-suminc.  staff   4093 Nov 20 04:20 test_c4_painted_ranks.py
-rw-r--r--@   1 zero-suminc.  staff  13650 Nov 20 03:24 test_c4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   8550 Nov 20 03:02 test_d1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   6466 Nov 20 04:42 test_d2_audio_coverage.py
-rw-r--r--@   1 zero-suminc.  staff  15598 Nov 20 03:44 test_d2_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   3968 Nov 20 03:58 test_d2_tail_source_contract.py
-rw-r--r--@   1 zero-suminc.  staff  10812 Nov 20 03:37 test_d3_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8808 Nov 20 04:19 test_d3_runtime_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   4673 Nov 20 04:30 test_d3_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  11573 Nov 20 02:38 test_d4_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   4711 Nov 20 04:56 test_d4_hook_layout.py
-rw-r--r--@   1 zero-suminc.  staff   6993 Nov 20 03:24 test_d4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   6594 Nov 20 02:31 test_d5_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5802 Nov 20 04:53 test_d5_codec_loss.py
-rw-r--r--@   1 zero-suminc.  staff   8132 Nov 20 03:00 test_d5_sol_regressions.py
-rw-r--r--@   1 zero-suminc.  staff  28003 Nov 20 04:51 test_d6_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  10817 Nov 20 01:41 test_d7_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   9615 Nov 20 04:37 test_d7_fps_authorities.py
-rw-r--r--@   1 zero-suminc.  staff  14166 Nov 20 03:01 test_d7_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  14865 Nov 20 00:48 test_d8_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8082 Nov 20 05:05 test_d8_indirect_and_masks.py
-rw-r--r--@   1 zero-suminc.  staff  10161 Nov 20 04:10 test_d8_media_bindings.py
-rw-r--r--@   1 zero-suminc.  staff  10396 Nov 20 03:38 test_d8_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  17384 Nov 20 03:34 test_e1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   6314 Nov 20 03:54 test_e1_sol_timeline.py
-rw-r--r--@   1 zero-suminc.  staff   6971 Nov 20 04:42 test_e2_context_and_producers.py
-rw-r--r--@   1 zero-suminc.  staff  12864 Nov 20 00:45 test_e2_evidence.py
-rw-r--r--@   1 zero-suminc.  staff   1640 Nov 20 04:16 test_e2_percentage_disclaimers.py
-rw-r--r--@   1 zero-suminc.  staff   6654 Nov 20 04:09 test_e2_runtime.py
-rw-r--r--@   1 zero-suminc.  staff   9364 Nov 20 04:51 test_e2_selected_and_delivered.py
-rw-r--r--@   1 zero-suminc.  staff  10868 Nov 20 03:24 test_e2_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  30966 Nov 20 04:15 test_e3_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  13523 Nov 20 02:26 test_e4_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5934 Nov 20 03:00 test_e4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   9416 Nov 20 02:06 test_f1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8394 Nov 20 02:29 test_f1_carousel_panel.py
-rw-r--r--@   1 zero-suminc.  staff   4050 Nov 20 03:14 test_f1_embedded_text.py
-rw-r--r--@   1 zero-suminc.  staff   1968 Nov 20 02:15 test_f1_measurement_errors.py
-rw-r--r--@   1 zero-suminc.  staff   3662 Nov 20 02:42 test_f1_panel_order.py
-rw-r--r--@   1 zero-suminc.  staff   8129 Nov 20 02:41 test_f1_source_binding.py
-rw-r--r--@   1 zero-suminc.  staff   8824 Nov 20 01:22 test_f2_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   6365 Nov 20 02:16 test_f2_control_scope.py
-rw-r--r--@   1 zero-suminc.  staff   3847 Nov 20 01:44 test_f2_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   5772 Nov 20 02:04 test_f2_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  12099 Nov 20 00:53 test_g1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  11373 Nov 20 03:43 test_g1_rendered_facts.py
-rw-r--r--@   1 zero-suminc.  staff   7728 Nov 20 01:50 test_g1_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   6276 Nov 20 02:58 test_g1_schema_coverage.py
-rw-r--r--@   1 zero-suminc.  staff   9417 Nov 20 02:10 test_g1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   3062 Nov 20 04:26 test_g1_static_html.py
-rw-r--r--@   1 zero-suminc.  staff   5975 Nov 20 02:22 test_g1_text_coverage.py
-rw-r--r--@   1 zero-suminc.  staff   8400 Nov 20 01:18 test_g2_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  10149 Nov 20 02:00 test_g2_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   6314 Nov 20 03:25 test_g2_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   3711 Nov 20 03:04 test_g2_sol_optout_postal.py
-rw-r--r--@   1 zero-suminc.  staff   6574 Nov 20 04:18 test_h1_export_reconciliation.py
-rw-r--r--@   1 zero-suminc.  staff  12661 Nov 20 03:18 test_h1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   8401 Nov 20 03:49 test_h1_source_identity.py
-rw-r--r--@   1 zero-suminc.  staff   5118 Nov 20 01:37 test_h2_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   7153 Nov 20 02:41 test_h2_rendered_evidence.py
-rw-r--r--@   1 zero-suminc.  staff   6712 Nov 20 01:56 test_h2_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   8606 Nov 20 05:03 test_h2_snapshot_and_page_guards.py
-rw-r--r--@   1 zero-suminc.  staff   8102 Nov 20 02:16 test_h2_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  11190 Nov 20 03:37 test_hg1_destination_findings.py
-rw-r--r--@   1 zero-suminc.  staff  10097 Nov 20 03:52 test_hg1_request_config.py
-rw-r--r--@   1 zero-suminc.  staff   9346 Nov 20 01:57 test_hg1_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   6595 Nov 20 03:13 test_hg1_scan_findings.py
-rw-r--r--@   1 zero-suminc.  staff   6644 Nov 20 02:27 test_hg1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  21037 Nov 20 03:21 test_hg3_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   6904 Nov 20 03:50 test_hg3_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   9175 Nov 20 00:59 test_hg4_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   6561 Nov 20 01:45 test_hg4_findings.py
-rw-r--r--@   1 zero-suminc.  staff   7788 Nov 20 01:21 test_hg4_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   7616 Nov 20 04:35 test_hg4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  20570 Nov 20 02:51 test_hg5_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5606 Nov 20 03:54 test_hg5_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  20169 Nov 20 03:05 test_hg6_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   7540 Nov 20 04:43 test_hg6_scope_and_derivation.py
-rw-r--r--@   1 zero-suminc.  staff   3134 Nov 20 03:41 test_hg6_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   7110 Nov 20 04:07 test_hg6_video_lineage.py
-rw-r--r--@   1 zero-suminc.  staff   7596 Nov 20 01:02 test_hg7_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   5007 Nov 20 04:18 test_hg7_labels_and_speech.py
-rw-r--r--@   1 zero-suminc.  staff   5744 Nov 20 04:12 test_hg7_runtime.py
-rw-r--r--@   1 zero-suminc.  staff   6398 Nov 20 04:44 test_hg7_selected_run_and_prices.py
-rw-r--r--@   1 zero-suminc.  staff   8073 Nov 20 03:35 test_hg7_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   7396 Nov 20 02:02 test_hg8_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  11882 Nov 20 05:02 test_hg8_astra_rebuild.py
-rw-r--r--@   1 zero-suminc.  staff   9781 Nov 20 03:57 test_hg8_replay_context.py
-rw-r--r--@   1 zero-suminc.  staff   9685 Nov 20 02:21 test_hg8_replay_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   7083 Nov 20 02:44 test_hg8_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff   5000 Nov 20 02:20 test_hg9_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8674 Nov 20 04:38 test_hg9_finding_identity.py
-rw-r--r--@   1 zero-suminc.  staff  16781 Nov 20 03:59 test_hg9_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  16220 Nov 20 02:52 test_i1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   7807 Nov 20 04:30 test_i1_blind_links_and_drop_binding.py
-rw-r--r--@   1 zero-suminc.  staff  10425 Nov 20 04:18 test_i1_review_provenance.py
-rw-r--r--@   1 zero-suminc.  staff   9692 Nov 20 03:52 test_i1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  11611 Nov 20 02:31 test_i2_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8279 Nov 20 04:29 test_i2_carousel_directory.py
-rw-r--r--@   1 zero-suminc.  staff   5699 Nov 20 02:52 test_i2_inventory_modality.py
-rw-r--r--@   1 zero-suminc.  staff  10208 Nov 20 04:05 test_i2_sol_pairing.py
-rw-r--r--@   1 zero-suminc.  staff   5371 Nov 20 01:58 test_i3_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  11479 Nov 20 00:57 test_i4_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  12109 Nov 20 02:33 test_i4_review_regressions.py
-rw-r--r--@   1 zero-suminc.  staff   7962 Nov 20 02:54 test_i4_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  20864 Nov 20 01:41 test_j1_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff  13338 Nov 20 04:46 test_j1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  11420 Nov 20 04:49 test_k1_run_identity_and_pin.py
-rw-r--r--@   1 zero-suminc.  staff   6360 Nov 20 01:18 test_k1_sink_evidence.py
-rw-r--r--@   1 zero-suminc.  staff  13592 Nov 20 04:33 test_k1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  24109 Nov 19 03:35 test_p02_review_fixes.py
-rw-r--r--@   1 zero-suminc.  staff   2154 Nov 20 03:44 test_zab68_k1_scope.py
-rw-r--r--@   1 zero-suminc.  staff   4028 Nov 20 03:29 test_zab68_sol_release.py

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
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests:
__init__.py
__pycache__
test_acceptance_core.py
test_decision_ticks.py
test_review_regressions.py
test_verifier_boundaries.py
test_verify.py

08-audit/gate-tests/fixes:
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_a4_sol_findings.py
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
test_c4_idna_and_destinations.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_sol_findings.py
test_d2_audio_coverage.py
test_d2_sol_findings.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_runtime_regressions.py
test_d3_sol_findings.py
test_d4_acceptance.py
test_d4_hook_layout.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_codec_loss.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d7_acceptance.py
test_d7_fps_authorities.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_indirect_and_masks.py
test_d8_media_bindings.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_sol_timeline.py
test_e2_context_and_producers.py
test_e2_evidence.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_selected_and_delivered.py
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
test_h2_snapshot_and_page_guards.py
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
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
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
test_k1_run_identity_and_pin.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 37ms:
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

 succeeded in 48ms:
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
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no billed `api.anthropic.com`/`api.openai.com` use and no billing key (subscription CLI traffic is allowed); (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine (bin, pipelines, agents, brand, templates, launchd, `09-mausbot`) depends on the pilot: no file names its state folder, ports 18899/18900, inert sink or `02-stack/openmausbot`. Production MausBot use (`09-mausbot`, `gate/mausbot.py`) is not the pilot; it is scored by its own rows and never counts toward K1. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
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
   146  | K OpenMausBot pilot | 2 | K1 2 |
   147  | **Total** | **100** | **Pass 98** |
   148  
   149  ## Where a human is the only way to score
   150  
   151  Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152  
   153  ## Mapping to the source specs
   154  
   155  | Merged row | Fable | Astra |
   156  |---|---|---|
   157  | A1-A4 | foundation criteria in A | R01 |
   158  | B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159  | C1-C4 | intel, plan, script criteria | R05, R06 |
   160  | D1-D8 | founder video criteria | R07-R09 |
   161  | E1-E4 | product film criteria | R10 |
   162  | F1-F2 | stills criteria | R10 |
   163  | G1-G2 | AEO and email criteria | R11, R12 |
   164  | H1-H2 | measure and learn criteria | R13 |
   165  | I1-I4 | judge and audit criteria | R14, R15 |
   166  | J1, K1 | ops criteria | optional experiment |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\":\"(03-pipelines/verify/|01-plan/RUBRIC)' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 30ms:
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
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
08-audit/findings.jsonl:623:{"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
08-audit/findings.jsonl:624:{"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
08-audit/findings.jsonl:625:{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
08-audit/findings.jsonl:626:{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
08-audit/findings.jsonl:627:{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
08-audit/findings.jsonl:631:{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
08-audit/findings.jsonl:633:{"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
08-audit/findings.jsonl:634:{"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
08-audit/findings.jsonl:636:{"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"(?:03-pipelines/verify/|01-plan/RUBRIC))(?=.*\"status\":\"(?:open|tracked)\")' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 22ms:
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
   187      turn_id = None
   188      done = False
   189      meta_id = None
   190      try:
   191          with hits[0].open(encoding="utf-8") as fh:
   192              for ln in fh:
   193                  try:
   194                      r = json.loads(ln)
   195                  except ValueError:
   196                      continue
   197                  pl = r.get("payload") or {}
   198                  if r.get("type") == "session_meta":
   199                      meta_id = pl.get("id")
   200                  elif r.get("type") == "turn_context":
   201                      model = pl.get("model")
   202                      sandbox = (pl.get("sandbox_policy") or {}).get("type")
   203                      turn_id = pl.get("turn_id")
   204                      done, last = False, None     # a resumed turn cannot supply context for an earlier verdict
   205                  elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
   206                      if pl.get("turn_id") is not None and pl["turn_id"] != turn_id:
   207                          return False, "the stored completion does not belong to its review turn"
   208                      done = True
   209                      last = pl.get("last_agent_message")
   210                  elif r.get("type") == "event_msg" and pl.get("type") in ("task_started", "turn_aborted"):
   211                      model = sandbox = turn_id = last = None
   212                      done = False
   213      except OSError as exc:
   214          return False, f"the stored session cannot be read: {exc}"
   215      if meta_id != sid:
   216          return False, "the stored session id does not match the transcript"
   217      if model != model_expected or sandbox != "read-only":
   218          return False, f"the stored session ran {model!r} in {sandbox!r}, not {model_expected} read-only"
   219      if not done or not isinstance(last, str) or not last.strip():
   220          return False, "the stored session never completed with a final message"
   221      fin = _final(txt)[len("\ncodex\n"):]
   222      body, sep, tail = fin.partition("\ntokens used\n")
   223      body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
   224      tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
   225      if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
   226          return False, "the transcript's final message is not exactly the final message of the stored session"
   227      return True, "session authenticated"
   228  
   229  def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
   230      tp = _transcript_path(root, rec, field)
   231      if tp is None or not tp.is_file():
   232          return False, "no Sol transcript on file inside the repo"
   233      if sha256_file(tp) != rec.get(f"{field}_sha256"):
   234          return False, "the Sol transcript changed after the record was made"
   235      ex = tp.with_suffix(".exit")
   236      try:
   237          code = ex.read_text(encoding="utf-8").strip()
   238      except OSError:
   239          code = None
   240      if code != "0":
   241          return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   242      txt = tp.read_text(encoding="utf-8", errors="replace")
   243      head = txt[:4000]
   244      if f"model: {SOL_MODEL}" not in head:
   245          return False, f"the transcript header is not a {SOL_MODEL} session"
   246      if "sandbox: read-only" not in head:
   247          return False, "the transcript is not from a read-only review session"
   248      ok, why = _authenticate_session(txt, root)
   249      if not ok:
   250          return False, why
   251      if need_token is not None:
   252          fin = _final(txt)
   253          if not fin or need_token not in fin:
   254              return False, "Sol's final message does not name these exact bytes"
   255          if _FINDING_LINE.search(fin):
   256              return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   257          last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   258          if last[0] != "VERDICT: CLEAN":
   259              return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   260      return True, "transcript ok"
   261  
   262  
   263  def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   264      """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   265      tp = _transcript_path(root, rec)
   266      txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   267      i = txt.find("\ncodex\n")
   268      out = txt[i:] if i >= 0 else ""
   269      return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   270  
   271  
   272  def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   273      """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   274      root = Path(root)
   275      f = root / rel_file
   276      if not f.is_file():
   277          return Verdict(False, f"{rel_file} does not exist")
   278      rec = _load(root / REVIEWS / f"{rid}.json")
   279      if rec is None:
   280          return Verdict(False, f"no Sol review record for {rid}")
   281      sha = sha256_file(f)
   282      if rec.get("sha256") != sha:
   283          return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   284      if rec.get("path") != rel_file:
   285          return Verdict(False, "the record names a different file", rec)
   286      verdict = rec.get("verdict")
   287      if verdict == "clean":
   288          ok, why = _check_transcript(root, rec, token(rel_file, sha))
   289      elif verdict == "fixed-after-escalation":
   290          ok, why = _check_transcript(root, rec, None)
   291          if ok:
   292              ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript")
   293              why = f"confirmation review of the final bytes: {why}" if not ok else why
   294          if ok and not _names_file(root, rec, [rel_file]):
   295              ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   296          if ok:
   297              ids = rec.get("closed_findings") or []
   298              if not ids:
   299                  ok, why = False, "fixed-after-escalation record lists no findings"
   300              else:
   301                  ok, why = _closed(root, ids, [rel_file])
   302      else:
   303          ok, why = False, f"unknown verdict {verdict!r}"
   304      return Verdict(ok, why, rec)
   305  
   306  
   307  def check_core(root: Path) -> Verdict:
   308      root = Path(root)
   309      rec = _load(root / REVIEWS / "_core.json")
   310      if rec is None:
   311          return Verdict(False, "no Sol review record for the verifier core")
   312      now, files = core_sha(root)
   313      if rec.get("core_sha256") != now:
   314          changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   315          return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   316      verdict = rec.get("verdict")
   317      toks = [token(k, v) for k, v in files.items()]
   318  
   319      def names_all(field: str) -> tuple[bool, str]:
   320          ok, why = _check_transcript(root, rec, toks[0] if toks else "", field)
   321          if ok:
   322              tp = _transcript_path(root, rec, field)
   323              text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   324              missing = [t for t in toks if t not in text]
   325              if missing:
   326                  ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   327          return ok, why
   328  
   329      if verdict == "clean":
   330          ok, why = names_all("transcript")
   331      elif verdict == "fixed-after-escalation":
   332          members = list(files)
   333          ok, why = _check_transcript(root, rec, None)
   334          if ok:
   335              ok, why = names_all("confirm_transcript")
   336              why = f"confirmation review of the final bytes: {why}" if not ok else why
   337          if ok and not _names_file(root, rec, members):
   338              ok, why = False, "the Sol transcript names no verifier core file"
   339          if ok:
   340              ids = rec.get("closed_findings") or []
   341              ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   342      else:
   343          ok, why = False, f"unknown verdict {verdict!r}"
   344      return Verdict(ok, why, rec)
   345  
   346  
   347  def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   348                   closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
   349                   confirm_transcript_rel: str | None = None) -> Path:
   350      from _lib.atomic import atomic_write_json
   351      root = Path(root)
   352      sha = sha256_file(root / rel_file)
   353      tp = root / transcript_rel
   354      rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   355             "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   356             "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   357      if confirm_transcript_rel:
   358          rec["confirm_transcript"] = confirm_transcript_rel
   359          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   360      return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   361  
   362  
   363  def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   364                        reviewed_at: str | None = None, note: str = "", confirm_transcript_rel: str | None = None) -> Path:
   365      from _lib.atomic import atomic_write_json
   366      root = Path(root)
   367      digest, files = core_sha(root)
   368      tp = root / transcript_rel
   369      rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   370             "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   371             "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   372      if confirm_transcript_rel:
   373          rec["confirm_transcript"] = confirm_transcript_rel
   374          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   375      return atomic_write_json(root / REVIEWS / "_core.json", rec)

 succeeded in 38ms:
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

 succeeded in 214ms:
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/astra.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2ms:
     1  """Astra, the independent scorer (rubric I4).
     2  
     3  GPT Astra reads a separate, retained evidence snapshot and scores the rubric itself. It never sees the code verifier's answer:
     4    * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
     5    * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
     6    * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
     7    * the scorecard carries the digest of the outputs it read (`o_digest`), the rubric SHA-256 and a digest of the other
     8      evidence it was pointed at (`evidence_digest`), so a scorecard made for other bytes is stale and fails I4;
     9    * each section writes a receipt (launch digests, exit code) next to its transcript; `assemble` refuses a section whose
    10      receipt is missing, names other bytes or a non-zero exit, and `read` rebuilds the rows from the hashed transcripts.
    11  The model call is `codex exec -m gpt-6.2-astra` (rubric I4: GPT-6.2 Astra) on the subscription login: no billed API.
    12  """
    13  from __future__ import annotations
    14  
    15  import json
    16  import re
    17  import shutil
    18  import subprocess
    19  import tempfile
    20  import time
    21  from datetime import datetime, timezone
    22  from pathlib import Path
    23  from typing import Callable
    24  
    25  from _lib import envsafe, secrets_scan
    26  from _lib.atomic import atomic_write_bytes
    27  from _lib.hashing import sha256_file
    28  
    29  from . import index as idx, runner, vrubric
    30  
    31  MODEL = "gpt-6.2-astra"
    32  OUT = "08-audit/acceptance-01/astra-scorecard.md"
    33  TRANSCRIPTS = "08-audit/verify/astra"
    34  SELF = "I4"       # Astra does not score its own row
    35  SECTIONS = {
    36      "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    37      "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    38      "intel": ["C1", "C2", "C3", "C4"],
    39      "video-a": ["D1", "D2", "D3", "D4", "D5"],
    40      "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    41      "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    42      "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    43      "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
    44  }
    45  FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
    46               "A/scorecard.md", "verify/20", "08-audit/verify/")
    47  # a command that names any of these touched (or went looking for) a verifier output
    48  _FORBID_CMD = re.compile(r"08-audit/verify(?![\w-])|(?<![\w-])verify/20\d\d|score\.json|scorecard\.md|acceptance-01/checks(?![\w-])"
    49                           r"|(?<![\w./-])A/(?:checks|score\.json|scorecard\.md)")
    50  # a line of command output that starts with such a path: a recursive search or listing reached a verifier output
    51  _FORBID_OUT = re.compile(r"^(?:\S*/)?(?:\./)?(?:[\w.-]+/)*(?:score\.json|scorecard\.md)(?::|\s*$)"
    52                           r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?verify/20\d\d[^\s:]*(?::|\s*$)"
    53                           r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?acceptance-01/checks/[^\s:]+(?::|\s*$)")
    54  _CMD_END = re.compile(r"\n (?:succeeded|exited -?\d+|failed|declined|timed out)\b[^\n]*\n")
    55  _TURN = re.compile(r"\n(?:codex|thinking|user|exec)\n")
    56  STATUSES = ("pass", "fail", "waiting")
    57  # every place the prompt points Astra at besides O and the rubric (PROMPT lists them); a change anywhere here makes the
    58  # scorecard stale. Only defined generated outputs are left out (GENERATED_*): the verifier's own run folders and the review
    59  # files of this package, which are written after the scorecard they would otherwise invalidate.
    60  EVIDENCE_TREES = ("data", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "08-audit/gate-tests",
    61                    "08-audit/judge-runs", "08-audit/reviews", "08-audit/acceptance-01/blind", "08-audit/acceptance-01/openmausbot")
    62  GENERATED_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
    63  GENERATED_SUFFIX = (".pyc", ".lock", ".DS_Store")
    64  GENERATED_PREFIX = ("08-audit/reviews/P13-",)
    65  DECISIONS = "08-audit/acceptance-01/decisions.jsonl"
    66  PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. The current directory is a separate evidence snapshot.
    67  Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
    68  Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
    69  02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
    70  A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
    71  
    72  Rules.
    73  - Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
    74  - Judge from bytes you read yourself using ONLY I4's evidence reading protocol. Do not trust a summary file over the files it summarises. Do not write anything.
    75  - Every tool call must be exec_command with JSON arguments containing "shell": "/bin/sh", "login": false, and "workdir" equal to the absolute current snapshot directory shown in the session header. Do not run pwd, ls, find, shell composition, scripts, expansions, or commands outside that directory. If only the exec wrapper is available, use exactly text((await tools.exec_command(JSON_ARGUMENTS)).output); with the same JSON arguments.
    76  - Start with the literal command /bin/cat -- 01-plan/RUBRIC.md. Read text evidence with /bin/cat -- relative/file (complete UTF-8 files only), or jq '.' relative/file for complete JSON. Offline media metadata: ffprobe -v error -show_format -show_streams -of json relative/file. wc -l relative/file and jq field projections are allowed inspections but do not prove a complete supporting read. No other tools or commands are supported. Use one literal command per call, only snapshot evidence files, and output limits large enough to avoid truncation. Fully read every file you cite, including failing rows. Do not cite directories or globs.
    77  - You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason. Never type those file or folder names in any command, not even in a filter that skips them: a command that names one is counted as touching it. Skip them by looking only at the paths this prompt lists.
    78  - "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
    79  - Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
    80  - Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
    81  - For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
    82  
    83  Rows to score (id, points, the rubric text):
    84  {rows}
    85  
    86  Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
    87  {{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
    88  Include every row listed, once.
    89  """
    90  
    91  
    92  def utc() -> str:
    93      return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    94  
    95  
    96  def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    97      by = vrubric.by_id(rows)
    98      return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
    99                       for i in ids if i in by)
   100  
   101  
   102  def parse_answer(text: str) -> dict | None:
   103      """The last JSON object in a Codex transcript that has a `rows` list (decoded as JSON, so braces inside strings are fine)."""
   104      best = None
   105      dec = json.JSONDecoder()
   106      for m in re.finditer(r'\{\s*"rows"\s*:', text):
   107          try:
   108              d, _ = dec.raw_decode(text, m.start())
   109          except ValueError:
   110              continue
   111          if isinstance(d, dict) and isinstance(d.get("rows"), list):
   112              best = d
   113      return best
   114  
   115  
   116  def final_answer(transcript: str) -> str:
   117      """Everything after the last `codex` marker: the model's last message."""
   118      i = transcript.rfind("\ncodex\n")
   119      return transcript[i:] if i != -1 else transcript
   120  
   121  
   122  def independence(transcript_text: str) -> list[str]:
   123      """Commands in the transcript that touched a verifier output. Empty = independent.
   124  
   125      The whole command of each `exec` block counts (every line, not only the first), and so does its output: a recursive
   126      search or listing that printed a path to a verifier output touched it even when the command did not name it."""
   127      bad = []
   128      blocks = re.split(r"\n(?=exec\n)", transcript_text)
   129      for b in blocks[1:]:
   130          body = b[len("exec\n"):] if b.startswith("exec\n") else b
   131          m = _CMD_END.search("\n" + body)
   132          cmd = body[:m.start()] if m else body
   133          out = body[m.end() - 1:] if m else ""
   134          t = _TURN.search(out)
   135          out = out[:t.start()] if t else out
   136          one = " ".join(cmd.split())
   137          if _FORBID_CMD.search(cmd) or any(f in cmd for f in FORBIDDEN):
   138              bad.append(one[:200])
   139          elif any(_FORBID_OUT.search(ln) for ln in out.splitlines()):
   140              hit = next(ln for ln in out.splitlines() if _FORBID_OUT.search(ln))
   141              bad.append(f"{one[:140]} -> printed {hit.strip()[:60]}")
   142      return bad
   143  
   144  
   145  def _evidence_files(root: Path) -> list[Path]:
   146      root = Path(root)
   147      out = []
   148      for tree in EVIDENCE_TREES:
   149          base = root / tree
   150          if not base.is_dir():
   151              continue
   152          for q in sorted(base.rglob("*")):
   153              if not q.is_file() or q.is_symlink() or q.name.endswith(GENERATED_SUFFIX):
   154                  continue
   155              rel = q.relative_to(root).as_posix()
   156              if GENERATED_DIRS & set(q.relative_to(root).parts) or rel.startswith(GENERATED_PREFIX):
   157                  continue
   158              out.append(q)
   159      return out
   160  
   161  
   162  RUNLOG = "data/runs.jsonl"
   163  
   164  
   165  def runs_line_count(root: Path) -> int:
   166      q = Path(root) / RUNLOG
   167      return len(q.read_bytes().splitlines()) if q.is_file() else 0
   168  
   169  
   170  def evidence_digest(root: Path, runs_lines: int | None = None) -> str:
   171      """SHA-256 over all the evidence Astra is pointed at besides O and the rubric: every file under EVIDENCE_TREES (path and
   172      bytes, minus the defined generated outputs) and the signed `recorded` rows of decisions.jsonl (the outstanding rows are
   173      rewritten on every run). An absent tree is hashed as absent, so a tree that appears later changes the digest."""
   174      import hashlib
   175      root = Path(root)
   176      h = hashlib.sha256()
   177      for tree in EVIDENCE_TREES:
   178          h.update(b"tree:" + tree.encode() + (b":1\n" if (root / tree).is_dir() else b":0\n"))
   179      for q in _evidence_files(root):
   180          if q.relative_to(root).as_posix() == RUNLOG:
   181              continue                       # an append-only log that scheduled jobs extend; bound below by its first N lines
   182          h.update(q.relative_to(root).as_posix().encode() + b"\0" + sha256_file(q).encode() + b"\n")
   183      # data/runs.jsonl is append-only and the scheduled jobs (ops inbox, every 30 minutes) add lines while Astra reads. The digest binds
   184      # its first N lines (N = the count at launch, kept in the receipts and the scorecard): a later run may add lines, but an edited,
   185      # removed or reordered line, or a log shorter than N, changes the digest.
   186      rp = root / RUNLOG
   187      lines = rp.read_bytes().splitlines(keepends=True) if rp.is_file() else []
   188      n = len(lines) if runs_lines is None else int(runs_lines)
   189      if n > len(lines):
   190          h.update(b"runs:short\n")
   191      else:
   192          h.update(f"runs:{n}:".encode() + hashlib.sha256(b"".join(lines[:n])).hexdigest().encode() + b"\n")
   193      dp = root / DECISIONS
   194      if dp.is_file():
   195          for ln in dp.read_text(encoding="utf-8", errors="replace").splitlines():
   196              try:
   197                  r = json.loads(ln)
   198              except ValueError:
   199                  h.update(b"unparsed:" + ln.encode() + b"\n")
   200                  continue
   201              if isinstance(r, dict) and r.get("kind") == "recorded":
   202                  h.update(json.dumps(r, sort_keys=True).encode() + b"\n")
   203      return h.hexdigest()
   204  
   205  
   206  def _receipt_path(root: Path, name: str) -> Path:
   207      return Path(root) / TRANSCRIPTS / f"{name}.receipt.json"
   208  
   209  
   210  def _write_receipt(root: Path, name: str, rec: dict) -> None:
   211      atomic_write_bytes(_receipt_path(root, name), json.dumps(rec, sort_keys=True, indent=1).encode("utf-8"))
   212  
   213  
   214  def _read_receipt(root: Path, name: str) -> dict:
   215      try:
   216          d = json.loads(_receipt_path(root, name).read_text(encoding="utf-8"))
   217          return d if isinstance(d, dict) else {}
   218      except (OSError, ValueError):
   219          return {}
   220  
   221  
   222  def _evidence_ok(root: Path, ev: list[str]) -> list[str]:
   223      """The cited evidence paths that exist on disk (`O/` and `A/` shorthands and a `:line` suffix allowed)."""
   224      root = Path(root)
   225      ok = []
   226      for e in ev:
   227          q = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", e.strip().strip("`"))
   228          if q.startswith("O/"):
   229              q = "07-outputs/acceptance-01/" + q[2:]
   230          elif q.startswith("A/"):
   231              q = "08-audit/acceptance-01/" + q[2:]
   232          if not q or q.startswith("/") or ".." in Path(q).parts:
   233              continue
   234          if any(c in q for c in "*?["):
   235              if next(iter(root.glob(q)), None) is not None:
   236                  ok.append(e)
   237          elif (root / q).exists():
   238              ok.append(e)
   239      return ok
   240  
   241  
   242  def _rows_of(root: Path, name: str, ids: list[str], ans: dict, got: dict, problems: list[str]) -> None:
   243      """Validated rows of one section's answer into `got`. A row without a known status, two existing evidence paths and
   244      a reason is recorded as `invalid` (it earns 0) and named in `problems`."""
   245      for r in ans.get("rows") or []:
   246          if not isinstance(r, dict) or r.get("id") not in ids or r.get("id") in got:
   247              continue
   248          status = str(r.get("status", "")).strip().lower()
   249          ev_raw = r.get("evidence")
   250          ev = [str(e) for e in ev_raw][:8] if isinstance(ev_raw, list) else []
   251          reason = str(r.get("reason") or "").strip()
   252          why = []
   253          if status not in STATUSES:
   254              why.append(f"status {status!r}")
   255          if len(_evidence_ok(root, ev)) < 2:
   256              why.append(f"fewer than two evidence paths that exist ({ev[:3]})")
   257          if len(reason) < 12:
   258              why.append("no reason")
   259          if why:
   260              problems.append(f"{name}: row {r['id']} invalid: {'; '.join(why)}")
   261              status = "invalid"
   262          got[r["id"]] = {"status": status, "evidence": ev, "reason": reason[:700], "section": name}
   263  
   264  
   265  def scrub_transcript(path: Path) -> int:
   266      """Replace secret-like text and number runs that pass the card check (a row-count table can match by chance) in a finished
   267      transcript with a marker, so the repo's secret scan stays clean. Returns the number of changed bytes."""
   268      try:
   269          raw = path.read_text(encoding="utf-8", errors="replace")
   270      except OSError:
   271          return 0
   272      text = secrets_scan.redact(raw)          # the repo's own redaction: key shapes, assigned values (quoted or not), bearer tokens, cards
   273      for _ in range(3):                        # a second pass catches a value that only became visible once another was removed
   274          if not secrets_scan.scan_text(text):
   275              break
   276          text = secrets_scan.redact(text)
   277      if text != raw:
   278          path.write_text(text, encoding="utf-8")
   279      return abs(len(text) - len(raw))
   280  
   281  
   282  def snapshot_source(root: Path, rel: str) -> Path:
   283      """Resolve only the registered asset directory; evidence files and all other parents must be link-free."""
   284      from _lib.assets import index_path
   285      src = Path(root) / rel
   286      if src == index_path(Path(root)):
   287          src = src.parent.resolve() / src.name
   288      if src.resolve() != src or not src.is_file():
   289          raise ValueError(f"snapshot evidence is linked or missing: {rel}")
   290      return src
   291  
   292  
   293  def authenticate_snapshot(root: Path, cwd: Path) -> tuple[Path, dict]:
   294      """I4's snapshot policy, shared with its launcher, including the registered asset source."""
   295      root, base = Path(root).resolve(), Path(cwd).resolve()
   296      if base.is_relative_to(root) or root.is_relative_to(base):
   297          raise ValueError("session needs a separate allowlisted evidence snapshot")
   298      mp = base / "evidence-snapshot.json"
   299      if not mp.is_file() or mp.is_symlink():
   300          raise ValueError("no evidence snapshot manifest")
   301      manifest = json.loads(mp.read_text(encoding="utf-8"))
   302      files = manifest.get("files")
   303      if manifest.get("schema") != "astra-evidence-v1" or not isinstance(files, dict) or "01-plan/RUBRIC.md" not in files:
   304          raise ValueError("invalid evidence snapshot manifest")
   305      actual = set()
   306      for p in base.rglob("*"):
   307          if p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1):
   308              raise ValueError("evidence snapshot contains a link")
   309          if p.is_file() and p != mp:
   310              actual.add(p.relative_to(base).as_posix())
   311      if actual != set(files):
   312          raise ValueError("evidence snapshot has missing or unlisted files")
   313      for rel, sha in files.items():
   314          canonical = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", str(rel).strip().strip("`"))
   315          if not rel or canonical != rel or Path(rel).is_absolute() or ".." in Path(rel).parts or Path(rel).as_posix() != rel:
   316              raise ValueError("noncanonical snapshot path")
   317          allowed = rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore", "assets/INDEX.json", DECISIONS)
   318          allowed |= any(rel.startswith(tree + "/") for tree in (*EVIDENCE_TREES, "07-outputs/acceptance-01"))
   319          denied = bool(set(Path(rel).parts) & (GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"}))
   320          denied |= rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
   321          if not allowed or denied or rel.startswith(GENERATED_PREFIX) or rel.endswith(GENERATED_SUFFIX):
   322              raise ValueError("snapshot contains evidence outside the allowlist")
   323          src, copy = snapshot_source(root, rel), base / rel
   324          if sha256_file(copy) != sha:
   325              raise ValueError("snapshot evidence changed")
   326          if rel == RUNLOG:
   327              raw = copy.read_bytes()
   328              equal = raw == b"".join(src.read_bytes().splitlines(keepends=True)[:len(raw.splitlines())])
   329          else:
   330              equal = sha256_file(src) == sha
   331          if not equal:
   332              raise ValueError("snapshot evidence differs from the repository bytes")
   333      return base, files
   334  
   335  
   336  def evidence_snapshot(root: Path) -> Path:
   337      """Copy only I4-allowlisted evidence, without links or verifier answers, and retain it for session authentication."""
   338      root = Path(root).resolve()
   339      base = Path(tempfile.mkdtemp(prefix="astra-evidence-")).resolve()
   340      try:
   341          if base.is_relative_to(root) or root.is_relative_to(base):
   342              raise ValueError("Astra evidence snapshot must be separate from the repository")
   343          sources = set(_evidence_files(root))
   344          sources.update(idx.o_files(root / "07-outputs" / "acceptance-01"))
   345          sources.update(root / rel for rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore",
   346                                                 "assets/INDEX.json", DECISIONS) if (root / rel).is_file())
   347          files = {}
   348          for src in sorted(sources):
   349              rel = src.relative_to(root).as_posix()
   350              if (set(Path(rel).parts) & (GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"})
   351                      or rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
   352                      or rel.startswith(GENERATED_PREFIX) or rel.endswith(GENERATED_SUFFIX)):
   353                  continue
   354              src = snapshot_source(root, rel)
   355              dest = base / rel
   356              dest.parent.mkdir(parents=True, exist_ok=True)
   357              shutil.copyfile(src, dest)
   358              files[rel] = sha256_file(dest)
   359          if "01-plan/RUBRIC.md" not in files:
   360              raise ValueError("snapshot needs the rubric")
   361          atomic_write_bytes(base / "evidence-snapshot.json", json.dumps({"schema": "astra-evidence-v1", "files": files},
   362                                                                       sort_keys=True, indent=1).encode("utf-8"))
   363          return base
   364      except BaseException:
   365          shutil.rmtree(base)
   366          raise
   367  
   368  
   369  def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000,
   370                  receipt: dict | None = None) -> subprocess.Popen:
   371      root = Path(root)
   372      d = root / TRANSCRIPTS
   373      d.mkdir(parents=True, exist_ok=True)
   374      snapshot = Path(receipt["snapshot"]) if receipt and receipt.get("snapshot") else evidence_snapshot(root)
   375      prompt = PROMPT.format(rows=_rows_text(rows, ids))
   376      _write_receipt(root, name, dict(receipt or {}, section=name, model=MODEL, snapshot=str(snapshot), started_at=utc(), exit=None))
   377      env = envsafe.tool_env()
   378      with open(d / f"{name}.md", "wb") as out:
   379          return subprocess.Popen(["codex", "exec", "--skip-git-repo-check", "--ignore-user-config",
   380                                   "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-c", "service_tier=priority",
   381                                   "-c", "project_doc_max_bytes=0", "-c", 'developer_instructions=""',
   382                                   "-s", "read-only", "-C", str(snapshot), prompt],
   383                                  stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(snapshot), env=env)
   384  
   385  
   386  def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   387      root = Path(root)
   388      with runner._take_run_lock(root):
   389          rows = vrubric.load(root)
   390          digest = idx.digest_of_outputs(root)
   391          n_runs = runs_line_count(root)
   392          launch = {"o_digest": digest, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "runs_lines": n_runs,
   393                    "evidence_digest": evidence_digest(root, n_runs), "snapshot": str(evidence_snapshot(root))}
   394          gone = runner.clear_outputs(root)
   395          say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   396          names = [n for n in SECTIONS if not only or n in only]
   397          running: dict[str, subprocess.Popen] = {}
   398          queue = list(names)
   399          results: dict[str, int] = {}
   400          t0 = time.time()
   401          try:
   402              while queue or running:
   403                  while queue and len(running) < parallel:
   404                      n = queue.pop(0)
   405                      say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   406                      running[n] = run_section(root, n, SECTIONS[n], rows, receipt=launch)
   407                  for n, p in list(running.items()):
   408                      if p.poll() is not None:
   409                          results[n] = p.returncode
   410                          running.pop(n)
   411                          scrub_transcript(root / TRANSCRIPTS / f"{n}.md")
   412                          _write_receipt(root, n, dict(_read_receipt(root, n), exit=p.returncode, finished_at=utc()))
   413                          say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   414                  time.sleep(3)
   415              return assemble(root, rows, digest, results)
   416          finally:
   417              for p in running.values():
   418                  if p.poll() is None:
   419                      p.terminate()
   420                  try:
   421                      p.wait(timeout=10)
   422                  except subprocess.TimeoutExpired:
   423                      p.kill()
   424                      p.wait()
   425  
   426  
   427  def _cell(t: str) -> str:
   428      return " ".join(str(t).replace("|", "/").replace("`", "'").split())
   429  
   430  
   431  def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   432      root = Path(root)
   433      by = vrubric.by_id(rows)
   434      got: dict[str, dict] = {}
   435      tx: dict[str, dict] = {}
   436      problems: list[str] = []
   437      rubric_sha = sha256_file(root / "01-plan" / "RUBRIC.md")
   438      launched = {_read_receipt(root, n).get("runs_lines") for n in SECTIONS}
   439      if len(launched) > 1:
   440          problems.append(f"the sections were launched on different run logs (lines {sorted(str(x) for x in launched)})")
   441      n_runs = next(iter(launched)) if len(launched) == 1 else None
   442      n_runs = n_runs if isinstance(n_runs, int) and not isinstance(n_runs, bool) else None
   443      ev_digest = evidence_digest(root, n_runs)
   444      for name, ids in SECTIONS.items():
   445          p = root / TRANSCRIPTS / f"{name}.md"
   446          if not p.is_file():
   447              problems.append(f"{name}: no transcript")
   448              continue
   449          text = p.read_text(encoding="utf-8", errors="replace")
   450          bad = independence(text)
   451          rc = _read_receipt(root, name)
   452          ex = (exits or {}).get(name, rc.get("exit"))
   453          tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   454                      "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": ex,
   455                      "receipt": rc}
   456          if not tx[name]["model_ok"]:
   457              problems.append(f"{name}: the transcript header is not a {MODEL} session")
   458          if not tx[name]["read_only"]:
   459              problems.append(f"{name}: the transcript is not a read-only session")
   460          if bad:
   461              problems.append(f"{name}: touched a verifier output: {bad[:2]}")
   462          if ex != 0:
   463              problems.append(f"{name}: exit {ex} (a section needs a recorded exit 0)")
   464          if rc.get("o_digest") != digest or rc.get("rubric_sha256") != rubric_sha or rc.get("evidence_digest") != ev_digest:
   465              problems.append(f"{name}: the transcript was made for other bytes (its receipt names other outputs, rubric or evidence)")
   466          ans = parse_answer(final_answer(text))
   467          if not ans:
   468              problems.append(f"{name}: no JSON answer")
   469              continue
   470          _rows_of(root, name, ids, ans, got, problems)
   471      missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   472      earned = 0
   473      lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   474      for r in rows:
   475          if r.id == SELF:
   476              lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
   477              continue
   478          g = got.get(r.id)
   479          if not g:
   480              lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
   481              continue
   482          pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
   483          earned += pts
   484          lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {_cell(g['reason'])} | "
   485                       f"{', '.join('`' + _cell(e) + '`' for e in g['evidence'][:4])} |")
   486      data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
   487              "rubric_sha256": rubric_sha, "evidence_digest": ev_digest, "runs_lines": n_runs, "rows": got, "transcripts": tx, "missing": missing,
   488              "problems": problems, "earned_excluding_I4": earned}
   489      md = [f"# Astra scorecard", "",
   490            f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
   491            f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
   492            f"and the transcripts were scanned for any command that touched them: "
   493            f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
   494            f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
   495           ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
   496      atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
   497      return 0 if not missing and not problems else 1
   498  
   499  
   500  def read(root: Path) -> dict | None:
   501      """The scorecard's data block (the last ```json fence with schema astra-v1), checked against the bytes: the rows are
   502      rebuilt from the hashed transcripts, and any difference, a stale evidence digest or a changed transcript is added to
   503      `problems` (which I4 requires empty). The rebuilt rows replace the block's own."""
   504      root = Path(root)
   505      p = root / OUT
   506      if not p.is_file():
   507          return None
   508      data = None
   509      for m in re.finditer(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S):
   510          try:
   511              d = json.loads(m.group(1))
   512          except ValueError:
   513              continue
   514          if isinstance(d, dict) and d.get("schema") == "astra-v1":
   515              data = d
   516      if data is None:
   517          return None
   518      problems = list(data.get("problems") or [])
   519      if data.get("evidence_digest") != evidence_digest(root, data.get("runs_lines")):
   520          problems.append("stale: the evidence (rehearsal data, blind panels, judge runs, gate tests, signed records) changed since the scorecard")
   521      rebuilt: dict[str, dict] = {}
   522      sink: list[str] = []
   523      for name, ids in SECTIONS.items():
   524          t = (data.get("transcripts") or {}).get(name) or {}
   525          tp = root / TRANSCRIPTS / f"{name}.md"
   526          if t.get("path") != f"{TRANSCRIPTS}/{name}.md" or not tp.is_file() or sha256_file(tp) != t.get("sha256"):
   527              problems.append(f"{name}: transcript missing or changed since the scorecard")
   528              continue
   529          ans = parse_answer(final_answer(tp.read_text(encoding="utf-8", errors="replace")))
   530          if ans:
   531              _rows_of(root, name, ids, ans, rebuilt, sink)
   532      stated = {k: (v or {}).get("status") for k, v in (data.get("rows") or {}).items()}
   533      if stated != {k: v["status"] for k, v in rebuilt.items()}:
   534          diff = sorted(k for k in set(stated) | set(rebuilt) if stated.get(k) != (rebuilt.get(k) or {}).get("status"))
   535          problems.append(f"the data block's rows differ from the transcripts: {diff[:8]}")
   536      data["rows"] = rebuilt
   537      data["problems"] = problems
   538      return data
   539  
   540  
   541  def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
   542      """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.
   543  
   544      A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
   545      earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
   546      record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
   547      got = (data or {}).get("rows", {})
   548      out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
   549      for r in rows:
   550          if r.id == SELF:
   551              continue
   552          rec = results.get(r.id) or {}
   553          a = got.get(r.id) or {}
   554          a_pass = a.get("status") == "pass"
   555          a_pts = r.weight if a_pass and r.kind == "row" else 0
   556          c_pass = bool(rec.get("passed"))
   557          c_pts = int(rec.get("points") or 0)
   558          out["rows"] += 1
   559          out["code"] += c_pts
   560          out["astra"] += a_pts
   561          if c_pass and not a_pass:
   562              out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
   563          if c_pass != a_pass or c_pts != a_pts:
   564              if rec.get("waiting_on_person"):
   565                  why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
   566              elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
   567                  why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
   568              elif rec.get("blocker"):
   569                  why = f"code: {str(rec.get('blocker'))[:200]}"
   570              elif not rec:
   571                  why = ""
   572              else:
   573                  why = "code: no blocker recorded"
   574              ar = str(a.get("reason") or "").strip()
   575              d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
   576              out["differences"].append(d)
   577              if not why or not ar or why.endswith("no blocker recorded"):
   578                  out["unexplained"].append(r.id)
   579      return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"(?:03-pipelines/verify/|01-plan/RUBRIC))(?=.*\"status\":\"(?:open|tracked)\")' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 160ms:
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so

codex
The scoring and CODE-gate paths have checks for empty results, non-boolean passes, stale hashes, and unauthenticated review transcripts. I’m now tracing evidence freshness, human records, and media measurements for gaps those checks may miss.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/capmeasure.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3ms:
     1  """Independent caption measurements for the Day 1 renders (RUBRIC D3). The verifier reads the final video and captions.vtt
     2  itself; it does not take the pack's qc.json `pass` fields on trust (a producer can edit them). It measures, from the
     3  video bytes:
     4    - safe zone: the caption text box of each sampled frame lies inside the caption band;
     5    - font size: the tallest one-line caption is 56 px or more at 1080 wide;
     6    - contrast: caption text (5th-percentile luminance of its pixels) against the 95th-percentile background luminance
     7      around the box is 4.5:1 or better (WCAG ratio);
     8    - timing: each caption cue that follows a pause starts within 200 ms of the first voiced audio frame after the pause
     9      (median 80 ms or less), measured on a 10 ms loudness curve of the render's own audio.
    10  Frames and audio are decoded with ffmpeg, once per version, into a temporary folder that is removed afterwards."""
    11  from __future__ import annotations
    12  
    13  import difflib
    14  import re
    15  import shutil
    16  import statistics
    17  from pathlib import Path
    18  
    19  import numpy as np
    20  from PIL import Image
    21  
    22  from . import checklib
    23  
    24  BAND = (120, 780, 1000, 1248)      # x0, x1, y0, y1 of the caption band at 1080x1920 (the pinned safe zone)
    25  BAND_TOL = 6                       # px of anti-aliasing slack on the box edge
    26  MIN_FONT_PX = 56
    27  MIN_CONTRAST = 4.5
    28  TEXT_LUM = 0.20                    # relative luminance above which a pixel in the band counts as caption ink
    29  MAX_FRAMES = 24
    30  BELOW_BAND = 220                   # px under the band that are scanned too: a second caption line there is ink outside the band
    31  OCR_READ, OCR_SHARE = 0.7, 0.85    # a chunk reads back at 70% or better; 85% of the sampled chunks must, and none with stray text
    32  OCR_STRAY = 10                     # letters read beyond the cue: more than this is another chunk's text still on screen (the hook headline
    33                                     # that overlaps the band's top edge adds 5 to 8 letters on the real packs, so it is not stray)
    34  TESS = shutil.which("tesseract") or "/opt/homebrew/bin/tesseract"
    35  ONSET_P95_S, ONSET_MEDIAN_S = 0.200, 0.080
    36  
    37  
    38  def _lin(c: np.ndarray) -> np.ndarray:
    39      return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    40  
    41  
    42  def lum(img: np.ndarray) -> np.ndarray:
    43      a = img.astype(np.float64) / 255.0
    44      return 0.2126 * _lin(a[..., 0]) + 0.7152 * _lin(a[..., 1]) + 0.0722 * _lin(a[..., 2])
    45  
    46  
    47  def _dilate(m: np.ndarray, r: int) -> np.ndarray:
    48      out = m.copy()
    49      for dy in range(-r, r + 1):
    50          for dx in range(-r, r + 1):
    51              if dy or dx:
    52                  out |= np.roll(np.roll(m, dy, axis=0), dx, axis=1)
    53      return out
    54  
    55  
    56  def box_stats(L: np.ndarray) -> dict | None:
    57      """Caption ink box, one-line height, row groups and contrast in one frame's luminance plane (1920x1080)."""
    58      y0, y1 = BAND[2], BAND[3] + BELOW_BAND
    59      band = L[y0:y1]
    60      mask = band > TEXT_LUM
    61      if int(mask.sum()) < 300:
    62          return None
    63      ys, xs = np.nonzero(mask)
    64      box = (int(xs.min()), int(ys.min()) + y0, int(xs.max()), int(ys.max()) + y0)
    65      rows = mask.sum(axis=1) > 2
    66      groups, start = 0, None
    67      for i, r in enumerate(list(rows) + [False]):
    68          if r and start is None:
    69              start = i
    70          if not r and start is not None:
    71              groups += 1 if (i - start) >= 8 else 0
    72              start = None
    73      px = max(8, 24)
    74      x0, x1 = max(0, box[0] - px), min(L.shape[1], box[2] + px)
    75      ya, yb = max(0, box[1] - px), min(L.shape[0], box[3] + px)
    76      region = L[ya:yb, x0:x1]
    77      ink = _dilate(region > TEXT_LUM, 4)          # anti-aliased glyph edges are not background
    78      bg = region[~ink]
    79      fg = L[box[1]:box[3] + 1, box[0]:box[2] + 1]
    80      fg = fg[fg > TEXT_LUM]
    81      if bg.size < 50 or fg.size < 50:
    82          return None
    83      bg95, fg5 = float(np.percentile(bg, 95)), float(np.percentile(fg, 5))
    84      return {"box": box, "height": box[3] - box[1] + 1, "rows": groups, "contrast": (fg5 + 0.05) / (bg95 + 0.05)}
    85  
    86  
    87  _TS = r"(?:(\d+):)?(\d\d):(\d\d\.\d+)"
    88  
    89  
    90  def _secs(h, m, sec) -> float:
    91      return int(h or 0) * 3600 + int(m) * 60 + float(sec)
    92  
    93  
    94  def cue_texts(vtt: str) -> list[tuple[float, float, str]]:
    95      """Every cue of a WebVTT file as (start, end, text). The hour field is optional (`00:01.500` is a valid timestamp)."""
    96      out = []
    97      for m in re.finditer(rf"^[ \t]*{_TS}\s+-->\s+{_TS}[^\n]*\n((?:(?!\s*\n).*\n?)*)", vtt, re.M):
    98          out.append((_secs(*m.group(1, 2, 3)), _secs(*m.group(4, 5, 6)), " ".join(m.group(7).split())))
    99      return out
   100  
   101  
   102  def cues(vtt: str) -> list[tuple[float, float]]:
   103      return [(a, b) for a, b, _t in cue_texts(vtt)]
   104  
   105  
   106  def loudness_curve(raw: bytes) -> np.ndarray:
   107      """RMS in dBFS of each 10 ms block of 16 kHz mono 16-bit audio."""
   108      x = np.frombuffer(raw[: len(raw) // 2 * 2], dtype="<i2").astype(np.float64) / 32768.0
   109      n = len(x) // 160
   110      if n == 0:
   111          return np.array([])
   112      blocks = x[: n * 160].reshape(n, 160)
   113      return 20 * np.log10(np.sqrt((blocks ** 2).mean(axis=1)) + 1e-9)
   114  
   115  
   116  def onset_offsets(cs: list[tuple[float, float]], db: np.ndarray) -> list[float]:
   117      """For each cue that starts after at least 150 ms of silence: its start minus the first voiced block at or after
   118      that pause begins (seconds, signed). The voiced level is 20 dB under the file's loud level (95th percentile)."""
   119      if db.size == 0:
   120          return []
   121      thr = float(np.percentile(db, 95)) - 20.0
   122      voiced = db > thr
   123      out = []
   124      for a, _b in cs:
   125          i = int(round(a * 100))
   126          if i >= len(voiced):
   127              continue
   128          lo = max(0, i - 15)
   129          if voiced[lo:i].any():           # speech runs into the cue start: no pause to measure against
   130              continue
   131          j = i - 15 if i - 15 >= 0 else 0
   132          k = next((x for x in range(max(j, 0), min(len(voiced), i + 60)) if voiced[x]), None)
   133          if k is not None:
   134              out.append(a - k / 100.0)
   135      return out
   136  
   137  
   138  def _squash(t: str) -> str:
   139      return re.sub(r"[^a-z0-9]", "", (t or "").lower())
   140  
   141  
   142  def _ocr(ctx, img, png: Path, want: str, t: float, box) -> dict:
   143      """Read the caption band of one frame with tesseract and score it against the cue's own text (1.0 = the same letters).
   144      `extra` is the number of letters read beyond the cue: text of another chunk still on screen shows up there."""
   145      if box is None:                                              # no caption ink at all: nothing to read
   146          return {"t": t, "want": want, "got": "", "score": 0.0, "extra": 0}
   147      x0, y0, x1, y1 = max(0, box[0] - 30), max(0, box[1] - 30), min(img.shape[1], box[2] + 30), min(img.shape[0], box[3] + 30)
   148      crop = Image.fromarray(img[y0:y1, x0:x1]).convert("L")
   149      crop = crop.resize((crop.width * 2, crop.height * 2))
   150      crop.save(png)
   151      r = ctx.sh([TESS, str(png), "-", "--psm", "6"], timeout=60, cache=False)
   152      if not r.ok:
   153          return {"t": t, "want": want, "got": "", "score": None, "extra": 0}
   154      got, w = _squash(r.out), _squash(want)
   155      score = difflib.SequenceMatcher(None, got, w).ratio() if got and w else 0.0
   156      return {"t": t, "want": want, "got": got[:60], "score": score, "extra": len(got) - len(w)}
   157  
   158  
   159  def measure(ctx, v: str, rel_final: str, rel_vtt: str) -> dict:
   160      """Measure one version. Returns {ok, why, frames, ...}; `ok` is False with `why` when anything could not be measured."""
   161      ct = cue_texts(ctx.text(rel_vtt))
   162      cs = [(a, b) for a, b, _t in ct]
   163      if not cs:
   164          return {"ok": False, "why": "no cue in captions.vtt"}
   165      pick = ct if len(ct) <= MAX_FRAMES else [ct[int(i * (len(ct) - 1) / (MAX_FRAMES - 1))] for i in range(MAX_FRAMES)]
   166      tmp = checklib.tempdir("capmeasure-")
   167      try:
   168          final = str(ctx.path(rel_final))
   169          frames, outside, none, reads = [], [], [], []
   170          for n, (a, b, want) in enumerate(pick):
   171              png = tmp / f"f{n}.png"
   172              r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{(a + b) / 2:.3f}", "-i", final, "-frames:v", "1", str(png)],
   173                         timeout=60, cache=False)
   174              if not r.ok or not png.is_file():
   175                  return {"ok": False, "why": f"could not decode a frame at {(a + b) / 2:.2f}s"}
   176              img = np.asarray(Image.open(png).convert("RGB"))
   177              if img.shape[:2] != (1920, 1080):
   178                  return {"ok": False, "why": f"frame size {img.shape[1]}x{img.shape[0]}, not 1080x1920"}
   179              st = box_stats(lum(img))
   180              reads.append(_ocr(ctx, img, tmp / f"o{n}.png", want, round((a + b) / 2, 2), st["box"] if st else None))
   181              if st is None:
   182                  none.append(round((a + b) / 2, 2))
   183                  continue
   184              x0, y0, x1, y1 = st["box"]
   185              if x0 < BAND[0] - BAND_TOL or x1 > BAND[1] + BAND_TOL or y0 < BAND[2] - BAND_TOL or y1 > BAND[3] + BAND_TOL:
   186                  outside.append((round((a + b) / 2, 2), st["box"]))
   187              frames.append(st)
   188          raw = tmp / "a.raw"
   189          ar = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", final, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", str(raw)],
   190                      timeout=120, cache=False)
   191          if not ar.ok or not raw.is_file():
   192              return {"ok": False, "why": "could not decode the audio"}
   193          offs = onset_offsets(cs, loudness_curve(raw.read_bytes()))
   194      finally:
   195          checklib.rmtree(tmp)
   196      one = [f["height"] for f in frames if f["rows"] == 1]
   197      three = [f for f in frames if f["rows"] > 2]
   198      worst = min((f["contrast"] for f in frames), default=0.0)
   199      ab = sorted(abs(o) for o in offs)
   200      p95 = ab[min(len(ab) - 1, int(0.95 * len(ab)))] if ab else None
   201      med = statistics.median(ab) if ab else None
   202      res = {
   203          "ok": True, "frames": len(frames), "no_caption_frames": none, "outside": outside, "tallest_one_line": max(one) if one else 0,
   204          "worst_contrast": round(worst, 2), "onsets": len(ab), "onset_median": med, "onset_p95": p95,
   205      }
   206      res["max_rows"] = max((f["rows"] for f in frames), default=0)
   207      res["rows_ok"] = bool(frames) and not three
   208      got = [r for r in reads if r["score"] is not None]
   209      res["ocr_reads"] = len(reads)
   210      res["ocr_ran"] = len(got) == len(reads) and bool(reads)
   211      res["ocr_ok_share"] = round(sum(1 for r in got if r["score"] >= OCR_READ) / len(got), 3) if got else 0.0
   212      res["ocr_stray"] = [r for r in got if r["extra"] > OCR_STRAY or r["score"] < 0.5][:4]
   213      res["ocr"] = res["ocr_ran"] and res["ocr_ok_share"] >= OCR_SHARE and not res["ocr_stray"]
   214      res["safe_zone"] = bool(frames) and not none and not outside
   215      res["font"] = res["tallest_one_line"] >= MIN_FONT_PX
   216      res["contrast"] = bool(frames) and worst >= MIN_CONTRAST
   217      res["timing"] = len(ab) >= 3 and p95 is not None and p95 <= ONSET_P95_S and med is not None and med <= ONSET_MEDIAN_S
   218      return res

 succeeded in 9ms:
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
   352          # The plaintext key and ledger hashes can both be rewritten. With the opened-file/open-event
   353          # precondition above, open_key only reads: it authenticates the sealed key and every lock MAC.
   354          for f in (pack / "pack.json", pack / "ledger.jsonl", pack / "sealed" / "key.enc.json"):
   355              ctx.sha(f)
   356          key = core.open_key(pack)
   357          kh = sha256_bytes(canonical_json(key))
   358          if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   359              why.append("the opened key does not match the commitment in the hash-chained ledger")
   360              return out
   361          roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   362          exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   363          if not roster or roster != exp:
   364              why.append("the key's roster differs from the roster committed in the ledger")
   365              return out
   366          locks = {}
   367          for e in rows:
   368              if e.get("event") == "lock":
   369                  locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   370          if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   371              why.append(f"the key must hold exactly {list(ROLES)}")
   372              return out
   373          cand = key["items"]["candidate"]
   374          out["candidate"] = cand.get("source_sha256")
   375          pack_hashes = core.sealed_pack_hashes(pack, key, rows)
   376          for judge, family in sorted(roster.items()):
   377              bp = pack / "ballots" / f"{judge}.json"
   378              if judge not in locks or not bp.is_file():
   379                  why.append(f"{judge}: no locked ballot (missing data fails)")
   380                  continue
   381              ctx.sha(bp)
   382              ballot = json.loads(bp.read_text("utf-8"))
   383              if sha256_json(ballot) != locks[judge]:
   384                  why.append(f"{judge}: ballot bytes changed after the lock")
   385                  continue
   386              jdir = pack / "judges" / judge
   387              seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   388              if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   389                  why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   390                  continue
   391              labels = (key.get("labels") or {}).get(judge) or {}
   392              if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   393                  why.append(f"{judge}: an item differs from the item the key commits to")
   394                  continue
   395              okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   396              if okj:
   397                  out["families"].add(family)
   398              else:
   399                  why.append(msg)
   400      except (core.JudgeError, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   401          why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   402          return out
   403      out["passed"] = not why and len(out["families"]) >= 3
   404      if not why and len(out["families"]) < 3:
   405          why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   406      return out
   407  
   408  
   409  def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   410      """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   411      ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   412      (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   413      item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   414      whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   415      frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   416      inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   417      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   418      try:
   419          from judge import core
   420      except ImportError as exc:
   421          return (name, False, f"the judge package cannot be imported ({exc})")
   422      base = ctx.A / "blind" / kind
   423      packs = []
   424      if base.is_dir():
   425          for v in sorted(base.glob("*/verdict.json")):
   426              vj = ctx.json(ctx.rel(v), {}) or {}
   427              if (v.parent / "pack").is_dir():
   428                  packs.append((str(vj.get("checked_at", "")), v.parent))
   429      packs.sort(key=lambda x: x[0])
   430      if not packs:
   431          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   432      evals = [(at, d, _evaluate_pack(ctx, core, d)) for at, d in packs]
   433      notes, bad = [], []
   434      if examples is None:
   435          at, d, ev = evals[-1]
   436          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   437          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   438          frozen = src.startswith("08-audit/") or not src
   439          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   440          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   441              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   442          if not ev["passed"]:
   443              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   444          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   445      else:
   446          if not examples:
   447              bad.append("no shipped example is named for this panel")
   448          for ex in examples:
   449              dig = _asset_digest(ctx, core, ex)
   450              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   451              if not dig:
   452                  bad.append(f"{ex} not found")
   453              elif not cover:
   454                  bad.append(f"{ex}: no pack judged these bytes")
   455              elif not cover[-1][2]["passed"]:
   456                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   457              else:
   458                  notes.append(f"{ex} ok via {cover[-1][1].name}")
   459      return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/decisions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 16ms:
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
   131  
   132  def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   133      f = rel(v, "final-9x16.mp4")
   134      pr = checklib.probe(ctx, f)
   135      out = []
   136      if not pr:
   137          return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
   138      vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
   139      fr = checklib.fps(vs)
   140      dur = float(fmt.get("duration", 0) or 0)
   141      br = float(fmt.get("bit_rate", 0) or 0) / 1e6
   142      out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
   143      out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
   144                  f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
   145      out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
   146      out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
   147      out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
   148      out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
   149      px = ctx.path(rel(v, "proxy-480.mp4"))
   150      ppr = checklib.probe(ctx, px) if px.is_file() else None
   151      pvs = checklib.video_stream(ppr) if ppr else {}
   152      psize = px.stat().st_size if px.is_file() else 0
   153      p480 = 480 in (pvs.get("width"), pvs.get("height"))
   154      out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
   155                  f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
   156      man = ctx.json(rel(v, "manifest.json"), {}) or {}
   157      inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
   158      root = Path(os.path.abspath(ctx.root))
   159      drift, roles = [], set()
   160      for i in inputs:
   161          path = str(i.get("path") or "")
   162          lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
   163          inside = root in lex.parents
   164          p = lex.resolve()
   165          if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
   166              drift.append(path or "<no path>")
   167              continue
   168          roles.add(i.get("role"))
   169      need = {"source-footage", "script"}
   170      out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
   171                  f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
   172      return out
   173  
   174  
   175  def human_tick_pending(ctx, what: str) -> list[str]:
   176      """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
   177      verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
   178      clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
   179      final = ctx.path(rel("v1", "final-9x16.mp4"))
   180      if not final.is_file():
   181          return [f"{what} (v1 final-9x16.mp4 is missing)"]
   182      try:
   183          from _lib.data import Store
   184          from gate import identity
   185          from qc.tick import verify_tick
   186          ctx.sha(final)
   187          res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
   188      except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
   189          return [f"{what} (ledger not readable: {type(exc).__name__})"]
   190      return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]

 succeeded in 30ms:
     1  """The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2  
     3  `08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4  
     5    outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6    recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7    card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8    external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9                  this file lists it so one list shows everything still waiting.
    10  
    11  A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12  checks, fail closed, that the message
    13    * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14    * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15      file it binds (changing one byte of a bound file voids the record),
    16    * has the same text hash it had when it was recorded, and
    17    * comes from a person this record allows (`who`).
    18  The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19  writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
    20  without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
    21  """
    22  from __future__ import annotations
    23  
    24  import fnmatch
    25  import json
    26  import re
    27  import subprocess
    28  from contextlib import contextmanager
    29  from contextvars import ContextVar
    30  from datetime import datetime, timezone
    31  from pathlib import Path
    32  from typing import Callable
    33  
    34  from _lib.atomic import atomic_write_bytes
    35  from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    36  
    37  ACCEPT = "acceptance-01"
    38  LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
    39  CHANNEL = "C0CGC45FS2E"
    40  Reader = Callable[[str, str], "list[dict]"]
    41  _ACTIVE_RUN = ContextVar("verify_decisions_run", default=ACCEPT)
    42  
    43  
    44  def _run_name(name: str | None = None) -> str:
    45      name = _ACTIVE_RUN.get() if name is None else name
    46      if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
    47          raise ValueError(f"bad run name {name!r}: lower-case letters, digits and dashes only")
    48      return name
    49  
    50  
    51  @contextmanager
    52  def for_run(name: str):
    53      """Carry the selected run through legacy check callers without changing their signatures or global definitions."""
    54      [masked:40]
    55      try:
    56          yield
    57      finally:
    58          _ACTIVE_RUN.reset(token)
    59  
    60  
    61  def _run_path(rel: str, name: str | None = None) -> str:
    62      name = _run_name(name)
    63      for tree in ("07-outputs", "08-audit"):
    64          prefix = f"{tree}/{ACCEPT}/"
    65          if rel.startswith(prefix):
    66              return f"{tree}/{name}/" + rel[len(prefix):]
    67      return rel
    68  
    69  
    70  def record_spec(rec: dict, name: str | None = None) -> dict:
    71      return dict(rec, **{key: [_run_path(rel, name) for rel in rec[key]]
    72                          for key in ("files", "globs", "tickless") if key in rec})
    73  
    74  
    75  def records_for(name: str | None = None) -> list[dict]:
    76      return [record_spec(rec, name) for rec in RECORDS]
    77  
    78  
    79  def now() -> str:
    80      return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    81  
    82  
    83  O = f"07-outputs/{ACCEPT}"
    84  A = f"08-audit/{ACCEPT}"
    85  
    86  # The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
    87  RECORDS: list[dict] = [
    88      {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
    89       "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
    90       "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    91      {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
    92       "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    93       "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4", f"{O}/day01/v1/rights.json",
    94                 f"{O}/day01/v1/captions.vtt", f"{O}/day01/v1/caption-ig.txt", f"{O}/day01/v1/caption-tiktok.txt",
    95                 f"{O}/day01/v1/proof-shot.png"]},
    96      {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    97       "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    98       "files": [f"{O}/aeo/HUMAN-needed.json", f"{O}/aeo/claim-check.json"],
    99       "globs": [f"{O}/aeo/pages/**/*", f"{O}/aeo/evidence/**/*"],
   100       "tickless": [f"{O}/aeo/pages/*/claims.md"]},
   101      {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
   102       "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
   103       "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
   104      {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
   105       "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
   106       "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
   107      {"id": "I3-still", "rubric": ["I3"], "who": ["devin"],
   108       "what": "Devin would post all six slides and three covers as is (4 or 5 of 5).",
   109       "files": [f"{O}/stills/{kind}-{n:02d}.png" for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)]},
   110      {"id": "I3-script", "rubric": ["I3"], "who": ["devin"],
   111       "what": "Devin would post all eight scripts as is (4 or 5 of 5).",
   112       "files": [f"{O}/week/day-{n:02d}.md" for n in range(1, 9)]},
   113      {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
   114       "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
   115       "files": [f"{O}/aeo/HUMAN-needed.json"],
   116       "globs": [f"{O}/aeo/pages/**/*"],
   117       "tickless": [f"{O}/aeo/pages/*/claims.md"]},
   118      {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
   119       "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
   120       "files": ["08-audit/findings.jsonl"]},
   121      {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
   122       "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
   123       "files": [f"{O}/email/HUMAN-needed.json", f"{O}/email/claims.json"],
   124       "globs": [f"{O}/email/*.eml", f"{O}/email/evidence/**/*"]},
   125  ]
   126  
   127  # Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
   128  EXTERNAL: list[dict] = [
   129      {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
   130       "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
   131       "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
   132      {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
   133       "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
   134       "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
   135      {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
   136       "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
   137       "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
   138      {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
   139       "who": ["devin", "alex", "meagan"], "what": "Approve the 26-creator watchlist proposal.",
   140       "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
   141  ]
   142  
   143  
   144  def bound_files(root: Path, rec: dict, *, name: str | None = None) -> list[str]:
   145      """Every file a record binds: its named files plus every file its globs match now (a glob that matches nothing is
   146      reported as the glob itself, which is missing, so the record fails closed)."""
   147      root = Path(root)
   148      rec = record_spec(rec, name)
   149      out = list(rec.get("files", []))
   150      for g in rec.get("globs", []):
   151          hits = sorted(q.relative_to(root).as_posix() for q in root.glob(g) if q.is_file() and q.name != ".DS_Store")
   152          out += hits or [g]
   153      return sorted(set(out))
   154  
   155  
   156  def missing_files(root: Path, rec: dict, *, name: str | None = None) -> list[str]:
   157      return [rel for rel in bound_files(root, rec, name=name) if not (Path(root) / rel).is_file()]
   158  
   159  
   160  def blank_tick_cells(text: str) -> str:
   161      """claims.md with the person-tick column emptied: every table row keeps its id, claim, evidence and agent check, and only
   162      the last cell (where a person writes `[x] <name> <date>`) is cleared."""
   163      out = []
   164      for line in text.splitlines():
   165          if line.startswith("|") and not line.startswith("|---") and not line.lower().startswith("| id "):
   166              cells = [c.strip() for c in line.strip().strip("|").split("|")]
   167              if len(cells) >= 5:
   168                  line = "| " + " | ".join(cells[:-1] + [""]) + " |"
   169          out.append(line)
   170      return "\n".join(out) + "\n"
   171  
   172  
   173  def file_hash(root: Path, rec: dict, rel: str, *, name: str | None = None) -> str:
   174      """SHA-256 of a bound file. A file named by the record's `tickless` globs is hashed with its tick column blank, so the
   175      digest a person approves binds the claims themselves; the person's own ticks, written after the approval, do not void it.
   176      Every other byte of those files (the claim text, its evidence, the agent verdict, even an agent-written tick that
   177      was added before approval) still changes the digest."""
   178      rec, rel = record_spec(rec, name), _run_path(rel, name)
   179      p = Path(root) / rel
   180      if not p.is_file():
   181          return "missing"
   182      if any(fnmatch.fnmatchcase(rel, g) for g in rec.get("tickless", [])):
   183          return sha256_bytes(blank_tick_cells(p.read_text(encoding="utf-8")).encode("utf-8"))
   184      return sha256_file(p)
   185  
   186  
   187  def digest_for(root: Path, rec: dict, *, name: str | None = None) -> str:
   188      name = _run_name(name)
   189      rec = record_spec(rec, name)
   190      files = {}
   191      for rel in bound_files(root, rec, name=name):
   192          files[rel] = file_hash(root, rec, rel, name=name)
   193      # the statement a person approves (`what`) and who may approve it are part of the digest: reword either and every earlier
   194      # reply stops matching, so a reply approves exactly the text shown on the card
   195      return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "what": rec.get("what", ""), "who": sorted(rec.get("who", [])),
   196                          **({"acceptance": name} if name != ACCEPT else {}),
   197                          "files": dict(sorted(files.items()))})[:12]
   198  
   199  
   200  def read_log(root: Path, *, name: str | None = None) -> list[dict]:
   201      p = Path(root) / _run_path(LOG, name)
   202      out = []
   203      try:
   204          for ln in p.read_text(encoding="utf-8").splitlines():
   205              if ln.strip():
   206                  try:
   207                      out.append(json.loads(ln))
   208                  except ValueError:
   209                      continue
   210      except OSError:
   211          pass
   212      return out
   213  
   214  
   215  def _people(root: Path) -> dict:
   216      from gate import identity
   217      return identity.load(Path(root))
   218  
   219  
   220  def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None, *, name: str | None = None) -> tuple[bool, str]:
   221      """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   222      from gate import carriers, identity
   223      name = _run_name(name)
   224      spec = next((r for r in records_for(name) if r["id"] == row.get("id")), None)
   225      if spec is None:
   226          return False, "no such record id in this verifier"
   227      try:
   228          people = people or _people(root)
   229      except Exception as exc:
   230          return False, f"people.json unreadable: {exc}"
   231      gone = missing_files(root, spec, name=name)
   232      if gone:
   233          return False, f"bound files are missing: {gone[:3]}"
   234      digest = digest_for(root, spec, name=name)
   235      if row.get("digest") != digest:
   236          return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   237      ev = row.get("evidence") or {}
   238      person = row.get("person")
   239      if person not in spec["who"]:
   240          return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   241      ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   242      if not ok:
   243          return False, why
   244      me = identity.person_by_slack(people, str(ev.get("user")))
   245      if me is None or me["id"] != person:
   246          return False, "the message author is not the recorded person"
   247      return True, "re-verified on Slack"
   248  
   249  
   250  def status(root: Path, reader: Reader | None = None, *, offline: bool = False, name: str | None = None) -> dict[str, dict]:
   251      """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   252      root = Path(root)
   253      name = _run_name(name)
   254      log = read_log(root, name=name)
   255      out: dict[str, dict] = {}
   256      for spec in records_for(name):
   257          digest = digest_for(root, spec, name=name)
   258          rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   259          if not rows:
   260              out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   261              continue
   262          row = rows[-1]
   263          if offline:
   264              out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   265              continue
   266          ok, why = verify_row(root, row, reader, name=name)
   267          if ok:
   268              out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   269          else:
   270              state = "unverified" if "could not read" in why else "invalid"
   271              out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   272      return out
   273  
   274  
   275  def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None,
   276             name: str | None = None) -> dict:
   277      """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   278      from gate import carriers, identity
   279      root = Path(root)
   280      name = _run_name(name)
   281      spec = next((r for r in records_for(name) if r["id"] == rec_id), None)
   282      if spec is None:
   283          raise ValueError(f"unknown record id {rec_id}")
   284      gone = missing_files(root, spec, name=name)
   285      if gone:
   286          raise ValueError(f"refused: bound files are missing: {gone[:3]}")
   287      cards = [r for r in read_log(root, name=name) if r.get("kind") == "card"]
   288      if str(channel) != CHANNEL or not any(str(c.get("channel")) == str(channel) and str(c.get("ts")) == str(thread_ts) for c in cards):
   289          raise ValueError(f"refused: the reply must be in the thread of a logged card in {CHANNEL}")
   290      people = _people(root)
   291      reader = reader or carriers.slack_replies
   292      msgs = reader(channel, thread_ts)
   293      msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   294      if msg is None:
   295          raise ValueError("that message is not in the thread")
   296      author = identity.classify(people, "slack_thread", msg)
   297      if not author.ok:
   298          raise ValueError(f"refused: {author.reason}")
   299      if author.person not in spec["who"]:
   300          raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   301      digest = digest_for(root, spec, name=name)
   302      parsed = identity.parse_decision(msg.get("text"))
   303      if parsed != ("approve", digest):
   304          raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   305      row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   306             "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   307                          "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   308             "recorded_at": now()}
   309      ok, why = verify_row(root, row, reader, people, name=name)
   310      if not ok:
   311          raise ValueError(f"refused: {why}")
   312      rows = read_log(root, name=name) + [row]
   313      _write(root, rows, name=name)
   314      return row
   315  
   316  
   317  def ingest(root: Path, reader: Reader | None = None, *, name: str | None = None) -> list[str]:
   318      """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   319      from gate import carriers
   320      root = Path(root)
   321      name = _run_name(name)
   322      log = read_log(root, name=name)
   323      cards = [r for r in log if r.get("kind") == "card"]
   324      if not cards:
   325          return []
   326      card = cards[-1]
   327      reader = reader or carriers.slack_replies
   328      try:
   329          msgs = reader(card["channel"], str(card["ts"]))
   330      except Exception:
   331          return []
   332      done: list[str] = []
   333      st = status(root, reader=reader, name=name)
   334      for spec in records_for(name):
   335          if st[spec["id"]]["state"] == "recorded":
   336              continue
   337          digest = digest_for(root, spec, name=name)
   338          for m in msgs:
   339              text = str(m.get("text", ""))
   340              if digest in text.lower():
   341                  try:
   342                      record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader, name=name)
   343                      done.append(spec["id"])
   344                      break
   345                  except ValueError:
   346                      continue
   347      return done
   348  
   349  
   350  def outstanding_from_files(root: Path, *, name: str | None = None) -> list[dict]:
   351      """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   352      root = Path(root)
   353      base = root / _run_path(O + "/", name)
   354      out: list[dict] = []
   355      for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   356          try:
   357              d = json.loads(p.read_text(encoding="utf-8"))
   358          except (OSError, ValueError):
   359              continue
   360          rel = p.relative_to(root).as_posix()
   361          items = d.get("to_do") or d.get("items") or []
   362          pipe = p.relative_to(base).parts[0]
   363          for it in items:
   364              iid = it.get("id", "?")
   365              status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   366              if status_text.startswith(("done", "closed", "ok")):
   367                  continue
   368              out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   369                          "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   370                          "what": str(it.get("what", ""))[:400], "carrier": "own"})
   371      c1 = base / "intel" / "c1-waiting.json"
   372      if c1.is_file():
   373          d = json.loads(c1.read_text(encoding="utf-8"))
   374          if d.get("status") == "waiting_on_person":
   375              out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   376                          "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   377      return out
   378  
   379  
   380  def _write(root: Path, rows: list[dict], *, name: str | None = None) -> None:
   381      body = b"".join(canonical_json(r) + b"\n" for r in rows)
   382      atomic_write_bytes(Path(root) / _run_path(LOG, name), body)
   383  
   384  
   385  def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False, name: str | None = None) -> dict:
   386      """Keep recorded/card rows and custom pending items; regenerate this verifier's outstanding/external rows.
   387      Returns the per-record status."""
   388      root = Path(root)
   389      name = _run_name(name)
   390      old = read_log(root, name=name)
   391      managed = {r["id"] for r in RECORDS + EXTERNAL}
   392      keep = [r for r in old if r.get("kind") in ("recorded", "card") or
   393              (r.get("kind") == "outstanding" and r.get("id") not in managed and r.get("carrier") not in ("decisions", "own"))]
   394      st = status(root, reader=reader, offline=offline, name=name)
   395      rows = list(keep)
   396      for spec in records_for(name):
   397          s = st[spec["id"]]
   398          if s["state"] == "recorded":
   399              continue
   400          rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   401                       "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   402                       "digest": s["digest"], "files": {rel: file_hash(root, spec, rel, name=name) for rel in bound_files(root, spec, name=name)},
   403                       "state": s["state"], "reason": s["reason"]})
   404      for ext in EXTERNAL:
   405          rows.append(dict(ext, kind="external", state="outstanding", what=ext["what"].replace(ACCEPT, name)))
   406      rows.extend(outstanding_from_files(root, name=name))
   407      _write(root, rows, name=name)
   408      return st
   409  
   410  
   411  def card_text(root: Path, *, name: str | None = None) -> str:
   412      name = _run_name(name)
   413      st = status(Path(root), offline=True, name=name)
   414      lines = [f"ZS marketing engine, {name}: records that only a person can make.",
   415               "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   416      for spec in records_for(name):
   417          if st[spec["id"]]["state"] == "recorded":
   418              continue
   419          lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   420      return "\n".join(lines)
   421  
   422  
   423  def post_card(root: Path, *, name: str | None = None) -> dict:
   424      """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   425      root = Path(root)
   426      name = _run_name(name)
   427      text = card_text(root, name=name)
   428      from _lib import envsafe
   429      p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   430                         stdin=subprocess.DEVNULL, env=envsafe.tool_env())      # zs-slack fetches its own token from ZS Vault
   431      m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   432      if p.returncode != 0 or not m:
   433          raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   434      row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   435             "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   436      _write(root, read_log(root, name=name) + [row], name=name)
   437      return row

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/__init__.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/vrubric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/disposition_migrations.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 18ms:
 succeeded in 22ms:
     1  """Pinned P11R legacy dispositions, paired to reviewer-derived finding fingerprints.
     2  
     3  Source: P11 rerun final answer and P11R-fixes.md, verified by id and cause.
     4  Both hashes must match; changes require an explicit new fingerprint disposition.
     5  Kept in Python so CODE core_sha covers this migration alongside the compiler.
     6  """
     7  
     8  MIGRATED_DISPOSITIONS = {
     9      'P11R-B1': ('9f410a6e4d8a9bedf431aafc62ffea7ea9e4c80fbcc2fe338a60c56eae10d28a',
    10                   '4775b98ead5e403f62d1430ea1b7d25eba60923dd8d5a4b4d6fe189b076330dc'),
    11      'P11R-B2': ('7eeb77d6ad6ecad0c69180f2ef5d03eaacc9c3db2ecb2cde809001011c135157',
    12                   '2499374552171c652131504ef65dde5ba75a289c20bee431564dfcac94a64a98'),
    13      'P11R-B3': ('efd6d1a16c57828bf08075cb0bb11d05af77d3fd7b3eb56aeeae018f63711e1d',
    14                   '3307e67f5918d2c45a050e08f48c31194391933713b6df5534a8bdab59d81e06'),
    15      'P11R-W1': ('e898e45cdbf823276ec9afbcc02e42670db8e7b955680e25fb3e061cc6442c88',
    16                   '9b95dcab528199471d35bbcfd3157d2ab5ec5778ea929b769d064160cc00703c'),
    17      'P11R-W2': ('422047afc8386da28e00a1252c02acc86e48154e774c7b285d55b4fcc7147f5e',
    18                   '8678ce9ef04bbb567cd10fd3931dc4d3f21dba36b6698089288f93c2d91c176e'),
    19      'P11R-W3': ('82045e9dce343f33c548d10ec17cef1aa2daec4ff8ed2da67be683d18cff432e',
    20                   'd51cf5f067405481c477650a8d11b0e57e6cda837a3b5533a89fa18c50cd3652'),
    21      'P11R-W4': ('8345c9c0c2a24bd302fa0bcaab5955703f754f9017ddc14a5f81261e33263f2e',
    22                   '45b3e3dd478d2bf04c59fe343b96e9a343132c12497e897e1b9425d12b8b917d'),
    23      'P11R-W5': ('94529fde5f610ce93352c0c8759ba6ba46cf8c8d28155913c761a9e43e929da1',
    24                   '7a40b2588c6a379494f16502870557885f973e2048765c2cfe6e20b3a680a4a0'),
    25      'P11R-W6': ('10b168bc760baef7b9d2baaa3ac75f7ec73a28b66c28cd49afa4cc19f7607ed0',
    26                   '1dcf500f64a766e6dd475aca9d2f010655052f5f9bdd87b03c5ce9bb5c23d199'),
    27      'P11R-W7': ('f8a30fb9de3c56546a7811ce65d7b0e263f283e283711861479c06ed2f138907',
    28                   'd4a7ed1393711fb1fe80e7b06ac00663cb7bb54152c0c93f555c6df78e558152'),
    29      'P11R-W8': ('22b8a882b83af8e78a3af66764cf463ea1fe510daf1979a2821b1fc893d987c5',
    30                   '3647499c4549e0941939cd0cc37a873afbc5ed371ccf79c5b5c8d3c366e364d0'),
    31      'P11R-W9': ('da14dd75a030f5c79ca25b8cd3d0b91ad4991c5c5f313d34fea09e4652522de9',
    32                   'd77c9a967ca74e8335e7430a4d613dc6361a4384b64aed6b5e2c8cb77f19258c'),
    33      'P11R-W10': ('7f86c94033b89b540c86e474dd00c306f1537cc324aaeb8289caeded8637a892',
    34                   '0f6839f7ab2aa48e98f294969c9fbd369bc7fee0a4b487dd9f6b4f5fe2d2f865'),
    35      'P11R-W11': ('ff07e931ff77d01063165caea8b56c1992f43a3ba5a8cc0343dbc06fb5895d74',
    36                   '9515cbd2d62c8b63d728a049b0ab38e304805ce8dedccaff5d98c79e706277b5'),
    37      'P11R-W12': ('e886cf6ecba61ae5088afe24f1349c67306e653ccc3843a219476e9b6b79dbd6',
    38                   '8ce91b7e48a018d281f70ac917ad78b09cedd669cab1e2aebfa5d340bff2a145'),
    39      'P11R-W13': ('433d6f4befd2a781823334e155e20a58a297be9498543a22af0492ab2b44cf90',
    40                   '37a0972f2704bd782312edde7971d279f98103799fa2c2130509b5213481c37c'),
    41      'P11R-W14': ('9ee2187d3df1a46a1b320e77321b9a065255d27ec0aff270366f680e2575470b',
    42                   '83f82c2b9bb6581f721f86d7fc8c213f3ce9a42a4ae7214042d4b4e36d1f6a94'),
    43      'P11R-W15': ('2d75cf25f0d6f14be4a7b8e3f92533e30222cce827b04e314ad20dd50ff50d90',
    44                   '43eb5c058e1a89832eba6f8d9e43a8ca3c636c668e5a127e7e5f6b01281ea1ce'),
    45      'P11R-W16': ('040f67dc990a0d51e5b1d69aa88158fe782237035403676d3d92e569c2f08287',
    46                   '3ac3dbfb38c348acf05c1a092aed48c769aa079809e75056e1fbbd5b38b5bc85'),
    47  }

 succeeded in 28ms:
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
   398          if not fx.is_file():
   399              continue
   400          for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   401              base = by_old.get(r["id"])
   402              if base is None:
   403                  continue                              # a round-fix row only updates a finding the ledger already holds
   404              row = dict(base)
   405              row.update({"status": r["status"], "verdict": r["verdict"], "fix": r["fix"], "source": rel})
   406              if row["id"] in SOURCE_BINDING and row["status"] in ("fixed", "false", "no_change_needed") and not bound_all:
   407                  row["status"] = "open"
   408                  row["verdict"] = "needs a valid confirmation record for every package"
   409              out.append(row)
   410      seen = {r["id"] for r in out if r.get("kind") != "review"}
   411      for tid in sorted(TRACKED):
   412          if tid not in seen:
   413              out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
   414                          "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
   415                          "source": "03-pipelines/verify/findings.py"})
   416      prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
   417      keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
   418              and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
   419      return out + keep
   420  
   421  
   422  def read(root: Path) -> list[dict]:
   423      p = Path(root) / FINDINGS
   424      rows = []
   425      try:
   426          text = p.read_text(encoding="utf-8")
   427      except OSError:
   428          return rows
   429      for n, ln in enumerate(text.splitlines(), 1):
   430          if not ln.strip():
   431              continue
   432          try:
   433              r = json.loads(ln)
   434          except ValueError:
   435              r = None
   436          if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
   437              r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
   438          rows.append(r)
   439      return rows
   440  
   441  
   442  def write(root: Path, rows: list[dict]) -> Path:
   443      p = Path(root) / FINDINGS
   444      atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   445      return p
   446  
   447  
   448  def current(rows: list[dict]) -> dict[str, dict]:
   449      """id -> latest row (a later row for the same id supersedes an earlier one)."""
   450      cur: dict[str, dict] = {}
   451      for r in rows:
   452          if r.get("kind") != "review" and r.get("id"):
   453              cur[r["id"]] = r
   454      return cur
   455  
   456  
   457  def summary(rows: list[dict]) -> dict:
   458      cur = list(current(rows).values())
   459      by = {}
   460      for sev in ("BLOCK", "WARN", "NIT"):
   461          by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
   462                     for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   463      reviews = [r for r in rows if r.get("kind") == "review"]
   464      return {"findings": len(cur), "by_severity": by,
   465              "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
   466                             and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
   467              "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
   468              "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")],
   469              "reviews_unbound": [r["package"] for r in reviews if not r.get("source_bound")]}

 succeeded in 39ms:
     1  """The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.
     2  
     3  RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
     4  scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
     5  """
     6  from __future__ import annotations
     7  
     8  import re
     9  from dataclasses import dataclass
    10  from pathlib import Path
    11  
    12  PASS_MARK = 98
    13  GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
    14  # The point table of 01-plan/RUBRIC.md, pinned: a RUBRIC.md that drops a row, adds one or moves points between rows (and
    15  # still adds up to 100) does not load. Change this only together with an approved rubric change.
    16  WEIGHTS: dict[str, int] = {
    17      "A1": 2, "A2": 3, "A3": 3, "A4": 2, "B1": 3, "B2": 4, "B3": 3, "B4": 2, "B5": 2, "C1": 3, "C2": 4, "C3": 2, "C4": 3,
    18      "D1": 2, "D2": 3, "D3": 4, "D4": 3, "D5": 2, "D6": 4, "D7": 3, "D8": 3, "E1": 3, "E2": 3, "E3": 1, "E4": 1, "F1": 3,
    19      "F2": 2, "G1": 4, "G2": 4, "H1": 3, "H2": 3, "I1": 3, "I2": 3, "I3": 1, "I4": 2, "J1": 2, "K1": 2,
    20  }
    21  _ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    22  
    23  
    24  @dataclass(frozen=True)
    25  class Row:
    26      id: str
    27      weight: int            # 0 for a hard gate
    28      kind: str              # "row" | "gate"
    29      section: str           # "A".."K" or "HG"
    30      judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    31      proof: str
    32      text: str
    33  
    34      @property
    35      def methods(self) -> tuple[str, ...]:
    36          return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    37  
    38  
    39  class RubricError(ValueError):
    40      pass
    41  
    42  
    43  def load(root: Path) -> list[Row]:
    44      p = Path(root) / "01-plan" / "RUBRIC.md"
    45      try:
    46          lines = p.read_text(encoding="utf-8").splitlines()
    47      except OSError as exc:
    48          raise RubricError(f"cannot read {p}: {exc}") from exc
    49      rows: list[Row] = []
    50      seen: set[str] = set()
    51      for ln in lines:
    52          m = _ROW.match(ln)
    53          if not m:
    54              continue
    55          rid = m.group(1)
    56          rest = [c.replace("\x00", "|").strip() for c in m.group(2).replace("\\|", "\x00").split("|")]   # `\|` is text
    57          if rid in seen:
    58              raise RubricError(f"duplicate rubric id {rid}")
    59          seen.add(rid)
    60          if rid.startswith("HG"):
    61              if len(rest) < 4:
    62                  raise RubricError(f"gate row {rid} has too few columns")
    63              rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    64          else:
    65              if len(rest) < 4 or not rest[0].isdigit() or int(rest[0]) <= 0:
    66                  raise RubricError(f"row {rid} has no positive point value")
    67              rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    68      scored = [r for r in rows if r.kind == "row"]
    69      total = sum(r.weight for r in scored)
    70      if total != 100:
    71          raise RubricError(f"rubric rows add up to {total}, not 100")
    72      missing = [g for g in GATE_IDS if g not in seen]
    73      if missing:
    74          raise RubricError(f"hard gates missing from the rubric: {missing}")
    75      extra_gates = sorted(r.id for r in rows if r.kind == "gate" and r.id not in GATE_IDS)
    76      got = {r.id: r.weight for r in scored}
    77      if got != WEIGHTS or extra_gates:
    78          diff = sorted(set(got.items()) ^ set(WEIGHTS.items()))
    79          raise RubricError(f"rubric rows or weights differ from the pinned point table: {diff[:6]}; unknown gates {extra_gates}")
    80      return scored + [r for r in rows if r.kind == "gate"]
    81  
    82  
    83  def by_id(rows: list[Row]) -> dict[str, Row]:
    84      return {r.id: r for r in rows}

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
/bin/zsh -lc 'wc -l 03-pipelines/verify/tests/*.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       0 03-pipelines/verify/tests/__init__.py
     286 03-pipelines/verify/tests/test_acceptance_core.py
      76 03-pipelines/verify/tests/test_decision_ticks.py
     305 03-pipelines/verify/tests/test_review_regressions.py
     242 03-pipelines/verify/tests/test_verifier_boundaries.py
    1185 03-pipelines/verify/tests/test_verify.py
    2094 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/index.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/cli.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 7ms:
     1  """engine verify: score the rubric from bytes.
     2  
     3      engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
     4                                                  score.json and scorecard.md, exit 0 only at 98 with every gate green
     5      engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
     6                                                  one line to #agent-alerts when the score drops
     7                                                  (written to alert.txt beside it; with --offline nothing is sent)
     8      engine verify B2 HG4                        run named checks; the record is written, the score is not
     9      engine verify decisions [--ingest|--post-card|--record ID --ts TS]
    10      engine verify findings [--compile]
    11      engine verify index [--check]
    12      engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    13      engine verify status                        print the last score
    14  """
    15  from __future__ import annotations
    16  
    17  import argparse
    18  import json
    19  import re
    20  import shutil
    21  import sys
    22  from pathlib import Path
    23  
    24  SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
    25  WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
    26  
    27  
    28  def _root() -> Path:
    29      from _lib.paths import engine_root
    30      return Path(engine_root())
    31  
    32  
    33  def _print_totals(doc: dict, say=print) -> None:
    34      t = doc["totals"]
    35      say("")
    36      say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
    37          f"open BLOCK findings {len(t['open_block_findings'])}")
    38      say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    39      if t["failed_rows"]:
    40          say("failed rows: " + ", ".join(t["failed_rows"]))
    41      if t["waiting_on_person"]:
    42          say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    43      red = [g for g, v in t["gates"].items() if not v["green"]]
    44      if red:
    45          say("red gates: " + ", ".join(red))
    46  
    47  
    48  def _nightly(root: Path, doc: dict, offline: bool = False) -> None:
    49      from datetime import datetime, timezone
    50      from _lib.atomic import atomic_write_json
    51      day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    52      d = root / "08-audit" / "verify" / day
    53      d.mkdir(parents=True, exist_ok=True)
    54      prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    55      last = None
    56      if prev and (prev[-1] / "score.json").is_file():
    57          try:
    58              last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
    59          except (ValueError, KeyError):
    60              last = None
    61      atomic_write_json(d / "score.json", doc)
    62      src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    63      if src.is_file():
    64          shutil.copyfile(src, d / "scorecard.md")
    65      t = doc["totals"]
    66      drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    67      if drop or (not t["pass"] and last is None):
    68          from ops import alert
    69          gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    70          newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    71          msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    72                 + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    73                 + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    74          (d / "alert.txt").write_text(msg + "\n", encoding="utf-8")     # the local record; delivery is the internal ops channel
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
   107      name = args.run or decisions.ACCEPT
   108      if args.post_card:
   109          decisions.refresh(root, offline=True, name=name)
   110          row = decisions.post_card(root, name=name)
   111          print(f"card posted to {row['channel']} ts {row['ts']}")
   112          return 0
   113      if args.ingest:
   114          done = decisions.ingest(root, name=name)
   115          print("recorded: " + (", ".join(done) or "none"))
   116      if args.record:
   117          row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts, name=name)
   118          print(f"recorded {row['id']} by {row['person']}")
   119      st = decisions.refresh(root, offline=args.offline, name=name)
   120      for k, v in st.items():
   121          print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   122      return 0
   123  
   124  
   125  def _findings(args, root: Path) -> int:
   126      from verify import findings
   127      if args.compile:
   128          rows = findings.compile_findings(root)
   129          findings.write(root, rows)
   130      s = findings.summary(findings.read(root))
   131      print(json.dumps(s, indent=2, sort_keys=True))
   132      return 0 if not s["open_block"] else 1
   133  
   134  
   135  def _index(args, root: Path, check_only: bool) -> int:
   136      from verify import index
   137      res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   138      print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   139      return 0 if res["ok"] else 1
   140  
   141  
   142  def _astra(args, root: Path) -> int:
   143      from verify import astra
   144      if args.assemble:
   145          from verify import index, vrubric
   146          rows = vrubric.load(root)
   147          return astra.assemble(root, rows, index.digest_of_outputs(root))
   148      return astra.run(root, only=args.only or None, parallel=args.parallel)
   149  
   150  
   151  def _status(root: Path) -> int:
   152      p = root / "08-audit" / "acceptance-01" / "score.json"
   153      if not p.is_file():
   154          print("no score yet: run `engine verify --run acceptance-01 --all`")
   155          return 1
   156      doc = json.loads(p.read_text(encoding="utf-8"))
   157      print(f"run {doc['run_id']} finished {doc['finished_at']}")
   158      _print_totals(doc)
   159      return 0 if doc["totals"]["pass"] else 1
   160  
   161  
   162  def _main(args) -> int:
   163      root = _root()
   164      word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
   165      if word == "decisions":
   166          return _decisions(args, root)
   167      if word == "findings":
   168          return _findings(args, root)
   169      if word in ("index", "index-check"):
   170          return _index(args, root, word == "index-check")
   171      if word == "astra":
   172          return _astra(args, root)
   173      if word == "status":
   174          return _status(root)
   175      if word == "rubric":
   176          from verify import vrubric
   177          for r in vrubric.load(root):
   178              print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
   179          return 0
   180      return _run(args, root)
   181  
   182  
   183  def register(parser) -> None:
   184      parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
   185      parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
   186      parser.add_argument("--all", action="store_true", help="every row and hard gate")
   187      parser.add_argument("--json", action="store_true", help="print the totals as JSON")
   188      parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
   189      parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
   190      g = parser.add_argument_group("decisions")
   191      g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
   192      g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
   193      g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
   194      g.add_argument("--channel", default="C0CGC45FS2E")
   195      g.add_argument("--thread-ts")
   196      g.add_argument("--ts")
   197      g2 = parser.add_argument_group("findings / index / astra")
   198      g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
   199      g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
   200      g2.add_argument("--only", nargs="*", help="astra: section names")
   201      g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
   202      g2.add_argument("--parallel", type=int, default=4)
   203      parser.set_defaults(func=_main)

 succeeded in 9ms:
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
   134      title = html.escape(O.name.replace("-", " ").title()) + " review"
   135      parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   136               f"<title>{title}</title><style>{CSS}</style></head><body><main>",
   137               f"<h1>{title}</h1>",
   138               "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   139               "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   140      tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   141      if summary:
   142          t = summary["totals"]
   143          tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   144                   (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   145      parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   146      if summary:
   147          t = summary["totals"]
   148          res = "PASS" if t["pass"] else "NOT PASSED"
   149          parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   150                       f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   151      if waiting:
   152          parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   153          for w in waiting:
   154              parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   155                           f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   156          parts.append("</table></div>")
   157      parts.append("<h2>Example outputs</h2>")
   158      for g in names:
   159          es = groups[g]
   160          size = sum(e["bytes"] for e in es)
   161          parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   162                       "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   163      if evidence:
   164          parts.append("<h2>Evidence behind the score</h2>"
   165                       f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   166                       "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   167      parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   168                   "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   169      return "".join(parts)
   170  
   171  
   172  def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None,
   173            *, name: str = ACCEPT) -> dict:
   174      root = Path(root)
   175      O = root / "07-outputs" / name
   176      O.mkdir(parents=True, exist_ok=True)
   177      files = [entry(O, p) for p in o_files(O)]
   178      digest = o_digest(files)
   179      evidence = [entry(O, p) for p in a_files(root, name)] if phase >= 2 else []
   180      if summary is None and phase >= 2:
   181          sp = root / "08-audit" / name / "score.json"
   182          if sp.is_file():
   183              try:
   184                  summary = json.loads(sp.read_text(encoding="utf-8"))
   185              except ValueError:
   186                  summary = None
   187      if waiting is None:
   188          waiting = []
   189          dp = root / "08-audit" / name / "decisions.jsonl"
   190          if dp.is_file():
   191              for ln in dp.read_text(encoding="utf-8").splitlines():
   192                  try:
   193                      r = json.loads(ln)
   194                  except ValueError:
   195                      continue
   196                  if r.get("kind") in ("outstanding", "external"):
   197                      waiting.append(r)
   198      manifest = {"schema": "review-manifest-v1", "acceptance": name, "base": f"07-outputs/{name}", "phase": phase,
   199                  "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   200                  "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   201      atomic_write_json(O / "manifest.json", manifest)
   202      atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   203      return check(root, name)
   204  
   205  
   206  _CSS_LOAD = re.compile(r"""url\(\s*['"]?\s*([^'")\s]+)|@import\s+['"]([^'"]+)""", re.I)
   207  _URLISH = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:|//)", re.I)
   208  _LOAD_ATTRS = {"src", "srcset", "poster", "data", "action", "formaction", "background", "xlink:href", "manifest", "ping", "content"}
   209  
   210  
   211  class _Links(HTMLParser):
   212      """Links and every way the page could load something: href/src and the other loading attributes, srcset, inline
   213      style attributes, <style> blocks (url() and @import), <meta http-equiv=refresh>, and script tags."""
   214  
   215      def __init__(self):
   216          super().__init__()
   217          self.links: list[tuple[str, str | None]] = []
   218          self.external: list[str] = []
   219          self.scripts = 0
   220          self._in_style = False
   221  
   222      def _css(self, text: str) -> None:
   223          for m in _CSS_LOAD.finditer(text or ""):
   224              v = m.group(1) or m.group(2)
   225              if v and not v.startswith("#"):
   226                  self.external.append(f"css:{v}")      # the page loads nothing: any CSS resource is a finding
   227  
   228      def handle_starttag(self, tag, attrs):
   229          d = {k.lower(): (v or "") for k, v in attrs}
   230          if tag == "script":
   231              self.scripts += 1
   232          if tag == "style":
   233              self._in_style = True
   234          if tag == "link" and d.get("href"):
   235              self.external.append(f"link:{d['href']}")  # stylesheets, preloads, icons: none is allowed
   236          self._css(d.get("style", ""))
   237          for k, v in d.items():
   238              if k.startswith("on"):
   239                  self.scripts += 1                     # an event handler is script
   240                  continue
   241              if k == "href" and tag == "a":
   242                  if v.startswith("#"):
   243                      continue
   244                  if _URLISH.match(v):
   245                      self.external.append(v)
   246                  else:
   247                      self.links.append((v, d.get("data-sha256")))
   248                  continue
   249              if k == "content":
   250                  if tag == "meta" and d.get("http-equiv", "").lower() == "refresh" and "url=" in v.lower():
   251                      self.external.append(f"meta refresh:{v[:80]}")
   252                  continue
   253              if k in _LOAD_ATTRS or k == "href":
   254                  for part in (v.split(",") if k == "srcset" else [v]):
   255                      part = part.strip()
   256                      if part and not part.startswith("#"):
   257                          self.external.append(f"{tag}[{k}]:{part[:80]}")
   258  
   259      def handle_endtag(self, tag):
   260          if tag == "style":
   261              self._in_style = False
   262  
   263      def handle_data(self, data):
   264          if self._in_style:
   265              self._css(data)
   266  
   267  
   268  def check(root: Path, name: str = ACCEPT) -> dict:
   269      """Read the page and the manifest back from disk and prove every link. `name` is the --run name (default acceptance-01)."""
   270      root = Path(root)
   271      O = root / "07-outputs" / name
   272      page, man = O / "review.html", O / "manifest.json"
   273      res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   274             "bad": [], "unlinked": [], "external": [], "scripts": 0}
   275      if not page.is_file() or not man.is_file():
   276          res["bad"].append("review.html or manifest.json is missing")
   277          return res
   278      try:
   279          manifest = json.loads(man.read_text(encoding="utf-8"))
   280      except ValueError:
   281          res["bad"].append("manifest.json is not JSON")
   282          return res
   283      p = _Links()
   284      p.feed(page.read_text(encoding="utf-8"))
   285      res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   286      by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   287      linked = set()
   288      root_r = root.resolve()
   289      for raw, want in p.links:
   290          parts = urlsplit(raw)
   291          if parts.scheme or parts.netloc or parts.query or parts.fragment:
   292              res["bad"].append(f"{raw}: not a plain relative file path")
   293              continue
   294          href = unquote(parts.path)
   295          target = (O / href).resolve()
   296          if not target.is_relative_to(root_r):
   297              res["bad"].append(f"{raw}: points outside the repo")
   298              continue
   299          if not target.is_file():
   300              res["bad"].append(f"{href}: no such file")
   301              continue
   302          res["resolved"] += 1
   303          got = sha256_file(target)
   304          if want != got:
   305              res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   306              continue
   307          if by_path.get(href, {}).get("sha256") != got:
   308              res["bad"].append(f"{href}: manifest disagrees with the file")
   309              continue
   310          res["hash_ok"] += 1
   311          linked.add(href)
   312      res["unlinked"] = sorted(set(by_path) - linked)[:20]
   313      if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
   314          need = {rel_to(O, q) for q in a_files(root, name)}
   315          ev = {e.get("path") for e in manifest.get("evidence", [])}
   316          if not need or need - ev:
   317              res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
   318      seen_now = {rel_to(O, q) for q in o_files(O)}
   319      extra = sorted(seen_now - set(by_path))[:20]
   320      if extra:
   321          res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   322      if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   323          res["bad"].append("o_digest in the manifest is stale")
   324      res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   325      return res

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_decision_ticks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_acceptance_core.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 14ms:
     1  """The signed decision for AEO claims binds the claim text, not the person's tick: a tick written after the approval keeps the
     2  record valid, while any change to a claim, its evidence, its agent verdict, or a tick written before approval voids it."""
     3  from __future__ import annotations
     4  
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  from verify import decisions
    10  
    11  CLAIMS = """# Claims for p
    12  
    13  | id | claim | evidence | agent check | person tick |
    14  |---|---|---|---|---|
    15  | C1 | The studio is in Los Angeles. | E1 | supported (Sol supported; Jev 0.90) | {t1} |
    16  | C2 | It fixes one workflow. | E2 | supported (Sol supported; Jev 0.82) | {t2} |
    17  """
    18  REC = {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"], "what": "x",
    19         "files": [], "globs": ["07-outputs/aeo/pages/**/*"], "tickless": ["07-outputs/aeo/pages/*/claims.md"]}
    20  
    21  
    22  class TicklessDigest(unittest.TestCase):
    23      def setUp(self):
    24          self._t = tempfile.TemporaryDirectory()
    25          self.addCleanup(self._t.cleanup)
    26          self.root = Path(self._t.name)
    27          self.page = self.root / "07-outputs/aeo/pages/p"
    28          self.page.mkdir(parents=True)
    29          (self.page / "page.md").write_text("page text\n", encoding="utf-8")
    30          self.write("[ ]", "[ ]")
    31  
    32      def write(self, t1, t2, text=None):
    33          (self.page / "claims.md").write_text(text or CLAIMS.format(t1=t1, t2=t2), encoding="utf-8")
    34  
    35      def digest(self):
    36          return decisions.digest_for(self.root, REC)
    37  
    38      def test_ticks_written_after_approval_keep_the_digest(self):
    39          before = self.digest()
    40          self.write("[x] Meagan 2026-11-19", "[x] Meagan 2026-11-19")
    41          self.assertEqual(self.digest(), before)
    42  
    43      def test_a_changed_claim_changes_the_digest(self):
    44          before = self.digest()
    45          self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("Los Angeles", "New York"))
    46          self.assertNotEqual(self.digest(), before)
    47  
    48      def test_a_changed_agent_verdict_changes_the_digest(self):
    49          before = self.digest()
    50          self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("Jev 0.90", "Jev 0.95"))
    51          self.assertNotEqual(self.digest(), before)
    52  
    53      def test_a_changed_evidence_id_changes_the_digest(self):
    54          before = self.digest()
    55          self.write("[ ]", "[ ]", CLAIMS.format(t1="[ ]", t2="[ ]").replace("| E2 |", "| E9 |"))
    56          self.assertNotEqual(self.digest(), before)
    57  
    58      def test_a_changed_page_changes_the_digest(self):
    59          before = self.digest()
    60          (self.page / "page.md").write_text("other page text\n", encoding="utf-8")
    61          self.assertNotEqual(self.digest(), before)
    62  
    63      def test_a_file_outside_the_tickless_globs_is_hashed_whole(self):
    64          (self.page / "notes.md").write_text("| a | b | c | d | e |\n", encoding="utf-8")
    65          before = self.digest()
    66          (self.page / "notes.md").write_text("| a | b | c | d | f |\n", encoding="utf-8")
    67          self.assertNotEqual(self.digest(), before)
    68  
    69      def test_the_real_records_blank_only_the_aeo_claims_files(self):
    70          for rid in ("G1-claims-aeo", "I3-aeo"):
    71              spec = next(r for r in decisions.RECORDS if r["id"] == rid)
    72              self.assertEqual(spec["tickless"], ["07-outputs/acceptance-01/aeo/pages/*/claims.md"])
    73  
    74  
    75  if __name__ == "__main__":
    76      unittest.main()

 succeeded in 4ms:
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
    12  
    13  
    14  class RootCase(unittest.TestCase):
    15      def setUp(self):
    16          tmp = tempfile.TemporaryDirectory(prefix="verify-review-test-")
    17          self.addCleanup(tmp.cleanup)
    18          self.root = Path(tmp.name).resolve()
    19  
    20      def put(self, rel, text="evidence\n"):
    21          path = self.root / rel
    22          path.parent.mkdir(parents=True, exist_ok=True)
    23          path.write_text(text, encoding="utf-8")
    24          return path
    25  
    26      def rubric(self):
    27          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text(encoding="utf-8"))
    28  
    29  
    30  class FindingCauseTests(RootCase):
    31      def compile(self, bullets, fixes, *, rerun=False):
    32          source = "08-audit/reviews/P98-sol.md"
    33          self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
    34          self.put(f"08-audit/reviews/P98{'R' if rerun else ''}-fixes.md", fixes)
    35          with mock.patch.object(findings, "PACKAGES", ["P98"]), \
    36                  mock.patch.object(findings, "TRACKED", {}), \
    37                  mock.patch.object(findings, "RERUNS", {"P98": source} if rerun else {}):
    38              return findings.summary(findings.compile_findings(self.root))
    39  
    40      def test_a_spelling_fix_at_the_same_location_leaves_the_block_open(self):
    41          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    42                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling and tested |\n")
    43          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    44  
    45      def test_a_location_without_a_cause_cannot_dispose_of_a_finding(self):
    46          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    47                                "| B1 | a.py:10 | FIXED | tested |\n")
    48          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    49  
    50      def test_each_cause_at_a_shared_location_needs_its_own_disposition(self):
    51          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated\n"
    52                                "- BLOCK [a.py:10](a): missing run lock",
    53                                "| B1 | a.py:10 evidence is unauthenticated | FIXED | tested |\n")
    54          self.assertEqual(result["open_block"], ["P98-B-unaccounted-2"])
    55  
    56      def test_matching_cause_allows_markdown_and_path_prefixes(self):
    57          result = self.compile("- BLOCK [src/a.py:10](src/a.py#L10): **Missing run lock**.",
    58                                "| B2 | `a.py:10` missing run lock | FIXED | tested |\n")
    59          self.assertEqual(result["open_block"], [])
    60  
    61      def test_different_operators_in_the_cause_do_not_match(self):
    62          result = self.compile("- BLOCK [a.py:10](a): accepts count <= 0",
    63                                "| B1 | a.py:10 accepts count >= 0 | FIXED | tested |\n")
    64          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    65  
    66      def test_secondary_locations_remain_part_of_the_cause(self):
    67          result = self.compile("- BLOCK [a.py:10](a): trusts the result at b.py:20",
    68                                "| B1 | a.py:10 trusts the result at c.py:30 | FIXED | tested |\n")
    69          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    70  
    71      def test_a_locationless_disposition_is_ambiguous_between_identical_causes(self):
    72          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    73                                "- BLOCK [b.py:20](b): missing run lock",
    74                                "| B1 | missing run lock | FIXED | tested |\n")
    75          self.assertEqual(result["open_block"], ["P98-B-unaccounted-1", "P98-B-unaccounted-2"])
    76  
    77      def test_two_dispositions_for_one_finding_are_ambiguous(self):
    78          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    79                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    80                                "| B2 | a.py:10 missing run lock | FIXED | tested again |\n")
    81          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    82  
    83      def test_a_rerun_block_cannot_be_closed_by_a_different_cause_at_the_same_location(self):
    84          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    85                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling |\n", rerun=True)
    86          self.assertIn("P98R-B1", result["open_block"])
    87  
    88      def test_duplicate_rerun_dispositions_cannot_close_the_finding(self):
    89          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    90                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    91                                "| B1 | a.py:10 missing run lock | FIXED | tested again |\n", rerun=True)
    92          self.assertIn("P98R-B1", result["open_block"])
    93  
    94      def test_a_rerun_disposition_without_a_location_cannot_choose_between_identical_causes(self):
    95          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    96                                "- BLOCK [b.py:20](b): missing run lock",
    97                                "| B1 | missing run lock | FIXED | tested |\n", rerun=True)
    98          self.assertEqual(result["open_block"], ["P98R-B1", "P98R-B2"])
    99  
   100      def test_rerun_secondary_links_match_the_same_plain_text_cause(self):
   101          result = self.compile("- BLOCK [a.py:10](a): trusts the result at [b.py:20](b)",
   102                                "| B1 | a.py:10 trusts the result at b.py:20 | FIXED | tested |\n", rerun=True)
   103          self.assertEqual(result["open_block"], [])
   104  
   105      def test_a_complete_long_cause_can_be_disposed_of(self):
   106          cause = "missing run lock " + "during scoring " * 20
   107          result = self.compile(f"- BLOCK [a.py:10](a): {cause}",
   108                                f"| B1 | a.py:10 {cause} | FIXED | tested |\n")
   109          self.assertEqual(result["open_block"], [])
   110  
   111      def test_rerun_causes_differing_after_240_characters_do_not_match(self):
   112          prefix = "a.py:10 " + "during scoring " * 20
   113          result = self.compile(f"- BLOCK {prefix}missing run lock",
   114                                f"| B1 | {prefix}spelling mistake | FIXED | tested |\n", rerun=True)
   115          self.assertIn("P98R-B1", result["open_block"])
   116  
   117  
   118  class I3RecordTests(RootCase):
   119      def setUp(self):
   120          super().setUp()
   121          people = (REAL_ROOT / "05-brand/people.json").read_text(encoding="utf-8")
   122          self.put("05-brand/people.json", people)
   123          self.devin = next(p["slack_user_id"] for p in json.loads(people)["people"] if p["id"] == "devin")
   124          self.examples = {
   125              "I3-still": [f"07-outputs/acceptance-01/stills/{kind}-{n:02d}.png"
   126                           for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)],
   127              "I3-script": [f"07-outputs/acceptance-01/week/day-{n:02d}.md" for n in range(1, 9)],
   128          }
   129          for paths in self.examples.values():
   130              for path in paths:
   131                  self.put(path)
   132          decisions._write(self.root, [{"kind": "card", "channel": decisions.CHANNEL, "ts": "100.1"}])
   133  
   134      def test_stills_and_scripts_can_be_signed_and_changed_bytes_invalidate_each_record(self):
   135          for rid, examples in self.examples.items():
   136              with self.subTest(record=rid):
   137                  spec = next((r for r in decisions.RECORDS if r["id"] == rid), None)
   138                  self.assertIsNotNone(spec, f"missing required record {rid}")
   139                  self.assertEqual(spec["who"], ["devin"])
   140                  self.assertEqual(spec["rubric"], ["I3"])
   141                  self.assertTrue(set(examples) <= set(decisions.bound_files(self.root, spec)))
   142                  digest = decisions.digest_for(self.root, spec)
   143                  msg = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
   144                  reader = lambda ch, th: [msg]
   145                  decisions.record(self.root, rid, channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2", reader=reader)
   146                  self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "recorded")
   147                  self.put(examples[-1], "changed example\n")
   148                  self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "invalid")
   149  
   150      def test_valid_i3_examples_wait_for_people_instead_of_failing_the_machine_check(self):
   151          for spec in decisions.RECORDS:
   152              if "I3" in spec.get("rubric", []):
   153                  for path in spec.get("files", []):
   154                      self.put(path)
   155          for name in ("warm", "cold"):
   156              self.put(f"07-outputs/acceptance-01/email/{name}.eml")
   157          self.put("07-outputs/acceptance-01/email/evidence/claims.md")
   158          for n in range(1, 4):
   159              for name in ("page.md", "index.html", "claims.md"):
   160                  self.put(f"07-outputs/acceptance-01/aeo/pages/p{n}/{name}")
   161          shared = ctxmod.Shared(self.root, "i3-regression")
   162          self.addCleanup(shared.close)
   163          shared.dec = decisions.status(self.root, offline=True)
   164          ctx = ctxmod.Ctx(shared, "I3")
   165          check = runner.load_check(REAL_ROOT / "08-audit/checks/I3.py")
   166          # The gate's pytest suite is a separate subprocess; this test exercises I3's record and file checks.
   167          with mock.patch.object(checklib, "pytest_part", return_value=("identity gate tests", True, "covered separately")):
   168              result = check(ctx)
   169          self.assertTrue(result.get("waiting_on_person"), result)
   170          self.assertFalse(result["passed"])
   171  
   172  
   173  class SelectedIndexTests(RootCase):
   174      def test_phase_one_builds_and_validates_the_selected_run(self):
   175          self.put("07-outputs/acceptance-01/legacy.txt", "legacy\n")
   176          self.put("07-outputs/acceptance-02/selected.txt", "selected\n")
   177          result = index.build(self.root, phase=1, name="acceptance-02")
   178          self.assertTrue(result["ok"], result)
   179          self.assertEqual(result["page"], "07-outputs/acceptance-02/review.html")
   180          manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
   181          self.assertEqual(manifest["acceptance"], "acceptance-02")
   182          self.assertEqual(manifest["base"], "07-outputs/acceptance-02")
   183          self.assertEqual([f["path"] for f in manifest["files"]], ["selected.txt"])
   184          self.assertFalse((self.root / "07-outputs/acceptance-01/review.html").exists())
   185          self.put("07-outputs/acceptance-02/selected.txt", "changed selected bytes\n")
   186          self.assertFalse(index.check(self.root, "acceptance-02")["ok"])
   187  
   188      def test_runner_indexes_the_selected_scorecard_checks_and_decisions(self):
   189          self.rubric()
   190          legacy = self.put("07-outputs/acceptance-01/review.html", "keep legacy page\n")
   191          self.put("07-outputs/acceptance-01/manifest.json", "keep legacy manifest\n")
   192          self.put("07-outputs/acceptance-02/selected.txt")
   193          self.put("08-audit/acceptance-02/decisions.jsonl", json.dumps({
   194              "kind": "outstanding", "id": "selected-person", "who": ["devin"], "what": "Selected run review"}) + "\n")
   195          with mock.patch.object(runner, "SLOW", ()):
   196              doc, _ = runner.run_all(self.root, name="acceptance-02", offline=True, rebuild_db=False, say=lambda _: None)
   197          self.assertEqual(doc["index"]["page"], "07-outputs/acceptance-02/review.html")
   198          self.assertTrue(doc["index"]["ok"], doc["index"])
   199          self.assertEqual(legacy.read_text(), "keep legacy page\n")
   200          self.assertEqual((legacy.parent / "manifest.json").read_text(), "keep legacy manifest\n")
   201          manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
   202          evidence = {e["path"] for e in manifest["evidence"]}
   203          self.assertIn("../../08-audit/acceptance-02/checks/A1.json", evidence)
   204          self.assertIn("../../08-audit/acceptance-02/scorecard.md", evidence)
   205          self.assertIn("../../08-audit/acceptance-02/decisions.jsonl", evidence)
   206          self.assertFalse(any("acceptance-01" in path for path in evidence))
   207          page = (self.root / "07-outputs/acceptance-02/review.html").read_text()
   208          self.assertIn(doc["run_id"], page)
   209          self.assertIn("selected-person", page)
   210  
   211  
   212  class AstraLockTests(RootCase):
   213      def setUp(self):
   214          super().setUp()
   215          self.rubric()
   216          self.put("07-outputs/acceptance-01/item.txt")
   217          self.check = self.put("08-audit/acceptance-01/checks/A1.json", "completed check\n")
   218          snapshot = astra.evidence_snapshot
   219          self.popen = astra.subprocess.Popen
   220  
   221          def retained_snapshot(root):
   222              path = snapshot(root)
   223              self.addCleanup(shutil.rmtree, path, True)
   224              return path
   225  
   226          for patch in (mock.patch.object(astra, "evidence_snapshot", side_effect=retained_snapshot),
   227                        mock.patch.object(astra.subprocess, "Popen", return_value=mock.Mock(returncode=0, poll=lambda: 0)),
   228                        mock.patch.object(astra.time, "sleep", return_value=None)):
   229              patch.start()
   230              self.addCleanup(patch.stop)
   231  
   232      def run_astra(self):
   233          return astra.run(self.root, only=["foundation"], say=lambda _: None)
   234  
   235      def test_a_running_verifier_blocks_astra_before_it_deletes_completed_records(self):
   236          with runner._take_run_lock(self.root):
   237              with self.assertRaises(runner.RunLocked):
   238                  self.run_astra()
   239              self.assertEqual(self.check.read_text(), "completed check\n")
   240  
   241      def test_astra_holds_the_shared_lock_while_scoring_and_assembling(self):
   242          phases = []
   243          assemble = astra.assemble
   244  
   245          def scoring(*args, **kwargs):
   246              phases.append("scoring")
   247              with self.assertRaises(runner.RunLocked):
   248                  with runner._take_run_lock(self.root):
   249                      pass
   250              return mock.Mock(returncode=0, poll=lambda: 0)
   251  
   252          def assembling(*args, **kwargs):
   253              phases.append("assembly")
   254              with self.assertRaises(runner.RunLocked):
   255                  with runner._take_run_lock(self.root):
   256                      pass
   257              return assemble(*args, **kwargs)
   258  
   259          with mock.patch.object(astra.subprocess, "Popen", side_effect=scoring), \
   260                  mock.patch.object(astra, "assemble", side_effect=assembling):
   261              self.run_astra()
   262          self.assertEqual(phases, ["scoring", "assembly"])
   263          with runner._take_run_lock(self.root):
   264              pass
   265  
   266      def test_astra_releases_the_lock_after_a_launch_failure(self):
   267          with mock.patch.object(astra.subprocess, "Popen", side_effect=RuntimeError("launch failed")):
   268              with self.assertRaisesRegex(RuntimeError, "launch failed"):
   269                  self.run_astra()
   270          with runner._take_run_lock(self.root):
   271              pass
   272  
   273      def test_a_later_launch_failure_reaps_started_sections_before_unlocking(self):
   274          child = self.popen([sys.executable, "-c", "import time; time.sleep(60)"],
   275                             stdin=astra.subprocess.DEVNULL, stdout=astra.subprocess.DEVNULL,
   276                             stderr=astra.subprocess.DEVNULL)
   277  
   278          def cleanup():
   279              if child.poll() is None:
   280                  child.kill()
   281              child.wait(timeout=5)
   282  
   283          self.addCleanup(cleanup)
   284          terminate, wait = child.terminate, child.wait
   285  
   286          def stop_under_lock():
   287              with self.assertRaises(runner.RunLocked):
   288                  with runner._take_run_lock(self.root):
   289                      pass
   290              terminate()
   291  
   292          def reap_under_lock(*args, **kwargs):
   293              with self.assertRaises(runner.RunLocked):
   294                  with runner._take_run_lock(self.root):
   295                      pass
   296              return wait(*args, **kwargs)
   297  
   298          with mock.patch.object(astra.subprocess, "Popen", side_effect=[child, RuntimeError("launch failed")]), \
   299                  mock.patch.object(child, "terminate", side_effect=stop_under_lock), \
   300                  mock.patch.object(child, "wait", side_effect=reap_under_lock):
   301              with self.assertRaisesRegex(RuntimeError, "launch failed"):
   302                  astra.run(self.root, only=["foundation", "gates"], say=lambda _: None)
   303              self.assertIsNotNone(child.poll(), "a section kept writing after the run unlocked")
   304          with runner._take_run_lock(self.root):
   305              pass

 succeeded in 14ms:
     1  """Acceptance-core regressions. Evidence and mutations stay in throwaway roots."""
     2  import importlib.util
     3  import json
     4  import os
     5  import shutil
     6  import tempfile
     7  import unittest
     8  from pathlib import Path
     9  from unittest import mock
    10  
    11  from _lib.hashing import sha256_file, sha256_json
    12  from _lib.tests.helpers import REAL_ROOT
    13  from judge import core
    14  from verify import astra, capmeasure, checklib, ctx as ctxmod, daylib, findings, runner, vrubric
    15  
    16  
    17  def load_file(name, path):
    18      spec = importlib.util.spec_from_file_location(name, path)
    19      module = importlib.util.module_from_spec(spec)
    20      spec.loader.exec_module(module)
    21      return module
    22  
    23  
    24  class EvidenceCase(unittest.TestCase):
    25      def setUp(self):
    26          tmp = tempfile.TemporaryDirectory(prefix="verify-core-test-")
    27          self.addCleanup(tmp.cleanup)
    28          self.root = Path(tmp.name).resolve() / "engine"
    29          self.root.mkdir()
    30          self.shared = ctxmod.Shared(self.root, "core-test")
    31          self.addCleanup(self.shared.close)
    32          self.ctx = ctxmod.Ctx(self.shared, "D1")
    33  
    34      def put(self, rel, text):
    35          p = self.root / rel
    36          p.parent.mkdir(parents=True, exist_ok=True)
    37          p.write_text(text, encoding="utf-8")
    38          return p
    39  
    40  
    41  class EvidenceHashTests(EvidenceCase):
    42      def test_same_size_rewrite_with_restored_mtime_invalidates_manifest(self):
    43          p = self.put("output/item.txt", "original")
    44          before = p.stat()
    45          self.put("output/manifest.json", json.dumps({"outputs": [{"path": "item.txt", "sha256": sha256_file(p)}]}))
    46          self.assertTrue(checklib.manifest_part(self.ctx, "output")[1])
    47          p.write_text("modified")
    48          os.utime(p, ns=(before.st_atime_ns, before.st_mtime_ns))
    49          self.assertEqual((p.stat().st_size, p.stat().st_mtime_ns), (before.st_size, before.st_mtime_ns))
    50          self.assertFalse(checklib.manifest_part(self.ctx, "output")[1])
    51          other = ctxmod.Ctx(self.shared, "D2")
    52          self.assertEqual(other.sha(p), sha256_file(p))
    53          self.assertEqual(self.ctx.inputs["output/item.txt"], sha256_file(p))
    54  
    55  
    56  class SelectedDayTests(EvidenceCase):
    57      def setUp(self):
    58          super().setUp()
    59          self.shared.acceptance = "acceptance-02"
    60          self.ctx = ctxmod.Ctx(self.shared, "D1")
    61          for v in ("v1", "v2"):
    62              p = self.put(f"07-outputs/acceptance-01/day01/{v}/final-9x16.mp4", "old video")
    63              qc = {"sha256": sha256_file(p), "checks": [{"id": i, "rubric": "D1", "level": "required", "pass": True}
    64                                                         for i in daylib.REQUIRED_QC["D1"]]}
    65              self.put(f"07-outputs/acceptance-01/day01/{v}/qc.json", json.dumps(qc))
    66  
    67      def test_missing_selected_packs_do_not_borrow_another_run(self):
    68          self.assertEqual(daylib.versions(self.ctx), [])
    69          self.assertEqual(daylib.qc_for(self.ctx, "v1"), {})
    70          self.assertFalse(daylib.qc_part(self.ctx, "v1", "D1")[1])
    71          self.assertFalse(self.ctx.path(daylib.rel("v1", "final-9x16.mp4")).exists())
    72  
    73      def test_legacy_check_paths_and_helpers_inspect_selected_bytes(self):
    74          selected = self.ctx.O / "day01"
    75          shutil.copytree(self.root / "07-outputs/acceptance-01/day01", selected)
    76          self.assertEqual(daylib.versions(self.ctx), ["v1", "v2"])
    77          self.assertTrue(daylib.qc_part(self.ctx, "v1", "D1")[1])
    78          final = selected / "v1/final-9x16.mp4"
    79          self.assertEqual(self.ctx.path(daylib.rel("v1", "final-9x16.mp4")), final)
    80          self.assertEqual(self.ctx.path(daylib.DAY), selected)
    81          final.write_text("corrupt selected bytes")
    82          self.assertFalse(daylib.qc_part(self.ctx, "v1", "D1")[1])
    83          self.assertTrue(all("acceptance-02" in p for p in self.ctx.inputs))
    84  
    85  
    86  class FindingIdentityTests(EvidenceCase):
    87      def compile(self, bullets, fixes, rerun=False):
    88          source = findings.RERUNS["P11"] if rerun else "08-audit/reviews/P98-sol.md"
    89          pk = "P11" if rerun else "P98"
    90          self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
    91          self.put(f"08-audit/reviews/{pk}{'R' if rerun else ''}-fixes.md", fixes)
    92          with mock.patch.object(findings, "PACKAGES", [pk]), mock.patch.object(findings, "TRACKED", {}):
    93              return findings.summary(findings.compile_findings(self.root))
    94  
    95      def test_unrelated_fixed_disposition_cannot_replace_reviewer_block(self):
    96          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    97                                "| B1 | b.py:20 unrelated issue | FIXED | tested the unrelated fix |\n")
    98          self.assertTrue(result["open_block"])
    99  
   100      def test_actual_finding_matches_even_with_global_numbering(self):
   101          result = self.compile("- WARN [a.py:1](a): warning\n- BLOCK [b.py:2](b): broken lock",
   102                                "| W1 | a.py:1 warning | FIXED | tested |\n| B2 | b.py:2 broken lock | FIXED | tested |\n")
   103          self.assertEqual(result["open_block"], [])
   104  
   105      def test_dispositions_cannot_both_cover_one_finding(self):
   106          result = self.compile("- BLOCK [a.py:1](a): first\n- BLOCK [b.py:2](b): second",
   107                                "| B1 | a.py:1 first | FIXED | tested |\n| B2 | a.py:1 first | FIXED | tested again |\n")
   108          self.assertTrue(result["open_block"])
   109  
   110      def test_unrelated_rerun_disposition_cannot_close_a_block(self):
   111          result = self.compile("- BLOCK [a.py:1](a): broken lock",
   112                                "| B1 | b.py:2 unrelated | FIXED | tested |\n", rerun=True)
   113          self.assertIn("P11R-B1", result["open_block"])
   114  
   115      def test_unrelated_disposition_cannot_overwrite_the_unaccounted_id(self):
   116          result = self.compile("- BLOCK [a.py:1](a): broken lock",
   117                                "| # | Finding | Verdict | Fix |\n| B-unaccounted-1 | b.py:2 unrelated | FIXED | tested |\n")
   118          self.assertIn("P98-B-unaccounted-1", result["open_block"])
   119  
   120  
   121  helpers = load_file("verifier_judge_helpers", REAL_ROOT / "03-pipelines/judge/tests/judge_helpers.py")
   122  
   123  
   124  class PanelAuthenticationTests(helpers.PackCase):
   125      def setUp(self):
   126          super().setUp()
   127          self.lock_all()
   128          core.open_key(self.pack)
   129          shared = ctxmod.Shared(self.root, "panel-test")
   130          self.addCleanup(shared.close)
   131          self.ctx = ctxmod.Ctx(shared, "I2")
   132  
   133      def evaluate(self):
   134          return checklib._evaluate_pack(self.ctx, core, self.pack.parent)
   135  
   136      def rewrite_ledger(self, rows):
   137          prev = core.GENESIS
   138          for i, row in enumerate(rows):
   139              row.update(seq=i, prev=prev)
   140              row["hash"] = core._entry_hash(row)
   141              prev = row["hash"]
   142          (self.pack / "ledger.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
   143  
   144      def test_authentic_opened_pack_passes_without_writes(self):
   145          before = core.tree_files(self.pack)
   146          self.assertTrue(self.evaluate()["passed"])
   147          self.assertEqual(core.tree_files(self.pack), before)
   148  
   149      def test_opened_key_and_rehashed_ledger_cannot_replace_a_sealed_key(self):
   150          (self.pack / "sealed/key.enc.json").unlink()
   151          result = self.evaluate()
   152          self.assertFalse(result["passed"])
   153          self.assertTrue(result["why"])
   154  
   155      def test_rehashed_locks_without_authentication_fail(self):
   156          rows = core.ledger_read(self.pack)
   157          for row in rows:
   158              if row["event"] == "lock":
   159                  row["data"].pop("mac", None)
   160          self.rewrite_ledger(rows)
   161          self.assertTrue(core.ledger_verify(rows)[0])
   162          self.assertFalse(self.evaluate()["passed"])
   163  
   164      def test_rewritten_ballot_and_rehashed_lock_fail_with_old_mac(self):
   165          rows = core.ledger_read(self.pack)
   166          bp = self.pack / "ballots/j1.json"
   167          ballot = json.loads(bp.read_text())
   168          label = next(l for l, r in self.key()["labels"]["j1"].items() if r == "candidate")
   169          ballot["items"][label]["scores"][core.DIMENSIONS[0]] = 4
   170          bp.write_text(json.dumps(ballot))
   171          for row in rows:
   172              if row["event"] == "lock" and row["data"]["judge"] == "j1":
   173                  row["data"]["ballot_sha256"] = sha256_json(ballot)
   174          self.rewrite_ledger(rows)
   175          self.assertFalse(self.evaluate()["passed"])
   176  
   177  
   178  class ReadOnlyTests(EvidenceCase):
   179      def test_full_read_only_run_never_starts_the_product_producer(self):
   180          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
   181          commands = []
   182  
   183          def run(cx, argv, *_a):
   184              commands.append(argv)
   185              # Model the producer's actual QC side effect, without invoking any real tools.
   186              if "product" in argv and "check" in argv:
   187                  self.put("assets/product-work/qc/measurement.txt", "producer wrote here")
   188              return ctxmod.Cmd(argv, 0, "", 0)
   189  
   190          before = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
   191          with mock.patch.object(ctxmod.Ctx, "_run", run):
   192              runner.run_all(self.root, write=False, offline=True, rebuild_db=False, index=False, say=lambda _: None)
   193          after = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
   194          self.assertEqual(after, before)
   195          self.assertFalse(any("product" in argv and "check" in argv for argv in commands))
   196  
   197      def test_caption_measurement_scratch_is_temporary_and_removed_on_failure(self):
   198          self.put("captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nA caption\n")
   199          paths = []
   200  
   201          def decode(argv, **_kw):
   202              paths.append(Path(argv[-1]))
   203              return ctxmod.Cmd(argv, 1, "decode failed", 0)
   204  
   205          self.ctx.sh = decode
   206          result = capmeasure.measure(self.ctx, "v1", "film.mp4", "captions.vtt")
   207          self.assertFalse(result["ok"])
   208          self.assertEqual(len(paths), 1)
   209          self.assertFalse(paths[0].is_relative_to(self.root))
   210          self.assertFalse(paths[0].parent.exists())
   211  
   212  
   213  class AstraLaunchTests(EvidenceCase):
   214      def test_launcher_retains_an_i4_snapshot_and_uses_the_supported_reader(self):
   215          i4 = load_file("verifier_launch_i4", REAL_ROOT / "08-audit/checks/I4.py")
   216          rubric = self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
   217          self.put("01-plan/SPEC.md", "spec evidence\n")
   218          self.put("data/evidence.jsonl", '{"proof":true}\n')
   219          self.put("07-outputs/acceptance-01/item.txt", "output evidence\n")
   220          for rel in ("08-audit/acceptance-01/checks/A1.json", "08-audit/verify/old/score.json",
   221                      "07-outputs/acceptance-01/scorecard.md", "data/__pycache__/cached.pyc"):
   222              self.put(rel, "forbidden generated answer")
   223          rows = vrubric.load(self.root)
   224          launched = {}
   225  
   226          def launch(argv, **kw):
   227              launched.update(argv=argv, **kw)
   228              return mock.Mock()
   229  
   230          with mock.patch.object(astra.subprocess, "Popen", side_effect=launch):
   231              astra.run_section(self.root, "foundation", ["A1"], rows)
   232          snapshot = Path(launched["cwd"]).resolve()
   233          if snapshot != self.root and not snapshot.is_relative_to(self.root):
   234              self.addCleanup(shutil.rmtree, snapshot, True)
   235          base, files = i4._snapshot(self.root, snapshot)
   236          self.assertEqual(launched["argv"][launched["argv"].index("-C") + 1], str(base))
   237          self.assertIn("--skip-git-repo-check", launched["argv"])   # the authenticated snapshot cannot contain .git
   238          self.assertIn("--ignore-user-config", launched["argv"])
   239          self.assertEqual(launched["argv"][-1], astra.PROMPT.format(rows=astra._rows_text(rows, ["A1"])))
   240          self.assertEqual(files["01-plan/RUBRIC.md"], sha256_file(rubric))
   241          self.assertIn("07-outputs/acceptance-01/item.txt", files)
   242          self.assertFalse(any("scorecard.md" in p or "checks/" in p or "__pycache__" in p for p in files))
   243          receipt = astra._read_receipt(self.root, "foundation")
   244          self.assertEqual(receipt["snapshot"], str(snapshot))
   245          prompt = launched["argv"][-1]
   246          self.assertIn("/bin/sh", prompt)
   247          self.assertIn('"login": false', prompt)
   248          self.assertIn("/bin/cat -- 01-plan/RUBRIC.md", prompt)
   249          args = {"cmd": "/bin/cat -- 01-plan/RUBRIC.md", "shell": "/bin/sh", "login": False, "workdir": str(base)}
   250          pl = {"type": "function_call", "name": "exec_command", "arguments": json.dumps(args)}
   251          self.assertEqual(i4._read_call(pl, base, files), ["01-plan/RUBRIC.md"])
   252          self.assertEqual(i4._inspection(pl, base, ["01-plan/RUBRIC.md"])[0], rubric.read_text())
   253  
   254          # Authenticate the launcher-selected cwd, canonical prompt, completed rubric/supporting reads,
   255          # and final answer together through the real I4 validators, without making a model call.
   256          sid = "[masked:18]-[masked:17]"
   257          answer = json.dumps({"rows": [{"id": "A1", "status": "fail", "reason": "Fixture evidence lacks the required proof.",
   258                                          "evidence": ["01-plan/SPEC.md", "data/evidence.jsonl"]}]})
   259          records = [{"type": "session_meta", "payload": {"id": sid, "cwd": str(base)}},
   260                     {"type": "turn_context", "payload": {"model": astra.MODEL, "sandbox_policy": {"type": "read-only"}}},
   261                     {"type": "response_item", "payload": {"type": "message", "role": "user",
   262                      "content": [{"type": "input_text", "text": prompt}]}}]
   263          for n, rel in enumerate(("01-plan/RUBRIC.md", "01-plan/SPEC.md", "data/evidence.jsonl")):
   264              args = {"cmd": f"/bin/cat -- {rel}", "shell": "/bin/sh", "login": False, "workdir": str(base)}
   265              records += [{"type": "response_item", "payload": {"type": "function_call", "name": "exec_command",
   266                           "call_id": str(n), "arguments": json.dumps(args)}},
   267                          {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(n),
   268                           "output": json.dumps({"exit_code": 0, "output": (base / rel).read_text()})}}]
   269          records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": answer}})
   270          store = self.root.parent / "sessions"
   271          rollout = store / "2026/11/20" / f"rollout-test-{sid}.jsonl"
   272          rollout.parent.mkdir(parents=True)
   273          rollout.write_text("".join(json.dumps(r) + "\n" for r in records))
   274          text = f"session id: {sid}\n\ncodex\n{answer}\ntokens used\n1\n"
   275          with mock.patch.object(i4.codegate, "_sessions_dir", return_value=store):
   276              self.assertTrue(i4.codegate._authenticate_session(text, self.root, model_expected=astra.MODEL)[0])
   277              self.assertEqual(i4._prompt_problems(self.root, text, ["A1"]), [])
   278              self.assertEqual(i4._session_problems(self.root, text), [])
   279  
   280      def test_snapshot_copies_regular_bytes_and_rejects_linked_output_evidence(self):
   281          self.put("01-plan/RUBRIC.md", "rubric\n")
   282          source = self.put("07-outputs/acceptance-01/item.txt", "output\n")
   283          link = source.with_name("linked.txt")
   284          link.symlink_to(source)
   285          with self.assertRaisesRegex(ValueError, "linked"):
   286              astra.evidence_snapshot(self.root)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1 420' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verifier_boundaries.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 17ms:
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
    13  from verify.tests.test_verify import Tmp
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
   156          super().setUp()
   157          people = (REAL_ROOT / "05-brand/people.json").read_text()
   158          self.put("05-brand/people.json", people)
   159          self.devin = next(p["slack_user_id"] for p in json.loads(people)["people"] if p["id"] == "devin")
   160          self.spec = next(r for r in decisions.RECORDS if r["id"] == "H2-monday-read")
   161          for rel in self.spec["files"]:
   162              self.put(rel, "approved old example\n")
   163              self.put(rel.replace("acceptance-01", "acceptance-02"), "unsigned changed example\n")
   164          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
   165  
   166      def sign_default(self):
   167          decisions._write(self.root, [{"kind": "card", "channel": decisions.CHANNEL, "ts": "100.1"}])
   168          digest = decisions.digest_for(self.root, self.spec)
   169          message = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
   170          self.reader = lambda ch, th: [message]
   171          decisions.record(self.root, self.spec["id"], channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2", reader=self.reader)
   172  
   173      def test_selected_run_never_credits_a_previous_run_approval_or_rewrites_its_log(self):
   174          self.sign_default()
   175          old_log = self.root / decisions.LOG
   176          before = old_log.read_bytes()
   177          doc, _ = runner.run_all(self.root, only=["H2"], name="acceptance-02", reader=self.reader,
   178                                  rebuild_db=False, index=False, say=lambda _: None)
   179          self.assertEqual(doc["decisions"][self.spec["id"]], "outstanding")
   180          self.assertEqual(old_log.read_bytes(), before)
   181          selected = self.root / "08-audit/acceptance-02/decisions.jsonl"
   182          rows = [json.loads(line) for line in selected.read_text().splitlines()]
   183          outstanding = next(r for r in rows if r["id"] == self.spec["id"])
   184          self.assertEqual(set(outstanding["files"]), {"07-outputs/acceptance-02/learning/monday.md",
   185                                                     "07-outputs/acceptance-02/learning/dashboard.html"})
   186  
   187      def test_copied_previous_run_approval_is_invalid_even_for_identical_shared_files(self):
   188          self.sign_default()
   189          for rel in self.spec["files"]:
   190              self.put(rel.replace("acceptance-01", "acceptance-02"), "approved old example\n")
   191          old = (self.root / decisions.LOG).read_text()
   192          self.put("08-audit/acceptance-02/decisions.jsonl", old)
   193          doc, _ = runner.run_all(self.root, only=["H2"], write=False, name="acceptance-02", reader=self.reader,
   194                                  rebuild_db=False, index=False, say=lambda _: None)
   195          self.assertEqual(doc["decisions"][self.spec["id"]], "invalid")
   196  
   197      def test_selected_run_can_record_verify_and_invalidate_its_own_approval(self):
   198          # Same API as the default run; the optional name must reach storage and every bound file.
   199          decisions._write(self.root, [{"kind": "card", "channel": decisions.CHANNEL, "ts": "100.1"}], name="acceptance-02")
   200          digest = decisions.digest_for(self.root, self.spec, name="acceptance-02")
   201          msg = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
   202          reader = lambda ch, th: [msg]
   203          decisions.record(self.root, self.spec["id"], channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2",
   204                           reader=reader, name="acceptance-02")
   205          self.assertEqual(decisions.status(self.root, reader, name="acceptance-02")[self.spec["id"]]["state"], "recorded")
   206          self.put("07-outputs/acceptance-02/learning/monday.md", "changed after selected approval\n")
   207          self.assertEqual(decisions.status(self.root, reader, name="acceptance-02")[self.spec["id"]]["state"], "invalid")
   208          self.assertFalse((self.root / decisions.LOG).exists())
   209  
   210      def test_run_identity_binds_approvals_of_shared_findings_too(self):
   211          self.put("08-audit/findings.jsonl", "[]\n")
   212          spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   213          self.assertNotEqual(decisions.digest_for(self.root, spec),
   214                              decisions.digest_for(self.root, spec, name="acceptance-02"))
   215  
   216      def test_legacy_check_callers_use_selected_files_and_the_scope_is_restored(self):
   217          for spec in decisions.records_for("acceptance-02"):
   218              if "I3" in spec["rubric"]:
   219                  for rel in spec["files"]:
   220                      self.put(rel)
   221          for name in ("warm", "cold"):
   222              self.put(f"07-outputs/acceptance-02/email/{name}.eml")
   223          self.put("07-outputs/acceptance-02/email/evidence/claim.md")
   224          for n in range(1, 4):
   225              for name in ("page.md", "index.html", "claims.md"):
   226                  self.put(f"07-outputs/acceptance-02/aeo/pages/p{n}/{name}")
   227          shared = ctxmod.Shared(self.root, "selected-i3", "acceptance-02")
   228          self.addCleanup(shared.close)
   229          shared.dec = decisions.status(self.root, offline=True, name="acceptance-02")
   230          cx = ctxmod.Ctx(shared, "I3")
   231          fn = runner.load_check(REAL_ROOT / "08-audit/checks/I3.py")
   232          with mock.patch.object(checklib, "pytest_part", return_value=("identity tests", True, "covered separately")):
   233              result = fn(cx)
   234          self.assertTrue(result.get("waiting_on_person"), result)
   235          self.assertEqual(cx.path("07-outputs/acceptance-01/week/day-01.md"),
   236                           self.root / "07-outputs/acceptance-02/week/day-01.md")
   237          self.assertTrue(all("acceptance-01" not in rel for rel in cx.inputs))
   238          self.assertTrue(all("acceptance-01" in rel for rel in decisions.bound_files(self.root, self.spec)))
   239  
   240  
   241  if __name__ == "__main__":
   242      unittest.main()

 succeeded in 31ms:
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
    43          # The CLI's unittest argv varies by launcher; opt fixtures into the existing test-only store hook.
    44          patch = mock.patch.object(codegate, "_under_tests", return_value=True)
    45          patch.start()
    46          self.addCleanup(patch.stop)
    47  
    48      def session(self, out, model="gpt-6.1-sol", sandbox="read-only", complete=True, sid=None):
    49          """A fake Codex session store entry for a Sol review whose final message is `out` (the text after the `codex` marker).
    50          Returns the transcript text a `codex exec` run would have printed."""
    51          sid = sid or str(uuid.uuid4())
    52          d = self.store / "2026" / "11" / "19"
    53          d.mkdir(parents=True, exist_ok=True)
    54          rows = [{"type": "session_meta", "payload": {"id": sid}},
    55                  {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": sandbox}}}]
    56          if complete:
    57              rows.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": out}})
    58          (d / f"rollout-2026-11-19T00-00-00-{sid}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    59          head = HEAD.replace("sandbox: read-only\n", f"sandbox: {sandbox}\n").replace("gpt-6.1-sol", model) + f"session id: {sid}\n"
    60          return head + "codex\n" + out
    61  
    62      def put(self, rel, text):
    63          p = self.root / rel
    64          p.parent.mkdir(parents=True, exist_ok=True)
    65          p.write_text(text, encoding="utf-8")
    66          return p
    67  
    68  
    69  class RubricTests(unittest.TestCase):
    70      def test_real_rubric_is_100_points_and_nine_gates(self):
    71          rows = vrubric.load(REAL_ROOT)
    72          self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    73          self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    74          self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    75  
    76      def test_a_dropped_row_is_refused(self):
    77          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    78          lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    79          d = Path(tempfile.mkdtemp(prefix="rub-"))
    80          self.addCleanup(shutil.rmtree, d, True)
    81          (d / "01-plan").mkdir()
    82          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    83          with self.assertRaises(vrubric.RubricError):
    84              vrubric.load(d)
    85  
    86      def test_a_missing_gate_is_refused(self):
    87          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    88          lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    89          d = Path(tempfile.mkdtemp(prefix="rub-"))
    90          self.addCleanup(shutil.rmtree, d, True)
    91          (d / "01-plan").mkdir()
    92          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    93          with self.assertRaises(vrubric.RubricError):
    94              vrubric.load(d)
    95  
    96      def test_moving_points_between_rows_is_refused(self):
    97          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    98          lines = [ln for ln in t.splitlines() if not ln.startswith("| B3 |")]                  # drop B3 (3 points)
    99          lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
   100          d = Path(tempfile.mkdtemp(prefix="rub-"))
   101          self.addCleanup(shutil.rmtree, d, True)
   102          (d / "01-plan").mkdir()
   103          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
   104          with self.assertRaises(vrubric.RubricError):
   105              vrubric.load(d)
   106  
   107  
   108  class ScoreTests(unittest.TestCase):
   109      def setUp(self):
   110          self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
   111          self.ok = {r.id: rec(True, r.weight) for r in self.rows}
   112          self.nofind = {"open_block": []}
   113  
   114      def test_all_green_passes(self):
   115          s = runner.score(self.rows, self.ok, self.nofind)
   116          self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
   117  
   118      def test_97_fails_even_with_gates_green(self):
   119          recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
   120          s = runner.score(self.rows, recs, self.nofind)
   121          self.assertEqual(s["earned"], 97)
   122          self.assertFalse(s["pass"])
   123  
   124      def test_98_passes_at_the_mark(self):
   125          recs = dict(self.ok, B1=rec(False, 0))
   126          self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
   127  
   128      def test_a_red_gate_fails_a_perfect_score(self):
   129          recs = dict(self.ok, HG2=rec(False, 0))
   130          s = runner.score(self.rows, recs, self.nofind)
   131          self.assertEqual(s["earned"], 100)
   132          self.assertFalse(s["pass"])
   133          self.assertEqual(s["gates_green"], 1)
   134  
   135      def test_an_open_block_fails_a_perfect_score(self):
   136          self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
   137  
   138      def test_a_row_that_did_not_run_is_not_a_pass(self):
   139          recs = {k: v for k, v in self.ok.items() if k != "B1"}
   140          self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   141  
   142      def test_waiting_is_zero_and_listed(self):
   143          recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   144          s = runner.score(self.rows, recs, self.nofind)
   145          self.assertEqual(s["waiting_on_person"], ["B1"])
   146          self.assertEqual(s["earned"], 98)
   147  
   148      def test_an_astra_gap_over_two_fails_the_run_at_98(self):
   149          rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]
   150          mand = [{"name": n + " (full text)", "ok": True, "detail": "d"} for n in runner.ASTRA_MANDATORY]
   151          gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
   152          parts = [gap if p["name"].startswith(runner.ASTRA_GAP_PART) else p for p in mand]
   153          recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=parts))
   154          s = runner.score(rows, recs, self.nofind)
   155          self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
   156          planted = {"name": "planted: a code pass over an Astra fail is flagged", "ok": False, "detail": "x"}
   157          recs["I4"] = rec(False, 0, parts=mand + [planted])                    # I4 lost its 2 points on a planted part alone, gap held
   158          self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # 98 passes
   159          recs["I4"] = rec(False, 0, parts=[p for p in mand if not p["name"].startswith("the scorecard is not stale")])
   160          s = runner.score(rows, recs, self.nofind)
   161          self.assertFalse(s["pass"])                                          # a missing mandatory part (staleness) fails the run
   162          recs["I4"] = rec(False, 0, parts=[dict(p, ok=False) if p["name"].startswith("the 8 Astra sections") else p for p in mand])
   163          self.assertFalse(runner.score(rows, recs, self.nofind)["pass"])      # so does a failed independence part
   164  
   165      def test_scorecard_has_one_row_per_id(self):
   166          doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   167          for r in self.rows:
   168              self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   169                                    "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   170          md = runner.scorecard_md(doc, self.rows, self.ok)
   171          for r in self.rows:
   172              self.assertEqual(md.count(f"| {r.id} |"), 1)
   173  
   174  
   175  class CodeGateTests(Tmp):
   176      """The planted test: a changed check with no Sol review record scores 0."""
   177  
   178      def review(self, rid="Z1", body="print(1)\n", verdict="clean", model="gpt-6.1-sol", sandbox="read-only", model_out=None, confirm=False):
   179          rel = f"08-audit/checks/{rid}.py"
   180          self.put(rel, body)
   181          sha = sha256_file(self.root / rel)
   182          out = model_out if model_out is not None else f"No findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"
   183          tdir = "08-audit/checks/reviews/transcripts"
   184          self.put(f"{tdir}/{rid}.md", self.session(out, model=model, sandbox=sandbox))
   185          self.put(f"{tdir}/{rid}.exit", "0\n")
   186          conf = None
   187          if confirm:
   188              conf = f"{tdir}/{rid}-confirm.md"
   189              self.put(conf, self.session(f"Final bytes reviewed {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"))
   190              self.put(f"{tdir}/{rid}-confirm.exit", "0\n")
   191          codegate.write_record(self.root, rid, rel, transcript_rel=f"{tdir}/{rid}.md", verdict=verdict, confirm_transcript_rel=conf)
   192          return rel
   193  
   194      def test_a_reviewed_check_is_accepted(self):
   195          rel = self.review()
   196          self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   197  
   198      def test_no_record_scores_zero(self):
   199          rel = "08-audit/checks/Z2.py"
   200          self.put(rel, "x=1\n")
   201          v = codegate.check_record(self.root, "Z2", rel)
   202          self.assertFalse(v.ok)
   203          self.assertIn("no Sol review record", v.reason)
   204  
   205      def test_one_changed_byte_voids_the_record(self):
   206          rel = self.review()
   207          (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   208          v = codegate.check_record(self.root, "Z1", rel)
   209          self.assertFalse(v.ok)
   210          self.assertIn("changed since its Sol review", v.reason)
   211  
   212      def test_token_only_in_the_prompt_does_not_count(self):
   213          rel = "08-audit/checks/Z3.py"
   214          self.put(rel, "x=3\n")
   215          sha = sha256_file(self.root / rel)
   216          # the prompt echo holds the token; the model's own output does not
   217          self.put("08-audit/checks/reviews/transcripts/Z3.md", self.session("looks fine\n").replace("the prompt", f"print {codegate.token(rel, sha)}"))
   218          codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   219          self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   220  
   221      def test_a_transcript_that_changed_voids_the_record(self):
   222          rel = self.review()
   223          t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   224          t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   225          self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   226  
   227      def test_other_model_or_writable_sandbox_is_refused(self):
   228          rel = self.review(rid="Z4", model="gpt-6-luna")
   229          self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   230          rel = self.review(rid="Z5", sandbox="workspace-write")
   231          self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   232  
   233      def test_fixed_after_escalation_needs_closed_findings(self):
   234          rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="- BLOCK [08-audit/checks/Z6.py:1]: x\n", confirm=True)
   235          tdir = "08-audit/checks/reviews/transcripts"
   236          v = codegate.check_record(self.root, "Z6", rel)
   237          self.assertFalse(v.ok)                                  # lists no findings
   238          self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   239          codegate.write_record(self.root, "Z6", rel, transcript_rel=f"{tdir}/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"],
   240                                confirm_transcript_rel=f"{tdir}/Z6-confirm.md")
   241          self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   242          self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   243          self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 does not name the file
   244          f1 = {"id": "F1", "status": "fixed", "severity": "BLOCK", "title": "[08-audit/checks/Z6.py:1]: x"}
   245          f2 = {"id": "F2", "status": "open", "severity": "BLOCK", "title": "checks/Z6.py:2 still wrong"}
   246          self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n" + json.dumps(f2) + "\n")
   247          self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # an unlisted BLOCK on the file is open
   248          self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n")
   249          self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   250  
   251      def test_escalation_without_a_confirmation_review_of_the_final_bytes_is_refused(self):
   252          rel = self.review(rid="Z10", verdict="fixed-after-escalation", model_out="- BLOCK [08-audit/checks/Z10.py:1]: x\n")
   253          self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK", "title": "[08-audit/checks/Z10.py:1]: x"}) + "\n")
   254          codegate.write_record(self.root, "Z10", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z10.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   255          v = codegate.check_record(self.root, "Z10", rel)
   256          self.assertFalse(v.ok)
   257          self.assertIn("confirm", v.reason)
   258  
   259      def test_a_transcript_with_no_stored_session_is_refused(self):
   260          rel = self.review(rid="Z11")
   261          shutil.rmtree(self.store)                                                   # the Codex store no longer holds the session
   262          v = codegate.check_record(self.root, "Z11", rel)
   263          self.assertFalse(v.ok)
   264          self.assertIn("session", v.reason)
   265  
   266      def test_a_transcript_whose_final_message_differs_from_the_stored_one_is_refused(self):
   267          rel = "08-audit/checks/Z12.py"
   268          self.put(rel, "x=12\n")
   269          sha = sha256_file(self.root / rel)
   270          txt = self.session("looks fine, nothing to report\n")
   271          forged = txt + f"\nNo findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"        # the model never said this
   272          self.put("08-audit/checks/reviews/transcripts/Z12.md", forged)
   273          self.put("08-audit/checks/reviews/transcripts/Z12.exit", "0\n")
   274          codegate.write_record(self.root, "Z12", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z12.md", verdict="clean")
   275          v = codegate.check_record(self.root, "Z12", rel)
   276          self.assertFalse(v.ok)
   277  
   278      def test_a_real_codex_tail_with_hook_lines_and_a_repeated_message_authenticates(self):
   279          out = "No findings.\nVERDICT: CLEAN"
   280          txt = self.session(out) + "\nhook: Stop\nhook: Stop Completed\ntokens used\n151,456\n" + out + "\n"
   281          ok, why = codegate._authenticate_session(txt)
   282          self.assertTrue(ok, why)
   283          ok, _ = codegate._authenticate_session(txt + "VERDICT: CLEAN\nanother line\n")      # text after the repeat is not Sol's
   284          self.assertFalse(ok)
   285  
   286      def test_a_session_store_inside_the_audited_repo_is_refused(self):
   287          """P13-CG-3: ZS_CODEX_SESSIONS can point at a folder the builder writes. A store (or one rollout) inside the repo proves nothing."""
   288          out = "No findings.\nVERDICT: CLEAN"
   289          txt = self.session(out)
   290          ok, why = codegate._authenticate_session(txt, self.root)                     # the store is outside the repo: accepted
   291          self.assertTrue(ok, why)
   292          inside = self.root / "forged-sessions"
   293          shutil.copytree(self.store, inside)
   294          with mock.patch.dict(os.environ, {"ZS_CODEX_SESSIONS": str(inside)}):
   295              ok, why = codegate._authenticate_session(txt, self.root)
   296          self.assertFalse(ok)
   297          self.assertIn("inside the audited repo", why)
   298  
   299      def test_a_rollout_that_links_out_of_the_store_into_the_repo_is_refused(self):
   300          out = "No findings.\nVERDICT: CLEAN"
   301          txt = self.session(out)
   302          rollout = next(self.store.glob("*/*/*/rollout-*.jsonl"))
   303          forged = self.put("08-audit/forged-rollout.jsonl", rollout.read_text(encoding="utf-8"))
   304          rollout.unlink()
   305          rollout.symlink_to(forged)
   306          ok, why = codegate._authenticate_session(txt, self.root)
   307          self.assertFalse(ok)
   308          self.assertIn("inside the audited repo", why)
   309  
   310      def test_a_stored_session_that_never_completed_is_refused(self):
   311          rel = "08-audit/checks/Z13.py"
   312          self.put(rel, "x=13\n")
   313          sha = sha256_file(self.root / rel)
   314          self.put("08-audit/checks/reviews/transcripts/Z13.md", self.session(f"ok {codegate.token(rel, sha)}\nVERDICT: CLEAN\n", complete=False))
   315          self.put("08-audit/checks/reviews/transcripts/Z13.exit", "0\n")
   316          codegate.write_record(self.root, "Z13", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z13.md", verdict="clean")
   317          self.assertFalse(codegate.check_record(self.root, "Z13", rel).ok)
   318  
   319      def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   320          rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   321          self.put("03-pipelines/verify/core.py", "x = 1\n")
   322          self.put("01-plan/RUBRIC.md", "# r\n")
   323          tr = "08-audit/checks/reviews/transcripts/core.md"
   324          files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   325          self.put(tr, self.session("\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n"))
   326          self.put(tr.replace(".md", ".exit"), "0\n")
   327          codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   328          core = codegate.check_core(self.root)
   329          self.assertTrue(core.ok, core.reason)
   330          sh = ctxmod.Shared(self.root, "t1")
   331          try:
   332              row = mkrow("Z7", 5)
   333              r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   334              self.assertEqual((r1["passed"], r1["points"]), (True, 5))
   335              (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
   336              r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   337              self.assertEqual((r2["passed"], r2["points"]), (False, 0))
   338              self.assertTrue(r2["would_pass_without_code_gate"])
   339              self.assertIn("CODE gate", r2["blocker"])
   340          finally:
   341              sh.close()
   342  
   343      def test_waiting_on_a_person_beats_a_machine_pass(self):
   344          rel = self.review(rid="Z8", body="def run(ctx):\n    return {'passed': True, 'waiting_on_person': ['tick'], 'observed': 'x'}\n")
   345          sh = ctxmod.Shared(self.root, "t2")
   346          try:
   347              r = runner.run_check(sh, mkrow("Z8", 5), core_ok=True, core_reason="", started="0", write=False)
   348              self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
   349          finally:
   350              sh.close()
   351  
   352      def test_a_string_false_is_not_a_pass(self):
   353          self.review(rid="Z9", body="def run(ctx):\n    return {'passed': 'false', 'observed': 'x'}\n")
   354          sh = ctxmod.Shared(self.root, "t3")
   355          try:
   356              r = runner.run_check(sh, mkrow("Z9", 5), core_ok=True, core_reason="", started="0", write=False)
   357              self.assertEqual((r["passed"], r["status"], r["points"]), (False, "fail", 0))
   358          finally:
   359              sh.close()
   360  
   361      def test_a_human_row_needs_its_reverified_records_even_when_the_check_passes(self):
   362          self.review(rid="I3", body="def run(ctx):\n    return ctx.passed('fine')\n")
   363          sh = ctxmod.Shared(self.root, "t4")
   364          try:
   365              row = vrubric.Row("I3", 1, "row", "I", "HUMAN", "A/decisions.jsonl", "t")
   366              sh.dec = {"I3-video-devin": {"state": "recorded"}}
   367              r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
   368              self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
   369              sh.dec = {i["id"]: {"state": "recorded"} for i in decisions.RECORDS if "I3" in i["rubric"]}
   370              r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
   371              self.assertEqual((r["passed"], r["status"], r["points"]), (True, "pass", 1))
   372          finally:
   373              sh.close()
   374  
   375      def test_a_changed_core_file_voids_the_core_record(self):
   376          self.put("03-pipelines/verify/core.py", "x = 1\n")
   377          self.put("01-plan/RUBRIC.md", "# r\n")
   378          files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   379          tr = "08-audit/checks/reviews/transcripts/core.md"
   380          self.put(tr, self.session("\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n"))
   381          self.put(tr.replace(".md", ".exit"), "0\n")
   382          codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   383          self.assertTrue(codegate.check_core(self.root).ok)
   384          (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
   385          self.assertFalse(codegate.check_core(self.root).ok)
   386  
   387  
   388  class IndexTests(Tmp):
   389      def setUp(self):
   390          super().setUp()
   391          self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
   392          self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
   393  
   394      def test_every_link_resolves_and_hashes(self):
   395          res = index.build(self.root, phase=1)
   396          self.assertTrue(res["ok"], res)
   397          self.assertEqual(res["links"], res["hash_ok"])
   398          self.assertGreaterEqual(res["links"], 2)
   399          self.assertEqual(res["external"], [])
   400  
   401      def test_a_changed_file_fails_the_check(self):
   402          index.build(self.root, phase=1)
   403          (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
   404          self.assertFalse(index.check(self.root)["ok"])
   405  
   406      def test_a_deleted_file_fails_the_check(self):
   407          index.build(self.root, phase=1)
   408          (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
   409          res = index.check(self.root)
   410          self.assertFalse(res["ok"])
   411          self.assertTrue(any("no such file" in b for b in res["bad"]))
   412  
   413      def test_a_new_unlisted_file_fails_the_check(self):
   414          index.build(self.root, phase=1)
   415          self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
   416          self.assertFalse(index.check(self.root)["ok"])
   417  
   418      def test_digest_moves_with_one_byte_and_not_with_order(self):
   419          e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   420          e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]

codex
I found a possible font-size gap: the verifier uses the tallest sampled one-line caption to decide the 56 px requirement. I’m checking D3 and the regression tests to see whether another check catches undersized captions.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 421 830' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/D3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?i)capmeasure|font|onset|offset|polarity|bright|contrast' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 52ms:
   421          self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
   422          self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
   423  
   424      def test_the_index_files_are_not_part_of_the_digest(self):
   425          d1 = index.digest_of_outputs(self.root)
   426          index.build(self.root, phase=1)
   427          self.assertEqual(d1, index.digest_of_outputs(self.root))
   428  
   429      def test_evidence_links_resolve_by_relative_path(self):
   430          self.put("08-audit/findings.jsonl", "{}\n")
   431          self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
   432          res = index.build(self.root, phase=2)
   433          self.assertTrue(res["ok"], res)
   434          man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
   435          self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
   436  
   437  
   438  class DecisionTests(Tmp):
   439      CH, TH = "C0CGC45FS2E", "100.1"
   440  
   441      def setUp(self):
   442          super().setUp()
   443          self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
   444          self.put("08-audit/findings.jsonl", "{}\n")
   445          spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   446          self.digest = decisions.digest_for(self.root, spec)
   447          self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
   448          decisions._write(self.root, [{"kind": "card", "channel": self.CH, "ts": self.TH}])
   449  
   450      def reader(self, msgs):
   451          return lambda ch, th: msgs
   452  
   453      def msg(self, text=None, **kw):
   454          m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
   455          m.update(kw)
   456          return m
   457  
   458      def test_a_real_reply_is_recorded_and_reverified(self):
   459          rd = self.reader([self.msg()])
   460          decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   461          st = decisions.status(self.root, rd)
   462          self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
   463  
   464      def test_forgeries_are_refused(self):
   465          cases = {
   466              "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
   467              "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
   468              "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
   469              "joined": self.msg(subtype="channel_join"),
   470          }
   471          for name, m in cases.items():
   472              with self.subTest(name):
   473                  with self.assertRaises(ValueError):
   474                      decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
   475          self.assertEqual([r for r in decisions.read_log(self.root) if r.get("kind") == "recorded"], [])
   476  
   477      def test_a_reply_outside_a_logged_card_thread_is_refused(self):
   478          with self.assertRaises(ValueError):
   479              decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))
   480  
   481      def test_a_missing_bound_file_fails_closed(self):
   482          (self.root / "08-audit/findings.jsonl").unlink()
   483          with self.assertRaises(ValueError):
   484              decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   485  
   486      def test_a_file_changed_after_the_record_voids_it(self):
   487          rd = self.reader([self.msg()])
   488          decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   489          (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
   490          self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
   491  
   492      def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
   493          row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
   494                 "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
   495          decisions._write(self.root, [row])
   496          st = decisions.status(self.root, self.reader([self.msg()]))
   497          self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
   498  
   499      def test_a_person_not_allowed_for_the_record_is_refused(self):
   500          # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   501          spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   502          dg = decisions.digest_for(self.root, spec)
   503          with self.assertRaises(ValueError):
   504              decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   505  
   506      def test_unknown_record_id_is_refused(self):
   507          with self.assertRaises(ValueError):
   508              decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   509  
   510  
   511  FIXES = """# P99 fixes
   512  
   513  | # | Finding | Verdict | Fix | Evidence |
   514  |---|---|---|---|---|
   515  | B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   516  | B2 | A wrong claim | False (BLOCK) | none | none |
   517  | B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   518  | W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   519  """
   520  
   521  
   522  class FindingsTests(Tmp):
   523      def test_parse_fixes_reads_severity_and_status(self):
   524          rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   525          self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   526          self.assertEqual(rows["P99-B1"]["status"], "fixed")
   527          self.assertEqual(rows["P99-B2"]["status"], "false")
   528          self.assertEqual(rows["P99-B3"]["status"], "partial")
   529          self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   530          self.assertIn("|", rows["P99-W1"]["title"])
   531  
   532      def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   533          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   534                  {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   535                  {"id": "e", "severity": "WARN", "status": "open"}]
   536          s = findings.summary(rows)
   537          self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   538          self.assertEqual(s["tracked_block"], ["c"])
   539  
   540      def test_a_later_row_supersedes_an_earlier_one(self):
   541          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   542          self.assertEqual(findings.summary(rows)["open_block"], [])
   543  
   544      def test_review_row_needs_model_sandbox_exit_and_answer(self):
   545          self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   546          self.put("08-audit/reviews/P50-sol.exit", "0\n")
   547          self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   548          self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   549          self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   550          self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   551          self.put("08-audit/reviews/P52-sol.exit", "0\n")
   552          self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   553  
   554      def test_rerun_bullets_become_open_findings(self):
   555          self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   556          rows = findings.parse_rerun(self.root, "P11")
   557          self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   558  
   559      def test_unfinished_verdicts_never_read_as_fixed(self):
   560          for v, want in {"CONFIRMED, not fixed": "open", "REAL (partly)": "partial", "REAL, PERSON": "open", "REAL (false pass)": "fixed",
   561                          "Real, partly closed": "partial", "unresolved": "open", "False (by design)": "false", "Real": "fixed"}.items():
   562              self.assertEqual(findings._status(v), want, v)
   563  
   564      def test_final_answer_excludes_the_prompt_and_needs_text(self):
   565          self.put("08-audit/reviews/P53-sol.md", HEAD + "user\n- BLOCK echoed\ncodex\ntokens used\n9\n")
   566          self.put("08-audit/reviews/P53-sol.exit", "0\n")
   567          self.assertFalse(findings.review_row(self.root, "P53")["complete"])
   568          self.assertEqual(findings.sol_counts(self.root, "P53")["BLOCK"], 0)
   569  
   570      def test_a_headerless_table_and_a_verdict_with_no_fix(self):
   571          rows = {r["id"]: r for r in findings.parse_fixes("| B1 | score passes on an empty list | OPEN |\n"
   572                                                           "| B2 | watermark still in the file | CONFIRMED |\n"
   573                                                           "| W1 | thing | REAL | guarded and tested |\n", "P98")}
   574          self.assertEqual({k: v["status"] for k, v in rows.items()}, {"P98-B1": "open", "P98-B2": "open", "P98-W1": "fixed"})
   575  
   576      def test_a_usage_footer_alone_is_not_a_final_answer(self):
   577          self.put("08-audit/reviews/P54-sol.md", HEAD + "codex\ntokens used\n9\nDone.\n")
   578          self.put("08-audit/reviews/P54-sol.exit", "0\n")
   579          self.assertFalse(findings.review_row(self.root, "P54")["complete"])
   580          self.put("08-audit/reviews/P55-sol.md", HEAD + "codex\nNo findings.\ntokens used\n9\n")
   581          self.put("08-audit/reviews/P55-sol.exit", "0\n")
   582          self.assertTrue(findings.review_row(self.root, "P55")["complete"])
   583  
   584      def test_a_sol_block_with_no_fixes_row_is_open(self):
   585          self.put("08-audit/reviews/P02-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): bad\ntokens used\n9\n")
   586          s = findings.summary(findings.compile_findings(self.root))
   587          self.assertIn("P02-B-unaccounted-1", s["open_block"])
   588  
   589      def test_a_damaged_findings_line_fails_closed(self):
   590          self.put("08-audit/findings.jsonl", '{"id":"X","severity":"BLOCK","status":"open"\n')
   591          self.assertEqual(len(findings.summary(findings.read(self.root))["open_block"]), 1)
   592  
   593      def test_tracked_blocks_name_real_rubric_rows(self):
   594          ids = {r.id for r in vrubric.load(REAL_ROOT)}
   595          for k, v in findings.TRACKED.items():
   596              self.assertTrue(set(v) <= ids, k)
   597  
   598  
   599  class ConfirmationTests(Tmp):
   600      """P13-find-source-binding: a review is bound to the file bytes it reviewed by a confirmation record."""
   601  
   602      def make(self, pk="P01", body="x = 1\n", final=None, bad_token=False):
   603          self.put("03-pipelines/a.py", body)
   604          files, tok = findings.manifest_for(self.root, ["03-pipelines/a.py"])
   605          out = final if final is not None else f"{'manifest@[masked:16]' if bad_token else tok}\nVERDICT: CLEAN\n"
   606          tr = f"08-audit/reviews/confirm/{pk}-confirm.md"
   607          self.put(tr, self.session(out))
   608          self.put(tr.replace(".md", ".exit"), "0\n")
   609          rec = {"schema": "review-confirm-v1", "package": pk, "verdict": "clean", "files": files,
   610                 "manifest_sha256": sha256_json(files), "transcript": tr, "transcript_sha256": sha256_file(self.root / tr)}
   611          self.put(f"{findings.CONFIRM}/{pk}-confirm.json", json.dumps(rec))
   612          return files
   613  
   614      def test_a_record_that_names_the_manifest_token_binds_the_bytes(self):
   615          self.make()
   616          c = findings.confirmation(self.root, "P01")
   617          self.assertTrue(c["ok"], c["reason"])
   618  
   619      def test_a_missing_record_binds_nothing_and_is_not_an_error(self):
   620          c = findings.confirmation(self.root, "P01")
   621          self.assertEqual((c["present"], c["ok"]), (False, False))
   622          rows = findings.compile_findings(self.root)
   623          self.assertFalse([r for r in rows if str(r.get("id", "")).endswith("confirm-invalid")])
   624  
   625      def test_a_changed_reviewed_file_voids_the_record(self):
   626          self.make()
   627          (self.root / "03-pipelines/a.py").write_text("x = 2\n", encoding="utf-8")
   628          c = findings.confirmation(self.root, "P01")
   629          self.assertFalse(c["ok"])
   630          self.assertIn("changed after", c["reason"])
   631          ids = [r["id"] for r in findings.compile_findings(self.root) if r.get("status") == "open"]
   632          self.assertIn("P01-confirm-invalid", ids)
   633  
   634      def test_a_transcript_that_does_not_print_the_token_is_refused(self):
   635          self.make(bad_token=True)
   636          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   637  
   638      def test_a_transcript_with_a_finding_is_refused(self):
   639          self.make(final="- BLOCK a.py:1: bad\nVERDICT: CLEAN\n")
   640          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   641  
   642      def test_an_edited_manifest_is_refused(self):
   643          files = self.make()
   644          p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
   645          rec = json.loads(p.read_text(encoding="utf-8"))
   646          rec["files"]["03-pipelines/a.py"] = "0" * 64
   647          p.write_text(json.dumps(rec), encoding="utf-8")
   648          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   649  
   650      def test_a_path_outside_the_repo_is_refused(self):
   651          self.make()
   652          p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
   653          rec = json.loads(p.read_text(encoding="utf-8"))
   654          rec["files"]["../x.py"] = "0" * 64
   655          p.write_text(json.dumps(rec), encoding="utf-8")
   656          self.assertIn("unsafe", findings.confirmation(self.root, "P01")["reason"])
   657  
   658      def test_source_binding_findings_close_only_when_every_package_is_bound(self):
   659          self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-HGb-9.3", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
   660          self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| HGb-9.3 | t | REAL | closed by records |\n")
   661          rows = {r["id"]: r for r in findings.compile_findings(self.root)}
   662          self.assertEqual(rows["P13-HGb-9.3"]["status"], "open")           # no confirmation records: the close is refused
   663  
   664      def test_a_round_fix_row_updates_a_ledger_finding_by_id(self):
   665          self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-X-1", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
   666          self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| X-1 | t | REAL | fixed in a.py, test passes |\n"
   667                                                "| X-2 | unknown id | REAL | ignored |\n")
   668          rows = {r["id"]: r for r in findings.compile_findings(self.root)}
   669          self.assertEqual((rows["P13-X-1"]["status"], rows["P13-X-1"]["severity"]), ("fixed", "BLOCK"))
   670          self.assertNotIn("P13-X-2", rows)
   671  
   672  
   673  class AstraTests(Tmp):
   674      def test_parse_answer_and_independence(self):
   675          good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   676          self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   677          self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   678          tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   679          self.assertEqual(len(astra.independence(tx)), 1)
   680          self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   681  
   682      def test_the_run_log_may_grow_after_launch_but_its_first_lines_stay_bound(self):
   683          """A scheduled job appends to data/runs.jsonl while Astra reads. The evidence digest binds the first N lines (N kept at launch)."""
   684          self.put("data/runs.jsonl", '{"n": 1}\n{"n": 2}\n')
   685          n = astra.runs_line_count(self.root)
   686          before = astra.evidence_digest(self.root, n)
   687          self.put("data/runs.jsonl", '{"n": 1}\n{"n": 2}\n{"n": 3}\n')               # a later run appended a line
   688          self.assertEqual(astra.evidence_digest(self.root, n), before)
   689          self.assertNotEqual(astra.evidence_digest(self.root), before)                  # the unbound digest sees the new count
   690          self.put("data/runs.jsonl", '{"n": 1}\n{"n": 9}\n{"n": 3}\n')               # an earlier line was edited
   691          self.assertNotEqual(astra.evidence_digest(self.root, n), before)
   692          self.put("data/runs.jsonl", '{"n": 1}\n')                                      # the log is shorter than at launch
   693          self.assertNotEqual(astra.evidence_digest(self.root, n), before)
   694  
   695      def rows(self):
   696          return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   697  
   698      def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   699          res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   700          data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   701          c = astra.compare(res, data, self.rows())
   702          self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   703          self.assertEqual((c["code"], c["astra"]), (5, 0))
   704  
   705      def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   706          res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   707          data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   708          c = astra.compare(res, data, self.rows())
   709          self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   710  
   711      def test_a_difference_without_a_code_reason_is_unexplained(self):
   712          res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   713          data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   714          c = astra.compare(res, data, self.rows()[:2])
   715          self.assertEqual(c["unexplained"], ["A1"])
   716  
   717      def test_a_waiting_row_is_explained_by_the_person(self):
   718          res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   719          data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   720          c = astra.compare(res, data, self.rows()[:1])
   721          self.assertEqual(c["unexplained"], [])
   722          self.assertIn("Meagan", c["differences"][0]["why_code"])
   723  
   724      def test_a_code_gate_zero_is_explained_by_the_gate(self):
   725          res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
   726          data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
   727          c = astra.compare(res, data, self.rows()[:1])
   728          self.assertIn("CODE gate", c["differences"][0]["why_code"])
   729  
   730      def test_read_returns_none_for_a_missing_scorecard(self):
   731          self.assertIsNone(astra.read(self.root))
   732          self.put(astra.OUT, "# x\n\n```json\n{\"schema\": \"astra-v1\"}\n```\n")
   733          self.assertEqual(astra.read(self.root)["schema"], "astra-v1")
   734  
   735  
   736  class ClearTests(Tmp):
   737      def test_clear_outputs_deletes_only_verifier_outputs(self):
   738          for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
   739                      "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
   740              self.put(rel, "{}")
   741          keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
   742          keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
   743          gone = runner.clear_outputs(self.root)
   744          self.assertEqual(len(gone), 5)
   745          self.assertTrue(keep.is_file() and keep2.is_file())
   746  
   747  
   748  class RunNameTests(Tmp):
   749      def test_ctx_derives_a_and_o_from_the_run_name(self):
   750          sh = ctxmod.Shared(self.root, "r1", "other-run")
   751          try:
   752              c = ctxmod.Ctx(sh, "Z9")
   753              self.assertEqual(c.A, self.root / "08-audit" / "other-run")
   754              self.assertEqual(c.O, self.root / "07-outputs" / "other-run")
   755          finally:
   756              sh.close()
   757          sh = ctxmod.Shared(self.root, "r2")
   758          try:
   759              self.assertEqual(ctxmod.Ctx(sh, "Z9").A, self.root / "08-audit" / "acceptance-01")
   760          finally:
   761              sh.close()
   762  
   763      def test_a_bad_run_name_is_refused(self):
   764          for bad in ("../x", "A B", "", "x/y", "UP"):
   765              with self.assertRaises(ValueError, msg=bad):
   766                  ctxmod.Shared(self.root, "r", bad)
   767  
   768      def test_clear_outputs_follows_the_run_name_and_keeps_the_pilot_record(self):
   769          self.put("08-audit/run-x/score.json", "{}")
   770          self.put("08-audit/run-x/checks/K1.json", "{}")
   771          rec = self.put("08-audit/run-x/openmausbot/receipts/a.txt", "receipt")
   772          other = self.put("08-audit/acceptance-01/score.json", "{}")
   773          gone = runner.clear_outputs(self.root, "run-x")
   774          self.assertEqual(sorted(gone), ["08-audit/run-x/checks/K1.json", "08-audit/run-x/score.json"])
   775          self.assertTrue(rec.is_file() and other.is_file())     # the pilot receipts survive a clear; another run is untouched
   776  
   777      def test_paths_follow_the_run_name(self):
   778          P = runner.paths(self.root, "run-y")
   779          self.assertEqual(P["score"], self.root / "08-audit" / "run-y" / "score.json")
   780          self.assertEqual(P["manifest"], self.root / "07-outputs" / "run-y" / "manifest.json")
   781  
   782  
   783  def _np():
   784      import numpy as np
   785      return np
   786  
   787  
   788  class HumanRowTests(Tmp):
   789      def ctx(self, dec=None):
   790          sh = ctxmod.Shared(self.root, "th")
   791          self.addCleanup(sh.close)
   792          sh.dec = dec or {}
   793          return ctxmod.Ctx(sh, "Z1")
   794  
   795      def test_a_bare_ledger_row_cannot_pass_a_human_row(self):
   796          r = checklib.human(self.ctx(), [("machine part", True, "ok")])
   797          self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))
   798  
   799      def test_an_external_carrier_the_check_re_verified_clears_the_wait(self):
   800          r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True)
   801          self.assertTrue(r["passed"])
   802  
   803      def test_an_external_carrier_does_not_hide_a_pending_approval(self):
   804          r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True, pending_extra=["tick is not signed"])
   805          self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))
   806  
   807      def test_a_failed_machine_part_fails_before_any_wait(self):
   808          r = checklib.human(self.ctx({"I3-x": {"state": "recorded"}}), [("machine part", False, "bad")], record_ids=["I3-x"], external=True)
   809          self.assertFalse(r["passed"])
   810          self.assertFalse(r.get("waiting_on_person"))
   811  
   812  
   813  class HardeningTests(Tmp):
   814      def test_redact_argv_hides_the_value_after_a_credential_flag(self):
   815          out = ctxmod.redact_argv(["tool", "--password", "hunter2", "--name", "ok", "--[masked:17]
   816          self.assertNotIn("hunter2", out)
   817          self.assertNotIn("abc123", " ".join(out))
   818          self.assertEqual(out[0], "tool")
   819          self.assertIn("ok", out)
   820          self.assertEqual(out[out.index("--password") + 1], "[redacted]")
   821  
   822      def test_the_approval_digest_binds_the_statement_and_the_approvers(self):
   823          self.put("a.txt", "x")
   824          rec = {"id": "R1", "rubric": ["I3"], "what": "approve the video", "who": ["devin", "alex"], "files": ["a.txt"]}
   825          base = decisions.digest_for(self.root, rec)
   826          self.assertEqual(base, decisions.digest_for(self.root, dict(rec, who=["alex", "devin"])))         # order does not matter
   827          self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, what="approve a different video")))
   828          self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, who=["devin"])))
   829          (self.root / "a.txt").write_text("y", encoding="utf-8")
   830          self.assertNotEqual(base, decisions.digest_for(self.root, rec))

 succeeded in 33ms:
     1  """D3: re-transcribe and independently align the final audio; measure every caption's pixels and cue files."""
     2  import csv
     3  import difflib
     4  import hashlib
     5  import html
     6  import io
     7  import json
     8  import math
     9  import os
    10  import re
    11  import statistics
    12  import sys
    13  import time
    14  import wave
    15  from pathlib import Path
    16  
    17  from verify import checklib, daylib
    18  
    19  
    20  def ts(s):
    21      """WebVTT timestamp: hh:mm:ss.ttt or mm:ss.ttt."""
    22      m = re.fullmatch(r"(?:(\d{2,}):)?(\d{2}):(\d{2}\.\d{3})", s)
    23      if not m or int(m[2]) >= 60 or float(m[3]) >= 60:
    24          raise ValueError("invalid WebVTT timestamp")
    25      return int(m[1] or 0) * 3600 + int(m[2]) * 60 + float(m[3])
    26  
    27  
    28  def cues(text):
    29      out = []
    30      blocks = re.split(r"\n(?:[ \t]*\n)+", text.lstrip("\ufeff").replace("\r\n", "\n").strip())
    31      if not blocks or not re.match(r"^WEBVTT(?:[ \t\n]|$)", blocks[0]):
    32          raise ValueError("missing WebVTT header")
    33      for blk in blocks[1:]:
    34          lines = blk.splitlines()
    35          if not lines:
    36              continue
    37          if re.match(r"^(?:NOTE|STYLE|REGION)(?:[ \t]|$)", lines[0]):
    38              continue
    39          i = 0 if "-->" in lines[0] else 1
    40          m = re.fullmatch(r"(\S+)[ \t]+-->[ \t]+(\S+)(?:[ \t]+.*)?", lines[i]) if i < len(lines) else None
    41          if not m or not lines[i + 1:]:
    42              raise ValueError("invalid WebVTT cue")
    43          out.append((ts(m[1]), ts(m[2]), lines[i + 1:]))
    44      return out
    45  
    46  
    47  def wer(ref, hyp):
    48      d = list(range(len(hyp) + 1))
    49      for i, r in enumerate(ref, 1):
    50          prev, d[0] = d[0], i
    51          for j, h in enumerate(hyp, 1):
    52              cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    53              prev, d[j] = d[j], cur
    54      return d[len(hyp)] / max(1, len(ref))
    55  
    56  
    57  def visible(s):
    58      return " ".join(html.unescape(re.sub(r"<[^>]*>", "", s)).split())
    59  
    60  
    61  def norm(s):
    62      return re.findall(r"[a-z0-9']+", visible(s).lower().replace("’", "'"))
    63  
    64  
    65  def ctc_runtime():
    66      """Reuse installed dependencies and local weights; acceptance never provisions them."""
    67      import importlib.util
    68      modules = ("torch", "transformers", "numpy")
    69      python = Path(sys.executable) if all(importlib.util.find_spec(m) for m in modules) else None
    70      cache = Path(os.environ.get("UV_CACHE_DIR", Path.home() / ".cache/uv"))
    71      if python is None:
    72          for cfg in sorted(cache.glob("archive-v0/*/pyvenv.cfg"), key=lambda p: p.stat().st_mtime, reverse=True):
    73              candidate = cfg.parent / "bin/python"
    74              if candidate.is_file() and any(all((site / m / "__init__.py").is_file() for m in modules)
    75                                            for site in cfg.parent.glob("lib/python*/site-packages")):
    76                  python = candidate
    77                  break
    78      hub = Path(os.environ.get("HF_HUB_CACHE", Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")) / "hub"))
    79      snapshots = hub / "models--facebook--wav2vec2-base-960h/snapshots"
    80      for model in sorted(snapshots.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True):
    81          if python and all((model / f).is_file() for f in ("config.json", "preprocessor_config.json", "vocab.json")) \
    82                  and any((model / f).is_file() for f in ("model.safetensors", "pytorch_model.bin")):
    83              return python, model
    84      return None
    85  
    86  
    87  def transcribe(ctx, v, tmp):
    88      """Whisper supplies words; CTC aligns them to the audio without caption or EDL times. No timing fallback."""
    89      from cut import common as cm
    90      runtime = ctc_runtime()
    91      if runtime is None:
    92          return None
    93      python, model_dir = runtime
    94      env = {k: str(tmp / name) for k, name in (
    95          ("UV_CACHE_DIR", "uv"), ("UV_PYTHON_INSTALL_DIR", "python"), ("HF_HOME", "hf"),
    96          ("HF_HUB_CACHE", "hf/hub"), ("HF_XET_CACHE", "hf/xet"), ("HF_ASSETS_CACHE", "hf/assets"),
    97          ("TRANSFORMERS_CACHE", "hf/hub"), ("TORCH_HOME", "torch"), ("XDG_CACHE_HOME", "cache"))}
    98      env.update(TMPDIR=str(tmp), TMP=str(tmp), TEMP=str(tmp), PYTHONDONTWRITEBYTECODE="1", HF_HUB_DISABLE_TELEMETRY="1",
    99                 HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", TOKENIZERS_PARALLELISM="false")
   100      wav, stem = tmp / f"{v}.wav", tmp / f"{v}.w"
   101      a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-vn", "-ac", "1", "-ar", "16000",
   102                  "-c:a", "pcm_s16le", str(wav)], timeout=120, cache=False, env=env)
   103      if not a.ok or not wav.is_file():
   104          return None
   105      # Same-run inference is reusable only for byte-identical decoded audio, including failed attempts.
   106      memo = tmp / ("heard-" + hashlib.sha256(wav.read_bytes()).hexdigest() + ".json")
   107      if memo.is_file():
   108          return json.loads(memo.read_text())
   109      memo.write_text("null")
   110      try:
   111          model = str(cm.whisper_model())
   112      except Exception:  # noqa: BLE001 - no model: the transcript is missing, the part fails
   113          return None
   114      argv = ["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"]
   115      w = ctx.sh(argv, timeout=300, cache=False, env=env)
   116      if not w.ok and not w.timed_out:
   117          w = ctx.sh([*argv, "-ng"], timeout=300, cache=False, env=env)
   118      txt = Path(str(stem) + ".txt")
   119      if not w.ok or not txt.is_file():
   120          return None
   121      text = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt.read_text(encoding="utf-8", errors="replace"))
   122      ref = norm(text)
   123      if not ref:
   124          return None
   125      with wave.open(str(wav), "rb") as audio:
   126          duration = audio.getnframes() / audio.getframerate()
   127      jobs, output = tmp / f"{v}.ctc.json", tmp / f"{v}.aligned.json"
   128      jobs.write_text(json.dumps({"wav": str(wav), "chunks": [{"id": 0, "start": 0, "end": duration, "words": ref}]}))
   129      worker = Path(cm.__file__).with_name("ctc_worker.py")
   130      code = ("import runpy,sys; worker,model,jobs,out=sys.argv[1:]; main=runpy.run_path(worker)['main']; "
   131              "main.__globals__['MODEL']=model; sys.argv=[worker,jobs,out]; raise SystemExit(main())")
   132      r = ctx.sh([str(python), "-c", code, str(worker), str(model_dir), str(jobs), str(output)], timeout=180, cache=False, env=env)
   133      if not r.ok or not output.is_file():
   134          return None
   135      spans = json.loads(output.read_text())["chunks"][0]["words"]
   136      if len(spans) != len(ref) or any(not s or len(s) != 2 or not all(math.isfinite(t) for t in s)
   137                                       or not 0 <= s[0] < s[1] <= duration for s in spans):
   138          return None
   139      if any(a[1] > b[0] for a, b in zip(spans, spans[1:])):
   140          return None
   141      heard = {"text": text, "words": [{"w": w, "s": s, "e": e} for w, (s, e) in zip(ref, spans)]}
   142      memo.write_text(json.dumps(heard))
   143      return heard
   144  
   145  
   146  def align(ref, hyp):
   147      """Edit alignment from each caption token to its spoken occurrence, including substitutions."""
   148      d = [list(range(len(hyp) + 1))]
   149      for i, r in enumerate(ref, 1):
   150          row = [i]
   151          for j, h in enumerate(hyp, 1):
   152              row.append(min(d[i - 1][j] + 1, row[-1] + 1, d[i - 1][j - 1] + (r != h)))
   153          d.append(row)
   154      i, j, paired = len(ref), len(hyp), {}
   155      while i or j:
   156          if i and j and d[i][j] == d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
   157              paired[j - 1] = i - 1
   158              i, j = i - 1, j - 1
   159          elif i and d[i][j] == d[i - 1][j] + 1:
   160              i -= 1
   161          else:
   162              j -= 1
   163      return paired
   164  
   165  
   166  def speech_parts(v, cs, heard, rendered=None, rendered_text=None):
   167      words = (heard or {}).get("words", [])
   168      ref = [w["w"] for w in words]
   169      tokens = [(ci, w) for ci, (_, _, ls) in enumerate(cs) for w in norm(" ".join(ls))]
   170      hyp = [w for _, w in tokens]
   171      paired = align(ref, hyp)
   172      starts = {ci: j for j, (ci, _) in reversed(list(enumerate(tokens)))}
   173      rendered = rendered or {}
   174      offsets = sorted(round(abs(rendered[ci][0] - words[paired[j]]["s"]), 9)
   175                       for ci, j in starts.items() if j in paired and ci in rendered)
   176      med = round(statistics.median(offsets), 9) if offsets else None
   177      p95 = offsets[min(len(offsets) - 1, int(.95 * len(offsets)))] if offsets else None
   178      timing = bool(offsets) and len(offsets) == len(cs) and med <= .080 and p95 <= .200
   179      tail = norm(re.split(r"(?<=[.!?])\s+", (heard or {}).get("text", "").strip())[-1])
   180      covered = {ri for j, ri in paired.items() if tokens[j][0] in rendered
   181                 and rendered[tokens[j][0]][0] <= words[ri]["e"] and rendered[tokens[j][0]][1] >= words[ri]["s"]}
   182      last = words[-1]["e"] if words else 0
   183      final_words = set(range(len(ref) - len(tail), len(ref)))
   184      tail_cue = norm(" ".join(cs[-1][2])) if cs else []
   185      said_last = bool(tail_cue) and bool(ref) and wer(ref[-len(tail_cue):], tail_cue) <= .25
   186      ending = bool(cs) and bool(final_words) and final_words <= covered and last > 0 and len(cs) - 1 in rendered \
   187          and rendered[len(cs) - 1][0] <= last <= rendered[len(cs) - 1][1] + .05 and said_last
   188      e = wer(ref, hyp)
   189      read = [w for ci in range(len(cs)) for w in norm((rendered_text or {}).get(ci, ""))]
   190      rendered_error = wer(ref, read)
   191      return [
   192          (f"{v} re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions", bool(ref) and e <= .02,
   193           f"{e:.3%} over {len(ref)} heard words, {len(cs)} cues" if heard else "transcription or independent alignment failed"),
   194          (f"{v} caption timing against independently aligned speech: median 80 ms or less and p95 200 ms or less, every cue measured",
   195           timing, f"{len(offsets)}/{len(cs)} rendered onsets; median {med}; p95 {p95}"),
   196          (f"{v} the last spoken sentence is covered at its independently aligned occurrence",
   197           ending, f"last cue ends {cs[-1][1] if cs else None}, last heard word ends {last}; {len(final_words - covered)} final sentence words uncovered"),
   198          (f"{v} independently read rendered captions have WER 2% or less against the final audio",
   199           bool(ref) and len(rendered_text or {}) == len(cs) and bool(read) and rendered_error <= .02,
   200           f"{rendered_error:.3%} over {len(ref)} heard words"),
   201      ]
   202  
   203  
   204  def text_lines(ctx, img, png):
   205      """Locate text on the entire frame; TSV line IDs group dots and stems on one baseline."""
   206      from PIL import Image
   207      from verify import capmeasure as cm
   208      Image.fromarray(img).save(png)
   209      r = ctx.sh([cm.TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
   210      if not r.ok:
   211          raise checklib.MeasureError("full-frame caption OCR failed")
   212      groups = {}
   213      for w in csv.DictReader(io.StringIO(r.stdout if r.stdout is not None else r.out), delimiter="\t"):
   214          if w["level"] != "5" or not w["text"].strip():
   215              continue
   216          x, y, width, height = (int(w[k]) for k in ("left", "top", "width", "height"))
   217          if not (0 <= x < x + width <= img.shape[1] and 0 <= y < y + height <= img.shape[0]):
   218              raise checklib.MeasureError("invalid full-frame OCR bounds")
   219          key = tuple(w[k] for k in ("page_num", "block_num", "par_num", "line_num"))
   220          groups.setdefault(key, []).append((w["text"], (x, y, x + width, y + height)))
   221      rows = []
   222      for ws in sorted(groups.values(), key=lambda ws: min(w[1][1] for w in ws)):
   223          b = bounds([box for _, box in ws])
   224          for row in rows:
   225              a = bounds([box for _, box in row])
   226              if abs(a[3] - b[3]) <= .3 * max(a[3] - a[1], b[3] - b[1]) and min(a[3], b[3]) > max(a[1], b[1]):
   227                  row.extend(ws)
   228                  row.sort(key=lambda w: w[1][0])
   229                  break
   230          else:
   231              rows.append(ws)
   232      return rows
   233  
   234  
   235  def bounds(boxes):
   236      return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
   237  
   238  
   239  def matching_lines(lines, want):
   240      from verify import capmeasure as cm
   241      boxes = [bounds([b for _, b in ws]) for ws in lines]
   242      selected = set()
   243      for i in range(len(lines)):
   244          words = []
   245          for j in range(i, len(lines)):
   246              if j > i:
   247                  a, b = boxes[j - 1], boxes[j]
   248                  if b[1] - a[3] > 1.5 * max(a[3] - a[1], b[3] - b[1]) or min(a[2], b[2]) <= max(a[0], b[0]):
   249                      break
   250              words.extend(w for w, _ in lines[j])
   251              if difflib.SequenceMatcher(None, cm._squash(" ".join(words)), cm._squash(want)).ratio() >= cm.OCR_READ:
   252                  selected.update(range(i, j + 1))
   253      return selected
   254  
   255  
   256  def caption_stats(L, lines, want):
   257      """Keep band text and every full-frame occurrence of this cue, including duplicates."""
   258      import numpy as np
   259      from verify import capmeasure as cm
   260      boxes = [bounds([b for _, b in ws]) for ws in lines]
   261      selected = matching_lines(lines, want) | {i for i, b in enumerate(boxes) if b[1] < cm.BAND[3] + cm.BELOW_BAND and b[3] > cm.BAND[2]}
   262      measured, heights, contrasts, glyphs = [], [], [], []
   263      for i in sorted(selected):
   264          ink_boxes = []
   265          for word, (x0, y0, x1, y1) in lines[i]:
   266              region = L[y0:y1, x0:x1]
   267              ys, xs = np.nonzero(region > cm.TEXT_LUM)
   268              if not len(xs):
   269                  return None
   270              box = (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1)
   271              ink_boxes.append(box)
   272              glyphs.append((word, L[box[1]:box[3], box[0]:box[2]] > cm.TEXT_LUM))
   273              foreground = region[region > cm.TEXT_LUM]
   274              around = L[max(0, y0 - 24):min(L.shape[0], y1 + 24), max(0, x0 - 24):min(L.shape[1], x1 + 24)]
   275              background = around[~cm._dilate(around > cm.TEXT_LUM, 4)]
   276              if foreground.size < 50 or background.size < 50:
   277                  return None
   278              contrasts.append(float((np.percentile(foreground, 5) + .05) / (np.percentile(background, 95) + .05)))
   279          box = bounds(ink_boxes)
   280          heights.append(box[3] - box[1])
   281          measured.extend(ink_boxes)
   282      if not measured:
   283          return None
   284      text = " ".join(w for i in sorted(selected) for w, _ in lines[i])
   285      return {"box": bounds(measured), "rows": len(heights), "heights": heights, "contrast": min(contrasts), "text": text, "glyphs": glyphs}
   286  
   287  
   288  def font_faces(ctx):
   289      """Local font bytes are candidates; glyph shape, not the declared CSS size, selects the face."""
   290      from PIL import ImageFont
   291      from fontTools.ttLib import TTFont
   292      paths = sorted(p for p in (ctx.root / "05-brand/fonts").glob("*") if p.suffix in {".ttf", ".otf", ".woff2"})
   293      paths += [p for p in (Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
   294                            Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
   295                            Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf")) if p.is_file()]
   296      faces = []
   297      for path in paths:
   298          ctx.sha(path)
   299          with TTFont(path) as ft:
   300              ft.flavor = None
   301              data = io.BytesIO()
   302              ft.save(data)
   303              axes = ft["fvar"].axes if "fvar" in ft else []
   304              for weight in (400, 500, 700) if any(a.axisTag == "wght" for a in axes) else (None,):
   305                  font = ImageFont.truetype(io.BytesIO(data.getvalue()), 56)
   306                  values = [weight if a.axisTag == "wght" else a.defaultValue for a in axes]
   307                  if values:
   308                      font.set_variation_by_axes(values)
   309                  faces.append((font, values))
   310      return faces
   311  
   312  
   313  def font_px(glyphs, faces):
   314      """Fit each observed word to rasterised font metrics; unidentified glyphs fail closed."""
   315      import numpy as np
   316      sizes = []
   317      for word, ink in glyphs:
   318          best = (0., 0)
   319          for base, axes in faces:
   320              mask = np.asarray(base.getmask(word)).reshape(base.getmask(word).size[::-1]) > 124
   321              ys, xs = np.nonzero(mask)
   322              if not len(xs):
   323                  continue
   324              estimate = round(56 * ink.shape[1] / (xs.max() - xs.min() + 1))
   325              for size in range(max(1, estimate - 2), max(1, estimate) + 3):
   326                  font = base.font_variant(size=size)
   327                  if axes:
   328                      font.set_variation_by_axes(axes)
   329                  glyph = font.getmask(word)
   330                  mask = np.asarray(glyph).reshape(glyph.size[::-1]) > 124
   331                  ys, xs = np.nonzero(mask)
   332                  if not len(xs):
   333                      continue
   334                  mask = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
   335                  h, w = min(mask.shape[0], ink.shape[0]), min(mask.shape[1], ink.shape[1])
   336                  score = float(2 * (mask[:h, :w] & ink[:h, :w]).sum() / (mask.sum() + ink.sum()))
   337                  if score > best[0]:
   338                      best = (score, size)
   339          if best[0] < .85:
   340              return None
   341          sizes.append(best[1])
   342      return min(sizes) if sizes else None
   343  
   344  
   345  def caption_parts(ctx, v, cs, tmp, samples=None, rendered_text=None):
   346      import numpy as np
   347      from PIL import Image
   348      from verify import capmeasure as cm
   349      frames, sizes, reads, outside, missing, text = [], [], [], [], [], {}
   350      faces = font_faces(ctx)
   351      for n, (a, b, lines) in enumerate(cs):
   352          png = tmp / f"{v}-{n}.png"
   353          r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{(a + b) / 2:.3f}", "-i",
   354                      str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-frames:v", "1", str(png)], timeout=60, cache=False)
   355          if not r.ok or not png.is_file():
   356              raise checklib.MeasureError("could not decode caption frame")
   357          with Image.open(png) as image:
   358              img = np.asarray(image.convert("RGB"))
   359          if img.shape[:2] != (1920, 1080):
   360              raise checklib.MeasureError("caption frame is not 1080x1920")
   361          L = cm.lum(img)
   362          want = visible(" ".join(lines))
   363          st = caption_stats(L, text_lines(ctx, img, tmp / f"{v}-locate{n}.png"), want)
   364          reads.append(cm._ocr(ctx, img, tmp / f"{v}-ocr{n}.png", want, (a + b) / 2, st["box"] if st else None))
   365          if st is None:
   366              missing.append(n)
   367              continue
   368          frames.append(st)
   369          text[n] = st["text"]
   370          if rendered_text is not None:
   371              rendered_text[n] = st["text"]
   372          if samples is not None:
   373              samples[n] = st["box"]
   374          sizes.append(font_px(st["glyphs"], faces))
   375          x0, y0, x1, y1 = st["box"]
   376          if x0 < cm.BAND[0] - cm.BAND_TOL or x1 > cm.BAND[1] + cm.BAND_TOL or y0 < cm.BAND[2] - cm.BAND_TOL or y1 > cm.BAND[3] + cm.BAND_TOL:
   377              outside.append(n)
   378      worst = min((f["contrast"] for f in frames), default=0.)
   379      share = sum(r["score"] is not None and r["score"] >= cm.OCR_READ for r in reads) / max(1, len(reads))
   380      ocr = bool(reads) and all(r["score"] is not None and r["score"] >= .5 and r["extra"] <= cm.OCR_STRAY for r in reads) and share >= cm.OCR_SHARE
   381      expected = [w for _, _, ls in cs for w in norm(" ".join(ls))]
   382      error = wer(expected, [w for n in range(len(cs)) for w in norm(text.get(n, ""))])
   383      measured_sizes = [s for s in sizes if s is not None]
   384      return [
   385          (f"{v} caption box inside the safe zone in every cue's sampled frame", bool(frames) and not missing and not outside, f"outside {outside}; missing {missing}"),
   386          (f"{v} every caption line is 56 px or more at 1080 wide", bool(sizes) and not missing and len(measured_sizes) == len(sizes) and min(measured_sizes) >= cm.MIN_FONT_PX,
   387           f"minimum {min(measured_sizes, default=0)} px from fitted font metrics; {sizes.count(None)} unidentified frames"),
   388          (f"{v} caption text contrast 4.5:1 or better in every sampled frame", bool(frames) and not missing and worst >= cm.MIN_CONTRAST, f"worst {worst}:1"),
   389          (f"{v} no sampled frame shows more than two caption rows", bool(frames) and not missing and all(1 <= f["rows"] <= 2 for f in frames), ""),
   390          (f"{v} caption OCR reads the cue's own text in 85% of frames, with no other chunk's text", ocr, f"{share:.3f} read back"),
   391          (f"{v} independently read rendered captions have WER 2% or less against the VTT",
   392           bool(expected) and len(text) == len(cs) and error <= .02, f"{error:.3%} over {len(expected)} caption words"),
   393      ]
   394  
   395  
   396  def rendered_spans(ctx, v, cs, tmp, samples):
   397      """Expand each midpoint only through the same independently read caption occurrence."""
   398      import numpy as np
   399      from verify import capmeasure as cm
   400      if not samples:
   401          return {}
   402      final = str(ctx.path(daylib.rel(v, "final-9x16.mp4")))
   403      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_entries",
   404                  "frame=best_effort_timestamp_time,pkt_duration_time", "-of", "json", final], timeout=120, cache=False)
   405      if not p.ok:
   406          raise checklib.MeasureError("could not read decoded frame timestamps")
   407      entries = p.json()["frames"]
   408      times = np.array([float(f["best_effort_timestamp_time"]) for f in entries])
   409      if len(times) < 2 or not np.isfinite(times).all() or times[0] < 0 or not (np.diff(times) > 0).all():
   410          raise checklib.MeasureError("invalid decoded frame timestamps")
   411      raw = tmp / f"{v}-frames.gray"
   412      r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", final, "-map", "0:v:0", "-vf", "scale=540:960",
   413                  "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", str(raw)], timeout=180, cache=False)
   414      if not r.ok or not raw.is_file() or raw.stat().st_size != len(times) * 540 * 960:
   415          raise checklib.MeasureError("could not decode every caption frame")
   416      video = np.memmap(raw, dtype=np.uint8, mode="r", shape=(len(times), 960, 540))
   417      spans, located, fingerprints = {}, {}, {}
   418      # Include every sampled caption's full width, so a neighbouring cue's extra words cannot be cropped away.
   419      box = bounds(list(samples.values()))
   420      top, bottom = max(0, box[1] // 2 - 8), min(960, (box[3] + 1) // 2 + 8)
   421      cutoff = round(255 * (1.055 * cm.TEXT_LUM ** (1 / 2.4) - .055))
   422  
   423      def read(index):
   424          if index not in fingerprints:
   425              fingerprints[index] = hashlib.sha256((video[index, top:bottom] > cutoff).tobytes()).digest()
   426          key = fingerprints[index]
   427          if key not in located:
   428              img = np.repeat(np.asarray(video[index, top:bottom])[..., None], 3, axis=2)
   429              located[key] = text_lines(ctx, img, tmp / f"{v}-onset-{index}.png")
   430          rows = located[key]
   431          return norm(" ".join(w for row in rows for w, _ in row))
   432  
   433      for ci in samples:
   434          a, b, _ = cs[ci]
   435          mid = int(np.searchsorted(times, (a + b) / 2))
   436          if mid >= len(times):
   437              continue
   438          anchor = read(mid)
   439          if not anchor:
   440              continue
   441          start, end = mid, mid + 1
   442          while start and read(start - 1) == anchor:
   443              start -= 1
   444          while end < len(times) and read(end) == anchor:
   445              end += 1
   446          stop = float(times[end]) if end < len(times) else float(times[-1] + float(entries[-1].get("pkt_duration_time", np.median(np.diff(times)))))
   447          spans[ci] = (float(times[start]), stop)
   448      del video
   449      return spans
   450  
   451  
   452  def caption_file_parts(ctx, v, cs):
   453      from cut import edl, pack
   454      from qc import checks
   455      expected = edl.caption_cues(ctx.json(daylib.rel(v, "edl.json"), {}) or {})
   456      want = pack.phrases(expected)
   457      same = bool(cs) and len(cs) == len(want) and all(visible(" ".join(lines)) == " ".join(w["text"].split()) and round(abs(a - w["s"]), 9) <= .005
   458               and round(abs(b - w["e"]), 9) <= .005 for (a, b, lines), w in zip(cs, want))
   459      sch = {c["id"]: c for c in checks.schedule_checks(ctx.json(daylib.rel(v, "caption-schedule.json"), None), expected)}
   460      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
   461      return [(f"{v} captions.vtt holds exactly the EDL cue chunks (text and times within 5 ms; same WebVTT parser throughout)", same, f"{len(cs)} blocks, expected {len(want)}"),
   462              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap", bool(s1.get("pass")) and bool(s2.get("pass")),
   463               f"{s1.get('value')}; {s2.get('value')}")]
   464  
   465  
   466  def run(ctx):
   467      parts = []
   468      vs = daylib.versions(ctx)
   469      parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
   470      tmp = checklib.tempdir("d3-")
   471      deadline, sh = time.monotonic() + 1080, ctx.sh
   472  
   473      def measured(argv, **kw):
   474          left = int(deadline - time.monotonic())
   475          if left <= 0:
   476              raise checklib.MeasureError("D3 measurement budget exhausted (1080 s); incomplete evidence fails")
   477          kw["timeout"] = min(kw.get("timeout", 300), left)
   478          return sh(argv, **kw)
   479  
   480      ctx.sh = measured
   481      try:
   482          for v in vs:
   483              try:
   484                  cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
   485              except ValueError:
   486                  cs = []
   487              heard = transcribe(ctx, v, tmp)
   488              parts.append((f"{v} no zero or negative cue", bool(cs) and all(b > a for a, b, _ in cs), ""))
   489              parts.append((f"{v} at most two displayed lines per cue", bool(cs) and all(len(ls) <= 2 for _, _, ls in cs), ""))
   490              parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + .001 for i in range(len(cs) - 1)), ""))
   491              parts.append(daylib.qc_part(ctx, v, "D3"))
   492              samples, text = {}, {}
   493              parts.extend(caption_parts(ctx, v, cs, tmp, samples, text))
   494              parts.extend(speech_parts(v, cs, heard, rendered_spans(ctx, v, cs, tmp, samples), text))
   495              parts.extend(caption_file_parts(ctx, v, cs))
   496      finally:
   497          ctx.sh = sh
   498          checklib.rmtree(tmp)
   499      q = daylib.qc_for(ctx, "v1")
   500      ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
   501      parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
   502      return ctx.all_of(parts)

 succeeded in 39ms:
08-audit/findings.jsonl:75:{"fix":"`group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected.","id":"P05-W3","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"four words per caption chu
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:97:{"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed w
08-audit/findings.jsonl:109:{"fix":"negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC ","id":"P06-W18","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:125:{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"R
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
08-audit/findings.jsonl:180:{"fix":"","id":"P11R-W3","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/lift.py:51]: Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by","verdict":"rerun
08-audit/findings.jsonl:225:{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WAR
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:349:{"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.m
08-audit/findings.jsonl:355:{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four valu
08-audit/findings.jsonl:408:{"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16p
08-audit/findings.jsonl:559:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_par
08-audit/findings.jsonl:579:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package"
08-audit/findings.jsonl:625:{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 736 1185' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 4ms:
   736  class ClearTests(Tmp):
   737      def test_clear_outputs_deletes_only_verifier_outputs(self):
   738          for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
   739                      "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
   740              self.put(rel, "{}")
   741          keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
   742          keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
   743          gone = runner.clear_outputs(self.root)
   744          self.assertEqual(len(gone), 5)
   745          self.assertTrue(keep.is_file() and keep2.is_file())
   746  
   747  
   748  class RunNameTests(Tmp):
   749      def test_ctx_derives_a_and_o_from_the_run_name(self):
   750          sh = ctxmod.Shared(self.root, "r1", "other-run")
   751          try:
   752              c = ctxmod.Ctx(sh, "Z9")
   753              self.assertEqual(c.A, self.root / "08-audit" / "other-run")
   754              self.assertEqual(c.O, self.root / "07-outputs" / "other-run")
   755          finally:
   756              sh.close()
   757          sh = ctxmod.Shared(self.root, "r2")
   758          try:
   759              self.assertEqual(ctxmod.Ctx(sh, "Z9").A, self.root / "08-audit" / "acceptance-01")
   760          finally:
   761              sh.close()
   762  
   763      def test_a_bad_run_name_is_refused(self):
   764          for bad in ("../x", "A B", "", "x/y", "UP"):
   765              with self.assertRaises(ValueError, msg=bad):
   766                  ctxmod.Shared(self.root, "r", bad)
   767  
   768      def test_clear_outputs_follows_the_run_name_and_keeps_the_pilot_record(self):
   769          self.put("08-audit/run-x/score.json", "{}")
   770          self.put("08-audit/run-x/checks/K1.json", "{}")
   771          rec = self.put("08-audit/run-x/openmausbot/receipts/a.txt", "receipt")
   772          other = self.put("08-audit/acceptance-01/score.json", "{}")
   773          gone = runner.clear_outputs(self.root, "run-x")
   774          self.assertEqual(sorted(gone), ["08-audit/run-x/checks/K1.json", "08-audit/run-x/score.json"])
   775          self.assertTrue(rec.is_file() and other.is_file())     # the pilot receipts survive a clear; another run is untouched
   776  
   777      def test_paths_follow_the_run_name(self):
   778          P = runner.paths(self.root, "run-y")
   779          self.assertEqual(P["score"], self.root / "08-audit" / "run-y" / "score.json")
   780          self.assertEqual(P["manifest"], self.root / "07-outputs" / "run-y" / "manifest.json")
   781  
   782  
   783  def _np():
   784      import numpy as np
   785      return np
   786  
   787  
   788  class HumanRowTests(Tmp):
   789      def ctx(self, dec=None):
   790          sh = ctxmod.Shared(self.root, "th")
   791          self.addCleanup(sh.close)
   792          sh.dec = dec or {}
   793          return ctxmod.Ctx(sh, "Z1")
   794  
   795      def test_a_bare_ledger_row_cannot_pass_a_human_row(self):
   796          r = checklib.human(self.ctx(), [("machine part", True, "ok")])
   797          self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))
   798  
   799      def test_an_external_carrier_the_check_re_verified_clears_the_wait(self):
   800          r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True)
   801          self.assertTrue(r["passed"])
   802  
   803      def test_an_external_carrier_does_not_hide_a_pending_approval(self):
   804          r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True, pending_extra=["tick is not signed"])
   805          self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))
   806  
   807      def test_a_failed_machine_part_fails_before_any_wait(self):
   808          r = checklib.human(self.ctx({"I3-x": {"state": "recorded"}}), [("machine part", False, "bad")], record_ids=["I3-x"], external=True)
   809          self.assertFalse(r["passed"])
   810          self.assertFalse(r.get("waiting_on_person"))
   811  
   812  
   813  class HardeningTests(Tmp):
   814      def test_redact_argv_hides_the_value_after_a_credential_flag(self):
   815          out = ctxmod.redact_argv(["tool", "--password", "hunter2", "--name", "ok", "--[masked:17]
   816          self.assertNotIn("hunter2", out)
   817          self.assertNotIn("abc123", " ".join(out))
   818          self.assertEqual(out[0], "tool")
   819          self.assertIn("ok", out)
   820          self.assertEqual(out[out.index("--password") + 1], "[redacted]")
   821  
   822      def test_the_approval_digest_binds_the_statement_and_the_approvers(self):
   823          self.put("a.txt", "x")
   824          rec = {"id": "R1", "rubric": ["I3"], "what": "approve the video", "who": ["devin", "alex"], "files": ["a.txt"]}
   825          base = decisions.digest_for(self.root, rec)
   826          self.assertEqual(base, decisions.digest_for(self.root, dict(rec, who=["alex", "devin"])))         # order does not matter
   827          self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, what="approve a different video")))
   828          self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, who=["devin"])))
   829          (self.root / "a.txt").write_text("y", encoding="utf-8")
   830          self.assertNotEqual(base, decisions.digest_for(self.root, rec))
   831  
   832      def test_a_second_run_on_the_same_root_is_refused(self):
   833          fh = runner._take_run_lock(self.root)
   834          try:
   835              with self.assertRaises(runner.RunLocked):
   836                  runner._take_run_lock(self.root)
   837          finally:
   838              fh.close()
   839          runner._take_run_lock(self.root).close()                                 # released when the first run ends
   840  
   841      def test_a_duplicate_disposition_id_is_an_open_block_and_counts_are_by_distinct_id(self):
   842          self.put("08-audit/reviews/P98-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): one\n- BLOCK [b.py:2](y): two\ntokens used\n9\n")
   843          self.put("08-audit/reviews/P98-sol.exit", "0\n")
   844          self.put("08-audit/reviews/P98-fixes.md", "| B1 | one | REAL | fixed |\n| B1 | two | REAL | fixed |\n")
   845          with mock.patch.object(findings, "PACKAGES", ["P98"]), mock.patch.object(findings, "TRACKED", {}), mock.patch.object(findings, "RERUNS", {}):
   846              rows = findings.compile_findings(self.root)
   847          ids = {r["id"]: r for r in rows}
   848          self.assertEqual(ids["P98-duplicate-B1"]["status"], "open")
   849          self.assertTrue(any(r.get("severity") == "BLOCK" and r.get("status") == "open" and r["id"] != "P98-duplicate-B1" for r in rows))   # B2 has no row
   850  
   851      def test_a_clean_environment_pass_clears_the_command_cache(self):
   852          sh = ctxmod.Shared(self.root, "tc")
   853          self.addCleanup(sh.close)
   854          c = ctxmod.Ctx(sh, "Z2")
   855          self.assertFalse(c.nocache)
   856          c.nocache = True
   857          self.assertTrue(c.nocache)
   858  
   859  
   860  class CapmeasureTests(unittest.TestCase):
   861      def frame(self, y0, y1, x0=200, x1=800):
   862          np = _np()
   863          L = np.zeros((1920, 1080))
   864          L[y0:y1, x0:x1] = 1.0
   865          return L
   866  
   867      def test_a_caption_block_inside_the_band_is_measured(self):
   868          st = capmeasure.box_stats(self.frame(1050, 1112))
   869          self.assertIsNotNone(st)
   870          self.assertGreaterEqual(st["height"], capmeasure.MIN_FONT_PX)
   871          self.assertGreaterEqual(st["contrast"], capmeasure.MIN_CONTRAST)
   872          self.assertTrue(capmeasure.BAND[2] <= st["box"][1] and st["box"][3] <= capmeasure.BAND[3] + 20)
   873  
   874      def test_a_small_font_is_measured_as_small(self):
   875          st = capmeasure.box_stats(self.frame(1050, 1080))
   876          self.assertLess(st["height"], capmeasure.MIN_FONT_PX)
   877  
   878      def test_ink_outside_the_band_is_not_a_caption(self):
   879          self.assertIsNone(capmeasure.box_stats(self.frame(1500, 1600)))
   880  
   881      def test_low_contrast_text_fails_the_contrast_bar(self):
   882          np = _np()
   883          L = np.full((1920, 1080), 0.15)
   884          L[1050:1112, 200:800] = 0.25
   885          st = capmeasure.box_stats(L)
   886          self.assertIsNotNone(st)
   887          self.assertLess(st["contrast"], capmeasure.MIN_CONTRAST)
   888  
   889      def test_cues_and_onsets(self):
   890          np = _np()
   891          cs = capmeasure.cues("WEBVTT\n\n00:00:00.980 --> 00:00:02.000\nhi\n\n00:00:00.500 --> 00:00:00.900\nlate\n")
   892          self.assertEqual(cs, [(0.98, 2.0), (0.5, 0.9)])
   893          db = np.full(400, -80.0)
   894          db[100:160] = -20.0
   895          offs = capmeasure.onset_offsets(cs, db)
   896          self.assertAlmostEqual(offs[0], -0.02, places=2)
   897          self.assertAlmostEqual(offs[1], -0.50, places=2)
   898          raw = (np.concatenate([np.zeros(1600), 8000 * np.ones(1600)]).astype("<i2")).tobytes()
   899          curve = capmeasure.loudness_curve(raw)
   900          self.assertEqual(len(curve), 20)
   901          self.assertGreater(curve[15], curve[2] + 40)
   902  
   903  
   904      def test_a_second_caption_line_below_the_band_is_ink_outside_the_band(self):
   905          """P13-daylib-qc: the scan stopped 20 px under the band, so a second line at y 1300-1360 was never seen."""
   906          np = _np()
   907          L = np.zeros((1920, 1080))
   908          L[1050:1112, 200:800] = 1.0                       # the caption, inside the band
   909          L[1300:1360, 200:800] = 1.0                       # a second line far below it
   910          st = capmeasure.box_stats(L)
   911          self.assertIsNotNone(st)
   912          self.assertGreater(st["box"][3], capmeasure.BAND[3] + capmeasure.BAND_TOL)
   913  
   914      def test_a_cue_with_no_hour_field_is_read(self):
   915          """P13-daylib-qc: WebVTT allows mm:ss.ttt; the parser read only hh:mm:ss.ttt and returned no cue."""
   916          vtt = "WEBVTT\n\n01:05.250 --> 01:07.000\nhello there\n\n1:00:01.000 --> 1:00:02.500\nlong\none\n"
   917          self.assertEqual(capmeasure.cues(vtt), [(65.25, 67.0), (3601.0, 3602.5)])
   918          self.assertEqual([t for _a, _b, t in capmeasure.cue_texts(vtt)], ["hello there", "long one"])
   919  
   920  
   921  class _FakeCtx:
   922      """The one ctx method capmeasure._ocr uses: sh(argv) returning a Cmd-like result."""
   923      def __init__(self, out, ok=True):
   924          self.out, self.ok_ = out, ok
   925  
   926      def sh(self, argv, **kw):
   927          return ctxmod.Cmd(argv, 0 if self.ok_ else 1, self.out, 0.0)
   928  
   929  
   930  class CapmeasureOcrTests(unittest.TestCase):
   931      def img(self):
   932          return _np().zeros((1920, 1080, 3), dtype="uint8")
   933  
   934      def test_the_caption_read_back_is_scored_against_the_cue_text(self):
   935          d = Path(tempfile.mkdtemp(prefix="ocr-"))
   936          self.addCleanup(shutil.rmtree, d, True)
   937          r = capmeasure._ocr(_FakeCtx("Nothing works yet.\n"), self.img(), d / "o.png", "Nothing works yet.", 1.0, (200, 1100, 700, 1160))
   938          self.assertGreaterEqual(r["score"], 0.99)
   939          r = capmeasure._ocr(_FakeCtx("a different line of words entirely\n"), self.img(), d / "o.png", "Nothing works yet.", 1.0, (200, 1100, 700, 1160))
   940          self.assertLess(r["score"], capmeasure.OCR_READ)
   941  
   942      def test_a_failed_ocr_and_a_frame_with_no_caption_are_not_reads(self):
   943          d = Path(tempfile.mkdtemp(prefix="ocr-"))
   944          self.addCleanup(shutil.rmtree, d, True)
   945          self.assertIsNone(capmeasure._ocr(_FakeCtx("", ok=False), self.img(), d / "o.png", "x y", 1.0, (200, 1100, 700, 1160))["score"])
   946          self.assertEqual(capmeasure._ocr(_FakeCtx("anything"), self.img(), d / "o.png", "x y", 1.0, None)["score"], 0.0)
   947  
   948  
   949  class DaylibQcTests(Tmp):
   950      """P13-CL-3 and P13-daylib-qc: the verifier does not take a producer's qc.json `pass` as the measurement."""
   951      def ctx(self):
   952          sh = ctxmod.Shared(self.root, "tq")
   953          self.addCleanup(sh.close)
   954          return ctxmod.Ctx(sh, "D1")
   955  
   956      def pack(self, entries, sha_of_final=True, final=b"not really a video"):
   957          self.put("07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "x")
   958          f = self.root / "07-outputs/acceptance-01/day01/v1/final-9x16.mp4"
   959          f.write_bytes(final)
   960          qc = {"sha256": sha256_file(f) if sha_of_final else "0" * 64, "checks": entries}
   961          self.put("07-outputs/acceptance-01/day01/v1/qc.json", json.dumps(qc))
   962  
   963      def all_pass(self, rubric):
   964          return [{"id": i, "rubric": rubric, "pass": True, "level": "required"} for i in daylib.REQUIRED_QC[rubric]]
   965  
   966      def test_every_pinned_qc_entry_names_the_measurement_that_covers_it(self):
   967          pinned = {i for ids in daylib.REQUIRED_QC.values() for i in ids}
   968          self.assertEqual(pinned - set(daylib.MEASURED), set(), "a required qc entry has no re-measurement named")
   969          self.assertEqual(set(daylib.MEASURED) - pinned, set(), "MEASURED names an entry that is not pinned")
   970  
   971      def test_a_producer_qc_of_all_passes_does_not_make_a_container_pass(self):
   972          """The qc.json says every D1 entry passes; the file is not a video. The measuring parts fail; the row cannot pass on the qc.json."""
   973          self.pack(self.all_pass("D1"))
   974          c = self.ctx()
   975          parts = daylib.container_parts(c, "v1")
   976          self.assertFalse(all(ok for _n, ok, _d in parts))
   977          self.assertTrue(any("ffprobe reads" in n and not ok for n, ok, _d in parts))
   978          n, ok, _d = daylib.qc_part(c, "v1", "D1")
   979          self.assertTrue(ok)                                   # structural: complete, bound, no producer failure ...
   980          self.assertTrue(daylib.MEASURED["container.size"])    # ... and the credit comes only from the measuring parts above
   981  
   982      def test_a_producer_failure_a_missing_entry_and_a_stale_hash_each_fail_the_part(self):
   983          ents = self.all_pass("D1")
   984          ents[0]["pass"] = False
   985          self.pack(ents)
   986          self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])
   987          self.pack(self.all_pass("D1")[1:])
   988          self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])
   989          self.pack(self.all_pass("D1"), sha_of_final=False)
   990          self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])
   991  
   992      def test_a_required_entry_with_no_named_measurement_fails_the_part(self):
   993          self.pack(self.all_pass("D1"))
   994          with mock.patch.dict(daylib.MEASURED, clear=False):
   995              gone = daylib.MEASURED.pop("container.audio")
   996              try:
   997                  n, ok, d = daylib.qc_part(self.ctx(), "v1", "D1")
   998              finally:
   999                  daylib.MEASURED["container.audio"] = gone
  1000          self.assertFalse(ok)
  1001          self.assertIn("container.audio", d)
  1002  
  1003      def test_a_black_wrong_size_video_fails_the_measured_container_parts(self):
  1004          import shutil as sh_
  1005          if not sh_.which("ffmpeg"):
  1006              self.skipTest("ffmpeg missing")
  1007          d = self.root / "07-outputs/acceptance-01/day01/v1"
  1008          d.mkdir(parents=True)
  1009          r = __import__("subprocess").run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=black:s=320x240:d=1",
  1010                                             "-f", "lavfi", "-i", "anullsrc=r=44100", "-t", "1", "-c:v", "libx264", "-c:a", "aac", str(d / "final-9x16.mp4")])
  1011          self.assertEqual(r.returncode, 0)
  1012          qc = {"sha256": sha256_file(d / "final-9x16.mp4"), "checks": self.all_pass("D1")}
  1013          self.put("07-outputs/acceptance-01/day01/v1/qc.json", json.dumps(qc))
  1014          parts = daylib.container_parts(self.ctx(), "v1")
  1015          failed = [n for n, ok, _d in parts if not ok]
  1016          self.assertTrue(any("1080x1920" in n for n in failed), failed)
  1017          self.assertTrue(any("30 fps" in n or "AAC 48" in n for n in failed), failed)
  1018  
  1019  
  1020  class PytestPartTests(Tmp):
  1021      """P13-CL-4: a green pytest run is not proof that the tests a row needs ran."""
  1022      def setUp(self):
  1023          super().setUp()
  1024          patch = mock.patch.dict(os.environ, {"UV_CACHE_DIR": str(self.root / "uv-cache")})
  1025          patch.start()
  1026          self.addCleanup(patch.stop)
  1027  
  1028      def ctx(self):
  1029          sh = ctxmod.Shared(self.root, "tpy")
  1030          self.addCleanup(sh.close)
  1031          return ctxmod.Ctx(sh, "B1")
  1032  
  1033      def run_part(self, body, **kw):
  1034          self.put("pt/test_sample.py", body)
  1035          return checklib.pytest_part(self.ctx(), "sample", "pt/test_sample.py", **kw)
  1036  
  1037      GOOD = "def test_alpha():\n    assert True\n\ndef test_beta():\n    assert True\n"
  1038  
  1039      def test_the_named_tests_must_have_run_and_passed(self):
  1040          _n, ok, d = self.run_part(self.GOOD, min_tests=2, require=("test_alpha", "test_beta"))
  1041          self.assertTrue(ok, d)
  1042          _n, ok, d = self.run_part(self.GOOD, min_tests=2, require=("test_alpha", "test_gamma"))
  1043          self.assertFalse(ok)
  1044          self.assertIn("test_gamma", d)
  1045  
  1046      def test_a_skipped_or_expected_failed_named_test_is_not_a_pass(self):
  1047          body = ("import pytest\n\ndef test_alpha():\n    assert True\n\n@pytest.mark.skip(reason='later')\ndef test_beta():\n    assert False\n")
  1048          _n, ok, d = self.run_part(body, min_tests=1, require=("test_alpha", "test_beta"))
  1049          self.assertFalse(ok, d)
  1050          body = "def test_alpha():\n    assert True\n"
  1051          _n, ok, d = self.run_part(body, min_tests=1, extra=("-k", "nomatch"))               # everything deselected: nothing ran
  1052          self.assertFalse(ok, d)
  1053  
  1054      def test_a_failing_test_fails_the_part_even_when_the_named_ones_passed(self):
  1055          body = self.GOOD + "\ndef test_broken():\n    assert False\n"
  1056          _n, ok, d = self.run_part(body, min_tests=2, require=("test_alpha",))
  1057          self.assertFalse(ok)
  1058  
  1059      def test_every_row_that_runs_pytest_names_its_tests(self):
  1060          """The caller passes `require`: no check file calls pytest_part without naming what must run."""
  1061          import re as re_
  1062          bare = []
  1063          for f in sorted((REAL_ROOT / "08-audit" / "checks").glob("*.py")):
  1064              t = f.read_text(encoding="utf-8")
  1065              for m in re_.finditer(r"pytest_part\((?:[^()]|\([^()]*\))*\)", t):
  1066                  if "require=" not in m.group(0) and "needed" not in m.group(0):
  1067                      bare.append(f.name)
  1068          self.assertEqual(bare, [])
  1069  
  1070  
  1071  class Hg4ReceiptTests(Tmp):
  1072      def load(self):
  1073          spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
  1074          mod = importlib.util.module_from_spec(spec)
  1075          spec.loader.exec_module(mod)
  1076          return mod
  1077  
  1078      def receipts(self, text):
  1079          self.put("08-audit/acceptance-01/openmausbot/receipts/c.txt", text)
  1080          sh = ctxmod.Shared(self.root, "th4")
  1081          self.addCleanup(sh.close)
  1082          return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))
  1083  
  1084      def test_a_connection_to_an_address_a_denied_host_resolved_to_is_a_hit(self):
  1085          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->1.2.3.4:443 (ESTABLISHED)\n')
  1086          self.assertEqual((n, [(h[1], h[2], h[3]) for h in hits]), (1, [("api.anthropic.com", "1.2.3.4", 1)]))
  1087  
  1088      def test_a_clean_receipt_has_no_hit(self):
  1089          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->127.0.0.1:11455 (ESTABLISHED)\n')
  1090          self.assertEqual((n, hits), (1, []))
  1091  
  1092      def test_an_unparsable_resolved_line_is_a_hit(self):
  1093          n, hits = self.receipts("resolved: {not json}\n")
  1094          self.assertEqual(len(hits), 1)
  1095  
  1096  
  1097  class RunExitTests(Tmp):
  1098      """The CLI exit code: a run that cannot take the lock exits 2 and says so; a run exits with the runner's return code."""
  1099  
  1100      def test_a_locked_root_exits_2_with_a_message(self):
  1101          import argparse
  1102          import io
  1103          from contextlib import redirect_stderr
  1104          from verify import cli
  1105          args = argparse.Namespace(ids=[], run=None, all=True, offline=True, no_rebuild=True, json=False)
  1106          fh = runner._take_run_lock(self.root)
  1107          try:
  1108              err = io.StringIO()
  1109              with redirect_stderr(err):
  1110                  rc = cli._run(args, self.root)
  1111          finally:
  1112              fh.close()
  1113          self.assertEqual(rc, 2)
  1114          self.assertIn("run.lock", err.getvalue())
  1115  
  1116      def test_the_return_code_of_run_all_is_the_exit_code(self):
  1117          import argparse
  1118          from verify import cli
  1119          args = argparse.Namespace(ids=[], run="acceptance-01", all=True, offline=True, no_rebuild=True, json=False)
  1120          doc = {"totals": {"earned": 10, "possible": 100, "pass_mark": 98, "gates_green": 0, "gates_total": 9, "open_block_findings": [],
  1121                            "pass": False, "failed_rows": ["A1"], "waiting_on_person": [], "gates": {}}}
  1122          for rc in (0, 1):
  1123              with mock.patch.object(runner, "run_all", return_value=(doc, rc)):
  1124                  with mock.patch("builtins.print"):
  1125                      self.assertEqual(cli._run(args, self.root), rc)
  1126  
  1127  
  1128  class RunAllTests(Tmp):
  1129      """run_all on an isolated root that holds only the real rubric: every row has no check file, so nothing passes."""
  1130  
  1131      def setUp(self):
  1132          super().setUp()
  1133          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8"))
  1134          self.put("08-audit/acceptance-01/score.json", '{"stale": true}')                        # a verifier output from an earlier run
  1135          self.put("08-audit/acceptance-01/checks/A1.json", '{"stale": true}')
  1136          self.keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
  1137  
  1138      def run_it(self, **kw):
  1139          return runner.run_all(self.root, offline=True, rebuild_db=False, index=False, say=lambda _s: None, **kw)
  1140  
  1141      def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):
  1142          doc, rc = self.run_it()
  1143          self.assertNotEqual(rc, 0)
  1144          self.assertFalse(doc["totals"]["pass"])
  1145          self.assertEqual(doc["totals"]["possible"], 100)
  1146          score = json.loads((self.root / "08-audit/acceptance-01/score.json").read_text(encoding="utf-8"))
  1147          self.assertNotIn("stale", score)                                                         # the old record was cleared, the new one written
  1148          self.assertFalse((self.root / "08-audit/acceptance-01/checks/A1.json").read_text(encoding="utf-8").count("stale"))
  1149          self.assertTrue(self.keep.is_file())                                                     # a shipped output is not a verifier output
  1150  
  1151      def test_a_second_full_run_is_refused_while_the_first_holds_the_root(self):
  1152          fh = runner._take_run_lock(self.root)
  1153          try:
  1154              with self.assertRaises(runner.RunLocked):
  1155                  self.run_it()
  1156          finally:
  1157              fh.close()
  1158  
  1159  
  1160  class PanelPartTests(Tmp):
  1161      def ctx(self):
  1162          sh = ctxmod.Shared(self.root, "tp")
  1163          self.addCleanup(sh.close)
  1164          return ctxmod.Ctx(sh, "Z3")
  1165  
  1166      def test_no_pack_for_the_type_fails(self):
  1167          name, ok, detail = checklib.panel_part(self.ctx(), "aeo")
  1168          self.assertFalse(ok)
  1169          self.assertIn("no pack", detail)
  1170  
  1171      def test_a_named_example_with_no_pack_judging_its_bytes_fails(self):
  1172          self.put("07-outputs/acceptance-01/day01/script.txt", "a script\n")
  1173          name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=["07-outputs/acceptance-01/day01/script.txt"])
  1174          self.assertFalse(ok)
  1175  
  1176      def test_an_empty_example_list_fails(self):
  1177          self.put("08-audit/acceptance-01/blind/script/p1/verdict.json", json.dumps({"checked_at": "2026-11-01"}))
  1178          self.put("08-audit/acceptance-01/blind/script/p1/pack/x.txt", "x")
  1179          name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=[])
  1180          self.assertFalse(ok)
  1181          self.assertIn("no shipped example", detail)
  1182  
  1183  
  1184  if __name__ == "__main__":
  1185      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'caption_parts|capmeasure|onset_offsets|human_tick_pending|digest_of_outputs' 08-audit/checks/*.py 03-pipelines/verify/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 44ms:
08-audit/checks/D3.py:207:    from verify import capmeasure as cm
08-audit/checks/D3.py:240:    from verify import capmeasure as cm
08-audit/checks/D3.py:259:    from verify import capmeasure as cm
08-audit/checks/D3.py:345:def caption_parts(ctx, v, cs, tmp, samples=None, rendered_text=None):
08-audit/checks/D3.py:348:    from verify import capmeasure as cm
08-audit/checks/D3.py:399:    from verify import capmeasure as cm
08-audit/checks/D3.py:493:            parts.extend(caption_parts(ctx, v, cs, tmp, samples, text))
08-audit/checks/HG8.py:211:    digest = index.digest_of_outputs(root)
08-audit/checks/HG8.py:600:    now = idx.digest_of_outputs(ctx.root)
08-audit/checks/I4.py:390:    now_o = idx.digest_of_outputs(root)
03-pipelines/verify/astra.py:390:        digest = idx.digest_of_outputs(root)
03-pipelines/verify/capmeasure.py:116:def onset_offsets(cs: list[tuple[float, float]], db: np.ndarray) -> list[float]:
03-pipelines/verify/capmeasure.py:166:    tmp = checklib.tempdir("capmeasure-")
03-pipelines/verify/capmeasure.py:193:        offs = onset_offsets(cs, loudness_curve(raw.read_bytes()))
03-pipelines/verify/cli.py:147:        return astra.assemble(root, rows, index.digest_of_outputs(root))
03-pipelines/verify/daylib.py:43:# naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
03-pipelines/verify/daylib.py:51:    "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
03-pipelines/verify/daylib.py:52:    "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
03-pipelines/verify/daylib.py:53:    "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
03-pipelines/verify/daylib.py:54:    "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
03-pipelines/verify/daylib.py:67:        a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
03-pipelines/verify/daylib.py:110:def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:112:    (verify/capmeasure.py), not read from qc.json."""
03-pipelines/verify/daylib.py:113:    from . import capmeasure
03-pipelines/verify/daylib.py:114:    m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
03-pipelines/verify/daylib.py:125:        (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
03-pipelines/verify/daylib.py:126:         m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
03-pipelines/verify/daylib.py:175:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/index.py:75:def digest_of_outputs(root: Path) -> str:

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/carriers.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Carrier access: read Slack thread replies (read only) and re-verify a stored decision against Slack.
     2  
     3  The bot token comes from ZS Vault through `zsvault run`; this module never sees or prints it. Tests inject a
     4  `reader` function, so nothing here needs the network to be tested.
     5  """
     6  from __future__ import annotations
     7  
     8  import json
     9  import os
    10  import subprocess
    11  import sys
    12  from pathlib import Path
    13  from typing import Callable
    14  
    15  from _lib import envsafe
    16  from _lib.hashing import sha256_bytes
    17  
    18  from . import identity
    19  
    20  HELPER = Path(__file__).with_name("slack_read.py")
    21  VAULT_ID = "slack_zs_agents_bot"
    22  Reader = Callable[[str, str], "list[dict]"]
    23  
    24  
    25  class CarrierError(RuntimeError):
    26      pass
    27  
    28  
    29  _CHILD_KEEP = ("HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "LC_CTYPE", "TMPDIR", "TERM", "SHELL", "TZ")
    30  
    31  
    32  def child_env() -> dict:
    33      """Environment for every subprocess P02 starts. It is an allow-list, not a filter: only the variables
    34      `zsvault` and the helpers need to run (HOME, locale, TMPDIR), a fixed PATH and the engine's quiet flags.
    35      No posting token, billed API key, proxy or vendor key from the parent survives. The one credential a child
    36      needs (the Slack bot token) is injected by `zsvault run` inside the child; it is never in this environment."""
    37      parent = {k: v for k, v in os.environ.items() if k in _CHILD_KEEP}
    38      parent["PATH"] = f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
    39      parent.update(envsafe.QUIET_ENV)
    40      clean, _report = envsafe.clean_env(parent)       # belt and braces: the sanitiser sees the result too
    41      return clean
    42  
    43  
    44  def _run_helper(*args: str) -> dict:
    45      env = child_env()
    46      cmd = ["zsvault", "run", "--env", f"SLACK_TOKEN={VAULT_ID}", "--", sys.executable, str(HELPER), *args]
    47      try:
    48          p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
    49      except (OSError, subprocess.TimeoutExpired) as exc:
    50          raise CarrierError(f"slack helper did not run: {exc}") from exc
    51      try:
    52          body = json.loads(p.stdout.strip().splitlines()[-1])
    53      except (ValueError, IndexError):
    54          raise CarrierError(f"slack helper gave no JSON (exit {p.returncode})") from None
    55      if not body.get("ok"):
    56          raise CarrierError(f"slack refused: {body.get('error')} {body.get('needed') or ''}".strip())
    57      return body
    58  
    59  
    60  def slack_replies(channel: str, thread_ts: str) -> list[dict]:
    61      """The root message and every reply of one thread, as Slack returns them."""
    62      return _run_helper("replies", channel, thread_ts)["messages"]
    63  
    64  
    65  def slack_whoami() -> dict:
    66      return _run_helper("whoami")
    67  
    68  
    69  def live_verifier(people: dict, evidence: dict) -> tuple[bool, str]:
    70      """The verifier the gate uses on the live store, chosen by the evidence's carrier. It looks up `slack_replies`
    71      (or the MausBot reader) at call time."""
    72      if evidence.get("carrier") == "mausbot_card":
    73          from . import mausbot
    74          return mausbot.verify_evidence(people, evidence)
    75      return verify_slack_evidence(people, evidence, reader=slack_replies)
    76  
    77  
    78  def verify_slack_evidence(people: dict, evidence: dict, reader: Reader | None = None) -> tuple[bool, str]:
    79      """Fetch the decision message again and confirm it is still an unedited human reply with the same text,
    80      that it still reads `approve <digest short>`, and that no later human `reject` or `revoke` for the same
    81      digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).
    82  
    83      `evidence["expect"]` (set by the gate) carries the digest short the approval must name."""
    84      reader = reader or slack_replies
    85      try:
    86          ch, thread, ts = evidence["channel"], evidence["thread_ts"], evidence["ts"]
    87      except KeyError as exc:
    88          return False, f"evidence is missing {exc}"
    89      try:
    90          msgs = reader(ch, thread)
    91      except Exception as exc:
    92          return False, f"could not read the thread from Slack: {exc}"
    93      msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    94      if msg is None:
    95          return False, "the decision message is no longer in the thread (deleted?)"
    96      author = identity.classify(people, "slack_thread", msg)
    97      if not author.ok:
    98          return False, author.reason
    99      if msg.get("user") != evidence.get("user"):
   100          return False, "the message author changed"
   101      if sha256_bytes(str(msg.get("text", "")).encode("utf-8")) != evidence.get("text_sha256"):
   102          return False, "the message text changed"
   103      want = (evidence.get("expect") or {}).get("short")
   104      if want is not None:
   105          parsed = identity.parse_decision(msg.get("text"))
   106          if parsed is None or parsed != ("approve", want):
   107              return False, f"the message in the thread does not read 'approve {want}' (it is not an approval of this digest)"
   108          try:
   109              at = float(ts)
   110              for m in msgs:
   111                  if float(m.get("ts", 0)) <= at:
   112                      continue
   113                  later = identity.parse_decision(m.get("text"))
   114                  if later and later[0] in ("reject", "revoke") and later[1] == want and \
   115                          identity.classify(people, "slack_thread", m).ok:
   116                      return False, f"a later {later[0]} for {want} is in the thread (ts {m.get('ts')}): run `engine gate ingest`"
   117          except (TypeError, ValueError):
   118              return False, "a message in the thread has no usable timestamp"
   119      return True, "decision message re-verified on Slack"

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/I4.py 251 510' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
   251              if r.get("type") == "session_meta":
   252                  base, files = _snapshot(root, pl.get("cwd"))
   253              elif r.get("type") == "turn_context":
   254                  if pl.get("model") != MODEL or (pl.get("sandbox_policy") or {}).get("type") != "read-only":
   255                      raise ValueError("every scorer turn must use Astra read-only")
   256              elif r.get("type") == "response_item" and str(pl.get("type", "")).endswith("_call"):
   257                  cid = pl.get("call_id")
   258                  if base is None or not cid or cid in pending:
   259                      raise ValueError("unbound evidence read")
   260                  pending[cid] = (pl, _read_call(pl, base, files))
   261              elif r.get("type") == "response_item" and str(pl.get("type", "")).endswith("_output"):
   262                  call = pending.pop(pl.get("call_id"), None)
   263                  if call is None:
   264                      raise ValueError("unbound evidence output")
   265                  expected, complete = _inspection(call[0], base, call[1])
   266                  if _read_output(pl.get("output")) != expected:
   267                      raise ValueError("stored output does not prove a complete snapshot read")
   268                  read.update(complete)
   269          if base is None or pending or "01-plan/RUBRIC.md" not in read:
   270              raise ValueError("no completed stored read of the rubric")
   271          answer = astra.parse_answer(astra.final_answer(txt)) or {}
   272          for row in answer.get("rows", []):
   273              cited = {_evidence_path(p) for p in row.get("evidence", [])}
   274              if len(cited) < 2 or not cited <= read:
   275                  raise ValueError("a row cites supporting evidence without completed stored reads")
   276      except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError):
   277          return ["session lacks verified rubric/supporting reads confined to an allowlisted evidence snapshot"]
   278      return []
   279  
   280  
   281  _EV = {}
   282  
   283  
   284  def _evidence_now(root, runs_lines):
   285      """The evidence digest on disk now over the first `runs_lines` lines of the append-only run log (the count kept at launch)."""
   286      k = (str(root), runs_lines)
   287      if k not in _EV:
   288          _EV[k] = astra.evidence_digest(root, runs_lines)
   289      return _EV[k]
   290  
   291  
   292  def transcript_problems(root, name, ids, t, now):
   293      """Re-derive a section's properties from the transcript bytes and the runner's receipt on disk; the scorecard's own
   294      flags are not trusted. Returns a list of problems (empty = a complete independent session)."""
   295      why = []
   296      want = f"{astra.TRANSCRIPTS}/{name}.md"
   297      if t.get("path") != want:
   298          why.append(f"path {t.get('path')!r} is not {want}")
   299      p = Path(root) / want
   300      try:
   301          rp = p.resolve(strict=True)
   302      except OSError:
   303          return why + ["no transcript file"]
   304      base = (Path(root) / astra.TRANSCRIPTS).resolve()
   305      if p.is_symlink() or rp.parent != base:
   306          why.append("the transcript is a link or lies outside the transcripts folder")
   307      if sha256_file(rp) != t.get("sha256"):
   308          why.append("the transcript changed since the scorecard")
   309      text = rp.read_text(encoding="utf-8", errors="replace")
   310      head = _header(text)
   311      models = re.findall(r"^model: (\S+)\s*$", head, re.M)
   312      if models != [MODEL]:
   313          why.append(f"header model {models} is not [{MODEL}]")
   314      if re.findall(r"^sandbox: (\S+)\s*$", head, re.M) != ["read-only"]:
   315          why.append("header sandbox is not read-only")
   316      ok_s, why_s = codegate._authenticate_session(text, root, model_expected=MODEL)     # a real Codex session in the store, not a typed file
   317      if not ok_s:
   318          why.append(f"not an authenticated {MODEL} session: {why_s}")
   319      if ok_s:
   320          why += _prompt_problems(root, text, ids)
   321          why += _session_problems(root, text)
   322      bad = astra.independence(text)
   323      if bad:
   324          why.append(f"touched a verifier output: {bad[:2]}")
   325      tail = astra.final_answer(text)
   326      if "tokens used" not in tail:
   327          why.append("the session did not finish (no `tokens used` after the last message)")
   328      ans = astra.parse_answer(tail)
   329      answer_rows = (ans or {}).get("rows") or []
   330      got = [r.get("id") for r in answer_rows if isinstance(r, dict) and isinstance(r.get("id"), str)]
   331      if len(got) != len(answer_rows) or len(got) != len(set(got)) or set(got) - set(ids):
   332          why.append("the final answer has duplicate, unexpected or malformed row IDs")
   333      if not ans or set(ids) - set(got):
   334          why.append(f"the final answer lacks rows {sorted(set(ids) - set(got))[:6] if ans else 'all (no JSON answer)'}")
   335      rc = astra._read_receipt(root, name)
   336      if rc.get("exit") != 0:
   337          why.append(f"runner receipt exit {rc.get('exit')!r} (needs a recorded 0)")
   338      if rc.get("model") not in (None, MODEL):
   339          why.append(f"receipt model {rc.get('model')}")
   340      if (rc.get("o_digest"), rc.get("rubric_sha256"), rc.get("evidence_digest")) != (now[0], now[1], _evidence_now(root, rc.get("runs_lines"))):
   341          why.append("the receipt names other outputs, rubric or evidence bytes")
   342      return why
   343  
   344  
   345  def _code_results(ctx, rows):
   346      """Trust only this runner's in-memory results. Re-run missing checks in an isolated copy; never load saved points."""
   347      results = {r.id: rec for r in rows if r.id != astra.SELF and isinstance(rec := ctx.shared.results.get(r.id), dict)
   348                 and rec.get("id") == r.id and rec.get("run_id") == ctx.shared.run_id}
   349      missing = [r for r in runner.order(rows, None) if r.id != astra.SELF and r.id not in results]
   350      rerun = []
   351      if missing:
   352          core = codegate.check_core(ctx.root)
   353          for row in missing:
   354              gate = codegate.check_record(ctx.root, row.id, f"08-audit/checks/{row.id}.py")
   355              if core.ok and gate.ok:
   356                  rerun.append(row)
   357              else:
   358                  results[row.id] = {"passed": False, "blocker": f"CODE gate: {core.reason if not core.ok else gate.reason}"}
   359      if rerun:
   360          with tempfile.TemporaryDirectory(prefix="i4-code-") as tmp:
   361              root = Path(tmp) / "engine"
   362              shutil.copytree(ctx.root, root, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".pytest_cache", ".venv", "node_modules"))
   363              shared = ctxmod.Shared(root, ctx.shared.run_id + "-i4", ctx.shared.acceptance)
   364              shared.rows, shared.write, shared.results = rows, False, dict(results)
   365              shared.dec = {}                     # a standalone comparison cannot inherit unverified human approvals
   366              try:
   367                  for row in rerun:
   368                      rec = runner.run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=runner.utc(), write=False)
   369                      shared.results[row.id] = results[row.id] = rec
   370              finally:
   371                  shared.close()
   372      return {r.id: dict(results[r.id], passed=(passed := results[r.id].get("passed") is True and not results[r.id].get("waiting_on_person")),
   373                         points=r.weight if passed and r.kind == "row" else 0)
   374              for r in rows if r.id != astra.SELF and r.id in results}, len(rerun)
   375  
   376  
   377  def run(ctx):
   378      parts = []
   379      root = ctx.root
   380      data = astra.read(root)
   381      ctx.sha(astra.OUT)                                         # the scorecard and every transcript and receipt the verdict rests on
   382      for _name in astra.SECTIONS:                               # are recorded as this check's inputs
   383          for _rel in (f"{astra.TRANSCRIPTS}/{_name}.md", ctx.rel(astra._receipt_path(root, _name))):
   384              if ctx.path(_rel).is_file():
   385                  ctx.sha(_rel)
   386      parts.append((f"08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by {MODEL} (the model RUBRIC I4 names; verify/astra.py runs {astra.MODEL})",
   387                    bool(data) and data.get("schema") == "astra-v1" and data.get("model") == MODEL and astra.MODEL == MODEL, f"scorecard model {(data or {}).get('model')}; astra.MODEL {astra.MODEL}"))
   388      if not data:
   389          return ctx.all_of(parts)
   390      now_o = idx.digest_of_outputs(root)
   391      now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
   392      now_e = _evidence_now(root, data.get("runs_lines"))
   393      parts.append(("the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails)",
   394                    data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r and data.get("evidence_digest") == now_e,
   395                    f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}; "
   396                    f"evidence {'equal' if data.get('evidence_digest') == now_e else ('MISSING' if not data.get('evidence_digest') else 'DIFFERENT')}"))
   397      tx = data.get("transcripts") or {}
   398      now = (now_o, now_r, now_e)
   399      tbad = {k: transcript_problems(root, k, ids, tx.get(k) or {}, now) for k, ids in astra.SECTIONS.items()}
   400      tbad = {k: v for k, v in tbad.items() if v}
   401      shas = [(tx.get(k) or {}).get("sha256") for k in astra.SECTIONS]
   402      parts.append((f"the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete {MODEL} session in the read-only sandbox, "
   403                    "a recorded exit 0, stored reads of the rubric and every cited supporting file confined to an allowlisted snapshot, and an answer for every row of its section (the scorecard's flags are not trusted)",
   404                    set(tx) == set(astra.SECTIONS) and len(set(shas)) == len(shas) and not tbad and not data.get("missing") and not data.get("problems"),
   405                    f"keys {sorted(set(tx) ^ set(astra.SECTIONS)) or 'ok'}; distinct {len(set(shas))}/{len(shas)}; "
   406                    f"{'; '.join(f'{k}: {v[:3]}' for k, v in list(tbad.items())[:4]) or 'transcripts ok'}; missing rows {data.get('missing')}; problems {(data.get('problems') or [])[:3]}"))
   407      if tbad:
   408          return ctx.all_of(parts)
   409      rows = list(getattr(ctx.shared, "rows", None) or vrubric.load(root))
   410      expected = [r.id for r in rows if r.id != astra.SELF]
   411      arows = data.get("rows") or {}
   412      nojudge = [i for i in expected if not (isinstance(arows.get(i), dict) and arows[i].get("status") in astra.STATUSES and str(arows[i].get("reason") or "").strip())]
   413      parts.append(("Astra gave a judgment (pass, fail or waiting, with a reason) for every rubric row except I4, rebuilt from the transcripts",
   414                    bool(expected) and not nojudge, f"{len(expected) - len(nojudge)} of {len(expected)} rows judged; none for {nojudge[:8]}"))
   415      results, reran = _code_results(ctx, rows)
   416      nocode = [i for i in expected if i not in results]
   417      cmp = astra.compare({k: v for k, v in results.items() if k in expected}, data, rows)
   418      gap = abs(cmp["code"] - cmp["astra"])
   419      parts.append(("Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row",
   420                    cmp["rows"] == len(expected) and not nocode and not nojudge and gap <= 2,
   421                    f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows; no usable code record for {nocode[:6]}; {reran} missing checks rerun in a temp copy"))
   422      parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (included in this check's comparison record)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
   423      parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
   424      # the Astra total in the scorecard equals the sum of its own row statuses
   425      sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
   426      parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
   427      # planted: the comparison catches a code pass over an Astra fail and a gap over 2
   428      fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
   429      pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
   430      parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
   431      fake3 = [type("R", (), {"id": "Z3", "weight": 3, "kind": "row"})(), type("R", (), {"id": "Z4", "weight": 2, "kind": "row"})()]
   432      p3 = astra.compare({"Z3": {"passed": True, "points": 3, "blocker": None}, "Z4": {"passed": True, "points": 2}},
   433                         {"rows": {"Z3": {"status": "fail", "reason": "r"}, "Z4": {"status": "pass", "reason": "r"}}}, fake3)
   434      g3 = abs(p3["code"] - p3["astra"])
   435      parts.append(("planted: a code total 5 against an Astra total 2 gives a gap of 3, which the 2-point bar rejects", g3 == 3 and not g3 <= 2, f"planted gap {g3}"))
   436      return ctx.all_of(parts, comparison=cmp)

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/I4.py 1 250' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """I4: authenticated independent evidence reads, fresh all-or-nothing scores, and explained row-by-row comparisons."""
     2  import hashlib
     3  import json
     4  import re
     5  import shlex
     6  import shutil
     7  import subprocess
     8  import tempfile
     9  from pathlib import Path
    10  
    11  from verify import astra, codegate, ctx as ctxmod, index as idx, runner, vrubric
    12  from _lib.hashing import sha256_file
    13  
    14  MODEL = "gpt-6.2-astra"       # RUBRIC I4 names GPT-6.2 Astra
    15  # Codex 0.170.0's Astra instructions_template, independently checked against its model catalogue.
    16  BUILTIN_SHA256 = "b311e82e86c45fc267d48e27e0fd14917be2ed01b4a7d1ce36bc16e69df80be9"
    17  TOOL_PATH = "/opt/homebrew/bin:/usr/bin:/bin"
    18  
    19  
    20  def _header(text):
    21      """The Codex session header: the lines between the first two `--------` rulers."""
    22      parts = text.split("\n--------\n", 2)
    23      return parts[1] if len(parts) == 3 else ""
    24  
    25  
    26  def _evidence_path(value):
    27      p = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", str(value).strip().strip("`"))
    28      for alias, prefix in (("O/", "07-outputs/acceptance-01/"), ("A/", "08-audit/acceptance-01/")):
    29          if p.startswith(alias):
    30              p = prefix + p[2:]
    31      if not p or Path(p).is_absolute() or ".." in Path(p).parts or Path(p).as_posix() != p:
    32          raise ValueError("evidence must name a relative file")
    33      return p
    34  
    35  
    36  def _snapshot(root, cwd):
    37      """The launcher must retain a separate, link-free snapshot plus its path/SHA manifest for authentication."""
    38      root, base = Path(root).resolve(), Path(cwd).resolve()
    39      if base.is_relative_to(root) or root.is_relative_to(base):
    40          raise ValueError("session needs a separate allowlisted evidence snapshot")
    41      mp = base / "evidence-snapshot.json"
    42      if not mp.is_file() or mp.is_symlink():
    43          raise ValueError("no evidence snapshot manifest")
    44      manifest = json.loads(mp.read_text(encoding="utf-8"))
    45      files = manifest.get("files")
    46      if manifest.get("schema") != "astra-evidence-v1" or not isinstance(files, dict) or "01-plan/RUBRIC.md" not in files:
    47          raise ValueError("invalid evidence snapshot manifest")
    48      actual = set()
    49      for p in base.rglob("*"):
    50          if p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1):
    51              raise ValueError("evidence snapshot contains a link")
    52          if p.is_file() and p != mp:
    53              actual.add(p.relative_to(base).as_posix())
    54      if actual != set(files):
    55          raise ValueError("evidence snapshot has missing or unlisted files")
    56      for rel, sha in files.items():
    57          if _evidence_path(rel) != rel:
    58              raise ValueError("noncanonical snapshot path")
    59          allowed = rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore", "assets/INDEX.json", astra.DECISIONS)
    60          allowed |= any(rel.startswith(tree + "/") for tree in (*astra.EVIDENCE_TREES, "07-outputs/acceptance-01"))
    61          denied = bool(set(Path(rel).parts) & (astra.GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"}))
    62          denied |= rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
    63          if not allowed or denied or rel.startswith(astra.GENERATED_PREFIX) or rel.endswith(astra.GENERATED_SUFFIX):
    64              raise ValueError("snapshot contains evidence outside the allowlist")
    65          src, copy = root / rel, base / rel
    66          if src.resolve() != src or not src.is_file() or sha256_file(copy) != sha:
    67              raise ValueError("snapshot evidence is linked, missing or changed")
    68          if rel == astra.RUNLOG:
    69              raw = copy.read_bytes()
    70              current = b"".join(src.read_bytes().splitlines(keepends=True)[:len(raw.splitlines())])
    71              equal = raw == current
    72          else:
    73              equal = sha256_file(src) == sha
    74          if not equal:
    75              raise ValueError("snapshot evidence differs from the repository bytes")
    76      return base, files
    77  
    78  
    79  def _read_args(pl, base):
    80      """One literal command, without shell composition, expansion, or a cwd override."""
    81      if pl.get("type") == "function_call" and pl.get("name") in ("exec_command", "functions.exec_command"):
    82          raw = pl.get("arguments")
    83      elif pl.get("type") == "custom_tool_call" and pl.get("name") == "exec":
    84          m = re.fullmatch(r"text\(\(await tools\.exec_command\((\{.*\})\)\)\.output\);?", pl.get("input", "").strip(), re.S)
    85          raw = m.group(1) if m else ""
    86      else:
    87          raise ValueError("session used a tool outside the evidence reader")
    88      args = json.loads(raw)
    89      if not isinstance(args, dict) or set(args) - {"cmd", "workdir", "shell", "login", "yield_time_ms", "max_output_tokens"}:
    90          raise ValueError("unsupported evidence reader arguments")
    91      if args.get("login") is not False or args.get("shell") != "/bin/sh" or Path(args.get("workdir", "")).resolve() != base:
    92          raise ValueError("evidence reader must use a non-login shell in the snapshot")
    93      cmd = args.get("cmd", "")
    94      argv = shlex.split(cmd)
    95      [masked:61]
    96      if not argv or not re.fullmatch(token + r"(?:[ \t]+" + token + r")*", cmd):
    97          raise ValueError("evidence command is not literal")
    98      return argv
    99  
   100  
   101  def _read_call(pl, base, files):
   102      """Supported protocol: cat, wc counts, jq field inspection, and offline ffprobe metadata."""
   103      argv = _read_args(pl, base)
   104      tool, args = Path(argv[0]).name, argv[1:]
   105      executable = shutil.which(tool, path=TOOL_PATH)
   106      if not executable or argv[0] not in (tool, executable, "/bin/cat", "/usr/bin/wc"):
   107          raise ValueError("untrusted evidence reader executable")
   108      if tool == "cat":
   109          paths = args[1:] if args[:1] == ["--"] else args
   110      elif tool == "wc":
   111          while args and re.fullmatch(r"-[lcmw]+", args[0]):
   112              args = args[1:]
   113          paths = args[1:] if args[:1] == ["--"] else args
   114      elif tool == "jq":
   115          while args and args[0] in ("-c", "-r", "-e"):
   116              args = args[1:]
   117          if not args or not re.fullmatch(r"\.(?:[A-Za-z_]\w*)?(?:\.[A-Za-z_]\w*|\[\d*\])*(?:\s*\|\s*(?:length|keys|type))?", args[0]):
   118              raise ValueError("unsupported jq inspection filter")
   119          paths = args[1:]
   120      elif tool == "ffprobe":
   121          while len(args) > 1:
   122              flag = args[0]
   123              if flag in ("-show_format", "-show_streams", "-count_frames", "-count_packets"):
   124                  args = args[1:]
   125              elif len(args) > 2 and ((flag in ("-v", "-loglevel") and args[1] == "error")
   126                      or (flag in ("-of", "-print_format") and args[1] == "json")
   127                      or (flag in ("-select_streams", "-show_entries") and re.fullmatch(r"[A-Za-z0-9_=,:]+", args[1]))):
   128                  args = args[2:]
   129              else:
   130                  raise ValueError("unsupported ffprobe inspection option")
   131          paths = args
   132      else:
   133          raise ValueError("unsupported evidence reader")
   134      if not paths or any(p not in files for p in paths):
   135          raise ValueError("command is not an allowlisted snapshot read")
   136      return paths
   137  
   138  
   139  def _inspection(pl, base, paths):
   140      """Reproduce bounded reads in a temporary copy. Counts/projections do not prove complete supporting reads."""
   141      argv = _read_args(pl, base)
   142      tool = Path(argv[0]).name
   143      if tool == "cat":
   144          return "".join((base / p).read_bytes().decode("utf-8") for p in paths), paths
   145      argv[0] = shutil.which(tool, path=TOOL_PATH)
   146      if tool == "ffprobe":
   147          # No playlists, devices, nested protocols, external references, or report-file switches.
   148          argv[1:1] = ["-protocol_whitelist", "file", "-format_whitelist",
   149                       "mov,matroska,avi,wav,mp3,flac,ogg,png_pipe,jpeg_pipe,webp_pipe"]
   150      with tempfile.TemporaryDirectory(prefix="i4-inspect-") as tmp:
   151          for rel in paths:
   152              dest = Path(tmp) / rel
   153              dest.parent.mkdir(parents=True, exist_ok=True)
   154              shutil.copyfile(base / rel, dest)
   155          proc = subprocess.run(argv, cwd=tmp, env={"PATH": TOOL_PATH, "HOME": tmp, "TMPDIR": tmp, "LC_ALL": "C"},
   156                                stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
   157      if proc.returncode or proc.stderr:
   158          raise ValueError("evidence inspection could not be reproduced")
   159      complete = ((tool == "ffprobe" and {"-show_format", "-show_streams"} <= set(argv)
   160                   and not {"-show_entries", "-select_streams"} & set(argv)) or (tool == "jq" and "." in argv[1:]))
   161      return proc.stdout.decode("utf-8"), paths if complete else []
   162  
   163  
   164  def _read_output(value):
   165      if isinstance(value, list):                 # the exact exec wrapper above prints only Cmd.output
   166          if (not value or any(not isinstance(v, dict) or v.get("type") != "input_text" or not isinstance(v.get("text"), str) for v in value)
   167                  or not re.fullmatch(r"Script completed\nWall time [\d.]+ seconds\nOutput:\n", value[0]["text"])):
   168              raise ValueError("evidence read did not complete")
   169          return "".join(v["text"] for v in value[1:])
   170      if isinstance(value, str):
   171          try:
   172              value = json.loads(value)
   173          except ValueError:
   174              header, sep, body = value.partition("\nFinal output:\n")
   175              if sep and "Process exited with code 0" in header and not re.search(r"truncat|running", header, re.I):
   176                  return body
   177              raise ValueError("evidence read has no successful result")
   178      if isinstance(value, dict) and type(value.get("exit_code")) is int and value["exit_code"] == 0 and not value.get("truncated"):
   179          return value.get("output")
   180      raise ValueError("evidence read failed or was truncated")
   181  
   182  
   183  def _session_records(txt):
   184      m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
   185      if not m:
   186          raise ValueError("no session id")
   187      base = codegate._sessions_dir()
   188      hits = sorted(base.glob(f"*/*/*/rollout-*-{m.group(1)}.jsonl")) if base.is_dir() else []
   189      if len(hits) != 1:
   190          raise ValueError("session not in the store")
   191      with hits[0].open(encoding="utf-8") as fh:
   192          for ln in fh:
   193              yield json.loads(ln)
   194  
   195  
   196  def _extra_instructions(value):
   197      if isinstance(value, dict):
   198          return any(((key == "instructions" or key.endswith("_instructions")) and item not in (None, ""))
   199                     or _extra_instructions(item) for key, item in value.items())
   200      return isinstance(value, list) and any(_extra_instructions(item) for item in value)
   201  
   202  
   203  def _prompt_problems(root, txt, ids):
   204      """Only the canonical section prompt is approved; metadata and resumed history cannot supply instructions."""
   205      try:
   206          prompt = astra.PROMPT.format(rows=astra._rows_text(vrubric.load(root), ids))
   207          messages, events, reading = 0, 0, False
   208          for r in _session_records(txt):
   209              pl = r.get("payload") or {}
   210              if r.get("type") in ("session_meta", "turn_context"):
   211                  if r.get("type") == "session_meta" and pl.get("base_instructions") not in (None, ""):
   212                      builtin = pl["base_instructions"]
   213                      if (not isinstance(builtin, dict) or set(builtin) != {"text"} or not isinstance(builtin["text"], str)
   214                              or pl.get("cli_version") != "0.170.0"
   215                              or hashlib.sha256(builtin["text"].encode()).hexdigest() != BUILTIN_SHA256):
   216                          raise ValueError("unrecognised Codex built-in instructions")
   217                      pl = {k: v for k, v in pl.items() if k != "base_instructions"}
   218                  if _extra_instructions(pl):
   219                      raise ValueError("unapproved instruction metadata")
   220              elif r.get("type") == "compacted":
   221                  raise ValueError("compacted instruction history cannot be authenticated")
   222              elif r.get("type") == "response_item":
   223                  if pl.get("type") == "message":
   224                      if pl.get("role") not in ("user", "assistant"):
   225                          raise ValueError("unapproved instruction role")
   226                      if pl.get("role") == "user":
   227                          if reading or pl.get("content") != [{"type": "input_text", "text": prompt}]:
   228                              raise ValueError("noncanonical user input")
   229                          messages += 1
   230                  elif str(pl.get("type", "")).endswith("_call"):
   231                      if messages != 1:
   232                          raise ValueError("read without the canonical scoring prompt")
   233                      reading = True
   234              elif r.get("type") == "event_msg" and pl.get("type") == "user_message":
   235                  if reading or pl.get("message") != prompt or any(pl.get(k) for k in ("images", "local_images", "text_elements")):
   236                      raise ValueError("additional user input")
   237                  events += 1
   238          if messages != 1 or events > 1:
   239              raise ValueError("scoring needs exactly one canonical user prompt")
   240      except (OSError, ValueError, TypeError, KeyError, AttributeError):
   241          return ["session lacks a single authenticated canonical scoring prompt without supplemental instructions or compacted history"]
   242      return []
   243  
   244  
   245  def _session_problems(root, txt):
   246      """Validate reads in the authenticated session store, never the editable transcript's claimed tool history."""
   247      base, files, pending, read = None, {}, {}, set()
   248      try:
   249          for r in _session_records(txt):
   250              pl = r.get("payload") or {}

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
/bin/zsh -lc 'ls 02-stack .venv ../.venv' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: ../.venv: No such file or directory
ls: .venv: No such file or directory
02-stack:
STACK.md
budget.json
launchd
openmausbot
platform-apps.md
versions.lock.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?i)read.*(?:code|source)|echo|no.*read|prompt|coverage|manifest|missing.*id|malformed' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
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
    14  def _compile(ctx):
    15      root = ctx.root.resolve()
    16      managed = set(findings.PACKAGES) | {f"{pk}R" for pk in findings.RERUNS}
    17      # The core independently compiles packages, but carries other rounds over from the ledger.
    18      rows = [r for r in findings.compile_findings(root) if r.get("package") in managed
    19              and str(r.get("id", "")).startswith(r["package"] + "-")]
    20      sources = {p: p.stem.removesuffix("-sol") for p in (root / findings.REVIEWS).glob("*-sol.md")
    21                 if p.stem.removesuffix("-sol") not in findings.PACKAGES}
    22      reruns = {root / rel for rel in findings.RERUNS.values()}
    23      archives = {p for p in (root / codegate.REVIEWS / "transcripts").glob("*.md") if p not in reruns}
    24      sources.update({p: p.stem for p in archives})
    25      ledger = findings.read(root)
    26      registered = {p for r in ledger for rel in str(r.get("source") or "").split(";")
    27                    if (p := codegate._transcript_path(root, {"transcript": rel.strip()}))}
    28      registered_rounds = {r.get("package") for r in ledger if isinstance(r.get("package"), str)}
    29      confirmations = {}
    30      for rp in (root / codegate.REVIEWS).glob("*.json"):
    31          rec = ctx.json(rp, {})
    32          if not isinstance(rec, dict):
    33              continue
    34          for field in ("transcript", "confirm_transcript"):
    35              p = codegate._transcript_path(root, rec, field)
    36              if p and p.is_file() and p not in reruns and p.stem.removesuffix("-sol") not in findings.PACKAGES:
    37                  registered.add(p)
    38                  sources.setdefault(p, p.stem.removesuffix("-sol"))
    39                  if field == "confirm_transcript" or rec.get("verdict") == "clean":
    40                      members = rec.get("files") if rp.stem == "_core" else {rec.get("path"): rec.get("sha256")}
    41                      valid = isinstance(members, dict) and all(isinstance(k, str) and isinstance(v, str)
    42                              and re.fullmatch(r"[0-9a-f]{64}", v) for k, v in members.items())
    43                      tokens = [codegate.token(k, v) for k, v in members.items()] if valid else []
    44                      confirmations.setdefault(p, []).append((rec, field, tokens))
    45      fixes = {p.stem.removesuffix("-fixes"): p for p in (root / findings.REVIEWS).glob("*-fixes.md")
    46               if p.stem.removesuffix("-fixes") not in managed}
    47      errors, seen = [], set()
    48      bound = all(r.get("source_bound") for r in rows if r.get("kind") == "review")
    49      for p, pk in sorted(sources.items()):
    50          if p in archives and p.resolve() not in registered and pk not in registered_rounds and pk not in fixes \
    51                  and ctx.text(p.with_suffix(".exit")).strip() != "0":
    52              continue
    53          if pk in seen:
    54              errors.append(f"duplicate review round {pk}")
    55          seen.add(pk)
    56          rel = p.relative_to(root).as_posix()
    57          text = ctx.text(rel)
    58          body = findings.final_answer(text)
    59          if p.name.endswith("-sol.md") or re.search(r"^model: gpt-6\.1-sol\s*$", text[:4000], re.M):
    60              ok, why = codegate._check_transcript(root, {"transcript": rel, "transcript_sha256": ctx.sha(rel)}, None)
    61              if not ok:
    62                  errors.append(f"{rel}: {why}")
    63          elif "\ncodex\n" in text:
    64              model = re.search(r"^model:\s*(\S+)\s*$", text[:4000], re.M)
    65              ok, why = codegate._authenticate_session(text, root, model_expected=model.group(1) if model else "")
    66              if not ok or ctx.text(p.with_suffix(".exit")).strip() != "0":
    67                  errors.append(f"{rel}: {why}; requires exit 0")
    68          else:
    69              try:
    70                  doc = json.loads(text)
    71                  body = doc.get("text", "") if isinstance(doc, dict) else ""
    72              except ValueError:
    73                  body = text
    74          bullets = list(findings._BULLET.finditer(body))
    75          if not bullets and not findings._NONE.search(body):
    76              fingerprints = re.findall(r"[\w./-]+@[0-9a-f]{16}\b", body)
    77              rec = {"transcript": rel, "transcript_sha256": ctx.sha(rel)}
    78              proofs = confirmations.get(p.resolve(), [(rec, "transcript", fingerprints[:1])])
    79              if not any(tokens and all(codegate._check_transcript(root, rec, token, field)[0] for token in tokens)
    80                         for rec, field, tokens in proofs):
    81                  errors.append(f"{rel}: no review findings or authenticated clean answer")
    82          fp = fixes.get(pk)
    83          dispositions = findings.parse_fixes(ctx.text(fp), pk) if fp else []
    84          by_id, duplicates = {}, set()
    85          for r in dispositions:
    86              if r["id"] in by_id:
    87                  errors.append(f"{pk}: duplicate disposition {r['id']}")
    88                  duplicates.add(r["id"])
    89              by_id[r["id"]] = r
    90          matches = [[rid for rid, r in by_id.items() if r["severity"] == m.group(1)
    91                      and findings._same_finding(r["title"], m.group(2))] for m in bullets]
    92          uses = {rid: sum(rid in candidates for candidates in matches) for rid in by_id}
    93          counts, used = {"BLOCK": 0, "WARN": 0, "NIT": 0}, set()
    94          for m, candidates in zip(bullets, matches):
    95              sev = m.group(1)
    96              counts[sev] += 1
    97              fix = by_id[candidates[0]] if len(candidates) == 1 and uses[candidates[0]] == 1 \
    98                  and candidates[0] not in duplicates else None
    99              if candidates and fix is None:
   100                  errors.append(f"{pk}: ambiguous disposition for {sev} finding {counts[sev]}")
   101              rid = fix["id"] if fix else f"{pk}-{sev[0]}{counts[sev]}"
   102              # Unmatched dispositions are retained below; they must not overwrite an open reviewer finding.
   103              while fix is None and rid in by_id:
   104                  rid += "-unaccounted"
   105              row = {"id": rid, "package": pk, "severity": sev, "title": m.group(2)[:240],
   106                     "status": "open", "verdict": "no disposition recorded", "fix": "", "source": rel}
   107              if fix:
   108                  used.add(rid)
   109                  row.update({k: fix[k] for k in ("status", "verdict", "fix")})
   110                  closure = fix["verdict"].strip().lower()
   111                  if closure in CLOSED and fix["fix"].strip():
   112                      row["status"] = closure
   113                  row["source"] = fp.relative_to(root).as_posix()
   114              rows.append(row)
   115          unmatched = sorted(set(by_id) - used)
   116          if unmatched:
   117              errors.append(f"{pk}: dispositions without matching reviewer findings {unmatched[:3]}")
   118              rows.extend(dict(by_id[rid], source=fp.relative_to(root).as_posix()) for rid in unmatched)
   119      for pk in sorted(set(fixes) - seen):
   120          errors.append(f"{pk}: dispositions have no review transcript")
   121          fp = fixes[pk]
   122          rows.extend(dict(r, source=fp.relative_to(root).as_posix()) for r in findings.parse_fixes(ctx.text(fp), pk))
   123      for row in rows:
   124          if row.get("id") in findings.SOURCE_BINDING and row.get("status") in CLOSED and not bound:
   125              row["status"] = "open"
   126              row["verdict"] = "needs a valid confirmation record for every package"
   127      return rows, errors
   128  
   129  
   130  def _summary(rows):
   131      s = findings.summary(rows)
   132      s["open_block"] = [i for i, r in findings.current(rows).items() if r.get("severity") == "BLOCK"
   133                         and r.get("status") not in CLOSED | {"tracked"}]
   134      return s
   135  
   136  
   137  def run(ctx):
   138      parts = []
   139      sh = ctx.shared
   140      root = ctx.root
   141      disk = findings.read(root)
   142      # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
   143      raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
   144      strict = ctx.jsonl(findings.FINDINGS, strict=False)
   145      fresh, round_errors = _compile(ctx)
   146      key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
   147      parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
   148                    bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
   149                    f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
   150      parts.append(("every review round is reconstructed from its transcript and dispositions independently of findings.jsonl",
   151                    not round_errors, f"source errors {round_errors[:3]}"))
   152      sev_ok = {"BLOCK", "WARN", "NIT"}
   153      odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and
   154             (not isinstance(r.get("id"), str) or not r["id"].strip() or
   155              r.get("severity") not in sev_ok or r.get("status") not in STATUSES)]
   156      parts.append(("every finding row has a nonempty string ID, a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"invalid {odd[:3]}"))
   157      s = _summary(fresh)
   158      reviews = [r for r in fresh if r.get("kind") == "review"]
   159      bad = []
   160      for r in reviews:
   161          ok, why = codegate._check_transcript(root, r, None)
   162          if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
   163                  or not ok:
   164              bad.append(f"{r.get('package')}: {why}")
   165      pk = sorted(str(r.get("package")) for r in reviews)
   166      parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, transcript hashes as recorded, and authentication against the trusted Codex session store",
   167                    pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
   168      parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
   169      rub = ctx.text("01-plan/RUBRIC.md")
   170      ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
   171      cur = findings.current(fresh)
   172      bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
   173      parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
   174      # the CODE gate, re-verified here for every check file
   175      # every rubric row and every check file on disk, this one and I4 included
   176      rows = [r for r in getattr(sh, "rows", [])]
   177      on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
   178      want = sorted(ids | set(on_disk) | {r.id for r in rows})
   179      miss, blocked = [], []
   180      for rid in want:
   181          v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
   182          if not v.ok:
   183              miss.append(f"{rid}: {v.reason[:50]}")
   184              continue
   185          # a clean record whose reviewer still listed a BLOCK is not clean
   186          rec = v.record or {}
   187          if rec.get("verdict") == "clean":
   188              tp = root / str(rec.get("transcript", ""))
   189              body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
   190              if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
   191                  blocked.append(rid)
   192      core = codegate.check_core(root)
   193      parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
   194                    len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
   195                    f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
   196      # planted: an open BLOCK must be seen as open
   197      plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
   198      ps = _summary(plant)
   199      parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
   200      return checklib_human(ctx, parts)
   201  
   202  
   203  def checklib_human(ctx, parts):
   204      from verify import checklib
   205      result = checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
   206      if result.get("passed"):
   207          return ctx.waiting(result["observed"], "Devin: HG9-findings-accepted", parts=result.get("parts"))
   208      return result

 succeeded in 110ms:
08-audit/findings.jsonl:1:{"complete":true,"exit":0,"final_answer":true,"id":"P01-sol","kind":"review","model_ok":true,"package":"P01","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P01-sol.md","transcript_sha256":"cc2883fb0346b1938d40d436845402d741dd42abe7282df5256d6946eb13742a"}
08-audit/findings.jsonl:2:{"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md",
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:6:{"fix":"A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed.","id":"P01-B5","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:219 asset verify passes with a missing file or no `resolved_path`","verdict":"REAL"}
08-audit/findings.jsonl:9:{"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports
08-audit/findings.jsonl:12:{"fix":"`correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`.","id":"P01-W3","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:276 `correct()` not locked, stale target acc
08-audit/findings.jsonl:13:{"fix":"`append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder.","id":"P01-W4","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:240 payload `rehearsal: tru
08-audit/findings.jsonl:14:{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
08-audit/findings.jsonl:16:{"complete":true,"exit":0,"final_answer":true,"id":"P02-sol","kind":"review","model_ok":true,"package":"P02","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P02-sol.md","transcript_sha256":"f4ab4e07b7307b986134130ffa55644b4f99495ebde183f6239a2d0aff2d47e0"}
08-audit/findings.jsonl:17:{"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core
08-audit/findings.jsonl:20:{"fix":"`verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count.","id":"P02-B4","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-4 carriers.py:66 later revoke or reject ignored","verdict":"Real"}
08-audit/findings.jsonl:28:{"fix":"The clock is read again after the live check; expiry and window are rechecked before consume.","id":"P02-W4","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-4 core.py:111 stale clock","verdict":"Real"}
08-audit/findings.jsonl:34:{"complete":true,"exit":0,"final_answer":true,"id":"P03-sol","kind":"review","model_ok":true,"package":"P03","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P03-sol.md","transcript_sha256":"ec9d5619f3c8e2cc46ad218a1183acb33e24ca1268684bbd7795aea6c396cd4a"}
08-audit/findings.jsonl:36:{"fix":"`--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` a","id":"P03-B2","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md",
08-audit/findings.jsonl:50:{"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title"
08-audit/findings.jsonl:53:{"complete":true,"exit":0,"final_answer":true,"id":"P04-sol","kind":"review","model_ok":true,"package":"P04","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P04-sol.md","transcript_sha256":"dd46559ad788c6e1398b2aef00f01c7db07204c65730b798e00fe34cd37e1cb1"}
08-audit/findings.jsonl:60:{"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:61:{"fix":"Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again.","id":"P04-W1","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`)"
08-audit/findings.jsonl:63:{"fix":"`week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label.","id":"P04-W3","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Weekly hours trust `hours_week` (`build.py:185`)","verdict":"REAL"}
08-audit/findings.jsonl:65:{"fix":"The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids.","id":"P04-W5","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542
08-audit/findings.jsonl:67:{"fix":"`batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder.","id":"P04-W7","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"`--from` refused after Day 8 (`cli.py:79`)"
08-audit/findings.jsonl:68:{"complete":true,"exit":0,"final_answer":true,"id":"P05-sol","kind":"review","model_ok":true,"package":"P05","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P05-sol.md","transcript_sha256":"23c888a9337cd869c1ba9d7b881c8706b115aef53e3928bc5563734bee1966e6"}
08-audit/findings.jsonl:78:{"fix":"`swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan.","id":"P05-W6","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"ffprobe result unused; short clips pass","verdict":"REAL"
08-audit/findings.jsonl:82:{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fix
08-audit/findings.jsonl:83:{"complete":true,"exit":0,"final_answer":true,"id":"P06-sol","kind":"review","model_ok":true,"package":"P06","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P06-sol.md","transcript_sha256":"0a118dbb725ba5c402f9bf3d3ce0dce0a1afa27fb4fed1eb5bc395eba3d86fbf"}
08-audit/findings.jsonl:84:{"fix":"`edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl[\"removed\"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against t","id":"P06-B1","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md
08-audit/findings.jsonl:85:{"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:89:{"fix":"`day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.","id":"P06-B6","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:140` no lock on ve
08-audit/findings.jsonl:92:{"fix":"`--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.","id":"P06-W1","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:158` overrides validated only for global existence.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:98:{"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:100:{"fix":"strict match of \"DAY 01\" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.","id":"P06-W9","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:307` day-label regex accepted \"DAY 61\".","verdict":"CONFIRMED"}
08-audit/findings.jsonl:101:{"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (water
08-audit/findings.jsonl:102:{"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:106:{"fix":"`PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).","id":"P06-W15","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:303` `verify_pack` did not require f
08-audit/findings.jsonl:107:{"fix":"when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.","id":"P06-W16","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/cli.py:17` QC rerun overwrote a finished pack.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:108:{"fix":"ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).","id":"P06-W17","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`ingest.py:47` no HDR handling.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:110:{"fix":"finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files","id":"P06-W19","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:111:{"complete":true,"exit":0,"final_answer":true,"id":"P07-sol","kind":"review","model_ok":true,"package":"P07","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P07-sol.md","transcript_sha256":"2807f550b1562d90db7172fd8b093d6d59b81b8b6f263679bc52e66b04835817"}
08-audit/findings.jsonl:117:{"fix":"`check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read.","id":"P07-B6","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.p
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:120:{"fix":"Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt.","id":"P07-W2","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"bro
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:125:{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"R
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:130:{"complete":true,"exit":0,"final_answer":true,"id":"P08-sol","kind":"review","model_ok":true,"package":"P08","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P08-sol.md","transcript_sha256":"b58f68aaf89ba9db992edd92ddda7d1123fda31f7cc06fd1cbf67608fa89b00d"}
08-audit/findings.jsonl:131:{"fix":"New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The ","id":"P08-B1","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:132:{"fix":"`claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `|` in a lin","id":"P08-B2","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:138:{"fix":"The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted.","id":"P08-B8","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9).","verdict":"Real."}
08-audit/findings.jsonl:139:{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local che
08-audit/findings.jsonl:144:{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest stil
08-audit/findings.jsonl:147:{"complete":true,"exit":0,"final_answer":true,"id":"P09-sol","kind":"review","model_ok":true,"package":"P09","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P09-sol.md","transcript_sha256":"630881ec799992a45e845453171f99a57388e4eb58894ae54e6fab1b3d245ad4"}
08-audit/findings.jsonl:149:{"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check
08-audit/findings.jsonl:151:{"fix":"`claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked","id":"P09-W4","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Stale Sol verdicts were reused after the claim or evidence changed","verdict":"real"}
08-audit/findings.jsonl:153:{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free c
08-audit/findings.jsonl:156:{"fix":"E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json`","id":"P09-W9","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"E17 accepted a missing or wrong step and segment","verdict":"real
08-audit/findings.jsonl:157:{"fix":"`tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0)","id":"P09-W10","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"The AEO tracker accepted blank, duplicate or absent UI captures as answers","verdict":"real"}
08-audit/findings.jsonl:162:{"complete":true,"exit":0,"final_answer":true,"id":"P10-sol","kind":"review","model_ok":true,"package":"P10","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P10-sol.md","transcript_sha256":"dcd66cd8039820be50c44df1ff7cddd04cd5b43b74a43f60037f5acd024febd7"}
08-audit/findings.jsonl:167:{"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:169:{"fix":"The judge CLI runs under a `sandbox-exec` profile that denies file-read and file-write of the engine root (`sandbox_profile`, `sandbox_wrap`; `ZS_JUDGE_SANDBOX=0` turns it off; skipped only when the judge cwd is inside the root, which tests use). Per-CLI hardening in `make_runner`: claude gets `--st","id":"P10-W2","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:172:{"fix":"`seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns.","id":"P10-W5","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:483 private anchors committable","verdict":"Real"}
08-audit/findings.jsonl:174:{"complete":true,"exit":0,"final_answer":true,"id":"P11-sol","kind":"review","model_ok":true,"package":"P11","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/checks/reviews/transcripts/P11-sol.md","transcript_sha256":"455a52b112c224944e89187b69619a5a438b0b5fb56fa8cbcea7a08825f4b48e"}
08-audit/findings.jsonl:178:{"fix":"","id":"P11R-W1","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:188]: Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric ","verdict":"rerun
08-audit/findings.jsonl:179:{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun
08-audit/findings.jsonl:186:{"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun
08-audit/findings.jsonl:191:{"fix":"","id":"P11R-W14","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/cli.py:142]: Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including ","verdict":"reru
08-audit/findings.jsonl:192:{"fix":"","id":"P11R-W15","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"manifest.json:8]: The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and ver","verdict":"reru
08-audit/findings.jsonl:194:{"fix":"`measure/cli.py` gained `run --due` (closes due windows, reads, ingests). The week job in `ops/jobs.py` now runs `learn build` (a command that exists). The per-day cut step takes `{day}`; the brief job has a calendar quiet check. `ops/PIPELINE.md` updated","id":"P11R-B1","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The scheduler ru
08-audit/findings.jsonl:196:{"fix":"`learn/spotcheck.py` rewritten: every dashboard figure is compared across `dashboard.json` (id, value, display, kind), the page and its SQL; page figures missing from the JSON are flagged; Monday heading counts, views, hold and watch lifts and the facts lifts and classes are recomputed from SQLite, ","id":"P11R-B3","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.m
08-audit/findings.jsonl:197:{"fix":"`learn/dashboard.py` and `spotcheck.py`: one reconciled value per post (MAX over agreeing rows of a window), then SUM; the SQL on each figure says so","id":"P11R-W1","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Totals counted readings, not post snapshots: an agreeing second source raised Instagram views from 76,342 to 84,219","verdi
08-audit/findings.jsonl:198:{"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
08-audit/findings.jsonl:200:{"fix":"`learn/review.py cohort()`: live = posts whose 7d read arrived in the 7 days before `now`; rehearsal = the labelled replay set. Winners, losers, mixed, no-call and no-lift are filtered to it; the older posts stay as the baseline; `facts[\"cohort\"]` states the basis","id":"P11R-W4","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Weekly
08-audit/findings.jsonl:205:{"fix":"`dashboard.py`: `cite_prompts_cited` is kind \"unavailable\" until a prompt is observed, with a `sql_zero` check; the \"of 20 prompts\" text is dropped","id":"P11R-W9","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"With no citation observations the headline said 0 cited prompts","verdict":"Real"}
08-audit/findings.jsonl:209:{"fix":"`spotcheck.py`: `sql_lifts(con, window, rehearsal=...)` and the store flag read from `facts[\"store\"]`; `dashboard.cte(rehearsal)`","id":"P11R-W13","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"SQL lift and Monday checks always queried the rehearsal tables","verdict":"Real"}
08-audit/findings.jsonl:210:{"fix":"`learn/cli.py`: `input_files()`; rights built from the files that exist, with a rehearsal or live source text; every existing input is added with `mb.add_input` (source-rows, business-export); versioned monday and facts files are outputs","id":"P11R-W14","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Rights always named rehearsal inpu
08-audit/findings.jsonl:211:{"fix":"The whole bundle is regenerated together with `bin/engine learn build --rehearsal`, last, so the manifest hashes match the files and the `prod_assets` count matches `data/assets.jsonl` at that moment","id":"P11R-W15","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The bundle kept `h2_cmd_ok: true` while its spot check failed and `spotc
08-audit/findings.jsonl:219:{"fix":"`demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live","id":"P11-F7","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable
08-audit/findings.jsonl:220:{"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
08-audit/findings.jsonl:223:{"fix":"`BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match","id":"P11-F11","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice","verdict":"Real (WARN)"}
08-audit/findings.jsonl:226:{"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdi
08-audit/findings.jsonl:228:{"fix":"A fixed path means no caller can point the engine at another file; read-only","id":"P11-F16","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Business export path is fixed, not an argument","verdict":"False (by design)"}
08-audit/findings.jsonl:231:{"fix":"Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it","id":"P11-F19","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"The orphan side effect (a post with no metrics) fails more than the join check in H1","verdict":"False"}
08-audit/findings.jsonl:232:{"complete":true,"exit":0,"final_answer":true,"id":"P12-sol","kind":"review","model_ok":true,"package":"P12","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P12-sol.md","transcript_sha256":"7d65fd4afbc2f731ad31b803761cdb8c8e2320b80b68dcfd70c789492f6bf45b"}
08-audit/findings.jsonl:233:{"fix":"`capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL","id":"P12-B1","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:339 receipt d records api.anthropic.c
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:250:{"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","sev
08-audit/findings.jsonl:251:{"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:255:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equal
08-audit/findings.jsonl:260:{"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree
08-audit/findings.jsonl:261:{"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"
08-audit/findings.jsonl:262:{"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit
08-audit/findings.jsonl:266:{"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns writt
08-audit/findings.jsonl:267:{"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A
08-audit/findings.jsonl:268:{"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the ru
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:270:{"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json d
08-audit/findings.jsonl:271:{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine ma
08-audit/findings.jsonl:272:{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manife
08-audit/findings.jsonl:276:{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-aud
08-audit/findings.jsonl:277:{"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:283:{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:296:{"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-p
08-audit/findings.jsonl:299:{"file":"08-audit/checks/B4.py","finding_ids":["R021","R251","R429","R611"],"fix":"Substring check removed. identity.ttl_hours({policy:{}}) == 72 and identity.ttl_hours(identity.load(root)) == 72, with people.json policy.approval_ttl_hours read strictly. A minted approval must have expires_at - approved_at == 72 h, must authorize at 71 h and must be refused after expiry.","id":"P13-B4-ttl-substrin
08-audit/findings.jsonl:300:{"file":"08-audit/checks/B5.py","finding_ids":["R243","R608","R430","R612","R023"],"fix":"B5 recomputes both chains from raw bytes: canonical-JSON sha256, prev_hash links from the genesis '0'*64, no blank or unterminated line. The CLI must agree on chain_ok, row count and head_hash. Plants on a temp copy: edits at the first, middle and last row, a deleted row, and a row re-hashed alone (break at t
08-audit/findings.jsonl:302:{"file":"08-audit/checks/B5.py","finding_ids":["R250","R422","R020"],"fix":"Copies all of data/ except sqlite files, the writer lock and _quarantine, so cross_check sees approvals and sinks. The untouched copy must verify with exit 0. Byte-level split, so blank lines are failures and do not shift rows. A missing file reads as an empty chain (the live part then fails on 0 rows). Any exception fails
08-audit/findings.jsonl:305:{"file":"08-audit/checks/C1.py","finding_ids":["R029"],"fix":"my_tier dedupes peers by normalized URL before the pool and median; a planted fake (one peer listed 6 times) must read unavailable.","id":"P13-C1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Duplicate peer uploads count as separate peers in the outlier median"
08-audit/findings.jsonl:312:{"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/che
08-audit/findings.jsonl:315:{"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked
08-audit/findings.jsonl:322:{"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"R
08-audit/findings.jsonl:323:{"file":"08-audit/checks/C2.py","finding_ids":["R040","R438","R439"],"fix":"checklib.panel_part (core file) now recomputes the rule from each judge's raw ballot and checks the candidate's bytes against the panel key's source_sha256; C2 line 116 and C4 line 56 call it unchanged (seen live: 'recomputed from ballots').","id":"P13-C2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/revi
08-audit/findings.jsonl:327:{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity
08-audit/findings.jsonl:330:{"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved li
08-audit/findings.jsonl:334:{"file":"08-audit/checks/C4.py","finding_ids":["R048","R436"],"fix":"The message at the receipt ts is read back from the carrier channel and its text must hash to the receipt's text_sha256 (and the receipt text); the receipt's digest sha must equal digest.md and the card's 'Inside:' counts must equal the counted sections. Live: it fails today because the receipt is for an older digest.","id":"P13-
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:341:{"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"D2 now detects cuts in the render itself: a 30 fps frame-difference series (tblend difference, signalstats YAVG on a 108x192 gray copy) finds jumps at every edl cut time (+-0.04 s) and requires none where the edl has no cut; the audio level is measured at each cut to confirm a pause cut; a negative control moves the probe +-0.5 s and mu
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:351:{"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:355:{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four valu
08-audit/findings.jsonl:356:{"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
08-audit/findings.jsonl:357:{"file":"08-audit/checks/D6.py","finding_ids":["R455"],"fix":"Every script line (script bound by manifest sha) must have evidence_ref(s) naming an id in data/events.jsonl. Current data fails honestly: 0 of 7 lines traced.","id":"P13-D6-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day-log trace not checked","verdi
08-audit/findings.jsonl:359:{"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/revi
08-audit/findings.jsonl:361:{"file":"08-audit/checks/D6.py","finding_ids":["R069","R448"],"fix":"Pending is now decided by qc.tick.verify_tick on the latest final against the live gate ledger (Store(root), identity, rehearsal=False); bare ledger rows no longer clear it; an unreadable ledger keeps it pending.","id":"P13-D6-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audi
08-audit/findings.jsonl:364:{"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"D7 now produces the lint, validate, copy-lint, token-sync and rebrand results itself: it parses each block's variables and params.schema.json, reads the copy rules from 05-brand/claims.md, compares every block's brand regions with brand.json without running sync, and renders a scratch copy with the accent changed through `npx hyp
08-audit/findings.jsonl:369:{"file":"08-audit/checks/D8.py","finding_ids":["R074","R280"],"fix":"Every file in each pack folder except manifest.json must be a manifest output, and every output must re-hash.","id":"P13-D8-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"manifest coverage not checked
08-audit/findings.jsonl:373:{"file":"08-audit/checks/D8.py","finding_ids":["R641","R271"],"fix":"Change requests are mapped by from_version/to_version (the file stores from-manifest as v1_manifest_sha256 and to-manifest as v2_manifest_sha256); all three manifest hashes must exist; v1 intact via c2; 0 < wall_s <= 600 / 300.","id":"P13-D8-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:378:{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify 
08-audit/findings.jsonl:380:{"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity"
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:393:{"file":"08-audit/checks/E2.py","finding_ids":["R643"],"fix":"`engine product tick verify` runs tick.verify, which re-reads the Slack thread and prints OK: only for a valid signed approve reply. E2 now also requires that the output starts with OK:, not only exit 0. A bare ledger row cannot satisfy it.","id":"P13-E2-16","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcript
08-audit/findings.jsonl:401:{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4
08-audit/findings.jsonl:404:{"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold th
08-audit/findings.jsonl:407:{"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:410:{"file":"08-audit/checks/F1.py","finding_ids":["R669","R304"],"fix":"Reading order words (3+ letters, at least 3) must be whole OCR tokens (>=60%); alt must share 3+ words with the slide OCR. jev.json is no longer trusted: one fresh jev_noul per slide asks about its own alt (>=0.6) and the next slide's alt as a mismatched control (<=0.4). That is 6 bounded calls.","id":"P13-F1-alt","package":"P13"
08-audit/findings.jsonl:413:{"file":"08-audit/checks/F2.py","finding_ids":["R483","R306","R667"],"fix":"The title is read from source/cover-NN.html (data-role=title, tags read as word breaks) and must equal the audit title. The zone check uses conf>=30 whole-word fuzzy hits (ratio>=0.75), at least half the distinct title words found. Any title-height box (>=0.5x median hit height) outside x 0-1080 / y 285-1635 fails, so smal
08-audit/findings.jsonl:414:{"file":"08-audit/checks/F2.py","finding_ids":["R106","R478"],"fix":"Under the gate rules, bounded TypeSafe Jev calls (jev_noul) are allowed. F2 makes a fixed 9 calls per run (6 readback, 3 event choice); none are unbounded.","id":"P13-F2-jev-spend","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.m
08-audit/findings.jsonl:415:{"file":"08-audit/checks/F2.py","finding_ids":["R107","R305","R489","R662"],"fix":"Adds one fresh TypeSafe Jev multiple-choice call per cover on F2's own 180x320 downscale (jev-decide, same clean env as checklib; jev_noul is yes/no only and per-option yes/no scores were not comparable). The options are built from the editable source/beat.json (event + event_distractors), not jev.json. Pass: choice
08-audit/findings.jsonl:416:{"file":"08-audit/checks/G1.py","finding_ids":["R487","R299","R670","R108","R298","R659"],"fix":"replay_bad() checks the exact check keys and values (Google 5/16 & 9/20, Perplexity 0/16 & 2/20). The fresh replay parses tmp/a/replay-baseline.json. The drop run reads replay-baseline-drop-perplexity.json, requires rc==1, perplexity checks observed 'missing' and pass False, summary state missing, visi
08-audit/findings.jsonl:417:{"file":"08-audit/checks/G1.py","finding_ids":["R488","R671"],"fix":"Requires 3 distinct prompt ids, with 17 among them.","id":"P13-G1-pages","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Three pages with duplicate prompt ids pass","verdict":"Real"}
08-audit/findings.jsonl:420:{"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","se
08-audit/findings.jsonl:430:{"file":"08-audit/checks/G2.py","finding_ids":["R120"],"fix":"Requires distinct X-ZS-Draft-Id, distinct (segment, step), and at least 2 cold segments each with step 1.","id":"P13-G2-coverage","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Counts do not prove segment/step coverage","verdict":"Real"}
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:496:{"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer 
08-audit/findings.jsonl:497:{"file":"08-audit/checks/H1.py","finding_ids":["R154","R348","R536","R713"],"fix":"A zero is flagged only when the numerator is None, the denominator is missing or zero, or no source is given. A numerator of 0 over a valid denominator now passes. Provenance also needs metric_meta.window to equal the row's window.","id":"P13-H1-measured-zero","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:498:{"file":"08-audit/checks/H1.py","finding_ids":["R155"],"fix":"Minima are now tied to coverage: values at least 3 x the full posts, at least 1 missed cell and at least 1 hold value. The fixed 177/8-style counts are gone.","id":"P13-H1-minima","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Fixture-specific minima reject valid 
08-audit/findings.jsonl:503:{"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:504:{"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived 
08-audit/findings.jsonl:507:{"file":"08-audit/checks/H2.py","finding_ids":["R530"],"fix":"The stored H2.json is no longer read. The check runs learn.verify.run_h2(Store(root), out, spot=False) fresh; with spot=False it writes nothing.","id":"P13-H2-stale-learn-record","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Stored learning/checks/H2.json
08-audit/findings.jsonl:515:{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sh
08-audit/findings.jsonl:519:{"file":"08-audit/checks/I3.py","finding_ids":["R352","R716"],"fix":"decisions.digest_for binds the signed statement (`what`) and the signer list into the digest, so a reply approves exactly the text shown, which names the 4-or-5 score and, for films, playing both with sound at phone size. I3.py now requires each statement to say the person would post or send it as is, a 4 or 5 score and, for film
08-audit/findings.jsonl:523:{"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (com
08-audit/findings.jsonl:526:{"file":"08-audit/checks/I4.py","finding_ids":["R354"],"fix":"A standalone run falls back to vrubric.load and the persisted A/checks/<id>.json records, and a missing record fails the gap part instead of crashing; verify I4 --no-rebuild runs clean. A new plant (code 5 vs Astra 2) must give a gap of 3 that the 2-point bar rejects. The I4-comparison.md write stays: it goes to the verifier's own audit
08-audit/findings.jsonl:529:{"file":"08-audit/checks/J1.py","finding_ids":["R180","R548"],"fix":"State path is now derived from ZS_OPS_STATE_DIR or ~/.local/state/zs-agent-business/ops/<root_id> using only opstate.root_id (no mkdir); log dir likewise derived without ops.state.log_dir.","id":"P13-J1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transc
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:545:{"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixe
08-audit/findings.jsonl:547:{"file":"08-audit/checks/K1.py","finding_ids":["R540","R722","R188"],"fix":"Engines may be only claude and codex (claude on); the only MCP server is inert-sink, pointing at this sink; every feature off; no composio/tunnel/relay/cloud/analytics/telemetry/funnel key on anywhere in config.json; no billing names and a positive ZS_PILOT_TOKEN_CAP in enabled engine environments. R722's 'codex must also 
08-audit/findings.jsonl:549:{"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title"
08-audit/findings.jsonl:551:{"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:552:{"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:553:{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:554:{"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
08-audit/findings.jsonl:555:{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scoreca
08-audit/findings.jsonl:556:{"file":"03-pipelines/verify/cli.py","finding_ids":["R206","R567"],"fix":"Fixed in astra.py: run() writes the process exit into a per-section receipt; assemble reads exits from the receipts and adds a problem for a missing or nonzero exit.","id":"P13-CLI-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-d
08-audit/findings.jsonl:558:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R737","R201","R378","R565"],"fix":"detect raises MeasureError on a missing file or failed ffmpeg run (the check crashes and scores 0) and returns [] only on a clean run; loudness returns None when the command failed.","id":"P13-CL-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-au
08-audit/findings.jsonl:559:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_par
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:565:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:566:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.",
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:575:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R735","R198","R381"],"fix":"sh re-runs a command the same check already ran (cache only across checks within one run).","id":"P13-CX-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-
08-audit/findings.jsonl:580:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles m
08-audit/findings.jsonl:583:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A mi
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep
08-audit/findings.jsonl:588:{"file":"03-pipelines/verify/findings.py","finding_ids":["R216","R579"],"fix":"The new final_answer() takes the text between the last 'codex' line and 'tokens used', or the repeat after the token count. review_row and parse_rerun use it. Test: final answer excludes the prompt.","id":"P13-find-answer","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md;
08-audit/findings.jsonl:591:{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted 
08-audit/findings.jsonl:592:{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl
08-audit/findings.jsonl:594:{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no long
08-audit/findings.jsonl:595:{"file":"03-pipelines/verify/index.py","finding_ids":["R401"],"fix":"At phase 2 and above, check() requires every a_files(root) entry in the manifest evidence.","id":"P13-idx-complete","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index did not prove it lists every output","verdict":"Real"}
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:599:{"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"ru
08-audit/findings.jsonl:600:{"file":"03-pipelines/verify/runner.py","finding_ids":["R222","R397"],"fix":"After writing, run_all builds the phase-2 index and checks it. On failure, pass is False, the outputs are written again and the index is rebuilt.","id":"P13-run-index","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:608:{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6",
08-audit/findings.jsonl:609:{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:610:{"file":"03-pipelines/verify/findings.py","finding_ids":["R755"],"fix":"final_answer returns the text before 'tokens used' whenever it is non-empty; checked: the finding's own example returns the BLOCK bullet.","id":"P13-B2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"parse_rerun only reads text after 'tokens us
08-audit/findings.jsonl:611:{"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:614:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R759"],"fix":"verify_row returns False on any missing bound file before the digest test, and record() refuses it, so status() can never return recorded while a bound file is absent.","id":"P13-B2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"digest 'miss
08-audit/findings.jsonl:615:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severi
08-audit/findings.jsonl:617:{"file":"03-pipelines/verify/runner.py","finding_ids":["R762"],"fix":"score() already excludes ids in waiting_on_person from failed_rows (test_waiting_is_zero_and_listed).","id":"P13-B2-15","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"waiting rows listed in failed_rows","verdict":"No change needed"}
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/tests/helpers.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 02-stack/versions.lock.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import sys; print(sys.version.split()[0]); import numpy; import PIL; print(\"measurement_dependencies_available\")'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"03-pipelines/verify/codegate.py\")(?i:read|source|prompt)' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 113ms:
     1  """Shared test helpers: a throwaway engine root with the stack files copied in."""
     2  from __future__ import annotations
     3  
     4  import shutil
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  from _lib import paths
    10  from _lib.data import Store
    11  
    12  REAL_ROOT = paths.DEFAULT_ROOT
    13  
    14  
    15  # The real budget.json has no Higgsfield credit cap (BRIEF section 6) and holds every credit spend until Devin asks
    16  # (`higgsfield_needs_owner_request`). The cap and package mechanism tests still need caps to test, so a test root
    17  # writes them in explicitly and turns the owner-request hold off. The production rule itself is tested on the real
    18  # file in `_lib/tests/test_budget_policy.py`.
    19  TEST_CREDIT_CAPS = {"higgsfield_weekly_credits": 300, "higgsfield_package_credits": 150,
    20                      "higgsfield_needs_owner_request": False}
    21  
    22  
    23  def write_test_budget(src: Path, dest: Path) -> None:
    24      import json as _json
    25      b = _json.loads(src.read_text(encoding="utf-8"))
    26      b["caps"].update(TEST_CREDIT_CAPS)
    27      dest.write_text(_json.dumps(b, indent=2) + "\n", encoding="utf-8")
    28  
    29  
    30  def creator(handle: str = "h", **kw) -> dict:
    31      row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
    32             "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
    33             "rights_note": "test row; no third-party material"}
    34      row.update(kw)
    35      return row
    36  
    37  
    38  class RootCase(unittest.TestCase):
    39      """Each test gets its own empty engine root (data/, 02-stack/)."""
    40  
    41      def setUp(self) -> None:
    42          self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
    43          self.addCleanup(self._tmp.cleanup)
    44          self.root = Path(self._tmp.name).resolve()
    45          (self.root / "02-stack").mkdir()
    46          shutil.copy(REAL_ROOT / "02-stack" / "versions.lock.json", self.root / "02-stack" / "versions.lock.json")
    47          write_test_budget(REAL_ROOT / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
    48          self.store = Store(self.root)
    49          self.store.ensure_files()

 succeeded in 120ms:
     1  {
     2    "schema_version": 1,
     3    "pinned_on": "2026-11-19",
     4    "note": "engine doctor compares each installed tool with this file. Policies: exact, prefix, min. A person changes a pin; agents do not.",
     5    "tools": {
     6      "hyperframes": {
     7        "version": "0.9.70", "policy": "exact",
     8        "probe": {"kind": "cmd", "argv": ["npx", "--yes", "hyperframes@0.9.70", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)", "timeout": 120},
     9        "role": "HTML to video render and `hyperframes diff`; always call it as hyperframes@0.9.70"
    10      },
    11      "ffmpeg": {
    12        "version": "9.0.2", "policy": "exact",
    13        "probe": {"kind": "cmd", "argv": ["ffmpeg", "-version"], "regex": "ffmpeg version (\\d+\\.\\d+(?:\\.\\d+)?)"},
    14        "role": "encode, mux, loudness, frame QC"
    15      },
    16      "ffprobe": {
    17        "version": "9.0.2", "policy": "exact",
    18        "probe": {"kind": "cmd", "argv": ["ffprobe", "-version"], "regex": "ffprobe version (\\d+\\.\\d+(?:\\.\\d+)?)"},
    19        "role": "decode check before any file is published"
    20      },
    21      "whisper-cli": {
    22        "version": "1.9.5_2", "policy": "exact",
    23        "probe": {"kind": "realpath", "exe": "whisper-cli", "regex": "whisper\\.cpp/([^/]+)/"},
    24        "files": [
    25          {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
    26           "bytes": 1624555275, "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"}
    27        ],
    28        "role": "word-level captions; model large-v3-turbo"
    29      },
    30      "higgsfield": {
    31        "version": "1.2.2", "policy": "exact",
    32        "probe": {"kind": "cmd", "argv": ["higgsfield", "--version"], "regex": "higgsfield (\\d+\\.\\d+\\.\\d+)"},
    33        "role": "image and video generation on subscription credits; `generate cost` before every job"
    34      },
    35      "claude": {
    36        "version": "2.1.328", "policy": "min",
    37        "probe": {"kind": "cmd", "argv": ["claude", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
    38        "role": "Claude models on the Max subscription (`claude -p`)"
    39      },
    40      "codex": {
    41        "version": "0.170.0", "policy": "min",
    42        "probe": {"kind": "cmd", "argv": ["codex", "--version"], "regex": "codex-cli (\\d+\\.\\d+\\.\\d+)"},
    43        "role": "GPT-6.1 Sol review and scoring (`codex exec ... < /dev/null`)"
    44      },
    45      "agy": {
    46        "version": "1.5.12", "policy": "min",
    47        "probe": {"kind": "cmd", "argv": ["agy", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
    48        "role": "Gemini 4 Neon second opinion (`agy -p`)"
    49      },
    50      "python": {
    51        "version": "3.12", "policy": "prefix",
    52        "probe": {"kind": "python", "regex": "(.*)"},
    53        "role": "engine runtime, started by uv"
    54      },
    55      "uv": {
    56        "version": "0.13.7", "policy": "min",
    57        "probe": {"kind": "cmd", "argv": ["uv", "--version"], "regex": "uv (\\d+\\.\\d+\\.\\d+)"},
    58        "role": "runs bin/engine with Python 3.12"
    59      },
    60      "node": {
    61        "version": "24.22.1", "policy": "min",
    62        "probe": {"kind": "cmd", "argv": ["node", "--version"], "regex": "v(\\d+\\.\\d+\\.\\d+)"},
    63        "role": "runs HyperFrames"
    64      }
    65    }
    66  }

 succeeded in 250ms:
3.12.13
measurement_dependencies_available

 succeeded in 445ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/paths.py 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"03-pipelines/verify/codegate.py\")(?=.*(?i:read|source|prompt))' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 193ms:
08-audit/findings.jsonl:569:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:570:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/c
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:621:{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/judge/tests/judge_helpers.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Throwaway engine root, a built pack and ballot makers for the judge tests."""
     2  from __future__ import annotations
     3  
     4  import os
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest import mock
     9  
    10  from judge import core
    11  
    12  FAMILIES = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c", "j4": "fam-d"}
    13  ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
    14  # mean scores by role for a passing ballot
    15  GOOD = {"candidate": 5, "comparison": 3, "slop-1": 2, "slop-2": 2, "slop-3": 1}
    16  
    17  
    18  class PackCase(unittest.TestCase):
    19      judges = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c"}
    20  
    21      def setUp(self) -> None:
    22          self._tmp = tempfile.TemporaryDirectory(prefix="judge-test-")
    23          self.addCleanup(self._tmp.cleanup)
    24          self.root = Path(self._tmp.name).resolve()
    25          (self.root / "04-agents" / "judges").mkdir(parents=True)
    26          p = mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
    27          p.start()
    28          self.addCleanup(p.stop)
    29          self.src = self.root / "src"
    30          self.src.mkdir()
    31          self.sources = {}
    32          for r in ROLES:
    33              f = self.src / f"{r}.txt"
    34              f.write_text(f"Item text for {r}. A plain note about a dentist and a waiting room, line {r}.\n", "utf-8")
    35              self.sources[r] = f
    36          self.pack = self.root / "pack"
    37          self.build()
    38  
    39      def build(self, judges=None, brief="Judge each item as a short script."):
    40          items = [core.ItemSpec(r, self.sources[r]) for r in ROLES]
    41          self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief=brief,
    42                                     items=items, judges=judges or self.judges, pack_id="run-script-test0001", seed="seed-1")
    43          return self.pub
    44  
    45      def key(self) -> dict:
    46          blob = __import__("json").loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
    47          return core._unseal_key(blob, self.pub["pack_id"])
    48  
    49      def ballot(self, judge: str, scores=None, cand_dim=None, rank_roles=None) -> dict:
    50          labels = self.key()["labels"][judge]            # label -> role
    51          scores = scores or GOOD
    52          items = {}
    53          for lab, role in labels.items():
    54              text = (self.pack / "judges" / judge / "items" / lab / "content.txt").read_text("utf-8").strip()
    55              dims = {d: scores[role] for d in core.DIMENSIONS}
    56              if role == "candidate" and cand_dim:
    57                  dims.update(cand_dim)
    58              items[lab] = {"scores": dims,
    59                            "cites": {d: {"at": 1, "note": "quoted the first line here"} for d in core.DIMENSIONS},
    60                            "saw": "The item is a short note about a dentist and a waiting room.",
    61                            "last_third": "The last line closes with a plain statement and no action.",
    62                            "last_third_at": text[-30:]}
    63          role_label = {r: l for l, r in labels.items()}
    64          order = rank_roles or ["candidate", "comparison", "slop-1", "slop-2", "slop-3"]
    65          return {"items": items, "ranking": [role_label[r] for r in order],
    66                  "inputs_consumed": {"modality": "text"}, "model": "fake"}
    67  
    68      def lock_all(self, only=None):
    69          for j in (only or self.judges):
    70              core.lock_ballot(self.pack, j, self.ballot(j))

codex
D3 now has its own per-cue font and timing checks, so the older caption helper does not affect its score. I’m excluding that candidate and checking CODE-session authentication and run selection with isolated reproductions.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/identity.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"03-pipelines/verify/(?:cli|runner|ctx|checklib).py\")(?=.*(?i:run name|selected|empty|command cache|billed|read.only))' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 47ms:
     1  """Human identity for approvals (SPEC 4.2 rule 2).
     2  
     3  An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
     4  written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
     5  message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
     6  `people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import re
    12  from dataclasses import dataclass
    13  from pathlib import Path
    14  from typing import Any
    15  
    16  from _lib import paths
    17  
    18  CARRIERS = ("slack_thread", "plane_comment", "mausbot_card")
    19  GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
    20  VERBS = ("approve", "reject", "revoke")
    21  _DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
    22  SLACK_OK_SUBTYPES = (None, "thread_broadcast")
    23  
    24  
    25  class PeopleError(ValueError):
    26      pass
    27  
    28  
    29  @dataclass(frozen=True)
    30  class Author:
    31      ok: bool
    32      person: str | None
    33      reason: str
    34  
    35  
    36  def people_path(root: Path | None = None) -> Path:
    37      return (root or paths.engine_root()) / "05-brand" / "people.json"
    38  
    39  
    40  def load(root: Path | None = None) -> dict:
    41      p = people_path(root)
    42      try:
    43          doc = json.loads(p.read_text(encoding="utf-8"))
    44      except (OSError, json.JSONDecodeError) as exc:
    45          raise PeopleError(f"cannot read {p}: {exc}") from exc
    46      for key in ("carriers", "people", "gate_approvers", "bots"):
    47          if key not in doc:
    48              raise PeopleError(f"people.json is missing {key!r}")
    49      seen: set[str] = set()
    50      for person in doc["people"]:
    51          pid = person.get("id")
    52          if not pid or pid in seen:
    53              raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
    54          seen.add(pid)
    55      bots = doc["bots"]
    56      for person in doc["people"]:
    57          if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
    58             person.get("plane_user_id") in bots.get("plane_user_ids", []):
    59              raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    60      # The MausBot card carrier opens only from 09-mausbot/approval/devices.json (enrolled sessions), never from
    61      # people.json, and is re-read with people.json on every decision.
    62      from . import mausbot
    63      doc["carriers"] = {**doc["carriers"], mausbot.CARRIER: mausbot.carrier_entry(p.parent.parent, doc)}
    64      return doc
    65  
    66  
    67  def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    68      if carrier not in CARRIERS:
    69          return False, f"{carrier!r} is not an approval carrier (only thread replies, Plane comments and MausBot card taps by an allowlisted human count)"
    70      c = people["carriers"].get(carrier) or {}
    71      if not c.get("enabled"):
    72          return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    73      return True, "open"
    74  
    75  
    76  def person_by_slack(people: dict, user_id: str) -> dict | None:
    77      return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)
    78  
    79  
    80  def person_by_plane(people: dict, user_id: str) -> dict | None:
    81      return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)
    82  
    83  
    84  def classify_slack(people: dict, msg: dict) -> Author:
    85      """Who wrote this Slack message, and may it count as a person's decision?"""
    86      if not isinstance(msg, dict):
    87          return Author(False, None, "message is not an object")
    88      bots = people["bots"]
    89      if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
    90          return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    91      if msg.get("subtype") not in SLACK_OK_SUBTYPES:
    92          return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    93      if msg.get("edited"):
    94          return Author(False, None, "message was edited: an edited reply never counts")
    95      uid = msg.get("user")
    96      if not isinstance(uid, str) or not uid:
    97          return Author(False, None, "message has no user ID")
    98      if uid in bots.get("slack_user_ids", []):
    99          return Author(False, None, f"{uid} is a bot user")
   100      person = person_by_slack(people, uid)
   101      if person is None:
   102          return Author(False, None, f"user {uid} is not in 05-brand/people.json")
   103      return Author(True, person["id"], "allowlisted human")
   104  
   105  
   106  def classify_plane(people: dict, comment: dict) -> Author:
   107      if not isinstance(comment, dict):
   108          return Author(False, None, "comment is not an object")
   109      bots = people["bots"]
   110      if comment.get("external_source") or comment.get("external_id"):
   111          return Author(False, None, "comment came from an integration (external_source set)")
   112      actor = comment.get("actor") or comment.get("created_by")
   113      if not isinstance(actor, str) or not actor:
   114          return Author(False, None, "comment has no actor")
   115      if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
   116          return Author(False, None, "comment actor and created_by differ")
   117      if actor in bots.get("plane_user_ids", []):
   118          return Author(False, None, f"{actor} is a bot user")
   119      person = person_by_plane(people, actor)
   120      if person is None:
   121          return Author(False, None, f"user {actor} is not in 05-brand/people.json")
   122      return Author(True, person["id"], "allowlisted human")
   123  
   124  
   125  def classify(people: dict, carrier: str, msg: dict) -> Author:
   126      ok, why = carrier_status(people, carrier)
   127      if not ok:
   128          return Author(False, None, why)
   129      if carrier == "mausbot_card":
   130          from . import mausbot
   131          return mausbot.classify_answer(people, msg)
   132      return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
   133  
   134  
   135  def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
   136      ga = people["gate_approvers"].get(gate)
   137      if not isinstance(ga, dict):
   138          return []
   139      if surface and surface in (ga.get("surfaces") or {}):
   140          return list(ga["surfaces"][surface])
   141      return list(ga.get("default", []))
   142  
   143  
   144  def parse_decision(text: Any) -> tuple[str, str] | None:
   145      """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
   146      if not isinstance(text, str):
   147          return None
   148      m = _DECISION.match(text)
   149      return (m.group(1).lower(), m.group(2).lower()) if m else None
   150  
   151  
   152  def ttl_hours(people: dict) -> float:
   153      pol = people.get("policy", {})
   154      ttl = float(pol.get("approval_ttl_hours", 72))
   155      return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))
   156  
   157  
   158  def max_ttl_hours(people: dict) -> float:
   159      return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))

 succeeded in 217ms:
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:572:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R736","R196","R566","R373"],"fix":"all_of materialises parts, fails an empty list ('no check part ran') and adds a failing part when any jsonl parse error was seen.","id":"P13-CX-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in

codex
The sandbox blocked the temporary files needed by the full test suite. I’m continuing with in-memory reproductions. One approval check needs closer scrutiny: re-verification does not repeat the logged-card-thread restriction enforced when a record is created.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import contextlib, io, sys, unittest; from pathlib import Path; sys.path.insert(0, str(Path.cwd() / \"03-pipelines\")); names = [\"verify.tests.test_verify.ScoreTests\", \"verify.tests.test_verify.CapmeasureTests\", \"verify.tests.test_verify.RubricTests.test_real_rubric_is_100_points_and_nine_gates\"]; stream=io.StringIO(); suite=unittest.TestLoader().loadTestsFromNames(names); result=unittest.TextTestRunner(stream=stream,verbosity=0).run(suite); print(\"MEMORY_ONLY_TESTS\", result.testsRun, \"FAILURES\", len(result.failures), \"ERRORS\", len(result.errors)); [print(\"FAILED_TEST\", t.id()) for t,_ in result.failures+result.errors]'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 170ms:
MEMORY_ONLY_TESTS 17 FAILURES 0 ERRORS 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c '
import io, json, sys, uuid
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import codegate, decisions, cli
from _lib.hashing import sha256_bytes

class MemoryFile:
    def __init__(self, path, text):
        self.path, self.text = path, text
    def __fspath__(self):
        return self.path
    def is_file(self):
        return True
    def read_text(self, **kw):
        return self.text
    def with_suffix(self, suffix):
        return MemoryFile(self.path + suffix, \"0\\n\")
    def open(self, **kw):
        return io.StringIO(self.text)

sid = str(uuid.uuid4())
need = codegate.token(\"08-audit/checks/Z1.py\", \"a\" * 64)
final = \"No findings.\\nTOKEN \" + need + \"\\nVERDICT: CLEAN\"
records = [
    {\"type\": \"session_meta\", \"payload\": {\"id\": sid}},
    {\"type\": \"turn_context\", \"payload\": {\"model\": codegate.SOL_MODEL, \"sandbox_policy\": {\"type\": \"read-only\"}}},
    {\"type\": \"event_msg\", \"payload\": {\"type\": \"task_complete\", \"last_agent_message\": final}},
]
rollout = MemoryFile(\"/tmp/review-session-store/2026/11/20/rollout-test.jsonl\", \"\\n\".join(json.dumps(x) for x in records))
class MemoryStore:
    def __fspath__(self):
        return \"/tmp/review-session-store\"
    def is_dir(self):
        return True
    def glob(self, pattern):
        return [rollout]
transcript = MemoryFile(\"/tmp/review-audit/transcript.md\", \"header\\nmodel: \" + codegate.SOL_MODEL + \"\\nsandbox: read-only\\nsession id: \" + sid + \"\\ncodex\\n\" + final)
with mock.patch.object(codegate, \"_sessions_dir\", return_value=MemoryStore()), mock.patch.object(codegate, \"_transcript_path\", return_value=transcript), mock.patch.object(codegate, \"sha256_file\", return_value=\"a\" * 64):
    ok, why = codegate._check_transcript(Path(\"/tmp/review-audit\"), {\"transcript_sha256\": \"a\" * 64}, need)
print(\"CODE_TRANSCRIPT_WITH_ZERO_SOURCE_READS_ACCEPTED\", ok)
print(\"SOURCE_READ_TOOL_CALLS\", sum(x.get(\"type\") == \"response_item\" for x in records))

digest = \"e\" * 12
person = {\"id\": \"devin\", \"slack_user_id\": \"U_REVIEW_PERSON\"}
people = {\"carriers\": {\"slack_thread\": {\"enabled\": True}}, \"people\": [person], \"bots\": {\"slack_user_ids\": []}}
msg = {\"ts\": \"100.2\", \"user\": person[\"slack_user_id\"], \"text\": \"approve \" + digest}
row = {\"kind\": \"recorded\", \"id\": \"H2-monday-read\", \"digest\": digest, \"person\": \"devin\",
       \"evidence\": {\"channel\": \"unrelated-channel\", \"thread_ts\": \"999.1\", \"ts\": msg[\"ts\"], \"user\": msg[\"user\"], \"text_sha256\": sha256_bytes(msg[\"text\"].encode())}}
def reader(channel, thread):
    assert channel == \"unrelated-channel\" and thread == \"999.1\"
    return [msg]
with mock.patch.object(decisions, \"read_log\", return_value=[row]), mock.patch.object(decisions, \"digest_for\", return_value=digest), mock.patch.object(decisions, \"missing_files\", return_value=[]), mock.patch.object(decisions, \"_people\", return_value=people):
    state = decisions.status(Path(\"/tmp/review-audit\"), reader)[\"H2-monday-read\"][\"state\"]
print(\"UNREGISTERED_THREAD_STATE\", state)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 76ms:
CODE_TRANSCRIPT_WITH_ZERO_SOURCE_READS_ACCEPTED True
SOURCE_READ_TOOL_CALLS 0
UNREGISTERED_THREAD_STATE recorded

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
/bin/zsh -lc 'ls 03-pipelines/_lib' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'constant|frame_rate|container_parts|ffprobe' 08-audit/checks/D1.py 08-audit/checks/E1.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def .*rebuild|sqlite|CREATE TABLE|rebuild' 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
 succeeded in 34ms:
08-audit/checks/D1.py:24:    c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_streams",
08-audit/checks/D1.py:61:    return (f"{v} the manifest names the original footage (role source-footage), ffprobe reads a video stream in it and it re-hashes",
08-audit/checks/D1.py:114:    c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
08-audit/checks/D1.py:163:            parts.extend(daylib.container_parts(ctx, v))
08-audit/checks/E1.py:24:            parts.append((f"{tag}{fmt} ffprobe reads {name}", False, "missing or unreadable"))
08-audit/checks/E1.py:30:        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz{duration_label}, 8-12 Mbps",
08-audit/checks/E1.py:32:                      and vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1" and au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000" and duration_ok and 8.0 <= br <= 12.0,
08-audit/checks/E1.py:33:                      f"{vs.get('width')}x{vs.get('height')} {vs.get('codec_name')} {vs.get('profile')} r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')} {au.get('codec_name')} {au.get('sample_rate')}; {dur:.2f} s; {br:.2f} Mbps"))
08-audit/checks/E1.py:34:        # constant 30 fps from the frame timestamps themselves, not the header
08-audit/checks/E1.py:35:        c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(ctx.path(f))], timeout=300)
08-audit/checks/E1.py:45:                      f"{len(ts)} frames; step min {min(steps) if steps else None} max {max(steps) if steps else None}; ffprobe exit {c.rc}"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/db.py 1 280' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 30ms:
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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"file\":\"03-pipelines/verify/checklib.py\")(?=.*(?i:panel|newest|checked_at|timestamp))' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/D1.py 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/I2.py 1 250' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
     1  """D1: container, quantized 30 fps cadence, proxy size and unchanged original footage.
     2  Watermarks: every decoded frame plus enlarged corner reads; metadata is only a hint."""
     3  import csv
     4  import json
     5  import math
     6  import re
     7  from fractions import Fraction
     8  
     9  from verify import capmeasure, checklib, daylib
    10  
    11  TESS = "/opt/homebrew/bin/tesseract"
    12  BRAND = (r"(?:capcut|inshot|kinemaster|filmora|wondershare|veed|clipchamp|canva|splice|vllo|powerdirector|videoleap|"
    13           r"tiktok|shutterstock|getty\s*images|istock|envato|storyblocks|pond5|adobe\s*stock|stock\.adobe\.com)")
    14  ATTRIBUTION = rf"\b(?:(?:made|created|edited|designed)\s+(?:with|in|by)|powered\s+by)\s+(?:www\.)?{BRAND}\b"
    15  MARK = re.compile(rf"{ATTRIBUTION}[^\n]*|^\s*(?:www\.)?{BRAND}(?:\.(?:com|io|net))?(?:\s+(?:{BRAND}|free(?:\s+plan)?|pro|trial|"
    16                    rf"unregistered|video\s+editor|elements|watermark|@[\w.-]+|\d+))*[\s\u00ae\u2122\u00a9]*$", re.I | re.M)
    17  CORNERS = {"tl": "crop=540:320:0:0", "tr": "crop=540:320:540:0", "bl": "crop=540:320:0:1600", "br": "crop=540:320:540:1600"}
    18  
    19  
    20  def cadence_part(ctx, v):
    21      name = f"{v} every presentation timestamp follows the quantized 30 fps schedule"
    22      f = daylib.rel(v, "final-9x16.mp4")
    23      ctx.sha(f)
    24      c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_streams",
    25                  "-show_entries", "stream=time_base,nb_frames:frame=pts", "-of", "json", str(ctx.path(f))], timeout=120)
    26      if not c.ok:
    27          return name, False, "frame timestamp probe failed"
    28      try:
    29          pr = json.loads(c.out)
    30          stream = pr["streams"][0]
    31          base = Fraction(stream["time_base"])
    32          pts = [int(frame["pts"]) for frame in pr["frames"]]
    33          count = stream.get("nb_frames", "N/A")
    34          complete = count == "N/A" or int(count) == len(pts)
    35          if base <= 0 or len(pts) < 2:
    36              raise ValueError("positive time base and at least two frames required")
    37          step = Fraction(1, 30) / base
    38          bad = [(i, float((b - a) * base)) for i, (a, b) in enumerate(zip(pts, pts[1:]))
    39                 if b <= a or b - a not in (math.floor(step), math.ceil(step))]
    40          errors = [p - pts[0] - i * step for i, p in enumerate(pts)]
    41          # All frames must share a quantization phase; per-interval tolerance alone permits drift.
    42          spread = max(errors) - min(errors)
    43      except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError):
    44          return name, False, "missing or invalid frame timestamps or time base"
    45      return (name, complete and not bad and spread <= 1,
    46              f"{len(pts)} frames; declared {count}; schedule error span {float(spread):.6g} ticks; "
    47              f"{len(bad)} bad intervals (index, seconds): {bad[:4]}")
    48  
    49  
    50  def footage_part(ctx, v):
    51      man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    52      src = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    53      bad = []
    54      for i in src:
    55          p = (ctx.path(daylib.rel(v)) / str(i.get("path", ""))).resolve()
    56          pr = checklib.probe(ctx, p) if p.is_file() else None
    57          if not pr or not checklib.video_stream(pr):
    58              bad.append(f"{i.get('path')}: not a readable video")
    59          elif ctx.sha(p) != i.get("sha256"):
    60              bad.append(f"{i.get('path')}: changed")
    61      return (f"{v} the manifest names the original footage (role source-footage), ffprobe reads a video stream in it and it re-hashes",
    62              bool(src) and not bad, f"{len(src)} footage inputs; {bad}")
    63  
    64  
    65  def caption_content(ctx, png, t, cues, text):
    66      """A brand alone needs timed cue, caption-sized ink and OCR boxes in the pinned caption band."""
    67      active = [s for a, b, s in cues if a <= t < b]
    68      if len(active) != 1 or re.search(ATTRIBUTION, text, re.I):
    69          return False
    70      o = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=90, cache=False)
    71      if not o.ok:
    72          return False
    73      try:
    74          rows = list(csv.DictReader((o.stdout if o.stdout is not None else o.out).splitlines(), delimiter="\t"))
    75          page = next(r for r in rows if r["level"] == "1")
    76          width, height = int(page["width"]), int(page["height"])
    77          if width <= 0 or height <= 0:
    78              return False
    79          words = [r for r in rows if r["level"] == "5" and r["text"].strip()]
    80          located = " ".join(r["text"] for r in words)
    81          norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    82          if not norm(text) or norm(text) != norm(located):
    83              return False
    84          brands = list(re.finditer(rf"\b{BRAND}\b", located, re.I))
    85          band, offset = [], 0
    86          x0, x1, y0, y1 = capmeasure.BAND
    87          tol = capmeasure.BAND_TOL
    88          for r in words:
    89              x, y, w, h = (int(r[k]) for k in ("left", "top", "width", "height"))
    90              if not (0 <= x < x + w <= width and 0 <= y < y + h <= height and 0 <= float(r["conf"]) <= 100):
    91                  return False
    92              inside = (x0 - tol <= x * 1080 / width and (x + w) * 1080 / width <= x1 + tol
    93                        and y0 - tol <= y * 1920 / height and (y + h) * 1920 / height <= y1 + tol)
    94              if any(m.start() < offset + len(r["text"]) and m.end() > offset for m in brands):
    95                  if not inside or h * 1920 / height < capmeasure.MIN_FONT_PX:
    96                      return False
    97              if inside:
    98                  band.append(r["text"])
    99              offset += len(r["text"]) + 1
   100          return bool(brands) and norm(" ".join(band)) == norm(active[0])
   101      except (ValueError, TypeError, KeyError, StopIteration):
   102          return False
   103  
   104  
   105  def watermark_part(ctx, v, tmp):
   106      name = f"{v} no watermark: every-frame OCR with timed caption layout context and enlarged corners at 3 times"
   107      f = daylib.rel(v, "final-9x16.mp4")
   108      pr = checklib.probe(ctx, f) or {}
   109      tags = [str(x) for s in [pr.get("format", {})] + pr.get("streams", []) for x in (s.get("tags") or {}).values()]
   110      tag_hits = [m.group(0) for t in tags if (m := MARK.search(t))]
   111      dur = float((pr.get("format") or {}).get("duration", 0) or 0)
   112      if not pr or not math.isfinite(dur) or dur <= 0:
   113          return name, False, "missing video or invalid duration"
   114      c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
   115                  "-show_entries", "stream=nb_read_frames", "-of", "json", str(ctx.path(f))], timeout=120)
   116      try:
   117          count = int(json.loads(c.out)["streams"][0]["nb_read_frames"]) if c.ok else 0
   118      except (ValueError, TypeError, KeyError, IndexError):
   119          count = 0
   120      frames = tmp / f"{v}-frames"
   121      frames.mkdir()
   122      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(ctx.path(f)),
   123                  "-map", "0:v:0", "-vf", "scale=iw*2:-1,format=gray", "-fps_mode", "passthrough",
   124                  "-start_number", "0", str(frames / "%06d.png")], timeout=300, cache=False)
   125      pngs = sorted(frames.glob("*.png"))
   126      if not c.ok or count <= 0 or len(pngs) != count:
   127          return name, False, f"frame decode failed or incomplete: {len(pngs)} extracted; {count} probed"
   128      cues = capmeasure.cue_texts(ctx.text(daylib.rel(v, "captions.vtt")))
   129      hits, fails = [], []
   130      for t in (1.0, round(dur / 2, 2), max(0.0, round(dur - 0.5, 2))):
   131          for k, crop in CORNERS.items():
   132              png = tmp / f"{v}-{k}-{t}.png"
   133              c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(ctx.path(f)), "-frames:v", "1",
   134                          "-vf", f"{crop},scale=iw*2:-1,format=gray", str(png)], timeout=60, cache=False)
   135              o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=60, cache=False) if c.ok and png.is_file() else None
   136              if o is None or not o.ok:
   137                  fails.append(f"{k}@{t}")
   138                  continue
   139              text = o.stdout if o.stdout is not None else o.out
   140              m = MARK.search(text)
   141              if m:
   142                  hits.append(f"{k}@{t}:{m.group(0)}")
   143      for i, png in enumerate(pngs):
   144          o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
   145          if not o.ok:
   146              fails.append(f"frame {i}")
   147              continue
   148          text = o.stdout if o.stdout is not None else o.out
   149          m = MARK.search(text)
   150          if m and not caption_content(ctx, png, i / 30, cues, text):
   151              hits.append(f"frame {i}:{m.group(0)}")
   152      return (name, not hits and not fails,
   153              f"{count} decoded frames read; metadata hints {tag_hits}; visual hits {hits[:8]}; failed reads {fails[:8]}")
   154  
   155  
   156  def run(ctx):
   157      parts = []
   158      vs = daylib.versions(ctx)
   159      parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
   160      tmp = checklib.tempdir("d1-")
   161      try:
   162          for v in vs:
   163              parts.extend(daylib.container_parts(ctx, v))
   164              parts.append(cadence_part(ctx, v))
   165              parts.append(footage_part(ctx, v))
   166              parts.append(watermark_part(ctx, v, tmp))
   167              parts.append(daylib.qc_part(ctx, v, "D1"))
   168      finally:
   169          checklib.rmtree(tmp)
   170      return ctx.all_of(parts)

 succeeded in 59ms:
     1  """I2 (PANEL): every required, judged and shipped example has a newest blind verdict
     2  that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
     3  slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
     4  import json
     5  import re
     6  
     7  from verify import checklib
     8  
     9  B = "08-audit/acceptance-01/blind"
    10  RUBRIC_TYPES = ("video", "still", "script", "email", "aeo")      # RUBRIC I2: every video, still, script, email and AEO example
    11  # The examples RUBRIC I2 names, kept here so deleting an entry from the editable 04-agents/judges/required-examples.json
    12  # cannot excuse it. Each maps to the place in the shipped outputs its judged candidate must come from.
    13  O = "07-outputs/acceptance-01"
    14  MIN_REQUIRED = {"script": {"day1-who-we-are": r"week/day-01\.md"},
    15                  "email": {"email-warm": r"email/warm\.eml", "email-cold": r"email/cold\.eml"},
    16                  "aeo": {"aeo-page": r"aeo/pages/[a-z0-9-]+(?:/index\.html)?"}, "digest": {"digest-2026-W47": r"intel/digest\.md"},
    17                  "still": {"carousel": r"stills/slide-0[1-6]\.png", "covers": r"stills/cover-0[1-3]\.png"},
    18                  "video": {"day01-video": r"day01/v\d+/final-9x16\.mp4", "product-film": r"product/(?:v\d+/)?film-(?:16x9|1x1)\.mp4"}}
    19  SHIPPED = {"script": r"week/(?:[^/]+/)*[^/]+\.(?i:md|txt)", "email": r"email/(?:[^/]+/)*[^/]+\.(?i:eml|html|md|txt)",
    20             "aeo": r"aeo/pages/(?:[^/]+/)*[^/]+\.(?i:html|md|txt)", "digest": r"intel/digest\.md",
    21             "still": r".+\.(?i:png|jpe?g|webp|gif|svg|avif|bmp|tiff?|heic)",
    22             "video": r".+\.(?i:mp4|mov|webm|m4v|mkv)"}
    23  MODALITIES = {k: {"frames", "video"} if k == "video" else {"frames"} if k == "still" else {"text"} for k in SHIPPED}
    24  
    25  
    26  def _internal(rel):
    27      return (any(p.startswith((".", "_")) for p in rel.split("/"))
    28              or re.match(r"(?:stills/(?:source|readback)|email/(?:src|bad|evidence)|aeo/(?:preview|site-fixes|evidence)"
    29                          r"|(?:day\d+|product)/(?:v\d+/)?(?:capture|jev-frames|seeded)"
    30                          r"|(?:stills|week|email|aeo|day\d+|product)/(?:v\d+/)?(?:tests?|fixtures?))/", rel)
    31              or re.fullmatch(r"(?:[^/]+/)*(?:(?:original-)?proxy(?:-[^/]+)?|original-excerpts(?:-[^/]+)?)\.(?i:mp4|mov|webm|m4v|mkv)", rel)
    32              or re.fullmatch(r"day\d+/(?:v\d+/)?proof-shot\.png", rel)
    33              or re.fullmatch(r"week/(?:batch|brief(?:-[^/]+)?)\.(?i:md|txt)", rel)
    34              or re.fullmatch(r"aeo/pages/(?:[^/]+/)*(?:claims|evidence)\.(?i:md|txt)", rel))
    35  
    36  
    37  def _rule(kind, example):
    38      pinned = MIN_REQUIRED.get(kind, {}).get(example)
    39      day = re.fullmatch(r"day(\d+)(?:-[a-z0-9-]+)?", example) if kind == "script" else None
    40      return pinned or (re.escape(f"week/day-{int(day[1]):02d}.md") if day else
    41                        SHIPPED["aeo"] + r"|aeo/pages/[a-z0-9-]+" if kind == "aeo" else SHIPPED.get(kind))
    42  
    43  
    44  def _num(x):
    45      return isinstance(x, (int, float)) and not isinstance(x, bool)
    46  
    47  
    48  def verdict_ok(v):
    49      bad, fam = [], set()
    50      for jn, j in (v.get("judges") or {}).items():
    51          m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
    52          others = [x for r, x in roles.items() if r != "candidate"]
    53          need = {"comparison", "slop-1", "slop-2", "slop-3"}
    54          if (_num(m) and len(dims) >= 6 and all(_num(x) for x in dims.values()) and m >= 4.4 and all(x >= 4.0 for x in dims.values())
    55                  and set(roles) == need | {"candidate"} and all(_num(x) for x in roles.values()) and roles["candidate"] > max(others) and j.get("family")):
    56              fam.add(j.get("family"))
    57          else:
    58              bad.append(f"{jn}")
    59      return not bad and len(fam) >= 3, bad, fam
    60  
    61  
    62  def _paired(key, kind, example, src, pairings):
    63      items = key.get("items") or {}
    64      want = {"type": kind, "example_id": example, "candidate_source_path": src,
    65              "candidate_sha256": (items.get("candidate") or {}).get("source_sha256"),
    66              "brief_sha256": key.get("brief_sha256"),
    67              "comparison_sha256": (items.get("comparison") or {}).get("source_sha256")}
    68      hashes = (want[k] for k in ("candidate_sha256", "brief_sha256", "comparison_sha256"))
    69      return (all(isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h) for h in hashes)
    70              and isinstance(pairings, list) and any(isinstance(p, dict) and all(p.get(k) == v for k, v in want.items()) for p in pairings))
    71  
    72  
    73  def _carousel(ctx, pack, key, src, out, judges):
    74      from PIL import Image
    75  
    76      slides = [f"{out}/stills/slide-{i:02}.png" for i in range(1, 7)]
    77      frames = [f"frames/{i:03}.png" for i in range(1, 7)]
    78      shown = key["items"]["candidate"].get("shown") or {}
    79      labels = key.get("labels") or {}
    80      originals = sorted(p for p in ctx.path(src).iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    81      if (sorted(f for f in shown if f.startswith("frames/")) != frames or len(originals) != 6
    82              or not judges or set(labels) != set(judges)
    83              or any(not ctx.path(s).resolve().is_relative_to(ctx.path(out).resolve()) for s in slides)):
    84          return set()
    85      images = [originals]
    86      for judge in judges:
    87          candidate = [label for label, role in labels[judge].items() if role == "candidate"]
    88          if len(candidate) != 1:
    89              return set()
    90          paths = [pack / "judges" / judge / "items" / candidate[0] / f for f in frames]
    91          if any(ctx.sha(p) != shown[f] for p, f in zip(paths, frames)):
    92              return set()
    93          images.append(paths)
    94      for paths in images:
    95          for slide, path in zip(slides, paths):
    96              if not path.resolve().is_relative_to(ctx.root.resolve()):
    97                  return set()
    98              ctx.sha(slide)
    99              with Image.open(ctx.path(slide)) as current, Image.open(path) as judged:
   100                  if current.size != judged.size or current.convert("RGBA").tobytes() != judged.convert("RGBA").tobytes():
   101                      return set()
   102      return set(slides) | {f"{src}/{p.name}" for p in originals}
   103  
   104  
   105  def run(ctx):
   106      parts = []
   107      from judge import core, panel, runs
   108      B = f"08-audit/{ctx.shared.acceptance}/blind"          # the selected run's verdicts and outputs, never a fixed run
   109      O = f"07-outputs/{ctx.shared.acceptance}"
   110      pairs = ctx.json("04-agents/judges/matched-comparisons.json", {}) or {}
   111      pairings = pairs.get("pairings") if isinstance(pairs, dict) else None
   112      req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {}) or {}
   113      if not isinstance(req, dict) or any(not isinstance(v, list) or not all(isinstance(e, str) and e for e in v) for v in req.values()):
   114          return ctx.failed("required examples must map types to lists of nonempty example IDs")
   115      for k, exs in MIN_REQUIRED.items():
   116          req[k] = list(dict.fromkeys(req.get(k, []) + list(exs)))
   117      for kind in req:
   118          base = ctx.path(f"{B}/{kind}")
   119          for d in sorted(base.iterdir()) if base.is_dir() else []:
   120              if d.is_dir() and (not d.name.startswith("_") or (d / "verdict.json").is_file() or (d / "pack").is_dir()):
   121                  ex = re.sub(r"-r\d+$", "", d.name)
   122                  if ex not in req[kind]:
   123                      req[kind].append(ex)
   124      shipped = {k: set() for k in SHIPPED}
   125      for p in ctx.path(O).rglob("*"):
   126          if p.is_symlink() and p.is_dir():
   127              parts.append(("shipped inventory contains no directory symlinks", False, f"{O}/{p.relative_to(ctx.path(O)).as_posix()}"))
   128          elif p.is_file():
   129              rel = p.relative_to(ctx.path(O)).as_posix()
   130              for kind, rule in SHIPPED.items():
   131                  if not _internal(rel) and re.fullmatch(rule, rel):
   132                      shipped[kind].add(f"{O}/{rel}")
   133      covered = {k: set() for k in SHIPPED}
   134      summ = ctx.json(f"{B}/summary.json", {}) or {}
   135      short = [t for t in RUBRIC_TYPES if not (isinstance(req.get(t), list) and req.get(t))]
   136      parts.append(("the required-example list names at least one example of every rubric type (video, still, script, email, AEO)", not short, f"types with no example {short}; listed {sum(len(v) for v in req.values() if isinstance(v, list))}"))
   137      try:
   138          registry = panel.load_registry()
   139          mod_ok = runs.modality_ok_map(runs.modality_doc(), registry)
   140      except Exception as e:
   141          registry, mod_ok = None, None
   142          parts.append(("the judge registry and modality probe load", False, f"{type(e).__name__}: {str(e)[:80]}"))
   143      for kind, ids in req.items():
   144          for ex in ids:
   145              vs = []
   146              for d in ctx.path(f"{B}/{kind}").iterdir() if ctx.path(f"{B}/{kind}").is_dir() else []:
   147                  m = re.fullmatch(re.escape(ex) + r"(?:-r(\d+))?", d.name)
   148                  if m and d.is_dir():
   149                      p = d / "verdict.json"
   150                      vs.append((int(m.group(1) or 0), d.name, (ctx.json(ctx.rel(p), {}) or {}) if p.is_file() else {}, p))
   151              # the newest revision is the highest -rN number (the base folder is 0), not the latest editable timestamp; a newer
   152              # revision that has no verdict.json is the newest and fails
   153              vs.sort(key=lambda x: x[0])
   154              vs = [(x[1], x[2], x[3]) for x in vs]
   155              if vs and not vs[-1][2]:
   156                  parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, f"{vs[-1][0]} has no verdict.json: not judged yet"))
   157                  continue
   158              if not vs:
   159                  parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
   160                  continue
   161              sub, v, p = vs[-1]
   162              pack = p.parent / "pack"
   163              # recompute from bytes: the pass rule run here on the pack (ledger, lock MACs, ballots against locks, the
   164              # candidate source re-hashed, means and roles from the ballots); only on an opened key, so nothing is written
   165              opened = (pack / "sealed" / "key.opened.json").is_file() and any(e.get("event") == "open" for e in _ledger(core, pack))
   166              res, why, act = {}, "", []
   167              if not opened:
   168                  why = "the key of this pack is not opened (verdicts not locked)"
   169              elif registry is not None:
   170                  try:
   171                      ptype = core.load_pack(pack)["type"]
   172                      act, _ = runs.active_judges(ptype, registry)
   173                      res = core.check_pack(pack, active={ptype: sorted(act)}, modality_ok=mod_ok, registry=registry)
   174                  except Exception as e:
   175                      why = f"cannot recompute: {type(e).__name__}: {str(e)[:80]}"
   176              ok, bad, fam = verdict_ok(res) if res else (False, [], set())
   177              ok = ok and bool(res.get("passed")) and res.get("candidate_sha256") == v.get("candidate_sha256") and res.get("pack_id") == v.get("pack_id")
   178              # bind the pack to this example: the pack's type is the example's kind, and its candidate is a file or folder of the
   179              # shipped deliverable named for this example whose bytes today equal what the panel judged
   180              bound, key, carousel_files = "", {}, set()
   181              try:
   182                  key = ctx.json(ctx.rel(pack / "sealed" / "key.opened.json"), {}) or {}
   183                  pub = core.load_pack(pack)
   184                  modality = key.get("modality")
   185                  src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   186                  carousel = kind == "still" and ex == "carousel" and ctx.path(src).is_dir()
   187                  want = _rule(kind, ex)
   188                  prefix = f"{O}/"
   189                  if any(t != kind for t in (key.get("type"), pub.get("type"), res.get("type"))):
   190                      bound = f"sealed, public and recomputed pack types must all be {kind!r}"
   191                  elif modality not in MODALITIES.get(kind, set()) or pub.get("modality") != modality or res.get("modality") != modality:
   192                      bound = f"pack modality must be {sorted(MODALITIES.get(kind, set()))} for {kind}, consistent with sealed and recomputed evidence"
   193                  elif not want:
   194                      bound = f"{ex} has no shipped-candidate rule in this check"
   195                  elif not (carousel or (src.startswith(prefix) and not _internal(src[len(prefix):]) and re.fullmatch(want, src[len(prefix):]))):
   196                      bound = f"candidate {src or '?'} is not the shipped {want}"
   197                  elif set(res.get("judges") or {}) != set(act):
   198                      bound = f"the pack was judged by {sorted(res.get('judges') or {})}, not every active judge {sorted(act)}"
   199                  elif not src or ".." in src.split("/") or src.startswith("/"):
   200                      bound = "the pack names no shipped candidate"
   201                  elif carousel and (not ctx.path(src).resolve().is_relative_to(ctx.root.resolve())
   202                                     or ctx.path(src).resolve().is_relative_to((ctx.root / "08-audit").resolve())):
   203                      bound = "the carousel source must resolve inside the repo and outside the audit tree"
   204                  elif not carousel and not ctx.path(src).resolve().is_relative_to(ctx.path(O).resolve()):
   205                      bound = "the candidate resolves outside the shipped outputs"
   206                  elif not _paired(key, kind, ex, src, pairings):
   207                      bound = "no registered matched comparison binds this candidate path, source hash and sealed brief hash to the judged comparison hash"
   208                  else:
   209                      now = checklib._asset_digest(ctx, core, src)
   210                      if not now or now != res.get("candidate_sha256") or now != key["items"]["candidate"].get("source_sha256"):
   211                          bound = f"the shipped bytes of {src} changed since the panel judged them"
   212                      elif carousel:
   213                          carousel_files = _carousel(ctx, pack, key, src, O, act)
   214                          if not carousel_files:
   215                              bound = "the carousel frames do not match all six current shipped slides in order for every judge"
   216              except Exception as e:
   217                  bound = f"cannot bind the pack to the shipped file: {type(e).__name__}"
   218              ok = ok and not bound
   219              ballots = sorted((pack / "ballots").glob("*.json")) if (pack / "ballots").is_dir() else []
   220              cite_bad = []
   221              for b in ballots:
   222                  try:
   223                      bj = json.loads(b.read_text())
   224                  except ValueError:
   225                      cite_bad.append(f"{b.stem} unreadable")
   226                      continue
   227                  if bj.get("modality") != key.get("modality") or (bj.get("inputs_consumed") or {}).get("modality") != key.get("modality"):
   228                      cite_bad.append(f"{b.stem}: ballot modality differs from sealed evidence")
   229                  items = bj.get("items") or {}
   230                  if len(items) != len(core.ROLES_PACK):
   231                      cite_bad.append(f"{b.stem}: {len(items)} items, not {len(core.ROLES_PACK)}")
   232                  for lab, it in items.items():
   233                      if not (isinstance(it.get("last_third"), str) and it["last_third"].strip()) or it.get("last_third_at") in (None, ""):
   234                          cite_bad.append(f"{b.stem}/{lab} no last-third observation")
   235                      cites = it.get("cites") or {}
   236                      for d in core.DIMENSIONS:
   237                          c = cites.get(d)
   238                          if not isinstance(c, dict) or c.get("at") in (None, "") or not (isinstance(c.get("note"), str) and c["note"].strip()):
   239                              cite_bad.append(f"{b.stem}/{lab}/{d}")
   240              failures = (res.get("failures") or [])[:2] if res else []
   241              parts.append((f"{kind}/{ex}: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation",
   242                            ok and not cite_bad and bool(ballots), f"{sub}: {why or 'recomputed'}; failures {failures}; judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}{'; ' + bound if bound else ''}"))
   243              if ok and not cite_bad and ballots:
   244                  covered[kind].update(carousel_files or {s for s in shipped[kind] if s == src or (ctx.path(src).is_dir() and s.startswith(src + "/"))})
   245      for kind, files in shipped.items():
   246          missing = sorted(files - covered[kind])
   247          parts.append((f"every shipped {kind} example has passing, byte-bound panel evidence", not missing, f"uncovered {missing}"))
   248      parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
   249      return ctx.all_of(parts)
   250  

 succeeded in 362ms:
08-audit/findings.jsonl:566:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.",
08-audit/findings.jsonl:627:{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c '
import sys
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import checklib
base = Path(\"/tmp/panel-selection/blind/script\")
old = base / \"day1-who-we-are\" / \"verdict.json\"
new = base / \"day1-who-we-are-r1\" / \"verdict.json\"
dates = {old: \"2026-11-19\", new: \"2026-11-20\"}
class Context:
    A = Path(\"/tmp/panel-selection\")
    def rel(self, path):
        return str(path)
    def json(self, path, default=None):
        return {\"checked_at\": dates[Path(path)]}
ctx = Context()
def evaluate(ctx, core, directory):
    return {\"passed\": directory == old.parent, \"candidate\": \"same-candidate\", \"why\": [] if directory == old.parent else [\"newer ballot fails\"], \"families\": {\"one\", \"two\", \"three\"}}
with mock.patch.object(Path, \"is_dir\", return_value=True), mock.patch.object(Path, \"glob\", return_value=[old, new]), mock.patch.object(checklib, \"_evaluate_pack\", side_effect=evaluate), mock.patch.object(checklib, \"_asset_digest\", return_value=\"same-candidate\"):
    before = checklib.panel_part(ctx, \"script\", examples=[\"delivered-script\"])[1]
    dates[old] = \"2099-01-01\"
    after = checklib.panel_part(ctx, \"script\", examples=[\"delivered-script\"])[1]
print(\"LATEST_FAILING_PANEL_ACCEPTED_BEFORE_TIMESTAMP_EDIT\", before)
print(\"LATEST_FAILING_PANEL_ACCEPTED_AFTER_TIMESTAMP_EDIT\", after)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 492ms:
LATEST_FAILING_PANEL_ACCEPTED_BEFORE_TIMESTAMP_EDIT False
LATEST_FAILING_PANEL_ACCEPTED_AFTER_TIMESTAMP_EDIT True

codex
The in-memory reproductions confirmed three gaps: a CODE transcript with no source reads is accepted, an approval from an unregistered thread is accepted, and editing a panel summary timestamp can select an older passing panel over a newer failing one. The 17 memory-only tests passed. I’m checking the final line references and hashes now.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 417 458' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/codegate.py 217 260' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/decisions.py 220 247' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '(?=.*\"id\":\"P13-dec-channel\")(?=.*\"status\":\"fixed\")' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 48ms:
   417      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   418      try:
   419          from judge import core
   420      except ImportError as exc:
   421          return (name, False, f"the judge package cannot be imported ({exc})")
   422      base = ctx.A / "blind" / kind
   423      packs = []
   424      if base.is_dir():
   425          for v in sorted(base.glob("*/verdict.json")):
   426              vj = ctx.json(ctx.rel(v), {}) or {}
   427              if (v.parent / "pack").is_dir():
   428                  packs.append((str(vj.get("checked_at", "")), v.parent))
   429      packs.sort(key=lambda x: x[0])
   430      if not packs:
   431          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   432      evals = [(at, d, _evaluate_pack(ctx, core, d)) for at, d in packs]
   433      notes, bad = [], []
   434      if examples is None:
   435          at, d, ev = evals[-1]
   436          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   437          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   438          frozen = src.startswith("08-audit/") or not src
   439          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   440          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   441              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   442          if not ev["passed"]:
   443              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   444          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   445      else:
   446          if not examples:
   447              bad.append("no shipped example is named for this panel")
   448          for ex in examples:
   449              dig = _asset_digest(ctx, core, ex)
   450              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   451              if not dig:
   452                  bad.append(f"{ex} not found")
   453              elif not cover:
   454                  bad.append(f"{ex}: no pack judged these bytes")
   455              elif not cover[-1][2]["passed"]:
   456                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   457              else:
   458                  notes.append(f"{ex} ok via {cover[-1][1].name}")

 succeeded in 115ms:
   220  def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None, *, name: str | None = None) -> tuple[bool, str]:
   221      """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   222      from gate import carriers, identity
   223      name = _run_name(name)
   224      spec = next((r for r in records_for(name) if r["id"] == row.get("id")), None)
   225      if spec is None:
   226          return False, "no such record id in this verifier"
   227      try:
   228          people = people or _people(root)
   229      except Exception as exc:
   230          return False, f"people.json unreadable: {exc}"
   231      gone = missing_files(root, spec, name=name)
   232      if gone:
   233          return False, f"bound files are missing: {gone[:3]}"
   234      digest = digest_for(root, spec, name=name)
   235      if row.get("digest") != digest:
   236          return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   237      ev = row.get("evidence") or {}
   238      person = row.get("person")
   239      if person not in spec["who"]:
   240          return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   241      ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   242      if not ok:
   243          return False, why
   244      me = identity.person_by_slack(people, str(ev.get("user")))
   245      if me is None or me["id"] != person:
   246          return False, "the message author is not the recorded person"
   247      return True, "re-verified on Slack"

 succeeded in 147ms:
   217      if model != model_expected or sandbox != "read-only":
   218          return False, f"the stored session ran {model!r} in {sandbox!r}, not {model_expected} read-only"
   219      if not done or not isinstance(last, str) or not last.strip():
   220          return False, "the stored session never completed with a final message"
   221      fin = _final(txt)[len("\ncodex\n"):]
   222      body, sep, tail = fin.partition("\ntokens used\n")
   223      body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
   224      tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
   225      if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
   226          return False, "the transcript's final message is not exactly the final message of the stored session"
   227      return True, "session authenticated"
   228  
   229  def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
   230      tp = _transcript_path(root, rec, field)
   231      if tp is None or not tp.is_file():
   232          return False, "no Sol transcript on file inside the repo"
   233      if sha256_file(tp) != rec.get(f"{field}_sha256"):
   234          return False, "the Sol transcript changed after the record was made"
   235      ex = tp.with_suffix(".exit")
   236      try:
   237          code = ex.read_text(encoding="utf-8").strip()
   238      except OSError:
   239          code = None
   240      if code != "0":
   241          return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   242      txt = tp.read_text(encoding="utf-8", errors="replace")
   243      head = txt[:4000]
   244      if f"model: {SOL_MODEL}" not in head:
   245          return False, f"the transcript header is not a {SOL_MODEL} session"
   246      if "sandbox: read-only" not in head:
   247          return False, "the transcript is not from a read-only review session"
   248      ok, why = _authenticate_session(txt, root)
   249      if not ok:
   250          return False, why
   251      if need_token is not None:
   252          fin = _final(txt)
   253          if not fin or need_token not in fin:
   254              return False, "Sol's final message does not name these exact bytes"
   255          if _FINDING_LINE.search(fin):
   256              return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   257          last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   258          if last[0] != "VERDICT: CLEAN":
   259              return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   260      return True, "transcript ok"

 succeeded in 553ms:
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep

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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ec2df81e3489fc7f4071e84c3e6c10f952d434f1222e9d8b03af990c8bdc0c85  03-pipelines/verify/findings.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/capmeasure.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
40381f05f319a6f5d458fedcc6e19992c9e0ed1db1a8dcd81e28c8f8e49a91c6  03-pipelines/verify/capmeasure.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/__init__.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  03-pipelines/verify/__init__.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/vrubric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
084ede03fef4497eda19dda96ecf839875197cc36aed0adabba19453b255c075  03-pipelines/verify/vrubric.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/index.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
f5ed2472603c7d7cf6977bdefdb90e46294085a1e38473c67c025eda5ee47665  03-pipelines/verify/index.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
a1f25e4f2be8ab088a5f5e95e3e9fb8b49b12206860c3f54335be5e0688e2263  03-pipelines/verify/codegate.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6c3e9b633af82feb557bce6b2d35ac3cd246394eead7e539efb80955c78c78b5  03-pipelines/verify/checklib.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/astra.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
d6fe7a755156391b8ba8ae9e87171c2e10a1c383eff1dc564ef7a788fab3fed8  03-pipelines/verify/astra.py

 succeeded in 0ms:
da5675ddc6d19b19c61fe4f0a68d80b0fa8ea7f2fac8c0fe174894fff115e203  03-pipelines/verify/ctx.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/decisions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/cli.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
0c16cd3169ea5419f5e32595b79ee0e36efae57cf2205a718dc685f47e679877  03-pipelines/verify/daylib.py

 succeeded in 0ms:
224acd8d68ac813f862d6d6dc61513f3e034e8f58c7d4a6d9aca51009e98e958  03-pipelines/verify/decisions.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/disposition_migrations.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
eabbe4822039ba6e7442fd35aeb907c625123ffa99a43a8ec8a64d24f416523b  03-pipelines/verify/cli.py

 succeeded in 0ms:
c8558e23e72e2afaa1329bd0902163436bd9c28c22085ac1ad1c68b35fc96940  03-pipelines/verify/disposition_migrations.py

exec
/bin/zsh -lc 'shasum -a 256 03-pipelines/verify/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
2ca880343363a15c861a939704fc4eab78eca433a00d85118da59f611e583230  03-pipelines/verify/runner.py

exec
/bin/zsh -lc 'shasum -a 256 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
66ca5aef3285810220f2c4d9e6fe13814f98fe94f196e82d95a1da16b458e6e2  01-plan/RUBRIC.md

codex
- BLOCK [03-pipelines/verify/codegate.py:248]: An authenticated read-only Sol session that merely echoes the file token and CLEAN verdict passes CODE with zero source reads. Fix: verify the review prompt and completed reads of every covered file against stored session history.
- BLOCK [03-pipelines/verify/decisions.py:241]: P13-dec-channel remains bypassable: a handwritten recorded row referencing a genuine approval in an unregistered Slack thread becomes recorded and clears the HUMAN wait. Fix: enforce the configured channel and logged card-thread binding during re-verification.
- BLOCK [03-pipelines/verify/checklib.py:428]: Editing an older passing panel’s checked_at timestamp can make it override a newer failing revision for identical candidate bytes, falsely passing the panel part. Fix: select the newest canonical revision independently of editable report timestamps.

TOKEN 03-pipelines/verify/__init__.py@e3b0c44298fc1c14
TOKEN 03-pipelines/verify/astra.py@d6fe7a755156391b
TOKEN 03-pipelines/verify/capmeasure.py@40381f05f319a6f5
TOKEN 03-pipelines/verify/checklib.py@6c3e9b633af82feb
TOKEN 03-pipelines/verify/cli.py@eabbe4822039ba6e
TOKEN 03-pipelines/verify/codegate.py@a1f25e4f2be8ab08
TOKEN 03-pipelines/verify/ctx.py@da5675ddc6d19b19
TOKEN 03-pipelines/verify/daylib.py@0c16cd3169ea5419
TOKEN 03-pipelines/verify/decisions.py@224acd8d68ac813f
TOKEN 03-pipelines/verify/disposition_migrations.py@c8558e23e72e2afa
TOKEN 03-pipelines/verify/findings.py@ec2df81e3489fc7f
TOKEN 03-pipelines/verify/index.py@f5ed2472603c7d7c
TOKEN 03-pipelines/verify/runner.py@2ca880343363a15c
TOKEN 03-pipelines/verify/vrubric.py@084ede03fef4497e
TOKEN 01-plan/RUBRIC.md@66ca5aef32858102
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
248,014
- BLOCK [03-pipelines/verify/codegate.py:248]: An authenticated read-only Sol session that merely echoes the file token and CLEAN verdict passes CODE with zero source reads. Fix: verify the review prompt and completed reads of every covered file against stored session history.
- BLOCK [03-pipelines/verify/decisions.py:241]: P13-dec-channel remains bypassable: a handwritten recorded row referencing a genuine approval in an unregistered Slack thread becomes recorded and clears the HUMAN wait. Fix: enforce the configured channel and logged card-thread binding during re-verification.
- BLOCK [03-pipelines/verify/checklib.py:428]: Editing an older passing panel’s checked_at timestamp can make it override a newer failing revision for identical candidate bytes, falsely passing the panel part. Fix: select the newest canonical revision independently of editable report timestamps.

TOKEN 03-pipelines/verify/__init__.py@e3b0c44298fc1c14
TOKEN 03-pipelines/verify/astra.py@d6fe7a755156391b
TOKEN 03-pipelines/verify/capmeasure.py@40381f05f319a6f5
TOKEN 03-pipelines/verify/checklib.py@6c3e9b633af82feb
TOKEN 03-pipelines/verify/cli.py@eabbe4822039ba6e
TOKEN 03-pipelines/verify/codegate.py@a1f25e4f2be8ab08
TOKEN 03-pipelines/verify/ctx.py@da5675ddc6d19b19
TOKEN 03-pipelines/verify/daylib.py@0c16cd3169ea5419
TOKEN 03-pipelines/verify/decisions.py@224acd8d68ac813f
TOKEN 03-pipelines/verify/disposition_migrations.py@c8558e23e72e2afa
TOKEN 03-pipelines/verify/findings.py@ec2df81e3489fc7f
TOKEN 03-pipelines/verify/index.py@f5ed2472603c7d7c
TOKEN 03-pipelines/verify/runner.py@2ca880343363a15c
TOKEN 03-pipelines/verify/vrubric.py@084ede03fef4497e
TOKEN 01-plan/RUBRIC.md@66ca5aef32858102
VERDICT: FINDINGS
