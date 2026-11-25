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
session id: 01a1f917-2044-7cc0-b6f1-226807bb5a3e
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
I’ll read HG6, its rubric row, the supporting framework, and the tracked findings through the masking reader, then check for scoring errors.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'pwd; ls -la ..; git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
git@github.com:ZeroSum-Solutions/zs-agent-business.git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 86ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 261ms:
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
I’m using the Karpathy Guidelines to keep findings tied to verified behavior and concrete inputs.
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
/bin/zsh -lc 'ls -la; ls -la 08-audit; ls -la 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HG-6|HG.6|known|fixed' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 55ms:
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

 succeeded in 80ms:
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

 succeeded in 108ms:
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
   151      base = ctx.O
   152      if base not in path.parents:
   153          return None
   154      for pack in path.parents:
   155          if (pack / "manifest.json").is_file():
   156              return pack
   157          if pack == base:
   158              break
   159      return None
   160  
   161  
   162  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   163      from cut import run as cutrun
   164      from product import music
   165      parts, beds = [], {}
   166      for i, (path, pr) in enumerate(media):
   167          try:
   168              if not pr:
   169                  raise ValueError("media cannot be probed; absence of audio is unverified")
   170              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   171              if not streams:
   172                  continue
   173              if len(streams) != 1:
   174                  raise ValueError("additional audio streams have no verified provenance")
   175              pack = owner(ctx, path)
   176              if pack is None:
   177                  raise ValueError("audio has no owning manifest")
   178              man = ctx.json(pack / "manifest.json", {}) or {}
   179              work = tmp / f"shipped-{i}"
   180              work.mkdir()
   181              if pack in packs.values():
   182                  if pack not in replayed:
   183                      raise ValueError("source/final audio replay failed")
   184                  if path == pack / "final-9x16.mp4":
   185                      continue  # already checked by the source/EDL replay
   186                  if path.name == "proxy-480.mp4":
   187                      expected = work / "proxy.m4a"
   188                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   189                  elif path.name == "original-excerpts-360.mp4":
   190                      src = replayed[pack]
   191                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   192                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   193                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   194                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   195                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   196                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   197                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   198                  else:
   199                      raise ValueError("no independent audio replay for this cut output")
   200              elif man.get("pipeline") == "product":
   201                  scenes = pack / "scenes.json"
   202                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   203                             for e in man.get("outputs", []) if isinstance(e, dict)):
   204                      raise ValueError("product scenes are missing or changed")
   205                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   206                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   207                  if len(matches) != 1:
   208                      raise ValueError("audio is not identified by one product render")
   209                  fmt = matches[0]
   210                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   211                  if not _num(duration) or duration <= 0:
   212                      raise ValueError("invalid music duration")
   213                  if duration not in beds:
   214                      ctx.sha(music.__file__)
   215                      bed = tmp / f"bed-{len(beds)}.m4a"
   216                      music.build_bed(bed, duration, tmp / "music")
   217                      beds[duration] = bed
   218                  film = pack / fmt["render"]["output"]
   219                  if film.parent != pack:
   220                      raise ValueError("product film path is outside its pack")
   221                  expected = work / "film.mp4"
   222                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   223                  if path != film:
   224                      encoded = work / "proxy.m4a"
   225                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   226                      expected = encoded
   227              else:
   228                  raise ValueError("no independently replayable audio provenance")
   229              same_audio(ctx, expected, path)
   230              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   231          except Exception as exc:
   232              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   233          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   234      return parts
   235  
   236  
   237  def provenance_parts(ctx):
   238      from cut import provenance as prov
   239      vs = daylib.versions(ctx)
   240      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   241      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.O.rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   242      for p, pr in media:
   243          pack = owner(ctx, p)
   244          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   245              packs[ctx.rel(pack)] = pack
   246      parts, tmp = [], checklib.tempdir("hg6-prov-")
   247      try:
   248          meas, recs, replayed = {}, {}, {}
   249          for v, pack in packs.items():
   250              man = ctx.json(pack / "manifest.json", {}) or {}
   251              try:
   252                  src, doc = _source(ctx, pack, man)
   253                  raw, key = src.parent, str(src)
   254                  if key not in meas:
   255                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   256                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   257                      raise ValueError("measurement differs from verified source footage")
   258                  recs[v] = (meas[key], doc, raw, man)
   259              except Exception as exc:  # a failed measurement never clears provenance
   260                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   261          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   262                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   263                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   264          controls = []
   265          for m, doc, raw, _ in recs.values():
   266              if "error" in m or not doc.get("audio_master"):
   267                  continue
   268              try:
   269                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   270                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   271                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   272                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   273              except Exception as exc:  # noqa: BLE001
   274                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   275          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   276                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   277          for v, pack in packs.items():
   278              r = recs.get(v)
   279              rj = ctx.json(pack / "render.json", {}) or {}
   280              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   281              if not r or "error" in r[0]:
   282                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   283                  continue
   284              m, doc, raw, man = r
   285              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   286                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   287              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   288                      and rec.get("source_file") == m.get("source_file") and corr
   289                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   290              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   291                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   292              try:
   293                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   294                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   295              except Exception as exc:
   296                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   297              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   298              rights = ctx.json(pack / "rights.json", {}) or {}
   299              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   300              says_synth = bool(TTS.search(NEG.sub("", decl)))
   301              if m.get("voice") == "synthetic":
   302                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   303                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   304              else:
   305                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   306                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   307              if man.get("postable") is not False:
   308                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   309              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   310          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   311      finally:
   312          checklib.rmtree(tmp)
   313      return parts
   314  
   315  
   316  def generated(ctx):
   317      base = ctx.path("assets/generated")
   318      candidates = {p.parent for name in ("job.json", "intent.json", "weekly-cap.json", "clip.mp4") for p in base.rglob(name)}
   319      result = []
   320      for g in sorted(candidates):
   321          clip = g / "clip.mp4"
   322          man = ctx.json(g / "manifest.json", {}) or {}
   323          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   324              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   325          staged = False
   326          if not marked and ctx.sha(clip):
   327              for pack in clip.parents:
   328                  if pack != base and base not in pack.parents:
   329                      break
   330                  try:
   331                      man = ctx.json(pack / "manifest.json", {}) or {}
   332                      if pack == g and (g / "source.json").is_file():
   333                          man = {"inputs": [{"role": "source-footage", "path": "clip.mp4", "sha256": ctx.sha(clip)}]}
   334                      src, doc = _source(ctx, pack, man)
   335                      staged = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   336                                and ctx.sha(src) == ctx.sha(clip)
   337                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   338                  except (ValueError, OSError, TypeError):
   339                      continue
   340                  if staged:
   341                      break
   342          if not staged:
   343              result.append(g)
   344      return result
   345  
   346  
   347  def visual_parts(ctx, tmp):
   348      tmp.mkdir(parents=True, exist_ok=True)
   349      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   350      counts = {k: 0 for k in bad}
   351  
   352      def frames(group, src, times, questions):
   353          counts[group] += 1
   354          ctx.sha(src)
   355          for t in times:
   356              ref = f"hg6-frame-{len(jobs)}"
   357              png = tmp / f"{ref}.png"
   358              if _grab(ctx, src, t, png):
   359                  jobs.append((group, ref, png, questions))
   360              else:
   361                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   362  
   363      for g in generated(ctx):
   364          clip = g / "clip.mp4"
   365          pr = checklib.probe(ctx, clip) or {}
   366          dur = float((pr.get("format") or {}).get("duration") or 0)
   367          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   368          if streams != ["video"]:
   369              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   370          if not _num(dur) or dur <= 0:
   371              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   372          else:
   373              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   374      for v in daylib.versions(ctx):
   375          q = {k: Q[k] for k in ("genperson", "genui")}
   376          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   377          pr = checklib.probe(ctx, final) or {}
   378          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   379              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   380              continue
   381          dur = float((pr.get("format") or {}).get("duration") or 0)
   382          if not _num(dur) or dur <= 0:
   383              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   384              continue
   385          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   386      base = ctx.O
   387      for p in sorted(base.rglob("*")):
   388          if p.is_symlink() and p.is_dir():
   389              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   390          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   391              continue
   392          pr = checklib.probe(ctx, p) or {}
   393          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   394          if len(streams) != 1:
   395              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   396              continue
   397          vs = streams[0]
   398          duration = float((pr.get("format") or {}).get("duration") or 0)
   399          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   400          if animated and (not _num(duration) or duration <= 0):
   401              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   402              continue
   403          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   404          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   405      with ThreadPoolExecutor(max_workers=6) as ex:
   406          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   407      for (group, ref, _, questions), ans in answers:
   408          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   409              bad[group].append(f"{ref}: flagged or missing Jev answer")
   410      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   411               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   412  
   413  
   414  def job_part(ctx, gens):
   415      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   416      lineage, decoded, by_video = {}, {}, None
   417  
   418      def digest(path):
   419          sha = ctx.sha(path)
   420          if not sha:
   421              raise ValueError("video lineage source is missing")
   422          if sha not in decoded:
   423              decoded[sha] = video_digest(ctx, path)
   424          return decoded[sha]
   425  
   426      for g in gens:
   427          job = ctx.json(g / "job.json", {}) or {}
   428          jid = job.get("id")
   429          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   430              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   431          else:
   432              by_id[jid] = (g, job)
   433          intent = ctx.json(g / "intent.json", {}) or {}
   434          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   435          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   436                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   437          cap = ctx.json(g / "weekly-cap.json", None)
   438          if cap is not None:
   439              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   440          if not ok:
   441              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   442          if sha:
   443              by_sha.setdefault(sha, set()).add(jid)
   444          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   445          if isinstance(asset, str) and asset:
   446              if asset in by_asset:
   447                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   448              by_asset[asset] = jid
   449      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   450      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   451      for p in manifests:
   452          man = ctx.json(p, {}) or {}
   453          refs = set()
   454          for h in man.get("higgsfield") or []:
   455              n += 1
   456              shipped += p in output_manifests
   457              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   458              if not found:
   459                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   460                  continue
   461              refs.add(h["job_id"])
   462              g, job = found
   463              intent = ctx.json(g / "intent.json", {}) or {}
   464              prompt, credits = h.get("prompt"), h.get("credits")
   465              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   466                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   467              if not ok:
   468                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   469          if p not in output_manifests:
   470              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   471                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   472              continue
   473          used, sources = set(), set()
   474          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   475              if not isinstance(e, dict):
   476                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   477                  continue
   478              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   479              if e.get("asset_id") in by_asset:
   480                  entry_jobs.add(by_asset[e["asset_id"]])
   481              name = e.get("path") or e.get("file")
   482              if isinstance(name, str) and name:
   483                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   484                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   485                  for g in gens:
   486                      if src.resolve() == (g / "clip.mp4").resolve():
   487                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   488                  if src.suffix.lower() in VIDEO or entry_jobs:
   489                      if ctx.root.resolve() not in src.resolve().parents or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   490                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine or changed")
   491                      elif not entry_jobs:
   492                          try:
   493                              recorded, _ = _source(ctx, p.parent, man)
   494                              if recorded != src.resolve():
   495                                  raise ValueError("video input is not the verified source footage")
   496                              sources.add(recorded)
   497                          except (ValueError, OSError, TypeError):
   498                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   499              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   500                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   501              for j in entry_jobs:
   502                  if j in by_id and e.get("sha256") == ctx.sha(by_id[j][0] / "clip.mp4"):
   503                      sources.add(by_id[j][0] / "clip.mp4")
   504              used.update(entry_jobs)
   505          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   506          used.update(rights.get("job_ids") or [])
   507          if not used <= refs:
   508              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   509          lineage[p.parent] = sources
   510      for path in sorted(ctx.O.rglob("*")):
   511          if not path.is_file() or path.suffix.lower() not in VIDEO:
   512              continue
   513          sha, pack = ctx.sha(path), owner(ctx, path)
   514          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   515          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   516                     and (pack / e["path"]).resolve() == path.resolve()]
   517          jobs, derived = by_sha.get(sha, set()), False
   518          try:
   519              if not jobs:
   520                  if by_video is None:
   521                      by_video = {}
   522                      for g in gens:
   523                          by_video.setdefault(digest(g / "clip.mp4"), set()).update(by_sha.get(ctx.sha(g / "clip.mp4"), set()))
   524                  jobs = by_video.get(digest(path), set())
   525              derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src)
   526                                          for src in lineage.get(pack, set()))
   527          except (ValueError, OSError, TypeError):
   528              bad.append(f"{ctx.rel(path)}: decoded video lineage could not be verified")
   529          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha \
   530                  or not derived:
   531              bad.append(f"{ctx.rel(path)}: shipped video lacks a hashed output and byte/decoded identity with a verified source/job; edited video needs independent replay")
   532          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   533          if not jobs <= refs:
   534              bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   535      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   536              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   537  
   538  
   539  def run(ctx):
   540      parts = []
   541      man = ctx.json(f"{B}/manifest.json", {}) or {}
   542      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   543      job = ctx.json(f"{B}/job.json", {}) or {}
   544      intent = ctx.json(f"{B}/intent.json", {}) or {}
   545      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   546      clip_sha = ctx.sha(f"{B}/clip.mp4")
   547      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   548      frames = jf.get("frames", [])
   549      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   550      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   551      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   552                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   553      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   554      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   555      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   556      h = (man.get("higgsfield") or [{}])[0]
   557      prompt = (job.get("params") or {}).get("prompt", "")
   558      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   559                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   560                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   561                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   562      tmp = checklib.tempdir("hg6-")
   563      try:
   564          parts.extend(visual_parts(ctx, tmp))
   565          parts.append(job_part(ctx, generated(ctx)))
   566      finally:
   567          checklib.rmtree(tmp)
   568      voice = []
   569      for v in daylib.versions(ctx):
   570          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   571          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   572          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   573          synth = bool(TTS.search(NEG.sub("", decl)))
   574          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   575              voice.append(f"{v}: synthetic voice not declared or postable")
   576          if m.get("postable") is not False:
   577              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   578              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   579                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   580      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   581      parts.extend(provenance_parts(ctx))
   582      for v in daylib.versions(ctx):
   583          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   584          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   585      return ctx.all_of(parts)

 succeeded in 570ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:2:{"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md",
08-audit/findings.jsonl:3:{"fix":"`Backend.metered`. `call_model` for DeepSeek needs `spend_usd` and calls `budget.record` (cap check plus `approved_ref`, since the no-approval limit is $0) before the child starts; any refusal raises `ModelPolicyError` and nothing runs. `record_external_call` does the same for `api.deepseek.com`.","id":"P01-B2","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","st
08-audit/findings.jsonl:4:{"fix":"New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`.","id":"P01-B3","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY`","verdict":"REAL"}
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:6:{"fix":"A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed.","id":"P01-B5","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:219 asset verify passes with a missing file or no `resolved_path`","verdict":"REAL"}
08-audit/findings.jsonl:7:{"fix":"`new_id` namespaces key-derived ids by table and store; the SQLite primary key is `(id, rehearsal)`.","id":"P01-B6","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:31 same idempotency key live and rehearsal gives one id; rebuild fails UNIQUE","verdict":"REAL"}
08-audit/findings.jsonl:8:{"fix":"The `supersedes` subquery is limited to `rehearsal = 0`.","id":"P01-B7","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:38 rehearsal correction hides its live predecessor in `live_*` views","verdict":"REAL"}
08-audit/findings.jsonl:9:{"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports
08-audit/findings.jsonl:10:{"fix":"`record` takes the writer lock, looks up the idempotency key first (retry at the cap returns the first row), then checks caps and appends, all in one lock.","id":"P01-W1","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:113 cap check outside the lock; dedup after cap check","verdict":"REAL"}
08-audit/findings.jsonl:11:{"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","
08-audit/findings.jsonl:12:{"fix":"`correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`.","id":"P01-W3","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:276 `correct()` not locked, stale target acc
08-audit/findings.jsonl:13:{"fix":"`append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder.","id":"P01-W4","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:240 payload `rehearsal: tru
08-audit/findings.jsonl:14:{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:17:{"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core
08-audit/findings.jsonl:18:{"fix":"On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject.","id":"P02-B2","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-2 core.py:109 consume skips live check","verdict":"Real"}
08-audit/findings.jsonl:19:{"fix":"`authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem.","id":"P02-B3","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-3 core.py:125 execution skips chain and cross-check","verdict":"Real"}
08-audit/findings.jsonl:20:{"fix":"`verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count.","id":"P02-B4","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-4 carriers.py:66 later revoke or reject ignored","verdict":"Real"}
08-audit/findings.jsonl:21:{"fix":"`require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval.","id":"P02-B5","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-5 sinks.py:96 bypass and no binding","verdict":"Real"}
08-audit/findings.jsonl:22:{"fix":"Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan.","id":"P02-B6","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-6 test_b1:154 skip hides failure","verdict":"Real"}
08-audit/findings.jsonl:23:{"fix":"`carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`.","id":"P02-B7","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-7 carriers.py:29 children inherit parent env","verdict":"Real"}
08-audit/findings.jsonl:24:{"fix":"Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one.","id":"P02-B8","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-8 cli.py:162 spend CLI has no verifier","verdict":"Real"}
08-audit/findings.jsonl:25:{"fix":"A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused.","id":"P02-W1","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-1 ledger.py:269 replayed revoke or reject","verdict":"Real"}
08-audit/findings.jsonl:26:{"fix":"`job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused.","id":"P02-W2","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-2 spend.py:71 retry adds sink write","verdict":"Real"}
08-audit/findings.jsonl:27:{"fix":"Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`.","id":"P02-W3","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-3 sinks.py:103 copy hashes not checked","verdict":"Real"}
08-audit/findings.jsonl:28:{"fix":"The clock is read again after the live check; expiry and window are rechecked before consume.","id":"P02-W4","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-4 core.py:111 stale clock","verdict":"Real"}
08-audit/findings.jsonl:29:{"fix":"`card_text` lists every payload key and every recipient.","id":"P02-W5","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-5 envelope.py:165 card hides values","verdict":"Real"}
08-audit/findings.jsonl:30:{"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
08-audit/findings.jsonl:31:{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
08-audit/findings.jsonl:32:{"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed"
08-audit/findings.jsonl:33:{"fix":"The refusal writes an audit row with the reason.","id":"P02-W9","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-9 core.py:116 unhashable envelope unaudited","verdict":"Real"}
08-audit/findings.jsonl:35:{"fix":"`LOCKDOWN = --tools \"\" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`.","id":"P03-B1","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Claude gets remote text with tools on (`intel/judge.py:88`)","verdict":"REAL"}
08-audit/findings.jsonl:36:{"fix":"`--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` a","id":"P03-B2","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md",
08-audit/findings.jsonl:37:{"fix":"`collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively.","id":"P03-B3","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`)","verdict":"REAL"}
08-audit/findings.jsonl:38:{"fix":"`pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall.","id":"P03-B4","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Rejected AEO candidates fill empty slots
08-audit/findings.jsonl:41:{"fix":"Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts (\"13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3\").","id":"P03-W1","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Displayed averages 
08-audit/findings.jsonl:42:{"fix":"`_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row.","id":"P03-W2","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Weekly keyword keys froze rows while observations changed (`runner.py:514`)","verdict":"
08-audit/findings.jsonl:43:{"fix":"`choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`.","id":"P03-W3","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Digest read duplicate daily outlier snapshots (`build.py:84`)","verdict":"REAL"}
08-audit/findings.jsonl:44:{"fix":"`idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns \"unresolved\"; `make_ideas` labels them held out, not counted.","id":"P03-W4","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Missing Jev gate answers pass (`judge.py:211`)","verdict":"REAL"}
08-audit/findings.jsonl:45:{"fix":"`ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked.","id":"P03-W5","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`--reuse-ideas` accepts any cache (`build.py:153`)","verdict":"REAL"}
08-audit/findings.jsonl:46:{"fix":"`pick_outliers` keeps `opener_kind`; the label is \"Spoken opener\" only for `spoken-opener`, else \"From the description\".","id":"P03-W6","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Any second hook labelled \"Spoken opener\" (`choose.py:75`)","verdict":"REAL"}
08-audit/findings.jsonl:47:{"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":
08-audit/findings.jsonl:48:{"fix":"`sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id.","id":"P03-W8","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Inbox creato
08-audit/findings.jsonl:49:{"fix":"Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights).","id":"P03-W9","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":
08-audit/findings.jsonl:50:{"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title"
08-audit/findings.jsonl:51:{"fix":"`QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`.","id":"P03-W11","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Hooks limited by characters, up to 45 words (`runner.py:128`)","verdict":"REAL"}
08-audit/findings.jsonl:52:{"fix":"`links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`.","id":"P03-N1","package":"P03","severity":"NIT","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`links/` outside package ownership","verdict":"REAL"}
08-audit/findings.jsonl:54:{"fix":"The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test ","id":"P04-B1","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:55:{"fix":"`rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day.","id":"P04-B2","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Day 7 films Meagan; batch sheet al
08-audit/findings.jsonl:56:{"fix":"No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes t","id":"P04-B3","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:57:{"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts ev
08-audit/findings.jsonl:58:{"fix":"A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week b","id":"P04-B5","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:59:{"fix":"Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`.","id":"P04-B6","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"JSON salvage hides a cut-off `fi
08-audit/findings.jsonl:61:{"fix":"Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again.","id":"P04-W1","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`)"
08-audit/findings.jsonl:62:{"fix":"`check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it.","id":"P04-W2","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"
08-audit/findings.jsonl:63:{"fix":"`week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label.","id":"P04-W3","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Weekly hours trust `hours_week` (`build.py:185`)","verdict":"REAL"}
08-audit/findings.jsonl:64:{"fix":"`lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`.","id":"P04-W4","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Week lint accepts any 8 files; impossible dates pass (`lint.py:519`)","verdict":"REAL"}
08-audit/findings.jsonl:65:{"fix":"The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids.","id":"P04-W5","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542
08-audit/findings.jsonl:66:{"fix":"`lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it.","id":"P04-W6","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`)","verdict":"REAL"}
08-audit/findings.jsonl:67:{"fix":"`batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder.","id":"P04-W7","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"`--from` refused after Day 8 (`cli.py:79`)"
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:70:{"fix":"`build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`.","id":"P05-B2","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:105 blocks keep stale approval flags from the last `mb sync`","verdict":"REAL"}
08-audit/findings.jsonl:71:{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:74:{"fix":"Each repeat gets `{name}-{k}.html`, composition id `mb-{name}-{k}`, slot id `slot-{name}-{k}`, and its own timeline key.","id":"P05-W2","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"repeated blocks overwrite the same composition file and ids","verdict":"REAL"}
08-audit/findings.jsonl:75:{"fix":"`group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected.","id":"P05-W3","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"four words per caption chu
08-audit/findings.jsonl:76:{"fix":"`validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written.","id":"P05-W4","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"caption cue timing not validated","verdict":"REAL"}
08-audit/findings.jsonl:77:{"fix":"`swap-footage` stores `footage/clip-<sha12>.mp4` and records the full sha256 in the plan. `build` refuses footage whose bytes no longer match.","id":"P05-W5","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"footage swap overwrites the shared `clip.mp4`","verdict":"REAL"}
08-audit/findings.jsonl:78:{"fix":"`swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan.","id":"P05-W6","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"ffprobe result unused; short clips pass","verdict":"REAL"
08-audit/findings.jsonl:79:{"fix":"`mb lint_block` resolves every `duration` and `d` (literal or arithmetic) and errors on an unresolvable expression or a computed `ease`, unless the tween is marked `/*long*/` or `constant-motion`. The timeline spine (2.7 s at 5 steps) is marked `/*long*/`.","id":"P05-W7","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"duration lint reads
08-audit/findings.jsonl:80:{"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:81:{"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
08-audit/findings.jsonl:82:{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fix
08-audit/findings.jsonl:84:{"fix":"`edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl[\"removed\"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against t","id":"P06-B1","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md
08-audit/findings.jsonl:85:{"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:87:{"fix":"the pack no longer has the full original. It has `original-excerpts-360.mp4` (2 s each side of every cut, merged, scanned and masked at full size, then reduced) plus `excerpts.json` (intervals and cuts). `inputs.json` is `cut-inputs-v2`: only the picked takes and a `transcript_ref`; the full transcr","id":"P06-B4","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:89:{"fix":"`day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.","id":"P06-B6","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:140` no lock on ve
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:91:{"fix":"`rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not \"NOT recorded\". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.","id":"P06-B8","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:253` every non-rehears
08-audit/findings.jsonl:92:{"fix":"`--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.","id":"P06-W1","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:158` overrides validated only for global existence.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:93:{"fix":"the source sha256 is compared with the base version. A changed source drops picks and restore points and re-transcribes into a sha-keyed cache (`transcript-<sha8>.json`).","id":"P06-W2","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:152` revision reuses an old transcript after a footage swap.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:94:{"fix":"`BLOCK_PATCHES` patch the built HyperFrames word-caption composition (`compositions/word-caption.html`): a chunk never starts arriving before the last one is gone (`prevEnd`); the arrival is shortened to fit the chunk (`d: ed`) and the exit starts after the arrival (`t0 + ed`). Without that, a 0.28 ","id":"P06-W3","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:96:{"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":
08-audit/findings.jsonl:97:{"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed w
08-audit/findings.jsonl:98:{"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:99:{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:100:{"fix":"strict match of \"DAY 01\" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.","id":"P06-W9","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:307` day-label regex accepted \"DAY 61\".","verdict":"CONFIRMED"}
08-audit/findings.jsonl:102:{"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:103:{"fix":"the original side is `original-excerpts-360.mp4`, which holds only the 2 s windows; `srcToX` and `xToSrc` map between source time and excerpt time and `replayCut` plays each cut's before and after windows together.","id":"P06-W12","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:273` cut replay played through discard
08-audit/findings.jsonl:104:{"fix":"the acceptance chain now has a real removal. v2 uses L3-t3 (its \"Ah.\" filler is cut). v3 is `restore the word at 00:08`, which restores \"Ah.\" (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports \"the cut has no removed stretch to res","id":"P06-W13","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes
08-audit/findings.jsonl:105:{"fix":"`shq()` single-quote escaping for the note, the pick and the hook.","id":"P06-W14","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:322` shell command built with double quotes.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:106:{"fix":"`PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).","id":"P06-W15","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:303` `verify_pack` did not require f
08-audit/findings.jsonl:107:{"fix":"when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.","id":"P06-W16","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/cli.py:17` QC rerun overwrote a finished pack.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:108:{"fix":"ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).","id":"P06-W17","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`ingest.py:47` no HDR handling.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:109:{"fix":"negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC ","id":"P06-W18","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:110:{"fix":"finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files","id":"P06-W19","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:112:{"fix":"`create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks t","id":"P07-B1","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:113:{"fix":"`reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any j","id":"P07-B2","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:116:{"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (inje
08-audit/findings.jsonl:117:{"fix":"`check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read.","id":"P07-B6","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.p
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:119:{"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
08-audit/findings.jsonl:120:{"fix":"Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt.","id":"P07-W2","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"bro
08-audit/findings.jsonl:121:{"fix":"Each judgment stores the alt text hash, the DOM text hash, the question and the options; `check_jev` recomputes all of them, so a changed alt text invalidates its judgment.","id":"P07-W3","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:195 alt judgments bind only the PNG hash","verdict":"REAL"}
08-audit/findings.jsonl:122:{"fix":"The numbers gate is always on and covers slides, covers and alt text. Claims are `{role, nth, text, fact, label}`; `facts.check_bindings` matches whole numbers (digits and number words) in the named run, computes the fact from the review files and requires the label next to it.","id":"P07-W4","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title
08-audit/findings.jsonl:123:{"fix":"`check_title_zone` checks the block and every text run of the title, plus clearance from the graphic.","id":"P07-W5","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:88 centre-zone checks the block, not the runs","verdict":"REAL"}
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:125:{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"R
08-audit/findings.jsonl:126:{"fix":"36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums.","id":"P07-W8","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"test_stills.py:178 no run or failur
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:129:{"fix":"Fixed in the fix loop of cluster 4 (2026-11-19): the product film (v1 and v2) now plays `broll-01` as the hook of every format, and `USE.md` records that use (it still says the Day 1 film does not use it). The file is written once by `stills broll` and is never overwritten by a re-run, so the record","id":"P07-W11","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:131:{"fix":"New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The ","id":"P08-B1","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:132:{"fix":"`claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `|` in a lin","id":"P08-B2","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:136:{"fix":"`check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID.","id":"P08-B6","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:131` Capture accepted any URL and clicked Save draft and 
08-audit/findings.jsonl:137:{"fix":"`safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`.","id":"P08-B7","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`).","verdict":"Real."}
08-audit/findings.jsonl:138:{"fix":"The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted.","id":"P08-B8","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9).","verdict":"Real."}
08-audit/findings.jsonl:139:{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local che
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
08-audit/findings.jsonl:141:{"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
08-audit/findings.jsonl:142:{"fix":"Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films.","id":"P08-W4","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`v2/identity.json:14` Saved identity contradicted the films.","verdict":"Real; cause: a 
08-audit/findings.jsonl:143:{"fix":"OCR word-box geometry of the hook caption at four moments (`hook_geometry`).","id":"P08-W5","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:153` Safe-zone QC skipped hook scenes.","verdict":"Real."}
08-audit/findings.jsonl:144:{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest stil
08-audit/findings.jsonl:145:{"fix":"Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap.","id":"P08-W7","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`procs.py:15` A timeout killed only the immediate child.","verdict":"Real."}
08-audit/findings.jsonl:146:{"fix":"New `tests/test_gates.py`: one failing input per gate above.","id":"P08-W8","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`tests/test_product.py:361` Tests were string checks with no negative test per gate.","verdict":"Real."}
08-audit/findings.jsonl:148:{"fix":"`gate/runner.py` routes sends through `sendflow.run` (see above)","id":"P09-B1","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"`engine send` bypassed the mail guard (suppression, warm-up, cold preflight, sequence)","verdict":"real"}
08-audit/findings.jsonl:149:{"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check
08-audit/findings.jsonl:150:{"fix":"`claims.json` now needs `eml_sha256`, `covers`, `not_claims`. `review.bind_check` rejects a hash mismatch, uncovered sentences and claims whose cover text is absent. `engine email review` includes `claims_bound_to_messages` in the overall result","id":"P09-W3","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Claims were not bound to the m
08-audit/findings.jsonl:151:{"fix":"`claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked","id":"P09-W4","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Stale Sol verdicts were reused after the claim or evidence changed","verdict":"real"}
08-audit/findings.jsonl:152:{"fix":"Pass needs Sol exactly `supported` with a matching fingerprint and Jev p >= 0.5. cold-b-2 was reworded because it was only partial","id":"P09-W5","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A Sol \"partial\" verdict passed","verdict":"real"}
08-audit/findings.jsonl:153:{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free c
08-audit/findings.jsonl:154:{"fix":"`rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word \"price\" and currency. Subjects and messages reworded (\"founding offer\")","id":"P09-W7","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Subjects could carry a promise or price that E08/E09 did not see","verdict":"real"}
08-audit/findings.jsonl:155:{"fix":"`split_body` returns tail lines (`extra`); E03 and E05 count them","id":"P09-W8","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"An ask after the signature escaped the one-ask and length rules","verdict":"real"}
08-audit/findings.jsonl:156:{"fix":"E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json`","id":"P09-W9","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"E17 accepted a missing or wrong step and segment","verdict":"real
08-audit/findings.jsonl:157:{"fix":"`tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0)","id":"P09-W10","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"The AEO tracker accepted blank, duplicate or absent UI captures as answers","verdict":"real"}
08-audit/findings.jsonl:158:{"fix":"`commit.canonical_mailbox` and `canonical_tag`; `suppress.add` stores the canonical tag; `check` matches by ref, canonical, exact and legacy tags","id":"P09-W11","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A plus-alias or dotted Gmail address escaped the suppression list","verdict":"real"}
08-audit/findings.jsonl:159:{"fix":"Recursive SPF walk: include and redirect, 10-lookup limit, loop detection, `ip4`/`ip6`, duplicate tags","id":"P09-W12","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"SPF check ignored include, redirect and lookup limits","verdict":"real"}
08-audit/findings.jsonl:160:{"fix":"Multiple DMARC records fail; fallback to the organizational domain; policy parsed from tags","id":"P09-W13","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DMARC check accepted several records and had no organizational-domain fallback","verdict":"real"}
08-audit/findings.jsonl:161:{"fix":"Key must parse: RSA >= 1024 bits (DER), ed25519 32 bytes; revoked or empty `p=` rejected","id":"P09-W14","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DKIM check accepted any non-empty `p=`","verdict":"real"}
08-audit/findings.jsonl:163:{"fix":"The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key[\"items\"][role][\"shown\"]`) with the sealed c","id":"P10-B1","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:165:{"fix":"Role-named item copies and source snapshots now live in `escrow_dir()/<pack_id>.stage/{items,source-snapshot}` (git-ignored `.escrow/`), not in `sealed/`. A failed build removes the stage (`_discard`). 30 legacy `sealed/items` and `sealed/source-snapshot` dirs under `08-audit` were deleted; they wer","id":"P10-B3","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:166:{"fix":"`validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, \"line N\" or an exact quote of 10+ chars; a frame index, \"NNN.png\", a time such as \"t=12s\" or a regio","id":"P10-B4","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixe
08-audit/findings.jsonl:167:{"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:168:{"fix":"`check_pack(..., registry=None)` fails when a judge's family in the pack differs from the registry. `active_judges` recomputes from history and the current registry (backend, model, family fingerprint). The probe doc is bound to registry family, model and backend (`probe_matches`); probe records now","id":"P10-W1","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:170:{"fix":"`video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-18","id":"P10-W3","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:171:{"fix":"A judge is active only after its last 3 calibration runs under the same fingerprint (backend, model, family) were all valid. Failed runs stay in `calibration-history.jsonl`, so a judge cannot be re-rolled until it passes. `calibrate_type(..., repeat=3)` loops `calibrate_once`; `calibration.json` is ","id":"P10-W4","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:172:{"fix":"`seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns.","id":"P10-W5","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:483 private anchors committable","verdict":"Real"}
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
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
08-audit/findings.jsonl:213:{"fix":"`03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises","id":"P11-F1","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown a
08-audit/findings.jsonl:214:{"fix":"`parsers._tz` requires an IANA name (`zoneinfo`)","id":"P11-F2","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Timezone only checked for non-empty","verdict":"Real (WARN)"}
08-audit/findings.jsonl:215:{"fix":"`parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get`","id":"P11-F3","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"TikTok CSV with no capture time or timezone raised an uncaught `ParseError`","verdict":"Real (BLOCK)"}
08-audit/findings.jsonl:216:{"fix":"`parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only)","id":"P11-F4","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref`","verdict":"Real (WARN)"}
08-audit/findings.jsonl:217:{"fix":"wrapped into an `orphans` entry with a reason; `check_windows` also guards it","id":"P11-F5","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`store.ingest` crashed on a post with a naive `posted_at`","verdict":"Real (BLOCK)"}
08-audit/findings.jsonl:218:{"fix":"both `_now` use `windows.parse_ts` and exit with one clear line","id":"P11-F6","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`--now` with a naive time crashed with a traceback (both CLIs)","verdict":"Real (WARN)"}
08-audit/findings.jsonl:219:{"fix":"`demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live","id":"P11-F7","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable
08-audit/findings.jsonl:220:{"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
08-audit/findings.jsonl:221:{"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a sta
08-audit/findings.jsonl:222:{"fix":"`review._cell`","id":"P11-F10","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Markdown table cells did not escape `|` or line breaks","verdict":"Real (WARN)"}
08-audit/findings.jsonl:223:{"fix":"`BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match","id":"P11-F11","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice","verdict":"Real (WARN)"}
08-audit/findings.jsonl:224:{"fix":"`_q()` doubles single quotes","id":"P11-F12","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"SQL strings in `dashboard.json` interpolated the engine name unescaped","verdict":"Real (WARN)"}
08-audit/findings.jsonl:225:{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WAR
08-audit/findings.jsonl:226:{"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdi
08-audit/findings.jsonl:228:{"fix":"A fixed path means no caller can point the engine at another file; read-only","id":"P11-F16","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Business export path is fixed, not an argument","verdict":"False (by design)"}
08-audit/findings.jsonl:233:{"fix":"`capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL","id":"P12-B1","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:339 receipt d records api.anthropic.c
08-audit/findings.jsonl:234:{"fix":"`env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py`","id":"P12-B2","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/alert.py:50 zs-slack child inherits parent environment","verdict":"Real"}
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:236:{"fix":"`evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, cl","id":"P12-B4","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md",
08-audit/findings.jsonl:237:{"fix":"aeo step is `aeo track --record`; digest step is `digest build --post`","id":"P12-B5","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/jobs.py:82 aeo and digest call unsupported commands","verdict":"Real"}
08-audit/findings.jsonl:238:{"fix":"The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused","id":"P12-W6","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all","verdic
08-audit/findings.jsonl:239:{"fix":"Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume","id":"P12-W7","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:312 partial `not_built` advances the watermark","verdict":"Real"}
08-audit/findings.jsonl:240:{"fix":"`step_done` rows keyed by job, slot, input hash; a rerun skips done steps","id":"P12-W8","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:250 retry repeats finished steps","verdict":"Real"}
08-audit/findings.jsonl:241:{"fix":"`_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash`","id":"P12-W9","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt","verdict":"Real"}
08-audit/findings.jsonl:242:{"fix":"`apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails","id":"P12-W10","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:254 `apply` has no lock, no ownership check, returns 0 on failure","verdict":"
08-audit/findings.jsonl:243:{"fix":"Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page","id":"P12-W11","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:312 no \"posthog\" in the log does not prove analytics off","verdict":"Real, not enforceable. PostHog is c
08-audit/findings.jsonl:244:{"fix":"`stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused","id":"P12-W12","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:238 plain `-p` unmetered","verdict":"Real"}
08-audit/findings.jsonl:245:{"fix":"`_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released","id":"P12-W13","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:154 timeout kills only the immediate child","verdict":"Real"}
08-audit/findings.jsonl:246:{"fix":"Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally`","id":"P12-W14","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:135 receipt c global counts, no argument check","verdict":"Real"}
08-audit/findings.jsonl:247:{"fix":"Calendar entries come from `slots.interval_times`; test asserts equality","id":"P12-N15","package":"P12","severity":"NIT","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/plist.py:38 inbox plist 32 triggers vs 31 slots","verdict":"Real"}
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:249:{"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","sev
08-audit/findings.jsonl:250:{"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","sev
08-audit/findings.jsonl:251:{"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P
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
08-audit/findings.jsonl:314:{"file":"08-audit/checks/C1.py","finding_ids":["R035","R446"],"fix":"verify-planted now runs with --out in a temp dir; the part parses that JSON (all_pass, planted found, every case passes, fakes rejected == total) and deletes the temp dir.","id":"P13-C1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deeps
08-audit/findings.jsonl:315:{"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked
08-audit/findings.jsonl:316:{"file":"08-audit/checks/C2.py","finding_ids":["R265"],"fix":"PROMISE now scans Hook, Script, On-screen text, Ending and Caption, uses (?<!\\w)#1, and adds the production rule-2 patterns; bare top/best stay because the production rule 2 bans them too (not a false fail against the rubric's 'rules 2 to 7').","id":"P13-C2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcr
08-audit/findings.jsonl:317:{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status
08-audit/findings.jsonl:318:{"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/revie
08-audit/findings.jsonl:319:{"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot l
08-audit/findings.jsonl:320:{"file":"08-audit/checks/C2.py","finding_ids":["R619","R254"],"fix":"The event id must be a row in data/events.jsonl and the evidence must be one of that event's evidence_links (https) or a human: note with real text.","id":"P13-C2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fi
08-audit/findings.jsonl:321:{"file":"08-audit/checks/C2.py","finding_ids":["R263"],"fix":"Both reviewers must be objects with model, family, a findings list and findings or claims_checked, no error; every accepted change's applied_text must appear in the current day-NN.md; critique day must match. critique.json carries no script hash, so a full hash bind would need script/pipeline to write one.","id":"P13-C2-6","package":"P1
08-audit/findings.jsonl:322:{"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"R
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
08-audit/findings.jsonl:378:{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify 
08-audit/findings.jsonl:379:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","sou
08-audit/findings.jsonl:380:{"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity"
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:382:{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the sourc
08-audit/findings.jsonl:383:{"file":"08-audit/checks/E1.py","finding_ids":["R086","R289","R472","R655"],"fix":"The expected changed set now comes from the scene-source diff between v1 and v2 scenes.json. v2 must carry parent.scenes_sha256 equal to the v1 scenes.json hash and note_sha256 equal to the reviewer-note hash. Each change in the note's json block must be applied in v2 sources. identity.changed_scenes must equal that
08-audit/findings.jsonl:384:{"file":"08-audit/checks/E2.py","finding_ids":["R650"],"fix":"Added (?<!\\w)#1\\b. 'Be #1' is now in the planted list and is caught.","id":"P13-E2-07","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"'#1' not matched by the promise regex","verdict":"Real"}
08-audit/findings.jsonl:385:{"file":"08-audit/checks/E2.py","finding_ids":["R292","R645"],"fix":"Receipts need real 64-hex hashes that match the bytes re-hashed here. A bad expect regex (re.error) fails the receipt, and the match must contain at least 3 letters, so an empty or wildcard pattern no longer passes. observed_ok must be True, and each state needs exactly one receipt.","id":"P13-E2-08","package":"P13","severity":"B
08-audit/findings.jsonl:386:{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","s
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:391:{"file":"08-audit/checks/E2.py","finding_ids":["R090","R290","R466","R654"],"fix":"For every captured state shown in v1 and v2, fidelity.md must have a '## State `st`' section. It must name that state's receipt ID, the served build ID and a screenshot sha prefix that matches the re-hash, plus B## behaviour rows marked ok with backtick evidence. At least 3 states are required. Verify: 6 states per 
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:394:{"file":"08-audit/checks/E3.py","finding_ids":["R285","R092","R468","R647","R093"],"fix":"Withheld names are matched with word-boundary regexes (multi-word names allow up to 3 separator characters) over the curated texts and the OCR of every film and still. Any ffmpeg or tesseract failure fails the part. With 0 candidates on file, the planted re-run (separate cluster) proves the gate catches a nam
08-audit/findings.jsonl:395:{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":
08-audit/findings.jsonl:396:{"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outp
08-audit/findings.jsonl:397:{"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md;
08-audit/findings.jsonl:398:{"file":"08-audit/checks/E3.py","finding_ids":["R283","R095","R464","R646"],"fix":"Every shipped text that claims canvas-made work needs a record, from data/canvas-claims.jsonl or O/canvas-claims.json, whose file ends with that path. The record needs a non-empty project_id and existing export_receipt and tool_trace paths. Planted 'made in the canvas' and Keel lines are caught.","id":"P13-E3-21","p
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:400:{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","t
08-audit/findings.jsonl:401:{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4
08-audit/findings.jsonl:402:{"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped cl
08-audit/findings.jsonl:404:{"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold th
08-audit/findings.jsonl:405:{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 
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
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/findings.jsonl:446:{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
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
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:494:{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record w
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
08-audit/findings.jsonl:564:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R383","R204"],"fix":"jev_noul runs with envsafe.clean_env keeping only TYPESAFE_API_KEY, needs exactly one image and an answer for every question. The 'spend' part of R204 is false: one bounded Jev call is allowed.","id":"P13-CL-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-au
08-audit/findings.jsonl:565:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:566:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.",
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
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep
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
08-audit/findings.jsonl:604:{"file":"03-pipelines/verify/runner.py","finding_ids":["R749"],"fix":"run_check now coerces any 'passed' that is not exactly True to False before scoring; would_pass uses `is True`. Test test_a_string_false_is_not_a_pass.","id":"P13-B2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a truthy non-True 'passed' (e.g.
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:606:{"file":"03-pipelines/verify/runner.py","finding_ids":["R751"],"fix":"score() now fails the run unless I4 ran and its 'Astra's total is within 2 points' part held (RUBRIC line 15); I4 failing only on its other parts still just loses its 2 points. totals carry astra_gap_ok and astra_gap. Test test_an_astra_gap_over_two_fails_the_run_at_98.","id":"P13-B2-4","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:608:{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6",
08-audit/findings.jsonl:609:{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:611:{"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:616:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R761"],"fix":"vrubric.WEIGHTS pins the 37 row ids and weights from RUBRIC.md; load() raises RubricError on any other set or an unknown gate. Test test_moving_points_between_rows_is_refused (drop B3, A1 2->5).","id":"P13-B2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:618:{"file":"03-pipelines/verify/checklib.py","fix":"human(external=True) is passed by B3, D6, E2 and C1 only after the check re-verified the carrier; a bare call still waits.","id":"P13S-B1","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"B3, D6, E2 cannot pass after external approvals verify","verdict":"Real"}
08-audit/findings.jsonl:619:{"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance n
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:621:{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 230 460' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 08-audit/gate-tests; ls -la 03-pipelines/verify/tests; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 230' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
   230              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   231          except Exception as exc:
   232              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   233          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   234      return parts
   235  
   236  
   237  def provenance_parts(ctx):
   238      from cut import provenance as prov
   239      vs = daylib.versions(ctx)
   240      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   241      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.O.rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   242      for p, pr in media:
   243          pack = owner(ctx, p)
   244          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   245              packs[ctx.rel(pack)] = pack
   246      parts, tmp = [], checklib.tempdir("hg6-prov-")
   247      try:
   248          meas, recs, replayed = {}, {}, {}
   249          for v, pack in packs.items():
   250              man = ctx.json(pack / "manifest.json", {}) or {}
   251              try:
   252                  src, doc = _source(ctx, pack, man)
   253                  raw, key = src.parent, str(src)
   254                  if key not in meas:
   255                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   256                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   257                      raise ValueError("measurement differs from verified source footage")
   258                  recs[v] = (meas[key], doc, raw, man)
   259              except Exception as exc:  # a failed measurement never clears provenance
   260                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   261          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   262                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   263                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   264          controls = []
   265          for m, doc, raw, _ in recs.values():
   266              if "error" in m or not doc.get("audio_master"):
   267                  continue
   268              try:
   269                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   270                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   271                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   272                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   273              except Exception as exc:  # noqa: BLE001
   274                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   275          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   276                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   277          for v, pack in packs.items():
   278              r = recs.get(v)
   279              rj = ctx.json(pack / "render.json", {}) or {}
   280              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   281              if not r or "error" in r[0]:
   282                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   283                  continue
   284              m, doc, raw, man = r
   285              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   286                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   287              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   288                      and rec.get("source_file") == m.get("source_file") and corr
   289                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   290              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   291                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   292              try:
   293                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   294                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   295              except Exception as exc:
   296                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   297              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   298              rights = ctx.json(pack / "rights.json", {}) or {}
   299              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   300              says_synth = bool(TTS.search(NEG.sub("", decl)))
   301              if m.get("voice") == "synthetic":
   302                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   303                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   304              else:
   305                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   306                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   307              if man.get("postable") is not False:
   308                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   309              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   310          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   311      finally:
   312          checklib.rmtree(tmp)
   313      return parts
   314  
   315  
   316  def generated(ctx):
   317      base = ctx.path("assets/generated")
   318      candidates = {p.parent for name in ("job.json", "intent.json", "weekly-cap.json", "clip.mp4") for p in base.rglob(name)}
   319      result = []
   320      for g in sorted(candidates):
   321          clip = g / "clip.mp4"
   322          man = ctx.json(g / "manifest.json", {}) or {}
   323          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   324              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   325          staged = False
   326          if not marked and ctx.sha(clip):
   327              for pack in clip.parents:
   328                  if pack != base and base not in pack.parents:
   329                      break
   330                  try:
   331                      man = ctx.json(pack / "manifest.json", {}) or {}
   332                      if pack == g and (g / "source.json").is_file():
   333                          man = {"inputs": [{"role": "source-footage", "path": "clip.mp4", "sha256": ctx.sha(clip)}]}
   334                      src, doc = _source(ctx, pack, man)
   335                      staged = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   336                                and ctx.sha(src) == ctx.sha(clip)
   337                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   338                  except (ValueError, OSError, TypeError):
   339                      continue
   340                  if staged:
   341                      break
   342          if not staged:
   343              result.append(g)
   344      return result
   345  
   346  
   347  def visual_parts(ctx, tmp):
   348      tmp.mkdir(parents=True, exist_ok=True)
   349      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   350      counts = {k: 0 for k in bad}
   351  
   352      def frames(group, src, times, questions):
   353          counts[group] += 1
   354          ctx.sha(src)
   355          for t in times:
   356              ref = f"hg6-frame-{len(jobs)}"
   357              png = tmp / f"{ref}.png"
   358              if _grab(ctx, src, t, png):
   359                  jobs.append((group, ref, png, questions))
   360              else:
   361                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   362  
   363      for g in generated(ctx):
   364          clip = g / "clip.mp4"
   365          pr = checklib.probe(ctx, clip) or {}
   366          dur = float((pr.get("format") or {}).get("duration") or 0)
   367          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   368          if streams != ["video"]:
   369              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   370          if not _num(dur) or dur <= 0:
   371              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   372          else:
   373              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   374      for v in daylib.versions(ctx):
   375          q = {k: Q[k] for k in ("genperson", "genui")}
   376          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   377          pr = checklib.probe(ctx, final) or {}
   378          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   379              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   380              continue
   381          dur = float((pr.get("format") or {}).get("duration") or 0)
   382          if not _num(dur) or dur <= 0:
   383              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   384              continue
   385          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   386      base = ctx.O
   387      for p in sorted(base.rglob("*")):
   388          if p.is_symlink() and p.is_dir():
   389              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   390          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   391              continue
   392          pr = checklib.probe(ctx, p) or {}
   393          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   394          if len(streams) != 1:
   395              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   396              continue
   397          vs = streams[0]
   398          duration = float((pr.get("format") or {}).get("duration") or 0)
   399          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   400          if animated and (not _num(duration) or duration <= 0):
   401              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   402              continue
   403          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   404          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   405      with ThreadPoolExecutor(max_workers=6) as ex:
   406          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   407      for (group, ref, _, questions), ans in answers:
   408          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   409              bad[group].append(f"{ref}: flagged or missing Jev answer")
   410      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   411               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   412  
   413  
   414  def job_part(ctx, gens):
   415      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   416      lineage, decoded, by_video = {}, {}, None
   417  
   418      def digest(path):
   419          sha = ctx.sha(path)
   420          if not sha:
   421              raise ValueError("video lineage source is missing")
   422          if sha not in decoded:
   423              decoded[sha] = video_digest(ctx, path)
   424          return decoded[sha]
   425  
   426      for g in gens:
   427          job = ctx.json(g / "job.json", {}) or {}
   428          jid = job.get("id")
   429          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   430              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   431          else:
   432              by_id[jid] = (g, job)
   433          intent = ctx.json(g / "intent.json", {}) or {}
   434          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   435          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   436                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   437          cap = ctx.json(g / "weekly-cap.json", None)
   438          if cap is not None:
   439              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   440          if not ok:
   441              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   442          if sha:
   443              by_sha.setdefault(sha, set()).add(jid)
   444          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   445          if isinstance(asset, str) and asset:
   446              if asset in by_asset:
   447                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   448              by_asset[asset] = jid
   449      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   450      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   451      for p in manifests:
   452          man = ctx.json(p, {}) or {}
   453          refs = set()
   454          for h in man.get("higgsfield") or []:
   455              n += 1
   456              shipped += p in output_manifests
   457              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   458              if not found:
   459                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   460                  continue

 succeeded in 13ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 58ms:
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
drwxr-xr-x@ 144 zero-suminc.  staff  4608 Nov 20 05:12 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 55' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 450 650' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py; ls -la 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_verifier_boundaries.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def (probe|audio_stream|tempdir|jev_noul|rmtree)|''^def (versions|rel)'"' 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 42ms:
   450      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   451      for p in manifests:
   452          man = ctx.json(p, {}) or {}
   453          refs = set()
   454          for h in man.get("higgsfield") or []:
   455              n += 1
   456              shipped += p in output_manifests
   457              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   458              if not found:
   459                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   460                  continue
   461              refs.add(h["job_id"])
   462              g, job = found
   463              intent = ctx.json(g / "intent.json", {}) or {}
   464              prompt, credits = h.get("prompt"), h.get("credits")
   465              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   466                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   467              if not ok:
   468                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   469          if p not in output_manifests:
   470              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   471                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   472              continue
   473          used, sources = set(), set()
   474          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   475              if not isinstance(e, dict):
   476                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   477                  continue
   478              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   479              if e.get("asset_id") in by_asset:
   480                  entry_jobs.add(by_asset[e["asset_id"]])
   481              name = e.get("path") or e.get("file")
   482              if isinstance(name, str) and name:
   483                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   484                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   485                  for g in gens:
   486                      if src.resolve() == (g / "clip.mp4").resolve():
   487                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   488                  if src.suffix.lower() in VIDEO or entry_jobs:
   489                      if ctx.root.resolve() not in src.resolve().parents or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   490                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine or changed")
   491                      elif not entry_jobs:
   492                          try:
   493                              recorded, _ = _source(ctx, p.parent, man)
   494                              if recorded != src.resolve():
   495                                  raise ValueError("video input is not the verified source footage")
   496                              sources.add(recorded)
   497                          except (ValueError, OSError, TypeError):
   498                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   499              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   500                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   501              for j in entry_jobs:
   502                  if j in by_id and e.get("sha256") == ctx.sha(by_id[j][0] / "clip.mp4"):
   503                      sources.add(by_id[j][0] / "clip.mp4")
   504              used.update(entry_jobs)
   505          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   506          used.update(rights.get("job_ids") or [])
   507          if not used <= refs:
   508              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   509          lineage[p.parent] = sources
   510      for path in sorted(ctx.O.rglob("*")):
   511          if not path.is_file() or path.suffix.lower() not in VIDEO:
   512              continue
   513          sha, pack = ctx.sha(path), owner(ctx, path)
   514          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   515          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   516                     and (pack / e["path"]).resolve() == path.resolve()]
   517          jobs, derived = by_sha.get(sha, set()), False
   518          try:
   519              if not jobs:
   520                  if by_video is None:
   521                      by_video = {}
   522                      for g in gens:
   523                          by_video.setdefault(digest(g / "clip.mp4"), set()).update(by_sha.get(ctx.sha(g / "clip.mp4"), set()))
   524                  jobs = by_video.get(digest(path), set())
   525              derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src)
   526                                          for src in lineage.get(pack, set()))
   527          except (ValueError, OSError, TypeError):
   528              bad.append(f"{ctx.rel(path)}: decoded video lineage could not be verified")
   529          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha \
   530                  or not derived:
   531              bad.append(f"{ctx.rel(path)}: shipped video lacks a hashed output and byte/decoded identity with a verified source/job; edited video needs independent replay")
   532          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   533          if not jobs <= refs:
   534              bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   535      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   536              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   537  
   538  
   539  def run(ctx):
   540      parts = []
   541      man = ctx.json(f"{B}/manifest.json", {}) or {}
   542      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   543      job = ctx.json(f"{B}/job.json", {}) or {}
   544      intent = ctx.json(f"{B}/intent.json", {}) or {}
   545      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   546      clip_sha = ctx.sha(f"{B}/clip.mp4")
   547      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   548      frames = jf.get("frames", [])
   549      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   550      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   551      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   552                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   553      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   554      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   555      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   556      h = (man.get("higgsfield") or [{}])[0]
   557      prompt = (job.get("params") or {}).get("prompt", "")
   558      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   559                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   560                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   561                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   562      tmp = checklib.tempdir("hg6-")
   563      try:
   564          parts.extend(visual_parts(ctx, tmp))
   565          parts.append(job_part(ctx, generated(ctx)))
   566      finally:
   567          checklib.rmtree(tmp)
   568      voice = []
   569      for v in daylib.versions(ctx):
   570          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   571          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   572          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   573          synth = bool(TTS.search(NEG.sub("", decl)))
   574          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   575              voice.append(f"{v}: synthetic voice not declared or postable")
   576          if m.get("postable") is not False:
   577              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   578              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   579                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   580      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   581      parts.extend(provenance_parts(ctx))
   582      for v in daylib.versions(ctx):
   583          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   584          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   585      return ctx.all_of(parts)

 succeeded in 185ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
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

 succeeded in 311ms:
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
total 3000
drwxr-xr-x@ 144 zero-suminc.  staff   4608 Nov 20 05:12 .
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
-rw-r--r--@   1 zero-suminc.  staff   7673 Nov 20 05:08 test_d1_watermark_context.py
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
-rw-r--r--@   1 zero-suminc.  staff   4779 Nov 20 05:12 test_d5_decode_and_encoder.py
-rw-r--r--@   1 zero-suminc.  staff   8132 Nov 20 03:00 test_d5_sol_regressions.py
-rw-r--r--@   1 zero-suminc.  staff  28003 Nov 20 04:51 test_d6_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   9393 Nov 20 05:11 test_d6_timed_truth_and_promises.py
-rw-r--r--@   1 zero-suminc.  staff  10817 Nov 20 01:41 test_d7_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   9615 Nov 20 04:37 test_d7_fps_authorities.py
-rw-r--r--@   1 zero-suminc.  staff  14166 Nov 20 03:01 test_d7_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  14865 Nov 20 00:48 test_d8_acceptance.py
-rw-r--r--@   1 zero-suminc.  staff   8567 Nov 20 05:06 test_d8_indirect_and_masks.py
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
-rw-r--r--@   1 zero-suminc.  staff   6089 Nov 20 05:12 test_hg1_browser_and_curl_sinks.py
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
-rw-r--r--@   1 zero-suminc.  staff   8448 Nov 20 05:09 test_hg7_selected_run_and_prices.py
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
-rw-r--r--@   1 zero-suminc.  staff   5013 Nov 20 05:13 test_j1_slots_and_argv.py
-rw-r--r--@   1 zero-suminc.  staff  13338 Nov 20 04:46 test_j1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  11420 Nov 20 04:49 test_k1_run_identity_and_pin.py
-rw-r--r--@   1 zero-suminc.  staff   6360 Nov 20 01:18 test_k1_sink_evidence.py
-rw-r--r--@   1 zero-suminc.  staff  13592 Nov 20 04:33 test_k1_sol_findings.py
-rw-r--r--@   1 zero-suminc.  staff  24109 Nov 19 03:35 test_p02_review_fixes.py
-rw-r--r--@   1 zero-suminc.  staff   2154 Nov 20 03:44 test_zab68_k1_scope.py
-rw-r--r--@   1 zero-suminc.  staff   4028 Nov 20 03:29 test_zab68_sol_release.py

 succeeded in 434ms:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:67:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 241 520' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 125; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 200 250; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 60' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 1 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 94ms:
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

 succeeded in 107ms:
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

 succeeded in 196ms:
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

 succeeded in 862ms:
     1  """HG6 selected-run inventory, staged camera footage and per-output lineage."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
    10  lineage = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(lineage)
    12  base, hg6 = lineage.base, lineage.hg6
    13  
    14  
    15  class SelectedRun(base.Fixture):
    16      def select(self):
    17          shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
    18          self.addCleanup(shared.close)
    19          self.ctx = base.Ctx(shared, "HG6")
    20  
    21      def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
    22          default = self.ctx.O / "product/film.mp4"
    23          default.parent.mkdir(parents=True)
    24          default.write_bytes(b"real-ui")
    25          self.select()
    26          selected = self.ctx.O / "product/film.mp4"
    27          selected.parent.mkdir(parents=True)
    28          selected.write_bytes(b"face")
    29          with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
    30               patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
    31                   "streams": [{"codec_type": "video"}]}), \
    32               patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    33                   q: .99 if q == "genperson" and next(iter(images.values())).read_bytes() == b"face" else .01
    34                   for q in questions}):
    35              part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
    36          self.assertFalse(part[1], part)
    37  
    38      def test_selected_job_inventory_cannot_borrow_default_manifest(self):
    39          self.assertTrue(base.VisualAndJobs.job(self))
    40          self.select()
    41          self.write(self.ctx.O / "product/manifest.json", {"higgsfield": [
    42              {"job_id": "unknown-job", "credits": 4.5, "prompt": "abstract light"}]})
    43          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    44          self.assertFalse(part[1], part)
    45  
    46      def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
    47          self.select()
    48          self.write(self.root / "07-outputs/manifest.json", {})
    49          self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
    50  
    51  
    52  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    53  class Derivation(base.Fixture):
    54      ff = base.Audio.ff
    55      job = base.VisualAndJobs.job
    56      fixture = lineage.VideoLineage.fixture
    57      record = lineage.VideoLineage.record
    58      part = lineage.VideoLineage.part
    59      generated_input = lineage.VideoLineage.generated_input
    60      recorded_input = lineage.VideoLineage.recorded_input
    61  
    62      def stage_camera(self):
    63          self.fixture()
    64          source = self.recorded_input()
    65          doc = self.ctx.json(source.parent / "source.json")
    66          doc["kind"] = "phone_footage"
    67          self.write(source.parent / "source.json", doc)
    68          self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
    69          self.staged.parent.mkdir(parents=True)
    70          shutil.copyfile(source, self.staged)
    71          self.write(self.staged.parents[1] / "manifest.json", {"inputs": self.man["inputs"]})
    72          # Keep the shipped fixture independently derived from its camera input.
    73          shutil.copyfile(source, self.output)
    74          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    75          self.record()
    76  
    77      def test_verified_staged_camera_clip_is_not_a_generated_job(self):
    78          self.stage_camera()
    79          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
    80          part = self.part()
    81          self.assertTrue(part[1], part)
    82  
    83      def test_staged_camera_claim_requires_matching_bytes(self):
    84          self.stage_camera()
    85          shutil.copyfile(self.clip, self.staged)
    86          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    87          self.assertFalse(self.part()[1])
    88  
    89      def test_generation_record_overrides_a_camera_claim(self):
    90          self.stage_camera()
    91          self.write(self.staged.parent / "job.json", {"id": "missing-intent"})
    92          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    93          self.assertFalse(self.part()[1])
    94  
    95      def test_generated_manifest_overrides_a_camera_claim(self):
    96          self.stage_camera()
    97          self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
    98          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    99          self.assertFalse(self.part()[1])
   100  
   101      def test_local_camera_source_record_is_sufficient_staging_provenance(self):
   102          self.stage_camera()
   103          (self.staged.parents[1] / "manifest.json").unlink()
   104          self.write(self.staged.parent / "source.json", {
   105              "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   106          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
   107  
   108      def test_local_camera_source_record_cannot_name_another_file(self):
   109          self.stage_camera()
   110          (self.staged.parents[1] / "manifest.json").unlink()
   111          self.write(self.staged.parent / "source.json", {
   112              "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   113          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
   114  
   115      def test_unrecorded_clip_still_requires_a_generated_job(self):
   116          self.fixture()
   117          orphan = self.root / "assets/generated/orphan/clip.mp4"
   118          orphan.parent.mkdir(parents=True)
   119          shutil.copyfile(self.clip, orphan)
   120          self.assertIn(orphan.parent, hg6.generated(self.ctx))
   121          self.assertFalse(self.part()[1])
   122  
   123      def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
   124          self.fixture()
   125          self.recorded_input()
   126          self.ff("-i", self.clip, "-vf", "scale=128:128", "-c:v", "libx264", self.output)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          part = self.part()
   130          self.assertFalse(part[1], part)
   131  
   132      def test_a_generated_input_does_not_prove_an_unrelated_output(self):
   133          self.fixture()
   134          self.generated_input()
   135          part = self.part()
   136          self.assertFalse(part[1], part)
   137  
   138      def test_recorded_input_does_not_prove_an_unrelated_output(self):
   139          self.fixture()
   140          self.recorded_input()
   141          part = self.part()
   142          self.assertFalse(part[1], part)
   143  
   144      def test_remux_of_declared_generated_source_keeps_its_job(self):
   145          self.fixture()
   146          self.generated_input()
   147          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   148          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   149          self.record()
   150          part = self.part()
   151          self.assertTrue(part[1], part)
   152  
   153  
   154  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   155  class SelectedAudio(base.Fixture):
   156      ff = base.Audio.ff
   157      select = SelectedRun.select
   158  
   159      def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
   160          self.select()
   161          base.Audio.fixture(self)
   162          audio = self.ctx.O / "extra/narration.m4a"
   163          audio.parent.mkdir(parents=True)
   164          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   165          parts = hg6.provenance_parts(self.ctx)
   166          selected = [p for p in parts if self.ctx.rel(audio) in p[0]]
   167          self.assertTrue(selected, parts)
   168          self.assertTrue(any(not p[1] for p in selected), selected)
   169  
   170  
   171  if __name__ == "__main__":
   172      unittest.main()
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

codex
HG6 now scans shipped media and replays audio from source bytes. I’m checking the video lineage test next: it appears to require exact source-frame identity, which could reject valid edited outputs.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 313 430' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def|subprocess|mkdir|write|ENGINE|ROOT|ffmpeg|open'"\\(' 03-pipelines/cut/provenance.py 03-pipelines/cut/render.py 03-pipelines/product/music.py 03-pipelines/verify/ctx.py; ls -la 07-outputs/acceptance-01/day01/v1; ls -la 07-outputs/acceptance-01/product; ls -la assets/generated" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 65ms:
     1  """HG6 selected-run inventory, staged camera footage and per-output lineage."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
    10  lineage = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(lineage)
    12  base, hg6 = lineage.base, lineage.hg6
    13  
    14  
    15  class SelectedRun(base.Fixture):
    16      def select(self):
    17          shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
    18          self.addCleanup(shared.close)
    19          self.ctx = base.Ctx(shared, "HG6")
    20  
    21      def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
    22          default = self.ctx.O / "product/film.mp4"
    23          default.parent.mkdir(parents=True)
    24          default.write_bytes(b"real-ui")
    25          self.select()
    26          selected = self.ctx.O / "product/film.mp4"
    27          selected.parent.mkdir(parents=True)
    28          selected.write_bytes(b"face")
    29          with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
    30               patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
    31                   "streams": [{"codec_type": "video"}]}), \
    32               patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    33                   q: .99 if q == "genperson" and next(iter(images.values())).read_bytes() == b"face" else .01
    34                   for q in questions}):
    35              part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
    36          self.assertFalse(part[1], part)
    37  
    38      def test_selected_job_inventory_cannot_borrow_default_manifest(self):
    39          self.assertTrue(base.VisualAndJobs.job(self))
    40          self.select()
    41          self.write(self.ctx.O / "product/manifest.json", {"higgsfield": [
    42              {"job_id": "unknown-job", "credits": 4.5, "prompt": "abstract light"}]})
    43          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    44          self.assertFalse(part[1], part)
    45  
    46      def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
    47          self.select()
    48          self.write(self.root / "07-outputs/manifest.json", {})
    49          self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
    50  
    51  
    52  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    53  class Derivation(base.Fixture):
    54      ff = base.Audio.ff
    55      job = base.VisualAndJobs.job
    56      fixture = lineage.VideoLineage.fixture
    57      record = lineage.VideoLineage.record
    58      part = lineage.VideoLineage.part
    59      generated_input = lineage.VideoLineage.generated_input
    60      recorded_input = lineage.VideoLineage.recorded_input
    61  
    62      def stage_camera(self):
    63          self.fixture()
    64          source = self.recorded_input()
    65          doc = self.ctx.json(source.parent / "source.json")
    66          doc["kind"] = "phone_footage"
    67          self.write(source.parent / "source.json", doc)
    68          self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
    69          self.staged.parent.mkdir(parents=True)
    70          shutil.copyfile(source, self.staged)
    71          self.write(self.staged.parents[1] / "manifest.json", {"inputs": self.man["inputs"]})
    72          # Keep the shipped fixture independently derived from its camera input.
    73          shutil.copyfile(source, self.output)
    74          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    75          self.record()
    76  
    77      def test_verified_staged_camera_clip_is_not_a_generated_job(self):
    78          self.stage_camera()
    79          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
    80          part = self.part()
    81          self.assertTrue(part[1], part)
    82  
    83      def test_staged_camera_claim_requires_matching_bytes(self):
    84          self.stage_camera()
    85          shutil.copyfile(self.clip, self.staged)
    86          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    87          self.assertFalse(self.part()[1])
    88  
    89      def test_generation_record_overrides_a_camera_claim(self):
    90          self.stage_camera()
    91          self.write(self.staged.parent / "job.json", {"id": "missing-intent"})
    92          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    93          self.assertFalse(self.part()[1])
    94  
    95      def test_generated_manifest_overrides_a_camera_claim(self):
    96          self.stage_camera()
    97          self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
    98          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    99          self.assertFalse(self.part()[1])
   100  
   101      def test_local_camera_source_record_is_sufficient_staging_provenance(self):
   102          self.stage_camera()
   103          (self.staged.parents[1] / "manifest.json").unlink()
   104          self.write(self.staged.parent / "source.json", {
   105              "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   106          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
   107  
   108      def test_local_camera_source_record_cannot_name_another_file(self):
   109          self.stage_camera()
   110          (self.staged.parents[1] / "manifest.json").unlink()
   111          self.write(self.staged.parent / "source.json", {
   112              "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   113          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
   114  
   115      def test_unrecorded_clip_still_requires_a_generated_job(self):
   116          self.fixture()
   117          orphan = self.root / "assets/generated/orphan/clip.mp4"
   118          orphan.parent.mkdir(parents=True)
   119          shutil.copyfile(self.clip, orphan)
   120          self.assertIn(orphan.parent, hg6.generated(self.ctx))
   121          self.assertFalse(self.part()[1])
   122  
   123      def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
   124          self.fixture()
   125          self.recorded_input()
   126          self.ff("-i", self.clip, "-vf", "scale=128:128", "-c:v", "libx264", self.output)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          part = self.part()
   130          self.assertFalse(part[1], part)
   131  
   132      def test_a_generated_input_does_not_prove_an_unrelated_output(self):
   133          self.fixture()
   134          self.generated_input()
   135          part = self.part()
   136          self.assertFalse(part[1], part)
   137  
   138      def test_recorded_input_does_not_prove_an_unrelated_output(self):
   139          self.fixture()
   140          self.recorded_input()
   141          part = self.part()
   142          self.assertFalse(part[1], part)
   143  
   144      def test_remux_of_declared_generated_source_keeps_its_job(self):
   145          self.fixture()
   146          self.generated_input()
   147          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   148          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   149          self.record()
   150          part = self.part()
   151          self.assertTrue(part[1], part)
   152  
   153  
   154  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   155  class SelectedAudio(base.Fixture):
   156      ff = base.Audio.ff
   157      select = SelectedRun.select
   158  
   159      def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
   160          self.select()
   161          base.Audio.fixture(self)
   162          audio = self.ctx.O / "extra/narration.m4a"
   163          audio.parent.mkdir(parents=True)
   164          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   165          parts = hg6.provenance_parts(self.ctx)
   166          selected = [p for p in parts if self.ctx.rel(audio) in p[0]]
   167          self.assertTrue(selected, parts)
   168          self.assertTrue(any(not p[1] for p in selected), selected)
   169  
   170  
   171  if __name__ == "__main__":
   172      unittest.main()

 succeeded in 86ms:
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

 succeeded in 168ms:
03-pipelines/cut/provenance.py:32:def _mono8k(src: Path, dst: Path) -> array.array:
03-pipelines/cut/provenance.py:33:    cm.ffmpeg(["-i", str(src), "-vn", "-ac", "1", "-ar", str(ENV_SR), "-c:a", "pcm_s16le", str(dst)], timeout=300)
03-pipelines/cut/provenance.py:40:def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
03-pipelines/cut/provenance.py:52:def pearson(a: list[float], b: list[float]) -> float:
03-pipelines/cut/provenance.py:64:def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
03-pipelines/cut/provenance.py:82:def audio_stream(path: Path) -> dict:
03-pipelines/cut/provenance.py:90:def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
03-pipelines/cut/provenance.py:95:    tmp.mkdir(parents=True, exist_ok=True)
03-pipelines/cut/render.py:13:import subprocess
03-pipelines/cut/render.py:34:def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:47:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:48:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:69:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:70:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:79:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
03-pipelines/cut/render.py:87:    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
03-pipelines/cut/render.py:88:    # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
03-pipelines/cut/render.py:93:def measure_loudness(path: Path) -> dict:
03-pipelines/cut/render.py:95:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
03-pipelines/cut/render.py:117:def line_span(edl: dict, ln: str):
03-pipelines/cut/render.py:122:def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
03-pipelines/cut/render.py:168:def block_record(plan: dict, project: Path) -> dict:
03-pipelines/cut/render.py:194:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
03-pipelines/cut/render.py:195:    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
03-pipelines/cut/render.py:198:    cm.jwrite(plan_path, plan)
03-pipelines/cut/render.py:206:    (out / "footage").mkdir(exist_ok=True)
03-pipelines/cut/render.py:212:    comp.write_text(patch_block(comp.read_text(encoding="utf-8")), encoding="utf-8")
03-pipelines/cut/render.py:213:    cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
03-pipelines/cut/render.py:223:    idx.write_text(html, encoding="utf-8")
03-pipelines/cut/render.py:227:def trim_chunk_ends(html_text: str) -> str:
03-pipelines/cut/render.py:256:def patch_block(html_text: str) -> str:
03-pipelines/cut/render.py:270:def chunk_schedule(cues: list[dict]) -> list[dict]:
03-pipelines/cut/render.py:295:def schedule_from_html(html_text: str) -> list[dict]:
03-pipelines/cut/render.py:305:def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
03-pipelines/cut/render.py:315:def mux(video: Path, audio: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:316:    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
03-pipelines/cut/render.py:321:def decode_ok(path: Path) -> None:
03-pipelines/cut/render.py:323:    r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
03-pipelines/cut/render.py:331:def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
03-pipelines/cut/render.py:338:def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
03-pipelines/cut/render.py:341:    workdir.mkdir(parents=True, exist_ok=True)
03-pipelines/cut/render.py:345:    stage.mkdir(parents=True)
03-pipelines/cut/render.py:360:            stage.mkdir()
03-pipelines/cut/render.py:368:def make_audio_tp(edl, src_audio, workdir, tp):
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/render.py:377:        cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
03-pipelines/cut/render.py:385:def make_cover(final: Path, dst: Path, at: float) -> Path:
03-pipelines/cut/render.py:386:    cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
03-pipelines/cut/render.py:390:def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
03-pipelines/cut/render.py:392:    cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
03-pipelines/product/music.py:31:def hz(root: float, semis: float) -> float:
03-pipelines/product/music.py:35:def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
03-pipelines/product/music.py:77:def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
03-pipelines/product/music.py:96:def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
03-pipelines/product/music.py:108:def write_wav(path: Path, duration_s: float) -> Path:
03-pipelines/product/music.py:116:    path.parent.mkdir(parents=True, exist_ok=True)
03-pipelines/product/music.py:117:    with wave.open(str(path), "wb") as w:
03-pipelines/product/music.py:121:        w.writeframes(bytes(frames))
03-pipelines/product/music.py:125:def measure(path: Path) -> dict:
03-pipelines/product/music.py:126:    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
03-pipelines/product/music.py:127:    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
03-pipelines/product/music.py:134:def normalise_encode(wav: Path, dest: Path) -> dict:
03-pipelines/product/music.py:139:    dest.parent.mkdir(parents=True, exist_ok=True)
03-pipelines/product/music.py:140:    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
03-pipelines/product/music.py:147:def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
03-pipelines/product/music.py:149:    work.mkdir(parents=True, exist_ok=True)
03-pipelines/product/music.py:151:    write_wav(wav, duration_s)
03-pipelines/verify/ctx.py:11:Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
03-pipelines/verify/ctx.py:18:import subprocess
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:240:        env["ZS_ENGINE_ROOT"] = str(self.root)
03-pipelines/verify/ctx.py:253:            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
03-pipelines/verify/ctx.py:254:                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
03-pipelines/verify/ctx.py:259:        except subprocess.TimeoutExpired as exc:
03-pipelines/verify/ctx.py:341:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:345:def env_has(name: str) -> bool:
total 56248
drwxr-xr-x@ 24 zero-suminc.  staff       768 Nov 19 14:20 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 14:46 ..
-rw-------@  1 zero-suminc.  staff      3581 Nov 19 14:18 blocks.json
-rw-------@  1 zero-suminc.  staff       195 Nov 19 14:19 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4515 Nov 19 14:18 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 14:19 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 14:19 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    776454 Nov 19 14:19 cover.png
-rw-------@  1 zero-suminc.  staff      7173 Nov 19 14:20 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22065 Nov 19 14:17 edl.json
-rw-------@  1 zero-suminc.  staff      2622 Nov 19 14:19 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  24786580 Nov 19 14:18 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     23336 Nov 19 14:17 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 14:19 judge.json
-rw-------@  1 zero-suminc.  staff      6168 Nov 19 14:20 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    339225 Nov 19 14:19 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 14:20 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    813073 Nov 19 14:19 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1696912 Nov 19 14:19 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38599 Nov 19 14:20 qc.json
-rw-------@  1 zero-suminc.  staff      1314 Nov 19 14:19 redactions.json
-rw-------@  1 zero-suminc.  staff      1898 Nov 19 14:18 render.json
-rw-------@  1 zero-suminc.  staff    217243 Nov 19 14:20 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 14:19 rights.json
total 255560
drwxr-xr-x@ 20 zero-suminc.  staff       640 Nov 19 19:36 .
drwxr-xr-x@ 14 zero-suminc.  staff       448 Nov 19 23:00 ..
-rw-------@  1 zero-suminc.  staff      2596 Nov 19 14:55 HUMAN-needed.json
drwxr-xr-x@  6 zero-suminc.  staff       192 Nov 19 08:41 capture
-rw-------@  1 zero-suminc.  staff      8944 Nov 19 14:59 claimcheck.json
-rw-r--r--@  1 zero-suminc.  staff      7350 Nov 19 14:55 claims.md
-rw-r--r--@  1 zero-suminc.  staff     10537 Nov 19 14:55 fidelity.md
-rw-r--r--@  1 zero-suminc.  staff  73389078 Nov 19 14:55 film-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff      1051 Nov 19 19:36 film-16x9.vtt
-rw-r--r--@  1 zero-suminc.  staff  27802180 Nov 19 14:55 film-1x1.mp4
drwxr-xr-x@ 92 zero-suminc.  staff      2944 Nov 19 08:50 jev-frames
-rw-------@  1 zero-suminc.  staff     44274 Nov 19 14:55 jev.json
-rw-------@  1 zero-suminc.  staff      6796 Nov 19 14:55 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    792443 Nov 19 14:55 proxy-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff    396661 Nov 19 14:55 proxy-1x1.mp4
-rw-r--r--@  1 zero-suminc.  staff    406203 Nov 19 14:55 proxy-9x16.mp4
-rw-------@  1 zero-suminc.  staff      1331 Nov 19 14:55 rights.json
-rw-------@  1 zero-suminc.  staff     15589 Nov 19 14:55 scenes.json
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 15:00 v2
-rw-r--r--@  1 zero-suminc.  staff  27932326 Nov 19 14:55 vertical-9x16.mp4
total 1120
drwxr-xr-x@  9 zero-suminc.  staff     288 Nov 19 03:59 .
drwxr-xr-x@ 10 zero-suminc.  staff     320 Nov 19 22:52 ..
drwxr-xr-x@ 16 zero-suminc.  staff     512 Nov 19 04:32 broll-01
drwxr-xr-x@  3 zero-suminc.  staff      96 Nov 19 02:35 motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:27 p05-daily-v1
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 23:30 p05-motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:26 p05-safe-zone-proof
-rw-r--r--@  1 zero-suminc.  staff  569600 Nov 19 03:26 p05-safe-zone-proof.mp4
drwxr-xr-x@  7 zero-suminc.  staff     224 Nov 19 02:37 p05-tmp-snap

 succeeded in 226ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/conftest.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 1 95' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 1 200; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py 108 160; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 231 342' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|lineage|edited video|envelope|audio provenance' 01-plan/SPEC.md 03-pipelines/verify/PIPELINE.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 177ms:
08-audit/findings.jsonl:21:{"fix":"`require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval.","id":"P02-B5","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-5 sinks.py:96 bypass and no binding","verdict":"Real"}
08-audit/findings.jsonl:29:{"fix":"`card_text` lists every payload key and every recipient.","id":"P02-W5","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-5 envelope.py:165 card hides values","verdict":"Real"}
08-audit/findings.jsonl:31:{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
08-audit/findings.jsonl:33:{"fix":"The refusal writes an audit row with the reason.","id":"P02-W9","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-9 core.py:116 unhashable envelope unaudited","verdict":"Real"}
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 375ms:
     1  """pytest setup for the gate tests: put 03-pipelines and this folder on sys.path, keep the engine root clean."""
     2  from __future__ import annotations
     3  
     4  import os
     5  import sys
     6  from pathlib import Path
     7  
     8  HERE = Path(__file__).resolve().parent
     9  ENGINE = HERE.parents[1]
    10  for p in (ENGINE / "03-pipelines", HERE):
    11      if str(p) not in sys.path:
    12          sys.path.insert(0, str(p))
    13  
    14  os.environ.pop("ZS_ENGINE_ROOT", None)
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
     1  """From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
     2  HyperFrames project, render it, mux, then publish atomically.
     3  
     4  The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
     5  without footage and this module adds the footage layer and a lighter scrim to the built project (the template
     6  files stay as they are), then muxes the cut audio after the render.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import re
    12  import shutil
    13  import subprocess
    14  import sys
    15  from pathlib import Path
    16  
    17  from _lib import atomic
    18  from _lib.hashing import sha256_file
    19  from _lib.paths import engine_root
    20  
    21  from . import common as cm
    22  
    23  LOUD_I = -14.0
    24  LOUD_TP = -1.5
    25  PUSH = 0.16
    26  SCRIM = ('<div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
    27           'background:linear-gradient(180deg,rgba(5,5,5,.58) 0%,rgba(5,5,5,.62) 22%,rgba(5,5,5,.84) 30%,rgba(5,5,5,.9) 48%,'
    28           'rgba(5,5,5,.975) 52%,rgba(5,5,5,.975) 72%,rgba(5,5,5,.9) 100%)"></div>\n')
    29  # The caption band (y 1000-1380) is nearly opaque: brand violet text (#847dff, luminance 0.268) needs a background luminance of
    30  # 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).
    31  
    32  
    33  # ---- footage + audio -------------------------------------------------------------------------
    34  def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
    35      parts, labels = [], []
    36      for i, sg in enumerate(edl["segments"]):
    37          z = sg["zoom"]
    38          crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
    39          parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
    40                       f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
    41          labels.append(f"[v{i}]")
    42      # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    43      push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
    44              f"crop={cm.W}:{cm.H},setsar=1")
    45      parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    46      script = dst.with_suffix(".filter.txt")
    47      script.write_text(";\n".join(parts), encoding="utf-8")
    48      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
    49                 "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    50      script.unlink(missing_ok=True)
    51      return dst
    52  
    53  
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

 succeeded in 448ms:
     1  """Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
     2  
     3  Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
     4  reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
     5  --with pillow` child (see draw_worker.py).
     6  """
     7  from __future__ import annotations
     8  
     9  import array
    10  import glob
    11  import json
    12  import math
    13  import os
    14  import re
    15  import shutil
    16  import subprocess
    17  import wave
    18  from pathlib import Path
    19  
    20  from _lib import envsafe
    21  from _lib.hashing import sha256_file
    22  from _lib.paths import engine_root
    23  
    24  FPS = 30
    25  W, H = 1080, 1920
    26  HF = "hyperframes@0.9.70"
    27  SR = 48000
    28  
    29  
    30  class CutError(RuntimeError):
    31      """A pipeline step refused or failed. The message names the step and the number."""
    32  
    33  
    34  def day_tag(day: int | str) -> str:
    35      return f"{int(day):02d}"
    36  
    37  
    38  LANE_ENV = "ZS_CUT_LANE"
    39  DEFAULT_OUT = "acceptance-01"
    40  
    41  
    42  def lane() -> str | None:
    43      """The cut lane (`engine cut --lane NAME`, env ZS_CUT_LANE). None is the acceptance lane (the paths below as they
    44      always were). A named lane keeps real footage apart from the acceptance rehearsal: its raw files, renders and packs
    45      live under their own folder, so a real Day 1 never touches the rehearsal Day 1."""
    46      v = os.environ.get(LANE_ENV, "").strip()
    47      if not v or v == DEFAULT_OUT:
    48          return None
    49      if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", v):
    50          raise CutError(f"lane {v!r}: use lower-case letters, digits and dashes (at most 40)")
    51      return v
    52  
    53  
    54  PRIVATE_LANE = re.compile(r"real-footage(-[a-z0-9-]+)?")
    55  LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"
    56  
    57  
    58  def is_private_source(src_doc: dict) -> bool:
    59      """Every source that is not the synthetic rehearsal (phone footage, an assembly of phone clips, anything unknown) is a
    60      person's real recording: it never leaves this computer and never lands in a git-eligible lane."""
    61      return (src_doc or {}).get("kind") != "internal_rehearsal"
    62  
    63  
    64  def require_private_lane(what: str) -> str:
    65      """Real footage lives only in a `real-footage` lane, whose media .gitignore keeps out of git (proxies included)."""
    66      ln = lane()
    67      if not ln or not PRIVATE_LANE.fullmatch(ln):
    68          raise CutError(f"{what}: real footage goes only in a private lane: pass --lane real-footage (or real-footage-<name>); "
    69                         f"lane {ln or DEFAULT_OUT!r} is git-eligible")
    70      return ln
    71  
    72  
    73  class force_local_only:
    74      """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""
    75  
    76      def __enter__(self):
    77          self._old = os.environ.get(LOCAL_ONLY_ENV)
    78          os.environ[LOCAL_ONLY_ENV] = "1"
    79          return self
    80  
    81      def __exit__(self, *exc):
    82          if self._old is None:
    83              os.environ.pop(LOCAL_ONLY_ENV, None)
    84          else:
    85              os.environ[LOCAL_ONLY_ENV] = self._old
    86          return False
    87  
    88  
    89  def raw_dir(day, root: Path | None = None) -> Path:
    90      base = (root or engine_root()) / "assets" / "raw"
    91      ln = lane()
    92      return (base / ln if ln else base) / f"day-{day_tag(day)}"
    93  
    94  
    95  def work_dir(day, version: int, root: Path | None = None) -> Path:
    96      base = (root or engine_root()) / "assets" / "renders"
    97      ln = lane()
    98      return (base / ln if ln else base) / f"day-{day_tag(day)}" / f"v{version}"
    99  
   100  
   101  def pack_dir(day, version: int, root: Path | None = None) -> Path:
   102      return day_out_dir(day, root) / f"v{version}"
   103  
   104  
   105  def day_out_dir(day, root: Path | None = None) -> Path:
   106      return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"
   107  
   108  
   109  def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
   110      kw.setdefault("capture_output", True)
   111      kw.setdefault("text", True)
   112      r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
   113      if check and r.returncode != 0:
   114          raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
   115      return r
   116  
   117  
   118  def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
   119      return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
   120  
   121  
   122  def probe(path: str | Path) -> dict:
   123      r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
   124      if r.returncode != 0:
   125          raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
   126      return json.loads(r.stdout)
   127  
   128  
   129  def duration(path: str | Path) -> float:
   130      return float(probe(path)["format"]["duration"])
   131  
   132  
   133  def tool_versions() -> dict:
   134      out = {}
   135      for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
   136                             ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
   137                             ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
   138          r = sh(argv, timeout=30)
   139          m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
   140          out[name] = m.group(1) if m else "not found"
   141      real = os.path.realpath(shutil.which("whisper-cli") or "")
   142      m = re.search(r"whisper\.cpp/([^/]+)/", real)
   143      out["whisper-cli"] = m.group(1) if m else "not found"
   144      out["whisper-model"] = "large-v3-turbo"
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
   166          if len(out) + len(t) + 2 > limit:
   167              break
   168          out += t + ", "
   169      return out.rstrip(", ") + "."
   170  
   171  
   172  def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
   173      ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
   174      return dst
   175  
   176  
   177  def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
   178      """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
   179      workdir = workdir or wav.parent
   180      stem = workdir / (wav.stem + ".whisper")
   181      argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
   182              "-np", "-nt", "--dtw", "large.v3.turbo", "-sow", "-ml", "1"]
   183      if prompt:
   184          argv += ["--prompt", prompt]
   185      r = sh(argv, timeout=1800)
   186      js = Path(str(stem) + ".json")
   187      if r.returncode != 0 or not js.is_file():
   188          raise CutError(f"whisper-cli failed (exit {r.returncode}): {(r.stderr or '')[-300:]}")
   189      return parse_whisper_json(json.loads(js.read_text(encoding="utf-8")))
   190  
   191  
   192  def parse_whisper_json(d: dict) -> list[dict]:
   193      """One entry per word. The word's span is its first and last real token (the trailing '.' token is what
   194      whisper stretches over a pause, so it is left out)."""
   195      words: list[dict] = []
   196      for seg in d.get("transcription", []):
   197          toks = [t for t in seg.get("tokens", []) if not t["text"].startswith("[_")]
   198          text = seg.get("text", "").strip()
   199          if not text:
   200              continue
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/procs.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/manifest.json 1 115' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'source-footage|mp4|higgsfield|sha256|inputs|role|path' 07-outputs/acceptance-01/day01/v1/manifest.json 07-outputs/acceptance-01/product/manifest.json; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 311ms:
07-outputs/acceptance-01/day01/v1/manifest.json:6:  "final": "final-9x16.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:7:  "higgsfield": [],
07-outputs/acceptance-01/day01/v1/manifest.json:8:  "inputs": [
07-outputs/acceptance-01/day01/v1/manifest.json:11:      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:12:      "role": "source-footage",
07-outputs/acceptance-01/day01/v1/manifest.json:13:      "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
07-outputs/acceptance-01/day01/v1/manifest.json:17:      "path": "../../../../assets/raw/day-01/script.json",
07-outputs/acceptance-01/day01/v1/manifest.json:18:      "role": "script",
07-outputs/acceptance-01/day01/v1/manifest.json:19:      "sha256": "529406ea27d0c9318135c782163fa4ba0a52c8d4317098404d907e382931ed53"
07-outputs/acceptance-01/day01/v1/manifest.json:30:      "role": "take choice (or the score fallback, recorded in inputs.json)"
07-outputs/acceptance-01/day01/v1/manifest.json:34:      "role": "transcript and QC re-transcription"
07-outputs/acceptance-01/day01/v1/manifest.json:38:      "role": "sensitive-scan image check"
07-outputs/acceptance-01/day01/v1/manifest.json:44:      "path": "cut-sheet.md",
07-outputs/acceptance-01/day01/v1/manifest.json:45:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:46:      "sha256": "fcfa1ad04f77e88d328f8b8e578438f7c8cf06df9974c8820651e91b55cd1b0f"
07-outputs/acceptance-01/day01/v1/manifest.json:50:      "path": "edl.json",
07-outputs/acceptance-01/day01/v1/manifest.json:51:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:52:      "sha256": "609ba8f6b76db72fb5da8e9fb991efd96de431fc3a4b269d3d5f7b971b15874c"
07-outputs/acceptance-01/day01/v1/manifest.json:56:      "path": "qc.json",
07-outputs/acceptance-01/day01/v1/manifest.json:57:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:58:      "sha256": "b97dea1e7714e3c7ab08f024b6e3661aa05bae5054658046f5587b7c69b100cb"
07-outputs/acceptance-01/day01/v1/manifest.json:62:      "path": "judge.json",
07-outputs/acceptance-01/day01/v1/manifest.json:63:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:64:      "sha256": "a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff"
07-outputs/acceptance-01/day01/v1/manifest.json:68:      "path": "redactions.json",
07-outputs/acceptance-01/day01/v1/manifest.json:69:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:70:      "sha256": "52d27aabe2bbb573a31819e168ef6808f7827bc1bc4ba7167b6ba133025365e2"
07-outputs/acceptance-01/day01/v1/manifest.json:74:      "path": "rights.json",
07-outputs/acceptance-01/day01/v1/manifest.json:75:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:76:      "sha256": "1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"
07-outputs/acceptance-01/day01/v1/manifest.json:80:      "path": "cover.png",
07-outputs/acceptance-01/day01/v1/manifest.json:81:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:82:      "sha256": "da94c400b64887ca82bfe76885d230bc228ec55497225c0c4000a13a69bb7492"
07-outputs/acceptance-01/day01/v1/manifest.json:86:      "path": "proxy-480.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:87:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:88:      "sha256": "befd09d385d3449f7a9e54498d407ee09e1fb0a20773686e84b56d619f87cfc5"
07-outputs/acceptance-01/day01/v1/manifest.json:92:      "path": "captions.vtt",
07-outputs/acceptance-01/day01/v1/manifest.json:93:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:94:      "sha256": "39426604f94fa9defbcbed3b0848d4f1a34964b11458b3c5f7ef31d581e6597d"
07-outputs/acceptance-01/day01/v1/manifest.json:98:      "path": "caption-ig.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:99:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:100:      "sha256": "cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05"
07-outputs/acceptance-01/day01/v1/manifest.json:104:      "path": "caption-tiktok.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:105:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:106:      "sha256": "6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5"
07-outputs/acceptance-01/day01/v1/manifest.json:110:      "path": "post-checklist.md",
07-outputs/acceptance-01/day01/v1/manifest.json:111:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:112:      "sha256": "d34563401a70fec5d08dd682b4efa6c957194a9023ef4c02732ee95acd064828"
07-outputs/acceptance-01/day01/v1/manifest.json:116:      "path": "review.html",
07-outputs/acceptance-01/day01/v1/manifest.json:117:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:118:      "sha256": "c7eea48467a19e4bb04eb55e733df9279b41a2fddcec69507b80907d0928a0ab"
07-outputs/acceptance-01/day01/v1/manifest.json:122:      "path": "final-9x16.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:123:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:124:      "sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719"
07-outputs/acceptance-01/day01/v1/manifest.json:128:      "path": "original-excerpts-360.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:129:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:130:      "sha256": "36ea516c94cf140ba610cb05acbe193ead6e4b4d2b452977b760300db134dc2d"
07-outputs/acceptance-01/day01/v1/manifest.json:134:      "path": "excerpts.json",
07-outputs/acceptance-01/day01/v1/manifest.json:135:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:136:      "sha256": "792162b8baa8c9f5b2cc2444786765963e206c0f4ae3dd0a0e5ffe567e921c33"
07-outputs/acceptance-01/day01/v1/manifest.json:140:      "path": "caption-schedule.json",
07-outputs/acceptance-01/day01/v1/manifest.json:141:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:142:      "sha256": "1646ff9b26d2d5d8fa3d0cacb55acb9b0b0ba22086895ce6feca11edbe71664b"
07-outputs/acceptance-01/day01/v1/manifest.json:146:      "path": "blocks.json",
07-outputs/acceptance-01/day01/v1/manifest.json:147:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:148:      "sha256": "100dbcfba9a2339befeaec3d18f566ce08258fe9743509b8575f2436bd76e3e5"
07-outputs/acceptance-01/day01/v1/manifest.json:152:      "path": "render.json",
07-outputs/acceptance-01/day01/v1/manifest.json:153:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:154:      "sha256": "8b8598921d07426650c8f90d2b8d92911e7580df054583bc7763670c24070cbf"
07-outputs/acceptance-01/day01/v1/manifest.json:158:      "path": "inputs.json",
07-outputs/acceptance-01/day01/v1/manifest.json:159:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:160:      "sha256": "37c5f68d53b646f8ccfa8d72b34b7b028bc488c8239be7f8d72312c29246474a"
07-outputs/acceptance-01/day01/v1/manifest.json:164:      "path": "proof-shot.png",
07-outputs/acceptance-01/day01/v1/manifest.json:165:      "role": "pack-file",
07-outputs/acceptance-01/day01/v1/manifest.json:166:      "sha256": "eaeb78094670a80bb15ef0acb02c1ae8173a9e8d46956db41f4eb1d0252979fe"
07-outputs/acceptance-01/day01/v1/manifest.json:177:    "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
07-outputs/acceptance-01/day01/v1/manifest.json:184:    "sha256": "b97dea1e7714e3c7ab08f024b6e3661aa05bae5054658046f5587b7c69b100cb"
07-outputs/acceptance-01/day01/v1/manifest.json:188:    "inputs": [
07-outputs/acceptance-01/day01/v1/manifest.json:189:      "assets/raw/day-01/rehearsal-session.mp4",
07-outputs/acceptance-01/product/manifest.json:10:  "higgsfield": [
07-outputs/acceptance-01/product/manifest.json:22:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:24:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:29:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:31:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:36:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:38:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:42:  "inputs": [
07-outputs/acceptance-01/product/manifest.json:45:      "role": "b-roll",
07-outputs/acceptance-01/product/manifest.json:46:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74"
07-outputs/acceptance-01/product/manifest.json:50:      "path": "../../../05-brand/brand.json",
07-outputs/acceptance-01/product/manifest.json:51:      "role": "brand-tokens",
07-outputs/acceptance-01/product/manifest.json:52:      "sha256": "a5ba46e29020aaa18b80cddde499ed92b5ddfd39579dc28b15110f5b8707b06a"
07-outputs/acceptance-01/product/manifest.json:56:      "path": "../../../06-templates/video/product-v1/template.py",
07-outputs/acceptance-01/product/manifest.json:57:      "role": "template",
07-outputs/acceptance-01/product/manifest.json:58:      "sha256": "1d6a92f8d6655c71a90c71a443ef30895a5a9525b13f5e555931a6a1e9ec1962"
07-outputs/acceptance-01/product/manifest.json:62:      "path": "capture/receipts.json",
07-outputs/acceptance-01/product/manifest.json:63:      "role": "capture-receipts",
07-outputs/acceptance-01/product/manifest.json:64:      "sha256": "53abc35234b74b4db38688a02c8cde07f0134e8e8440d1ab94a0384078364567"
07-outputs/acceptance-01/product/manifest.json:76:      "path": "film-16x9.mp4",
07-outputs/acceptance-01/product/manifest.json:77:      "role": "film-16x9",
07-outputs/acceptance-01/product/manifest.json:78:      "sha256": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11"
07-outputs/acceptance-01/product/manifest.json:82:      "path": "proxy-16x9.mp4",
07-outputs/acceptance-01/product/manifest.json:83:      "role": "proxy-16x9",
07-outputs/acceptance-01/product/manifest.json:84:      "sha256": "b1a783dedf4d44f271d65d8ec1760c137399c3592fdbfc260b15c9d1d25dc159"
07-outputs/acceptance-01/product/manifest.json:88:      "path": "vertical-9x16.mp4",
07-outputs/acceptance-01/product/manifest.json:89:      "role": "film-9x16",
07-outputs/acceptance-01/product/manifest.json:90:      "sha256": "0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44"
07-outputs/acceptance-01/product/manifest.json:94:      "path": "proxy-9x16.mp4",
07-outputs/acceptance-01/product/manifest.json:95:      "role": "proxy-9x16",
07-outputs/acceptance-01/product/manifest.json:96:      "sha256": "c2710d49d0df2765934f49171e0c79e6192bc8bc8ebc1c02df8bf2b68ee58871"
07-outputs/acceptance-01/product/manifest.json:100:      "path": "film-1x1.mp4",
07-outputs/acceptance-01/product/manifest.json:101:      "role": "film-1x1",
07-outputs/acceptance-01/product/manifest.json:102:      "sha256": "f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d"
07-outputs/acceptance-01/product/manifest.json:106:      "path": "proxy-1x1.mp4",
07-outputs/acceptance-01/product/manifest.json:107:      "role": "proxy-1x1",
07-outputs/acceptance-01/product/manifest.json:108:      "sha256": "5683bb83a2ad93f2605211e2e7b5e733751aad653d4a93f8f93d84e778b4b8f6"
07-outputs/acceptance-01/product/manifest.json:112:      "path": "scenes.json",
07-outputs/acceptance-01/product/manifest.json:113:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:114:      "sha256": "a78d51ce043cd89de6739d02949f05ed79bac89479fbca7e647860f3ebf06ddb"
07-outputs/acceptance-01/product/manifest.json:118:      "path": "fidelity.md",
07-outputs/acceptance-01/product/manifest.json:119:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:120:      "sha256": "c0a64589d9f71c9a5297fea299f3ec6c9a3fe5930249f1866813dd678951b9ab"
07-outputs/acceptance-01/product/manifest.json:124:      "path": "claims.md",
07-outputs/acceptance-01/product/manifest.json:125:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:126:      "sha256": "730f7b967e12934cd0571b483dcdfdcfeaa0857d016642e7e43b208e86bf9c90"
07-outputs/acceptance-01/product/manifest.json:130:      "path": "rights.json",
07-outputs/acceptance-01/product/manifest.json:131:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:132:      "sha256": "0aa658e4d3354eb9fa5faea508dbff6bc01f4d7062c294a3838f74ffc3d979ca"
07-outputs/acceptance-01/product/manifest.json:136:      "path": "HUMAN-needed.json",
07-outputs/acceptance-01/product/manifest.json:137:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:138:      "sha256": "3b5379066482c29c856a6225904280be2df2745705f39c52ac97aff4614cde51"
07-outputs/acceptance-01/product/manifest.json:142:      "path": "jev.json",
07-outputs/acceptance-01/product/manifest.json:143:      "role": "support",
07-outputs/acceptance-01/product/manifest.json:144:      "sha256": "f4e2eacad1cd7e99d557c17807ce67171bfbf8b4dee69178d18f7178321d9730"
07-outputs/acceptance-01/product/manifest.json:159:    "inputs": [
07-outputs/acceptance-01/product/manifest.json:165:      "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)"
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

 succeeded in 548ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/_lib/procs.py'
     1  {
     2    "ai_generated": true,
     3    "approval_ref": null,
     4    "content_digest": "b8fe22c4addd65b429c7870de11341cab43e15ab274ba6f20f26f599d0e6432c",
     5    "created_at": "2026-11-19T22:20:30Z",
     6    "final": "final-9x16.mp4",
     7    "higgsfield": [],
     8    "inputs": [
     9      {
    10        "bytes": 84964612,
    11        "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
    12        "role": "source-footage",
    13        "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
    14      },
    15      {
    16        "bytes": 1654,
    17        "path": "../../../../assets/raw/day-01/script.json",
    18        "role": "script",
    19        "sha256": "529406ea27d0c9318135c782163fa4ba0a52c8d4317098404d907e382931ed53"
    20      }
    21    ],
    22    "internal_rehearsal": true,
    23    "judge": {
    24      "file": "judge.json",
    25      "status": "partial"
    26    },
    27    "models": [
    28      {
    29        "model": "claude-opus-5-5",
    30        "role": "take choice (or the score fallback, recorded in inputs.json)"
    31      },
    32      {
    33        "model": "whisper-cli large-v3-turbo",
    34        "role": "transcript and QC re-transcription"
    35      },
    36      {
    37        "model": "jev-latest",
    38        "role": "sensitive-scan image check"
    39      }
    40    ],
    41    "outputs": [
    42      {
    43        "bytes": 7173,
    44        "path": "cut-sheet.md",
    45        "role": "pack-file",
    46        "sha256": "fcfa1ad04f77e88d328f8b8e578438f7c8cf06df9974c8820651e91b55cd1b0f"
    47      },
    48      {
    49        "bytes": 22065,
    50        "path": "edl.json",
    51        "role": "pack-file",
    52        "sha256": "609ba8f6b76db72fb5da8e9fb991efd96de431fc3a4b269d3d5f7b971b15874c"
    53      },
    54      {
    55        "bytes": 38599,
    56        "path": "qc.json",
    57        "role": "pack-file",
    58        "sha256": "b97dea1e7714e3c7ab08f024b6e3661aa05bae5054658046f5587b7c69b100cb"
    59      },
    60      {
    61        "bytes": 438,
    62        "path": "judge.json",
    63        "role": "pack-file",
    64        "sha256": "a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff"
    65      },
    66      {
    67        "bytes": 1314,
    68        "path": "redactions.json",
    69        "role": "pack-file",
    70        "sha256": "52d27aabe2bbb573a31819e168ef6808f7827bc1bc4ba7167b6ba133025365e2"
    71      },
    72      {
    73        "bytes": 575,
    74        "path": "rights.json",
    75        "role": "pack-file",
    76        "sha256": "1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"
    77      },
    78      {
    79        "bytes": 776454,
    80        "path": "cover.png",
    81        "role": "pack-file",
    82        "sha256": "da94c400b64887ca82bfe76885d230bc228ec55497225c0c4000a13a69bb7492"
    83      },
    84      {
    85        "bytes": 1696912,
    86        "path": "proxy-480.mp4",
    87        "role": "pack-file",
    88        "sha256": "befd09d385d3449f7a9e54498d407ee09e1fb0a20773686e84b56d619f87cfc5"
    89      },
    90      {
    91        "bytes": 1018,
    92        "path": "captions.vtt",
    93        "role": "pack-file",
    94        "sha256": "39426604f94fa9defbcbed3b0848d4f1a34964b11458b3c5f7ef31d581e6597d"
    95      },
    96      {
    97        "bytes": 195,
    98        "path": "caption-ig.txt",
    99        "role": "pack-file",
   100        "sha256": "cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05"
   101      },
   102      {
   103        "bytes": 109,
   104        "path": "caption-tiktok.txt",
   105        "role": "pack-file",
   106        "sha256": "6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5"
   107      },
   108      {
   109        "bytes": 1752,
   110        "path": "post-checklist.md",
   111        "role": "pack-file",
   112        "sha256": "d34563401a70fec5d08dd682b4efa6c957194a9023ef4c02732ee95acd064828"
   113      },
   114      {
   115        "bytes": 217243,

codex
The sandbox blocked writing a test log under `/tmp`, so the regression suite has not run. I’ll verify the suspect branches with an in-memory harness, keeping repository reads behind the masking reader.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import hashlib, subprocess, sys, types
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
numbered = subprocess.check_output([sys.executable, '\\''-B'\\'', reader, '\\''08-audit/checks/HG6.py'\\''], text=True)
source = '\\''\\n'\\''.join(line[8:] for line in numbered.splitlines())
assert '\\''[masked:'\\'' not in source
verify = types.ModuleType('\\''verify'\\'')
verify.checklib = types.SimpleNamespace()
verify.daylib = types.SimpleNamespace()
sys.modules['\\''verify'\\''] = verify
ns = {}
exec(compile(source, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), ns)
root = Path('\\''/private/tmp/hg6-in-memory'\\'')
out = root / '\\''07-outputs/acceptance-01'\\''
g = root / '\\''assets/generated/extra'\\''
gclip = g / '\\''clip.mp4'\\''
pack = out / '\\''extra'\\''
output = pack / '\\''final.mp4'\\''
raw = root / '\\''assets/raw/recording/source.mp4'\\''
jobref = {'\\''job_id'\\'': '\\''job-local'\\'', '\\''credits'\\'': 4.5, '\\''prompt'\\'': '\\''abstract light'\\''}
docs = {
 g / '\\''job.json'\\'': {'\\''id'\\'': '\\''job-local'\\'', '\\''params'\\'': {'\\''prompt'\\'': '\\''abstract light'\\''}},
 g / '\\''intent.json'\\'': dict(jobref, clip_sha256='\\''generated-bytes'\\'', prompt_sha256=hashlib.sha256(b'\\''abstract light'\\'').hexdigest()),
 out / '\\''product/manifest.json'\\'': {'\\''higgsfield'\\'': [jobref]},
 pack / '\\''manifest.json'\\'': {'\\''inputs'\\'': [{'\\''role'\\'': '\\''source-footage'\\'', '\\''path'\\'': str(raw), '\\''sha256'\\'': '\\''recorded-bytes'\\''}], '\\''outputs'\\'': [{'\\''path'\\'': output.name, '\\''sha256'\\'': '\\''output-bytes'\\''}]},
 raw.parent / '\\''source.json'\\'': {'\\''file'\\'': raw.name, '\\''sha256'\\'': '\\''recorded-bytes'\\''},
}
hashes = {gclip: '\\''generated-bytes'\\'', raw: '\\''recorded-bytes'\\'', output: '\\''output-bytes'\\''}
class Ctx:
 O = out
 def __init__(self): self.root = root
 def json(self, p, default=None): return docs.get(Path(p), default)
 def sha(self, p): return hashes.get(Path(p))
 def rel(self, p): return str(Path(p).relative_to(root))
ctx = Ctx()
def rglob(p, pattern):
 if p == out:
  return iter([q for q in docs if q.name == '\\''manifest.json'\\'']) if pattern == '\\''manifest.json'\\'' else iter([output])
 return iter([])
def evaluate(output_frames):
 ns['\\''video_digest'\\''] = lambda c, p: {'\\''generated-bytes'\\'': (64, 64, '\\''generated-frames'\\''), '\\''recorded-bytes'\\'': (64, 64, '\\''recorded-frames'\\''), '\\''output-bytes'\\'': output_frames}[c.sha(p)]
 with patch.object(Path, '\\''rglob'\\'', rglob), patch.object(Path, '\\''is_file'\\'', lambda p: p in docs or p in hashes):
  return ns['\\''job_part'\\''](ctx, [g])
copy = evaluate((64, 64, '\\''recorded-frames'\\''))
edit = evaluate((128, 128, '\\''edited-recorded-frames'\\''))
print('\\''COPY_RECORDED_OUTPUT_ACCEPTED'\\'', copy[1])
print('\\''EDITED_RECORDED_OUTPUT_ACCEPTED'\\'', edit[1])
print('\\''EDITED_REJECTION'\\'', edit[2])
print('\\''MEDIA_BOUNDARY'\\'', '\\''mocked; branch logic executed from masked source; no filesystem writes'\\'')
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 497ms:
COPY_RECORDED_OUTPUT_ACCEPTED True
EDITED_RECORDED_OUTPUT_ACCEPTED False
EDITED_REJECTION 1 records (1 shipped); invalid ['07-outputs/acceptance-01/extra/final.mp4: shipped video lacks a hashed output and byte/decoded identity with a verified source/job; edited video needs independent replay']
MEDIA_BOUNDARY mocked; branch logic executed from masked source; no filesystem writes

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'generated|b-roll|synthetic|product UI|screen' 01-plan/SPEC.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py 1 31; ls -la 03-pipelines/_lib; ls -la 03-pipelines/product" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6.py|H[Gg]6.*(tracked|open)|edited video|video lineage|generated.*text|generated.*still' 08-audit/findings.jsonl; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'apng|m2ts|mime|VIDEO|IMAGE|MEDIA|suffix' 08-audit/checks/HG5.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 388ms:
08-audit/findings.jsonl:116:{"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (inje
08-audit/findings.jsonl:275:{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/checks/HG5.py:9:MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv",
08-audit/checks/HG5.py:125:        if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
08-audit/checks/HG5.py:127:        if p.suffix.lower() in MEDIA | POST_TEXT:
08-audit/checks/HG5.py:129:        elif p.suffix.lower() not in INTERNAL_DATA:
08-audit/checks/HG5.py:166:            if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):

 succeeded in 554ms:
01-plan/SPEC.md:35:| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. No credit cap (removed in the grill, ZAB-20, 2026-11-17): Higgsfield runs only when Devin asks, and the spend gate 
01-plan/SPEC.md:106:- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:120:- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
01-plan/SPEC.md:131:| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
01-plan/SPEC.md:172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
01-plan/SPEC.md:184:| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Only when Devin asks (his SPEND approval). No credit cap. |
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A ca
01-plan/SPEC.md:230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
01-plan/SPEC.md:238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-
01-plan/SPEC.md:240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep n
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:294:| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
01-plan/SPEC.md:300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screen
01-plan/SPEC.md:383:| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
01-plan/SPEC.md:440:4. No generated product UI.
01-plan/SPEC.md:466:| 10 | Analytics access is late | CSV exports and screenshots carry the first weeks. |
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
01-plan/SPEC.md:494:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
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
total 368
drwxr-xr-x@ 21 zero-suminc.  staff    672 Nov 19 22:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   1246 Nov 19 03:00 __init__.py
drwxr-xr-x@ 41 zero-suminc.  staff   1312 Nov 19 23:03 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5925 Nov 19 02:39 assets.py
-rw-r--r--@  1 zero-suminc.  staff   2607 Nov 19 02:33 atomic.py
-rw-r--r--@  1 zero-suminc.  staff   8185 Nov 19 22:51 budget.py
-rw-r--r--@  1 zero-suminc.  staff  16605 Nov 19 22:49 builtin_cli.py
-rw-r--r--@  1 zero-suminc.  staff  21625 Nov 19 02:57 data.py
-rw-r--r--@  1 zero-suminc.  staff   5518 Nov 19 02:57 db.py
-rw-r--r--@  1 zero-suminc.  staff   7217 Nov 19 14:00 envsafe.py
-rw-r--r--@  1 zero-suminc.  staff  18405 Nov 19 22:52 footage.py
-rw-r--r--@  1 zero-suminc.  staff    832 Nov 19 02:33 hashing.py
-rw-r--r--@  1 zero-suminc.  staff  10371 Nov 19 02:57 manifest.py
-rw-r--r--@  1 zero-suminc.  staff  17378 Nov 19 21:30 models.py
-rw-r--r--@  1 zero-suminc.  staff   1235 Nov 19 02:33 paths.py
-rw-r--r--@  1 zero-suminc.  staff   5433 Nov 19 04:14 runlog.py
-rw-r--r--@  1 zero-suminc.  staff  13291 Nov 19 22:58 schema.py
-rw-r--r--@  1 zero-suminc.  staff   6141 Nov 19 04:14 secrets_scan.py
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 22:51 tests
-rw-r--r--@  1 zero-suminc.  staff   4574 Nov 19 02:56 versions.py
total 456
drwxr-xr-x@ 23 zero-suminc.  staff    736 Nov 19 14:01 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   5761 Nov 19 15:07 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 07:29 __init__.py
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 19 22:50 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  17334 Nov 19 08:54 build.py
-rw-r--r--@  1 zero-suminc.  staff  15204 Nov 19 08:35 capture.py
-rw-r--r--@  1 zero-suminc.  staff  22911 Nov 19 08:32 checks.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 14:44 claimcheck.py
-rw-r--r--@  1 zero-suminc.  staff  10866 Nov 19 14:27 claims.py
-rw-r--r--@  1 zero-suminc.  staff   6480 Nov 19 14:01 cli.py
-rw-r--r--@  1 zero-suminc.  staff    209 Nov 19 08:35 demo-origins.json
-rw-r--r--@  1 zero-suminc.  staff  14196 Nov 19 14:23 fidelity.py
-rw-r--r--@  1 zero-suminc.  staff   4018 Nov 19 07:50 footage.py
-rw-r--r--@  1 zero-suminc.  staff  17497 Nov 19 08:39 jevcheck.py
-rw-r--r--@  1 zero-suminc.  staff   6102 Nov 19 07:42 music.py
-rw-r--r--@  1 zero-suminc.  staff   9942 Nov 19 14:31 plan.py
-rw-r--r--@  1 zero-suminc.  staff   3017 Nov 19 08:32 procs.py
-rw-r--r--@  1 zero-suminc.  staff  17115 Nov 19 08:40 qc.py
-rw-r--r--@  1 zero-suminc.  staff   6667 Nov 19 08:48 render.py
-rw-r--r--@  1 zero-suminc.  staff   9227 Nov 19 08:48 revise.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 14:47 tests
-rw-r--r--@  1 zero-suminc.  staff   9253 Nov 19 08:51 tick.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/procs.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 1 30; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 115 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/SPEC.md 28 45; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/SPEC.md 242 248; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 316 344' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 374ms:
    28  
    29  ### 1.1 Settled by agreement
    30  
    31  | # | Decision |
    32  |---|---|
    33  | 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
    34  | 2 | Captions and motion graphics render in HyperFrames 0.9.70 only. The local ffmpeg has no `ass`, `subtitles` or `drawtext` filter (tested). |
    35  | 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
    36  | 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
    37  | 5 | JSONL files are the durable record. SQLite is a disposable index. |
    38  | 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
    39  | 7 | OpenMausBot (MausBot) owns the jobs, handoffs, schedules and owner talk; the engine (`bin/engine`) is its toolbox. The operating contract is `09-mausbot/WORKFLOW.md`. The approval gate stays the Slack thread reply (`engine gate`); a bot's word is never an approval. Plane stays the inbox of record. (Changed 2026-11-20 after the Sol audit: the earlier "not on the critical path" line was a misread of the owner's ask.) |
    40  | 8 | Paid ads, AI-avatar UGC, hosted warehouse, automated outreach, a new canvas implementation are out. |
    41  | 9 | Kimi K3 has a role but is inactive (balance suspended). Nobody recharges it without Devin. |
    42  | 10 | Paper MCP may be used for our own design work. Never inside the canvas product (ToS). |
    43  | 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
    44  
    45  ### 1.2 Conflicts resolved
   242  Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
   243  
   244  **P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
   245  
   246  **P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
   247  
   248  **P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
   316  def generated(ctx):
   317      base = ctx.path("assets/generated")
   318      candidates = {p.parent for name in ("job.json", "intent.json", "weekly-cap.json", "clip.mp4") for p in base.rglob(name)}
   319      result = []
   320      for g in sorted(candidates):
   321          clip = g / "clip.mp4"
   322          man = ctx.json(g / "manifest.json", {}) or {}
   323          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   324              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   325          staged = False
   326          if not marked and ctx.sha(clip):
   327              for pack in clip.parents:
   328                  if pack != base and base not in pack.parents:
   329                      break
   330                  try:
   331                      man = ctx.json(pack / "manifest.json", {}) or {}
   332                      if pack == g and (g / "source.json").is_file():
   333                          man = {"inputs": [{"role": "source-footage", "path": "clip.mp4", "sha256": ctx.sha(clip)}]}
   334                      src, doc = _source(ctx, pack, man)
   335                      staged = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   336                                and ctx.sha(src) == ctx.sha(clip)
   337                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   338                  except (ValueError, OSError, TypeError):
   339                      continue
   340                  if staged:
   341                      break
   342          if not staged:
   343              result.append(g)
   344      return result

 succeeded in 395ms:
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
    79  def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    80      return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]
    81  
    82  
    83  def run_bytes(argv, **kw):
    84      """Like run() but returns stdout as bytes (raw frames)."""
    85      kw.pop("text", None)
    86      return _run(argv, envsafe.tool_env(), text=False, **kw).stdout
     1  """HG5: a rights line on every shipped asset. Walks every file under ctx.O that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
     2  and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3  inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4  and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5  import re
     6  from pathlib import Path
     7  
     8  O = "07-outputs/acceptance-01"
     9  MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv",
    10           ".m4a", ".mp3", ".wav", ".aac", ".flac", ".ogg", ".oga", ".opus", ".aiff",
    11           ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff",
    12           ".pdf", ".docx", ".pptx", ".xlsx", ".zip"}
    13  # text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
    14  POST_TEXT = {".eml", ".html", ".htm", ".xhtml", ".json", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md", ".markdown", ".csv", ".tsv", ".rtf"}
    15  INTERNAL_DATA = {".jsonl", ".fp"}  # ledgers and pipeline fingerprints
    16  # Exact internal report paths, schema markers and complete top-level fields.
    17  INTERNAL_JSON = {
    18      "manifest.json": ("review-manifest-v1", "schema acceptance base phase o_digest file_count files evidence note"),
    19      "calendar.json": ("calendar-v1.0.0", "version built_for first_day last_day go_live soft_launch target_hours_per_week rows weeks"),
    20      "day01/approval-demo.json": ("approval-demo-v1", "schema day store v1_digest v2_digest digests_differ steps changed_fields v1_approval_allows_v1 v1_approval_fails_on_v2 tick_steps tick_follows_ledger_only note"),
    21      "day01/human-open.json": ("human-open-v1", "schema day packs items note"),
    22      "day01/recovery-test.json": ("recovery-test-v1", "schema day version ok after_kill replay edl_replay"),
    23      "day01/seeded-tests.json": ("seeded-tests-v1", "schema day pack ran_at tests all_caught"),
    24      **{f"day01/change-request-v{v}.json": ("change-request-v1", "schema from_version to_version note resolved wall_s limit_s within_limit v1_unchanged v1_manifest_sha256 v2_manifest_sha256") for v in (2, 3)},
    25  }
    26  # internal review pages that are never posted (the per-version review page and the top-level planning calendar)
    27  INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
    28  FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    29  ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|distribution)"
    30  PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
   115      for p in sorted(base.rglob("*")):
   116          if p.is_symlink() and p.is_dir():
   117              directory_links.append(p.relative_to(ctx.root).as_posix())
   118              continue
   119          if not p.is_file() or p.name == ".DS_Store":
   120              continue
   121          rel = p.relative_to(ctx.root).as_posix()
   122          relb = p.relative_to(base)
   123          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   124              continue
   125          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   126              continue
   127          if p.suffix.lower() in MEDIA | POST_TEXT:
   128              files.append((p, rel))
   129          elif p.suffix.lower() not in INTERNAL_DATA:
   130              unclassified.append(rel)
   131      excluded = [r for r in ev if ctx.path(r).is_file()]
   132      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   133      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
   134      rights_by_dir = {}
   135      uncovered = []
   136      for p, rel in files:
   137          d = p.parent
   138          found = None
   139          while True:
   140              rj = d / "rights.json"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/paths.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'Shared\\(|root =|resolve\\(|def run' 03-pipelines/verify/runner.py 03-pipelines/verify/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'from pathlib import Path; root=Path.cwd(); asset=root/\"assets/generated/broll-01/clip.mp4\"; print(\"ASSETS_IS_SYMLINK\", (root/\"assets\").is_symlink()); print(\"CURRENT_ASSET_EXISTS\", asset.is_file()); print(\"LEXICAL_ENGINE_CONTAINMENT\", root in asset.parents); print(\"RESOLVED_ENGINE_CONTAINMENT\", root.resolve() in asset.resolve().parents)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ASSETS_IS_SYMLINK True
CURRENT_ASSET_EXISTS True
LEXICAL_ENGINE_CONTAINMENT True
RESOLVED_ENGINE_CONTAINMENT False

 succeeded in 170ms:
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
03-pipelines/verify/runner.py:48:    root = Path(root)
03-pipelines/verify/runner.py:84:    def run(cx):
03-pipelines/verify/runner.py:104:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:105:    root = shared.root
03-pipelines/verify/runner.py:307:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:311:    root = Path(root)
03-pipelines/verify/runner.py:313:    prev_root = os.environ.get("ZS_ENGINE_ROOT")
03-pipelines/verify/runner.py:320:    shared = ctxmod.Shared(root, run_id, name)
03-pipelines/verify/cli.py:163:    root = _root()

codex
The in-memory check confirms that a hashed source copy passes while a legitimate edited version fails. I also confirmed that the current `assets` symlink fails HG6’s resolved-path check. I’m finishing the inventory review before hashing the file.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import fnmatch, subprocess, sys, types
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
lines = subprocess.check_output([sys.executable, '\\''-B'\\'', reader, '\\''08-audit/checks/HG6.py'\\''], text=True).splitlines()
source = '\\''\\n'\\''.join(ln[8:] for ln in lines)
assert '\\''[masked:'\\'' not in source
verify = types.ModuleType('\\''verify'\\'')
verify.checklib = types.SimpleNamespace()
verify.daylib = types.SimpleNamespace()
sys.modules['\\''verify'\\''] = verify
ns = {}
exec(compile(source, '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), ns)
root = Path('\\''/private/tmp/hg6-inventory-in-memory'\\'')
base = root / '\\''assets/generated'\\''
folder = base / '\\''extra'\\''
clip = folder / '\\''take.webm'\\''
manifest = folder / '\\''manifest.json'\\''
files = {clip, manifest}
docs = {manifest: {'\\''ai_generated'\\'': True}}
class Ctx:
 def path(self, p): return root / p
 def json(self, p, default=None): return docs.get(Path(p), default)
 def sha(self, p): return '\\''video-hash'\\'' if p == clip else None
ctx = Ctx()
def rglob(p, pattern): return iter(f for f in files if p in f.parents and fnmatch.fnmatch(f.name, pattern))
with patch.object(Path, '\\''rglob'\\'', rglob), patch.object(Path, '\\''is_file'\\'', lambda p: p in files):
 result = ns['\\''generated'\\''](ctx)
 print('\\''EXPLICITLY_GENERATED_VIDEO_WITHOUT_JOB_IS_DISCOVERED'\\'', folder in result)
 print('\\''FOUND_GENERATION_FOLDERS'\\'', len(result))
 print('\\''BOUNDARY'\\'', '\\''virtual filesystem only; actual scanner function; no filesystem writes'\\'')
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 639ms:
EXPLICITLY_GENERATED_VIDEO_WITHOUT_JOB_IS_DISCOVERED False
FOUND_GENERATION_FOLDERS 0
BOUNDARY virtual filesystem only; actual scanner function; no filesystem writes

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
f5b989839f741582ac861e3458d3ebb3b733996116825edd84031b92864099c2  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:318]: A generated `take.webm` with `manifest.json` declaring `ai_generated: true`, but no job/intent/cap records, is never discovered; its missing job ID, cost and prompt cannot fail HG6. Fix: inventory all video assets and generation manifests regardless of filename.
- BLOCK [08-audit/checks/HG6.py:525]: Valid cuts, resized proxies and captioned films fail because lineage requires complete byte or decoded-frame identity with an unedited source. Fix: independently replay the declared edit/render transformations and compare the delivered video.
- BLOCK [08-audit/checks/HG6.py:489]: This worktree’s existing `assets` symlink resolves outside `ctx.root`, so valid hashed footage and generated inputs are rejected as outside the engine. Fix: validate containment against the configured assets root while retaining hash checks.

TOKEN 08-audit/checks/HG6.py@f5b989839f741582
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
138,963
- BLOCK [08-audit/checks/HG6.py:318]: A generated `take.webm` with `manifest.json` declaring `ai_generated: true`, but no job/intent/cap records, is never discovered; its missing job ID, cost and prompt cannot fail HG6. Fix: inventory all video assets and generation manifests regardless of filename.
- BLOCK [08-audit/checks/HG6.py:525]: Valid cuts, resized proxies and captioned films fail because lineage requires complete byte or decoded-frame identity with an unedited source. Fix: independently replay the declared edit/render transformations and compare the delivered video.
- BLOCK [08-audit/checks/HG6.py:489]: This worktree’s existing `assets` symlink resolves outside `ctx.root`, so valid hashed footage and generated inputs are rejected as outside the engine. Fix: validate containment against the configured assets root while retaining hash checks.

TOKEN 08-audit/checks/HG6.py@f5b989839f741582
VERDICT: FINDINGS
