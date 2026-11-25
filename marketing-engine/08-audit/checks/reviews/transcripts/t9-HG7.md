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
session id: 01a1f9c1-ce42-70f3-80b4-2bfa95f49d8e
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
I’ll compare HG7 with the rubric and framework, check the tracked findings, and verify any defect using the masking reader.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'pwd; ls -la; ls -la ..; ls -la /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 187ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'zs-agent-business|HG7|Marketing Engine' /Users/zero-suminc./.codex/memories/MEMORY.md; cat /Users/zero-suminc./.codex/skills/.system/../..//plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
name: using-superpowers
description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
---

<SUBAGENT-STOP>
If you were dispatched as a subagent to execute a specific task, ignore this skill.
</SUBAGENT-STOP>

<EXTREMELY-IMPORTANT>
If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.

IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.

This is not negotiable. You cannot rationalize your way out of this.
</EXTREMELY-IMPORTANT>

## The Rule

**Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.

**Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.

Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.

## Skill Priority

When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.

- "Let's build X" → superpowers:brainstorming first, then implementation skills.
- "Fix this bug" → superpowers:systematic-debugging first, then domain skills.

## Red Flags

These thoughts mean STOP—you're rationalizing:

| Thought | Reality |
|---------|---------|
| "This is just a simple question" | Questions are tasks. Check for skills. |
| "I need more context first" | Skill check comes BEFORE clarifying questions. |
| "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
| "I can check git/files quickly" | Files lack conversation context. Check for skills. |
| "Let me gather information first" | Skills tell you HOW to gather information. |
| "This doesn't need a formal skill" | If a skill exists, use it. |
| "I remember this skill" | Skills evolve. Read current version. |
| "This doesn't count as a task" | Action = task. Check for skills. |
| "The skill is overkill" | Simple things become complex. Use it. |
| "I'll just do this one thing first" | Check BEFORE doing anything. |
| "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
| "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |

## Platform Adaptation

If your harness appears here, read its reference file for special instructions:

- Claude Code: `references/claude-code-tools.md`
- Codex: `references/codex-tools.md`
- Pi: `references/pi-tools.md`
- Antigravity: `references/antigravity-tools.md`
- Hermes Agent: `references/hermes-tools.md`
- Muse: `references/muse-tools.md`

## User Instructions

User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|HG-7|secrets|credential' 01-plan/RUBRIC.md 08-audit/findings.jsonl; ls -la 03-pipelines/verify; ls -la 08-audit; ls -la 03-pipelines" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 187ms:
---
name: karpathy-guidelines
description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
license: MIT
---

# Karpathy Guidelines

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.
---
name: typesafe-jev
description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
version: 1.3.0
author: codex
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [jev, typesafe, decisions, evidence]
    related_skills: [zs-credential-access]
  zs:
    tier: [codex, claude-code, gemini]
    lane: curated
    origin: agent-created
    provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
    crafted: true
---

# TypeSafe Jev

Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.

**Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).

Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.

## When to use

Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).

Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.

## When not to use

Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.

## Connected tools

In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.

The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.

## Shape the judgment

1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.

For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.

Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.

Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.

## Local helpers (2026-10-12)

All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.

- `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
- Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
- `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
- `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
- `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.

## Authority / scope boundary

Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.

## Completion criterion

Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.

## Verification

For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.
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

 succeeded in 325ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of shipped text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import mimetypes
     7  import re
     8  import shutil
     9  import sys
    10  from concurrent.futures import ThreadPoolExecutor
    11  from email import policy
    12  from email.parser import Parser
    13  from hashlib import file_digest
    14  from html import unescape
    15  from html.parser import HTMLParser
    16  from time import monotonic
    17  from types import ModuleType, SimpleNamespace
    18  from unicodedata import normalize
    19  from urllib.parse import quote, unquote, urlsplit
    20  
    21  from verify import checklib, daylib
    22  from verify.ctx import Cmd
    23  
    24  
    25  # Name, price and withheld-name rule tests that must each run and pass.
    26  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    27                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    28                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    29  
    30  TESS = "/opt/homebrew/bin/tesseract"
    31  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    32  IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
    33  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    34  TEXT = {".txt", ".md", ".markdown", ".html", ".htm", ".xhtml", ".eml", ".vtt", ".srt", ".csv", ".tsv", ".xml", ".jsonld", ".svg", ".rtf"}
    35  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    36  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    37  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    38  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen|chf)"
    39  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?|times?|rounds?)"
    40  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    41  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    42  # Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
    43  _LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
    44  _LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
    45  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    46  _TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
    47  _OFFER = r"(?:(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    48  PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    49                     rf"\b(?:prices?|pricing|fees?|charges?|costs?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    50                     rf"\b{_BILLING}\b(?:[ \t]+(?:is|are|of|at|from|for|starts?|starting|just|only))*[ \t]*[:=]?[ \t]*(?:\r?\n[ \t]*)?"
    51                     rf"(?:(?:{_CURRENCY}|(?-i:[A-Z]{{3}}))[ \t]*)?(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    52                     rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    53                     rf"\bit(?:['’]s|\s+is)\s+{_LABEL_RATE}|"
    54                     rf"\b{_RATE}\s+{_BILLING}\b|\b{_AMOUNT}\s*/\s*{_LABEL_PERIOD}\b|"
    55                     rf"(?:^|(?<=[.!?;:(]))[ \t]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})", re.I | re.M)
    56  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    57  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    58  FONT = "/System/Library/Fonts/Helvetica.ttc"
    59  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    60  
    61  
    62  class BoundedCtx:
    63      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    64      def __init__(self, ctx, seconds=1000):
    65          self.ctx, self.until = ctx, monotonic() + seconds
    66  
    67      def __getattr__(self, name):
    68          return getattr(self.ctx, name)
    69  
    70      def sh(self, argv, **kw):
    71          remaining = self.until - monotonic()
    72          if remaining <= 0:
    73              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    74              self.ctx.commands.append(c.record())
    75              return c
    76          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    77          return self.ctx.sh(argv, **kw)
    78  
    79  
    80  def ocr_images(ctx, imgs, cache):
    81      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    82      keys, todo = [], {}
    83      for label, path in imgs:
    84          with path.open("rb") as f:
    85              key = file_digest(f, "sha256").digest()
    86          keys.append((label, key))
    87          if key not in cache:
    88              todo.setdefault(key, path)
    89  
    90      def ocr(item):
    91          key, path = item
    92          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    93          return key, (c.ok, c.out if c.ok else "")
    94      with ThreadPoolExecutor(max_workers=8) as ex:
    95          cache.update(ex.map(ocr, todo.items()))
    96      return [(label, *cache[key]) for label, key in keys]
    97  
    98  
    99  def bounded_gate(ctx, production):
   100      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
   101      gate = ModuleType("hg7_planted")
   102      gate.__file__ = production.__file__
   103      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
   104  
   105      def sh(argv, **kw):
   106          c = ctx.sh(argv, timeout=60, cache=False)
   107          if not c.ok:
   108              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
   109          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
   110      gate.subprocess = SimpleNamespace(run=sh)
   111      return gate
   112  
   113  
   114  def norm(s):
   115      return re.sub(r"[^a-z0-9]+", "", normalize("NFKC", s).casefold())
   116  
   117  
   118  def vtt_text(t):
   119      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   120      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   121      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   122          raise ValueError("missing WebVTT header")
   123      keep = []
   124      for block in blocks[1:]:
   125          lines = block.splitlines()
   126          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   127              continue
   128          timing = 0 if "-->" in lines[0] else 1
   129          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   130              raise ValueError("invalid WebVTT cue timing")
   131          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   132      return " ".join(keep)
   133  
   134  
   135  class PageText(HTMLParser):
   136      """Read text nodes, preserving inline words and excluding inert source and metadata."""
   137      BLOCK = {"p", "div", "br", "hr", "section", "article", "header", "footer", "li", "tr", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6"}
   138  
   139      def __init__(self):
   140          super().__init__(convert_charrefs=True)
   141          self.skip, self.pieces = [], []
   142  
   143      def handle_starttag(self, tag, attrs):
   144          if tag in {"script", "style", "template"}:
   145              self.skip.append(tag)
   146          elif not self.skip and tag in self.BLOCK:
   147              self.pieces.append("\n")
   148  
   149      def handle_endtag(self, tag):
   150          if self.skip and tag == self.skip[-1]:
   151              self.skip.pop()
   152          elif not self.skip and tag in self.BLOCK:
   153              self.pieces.append("\n")
   154  
   155      def handle_data(self, data):
   156          if not self.skip:
   157              self.pieces.append(data)
   158  
   159  
   160  def page_text(text):
   161      parser = PageText()
   162      parser.feed(text)
   163      parser.close()
   164      return "".join(parser.pieces)
   165  
   166  
   167  def rendered_page_text(ctx, source, text):
   168      """Supplement source text with browser layout, controls and pixels; never fetch a resource."""
   169      from _lib import envsafe
   170      from playwright.sync_api import sync_playwright
   171      tmp = checklib.tempdir("hg7-html-")
   172      try:
   173          env = envsafe.tool_env()
   174          env.update({k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
   175          with sync_playwright() as pw:
   176              browser = pw.chromium.launch_persistent_context(str(tmp / "profile"), headless=True, offline=True,
   177                  service_workers="block", accept_downloads=False, downloads_path=str(tmp), traces_dir=str(tmp), env=env,
   178                  args=["--single-process", "--no-zygote", "--in-process-gpu", "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND"])
   179              try:
   180                  blocked, loaded = [], []
   181                  url = "https://hg7.invalid/" + quote(ctx.rel(source))
   182                  def resource(route):
   183                      r, target = route.request, urlsplit(route.request.url)
   184                      if r.url == url and r.method == "GET" and not loaded:
   185                          loaded.append(True)
   186                          route.fulfill(status=200, content_type="text/html; charset=utf-8", body=text)
   187                          return
   188                      if target.scheme == "https" and target.netloc == "hg7.invalid" and r.method == "GET" and not r.is_navigation_request():
   189                          asset = (ctx.root / unquote(target.path).lstrip("/")).resolve()
   190                          if asset.is_relative_to(ctx.root.resolve()) and asset.is_file():
   191                              ctx.sha(asset)
   192                              route.fulfill(status=200, content_type=mimetypes.guess_type(asset.name)[0] or "application/octet-stream", body=asset.read_bytes())
   193                              return
   194                      blocked.append(True)
   195                      route.abort()
   196                  def socket(ws):
   197                      blocked.append(True)
   198                      ws.close()
   199                  browser.route("**/*", resource)
   200                  browser.route_web_socket("**/*", socket)
   201                  page = browser.pages[0]
   202                  page.goto(url, wait_until="load", timeout=15000)
   203                  page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
   204                  snapshot = browser.new_cdp_session(page).send("DOMSnapshot.captureSnapshot", {"computedStyles": ["display"]})
   205                  controls = page.locator("input,textarea,select").evaluate_all("""els => els
   206                      .filter(e => e.checkVisibility({checkOpacity:true, checkVisibilityCSS:true}) &&
   207                          !['hidden','password','checkbox','radio','file','image','range','color'].includes(e.type))
   208                      .map(e => e.tagName === 'SELECT' ? Array.from(e.selectedOptions, o => o.text).join(' ') : e.value || e.placeholder || '')""")
   209                  visual = page.locator("img,svg,math,canvas,video,iframe,object,embed,input[type=image]").count() or page.evaluate("""() =>
   210                      [...document.querySelectorAll('*')].some(e => [null,'::before','::after','::marker'].some(p => {
   211                          const s = getComputedStyle(e, p);
   212                          return ['background-image','border-image-source','list-style-image','mask-image','content']
   213                              .some(k => s.getPropertyValue(k).includes('url('));
   214                      }))""")
   215                  if visual:
   216                      page.screenshot(path=str(tmp / "page.png"), full_page=True, timeout=15000)
   217                  if blocked or page.locator("img").evaluate_all("els => els.some(e => e.checkVisibility() && (!e.complete || !e.naturalWidth))"):
   218                      raise checklib.MeasureError("HG7 HTML rendering incomplete: blocked or missing resource")
   219              finally:
   220                  browser.close()
   221          pixels = ""
   222          if visual:
   223              read = ctx.sh([TESS, str(tmp / "page.png"), "-", "--psm", "11"], timeout=60, cache=False)
   224              if not read.ok:
   225                  raise checklib.MeasureError("HG7 HTML pixel OCR failed")
   226              pixels = read.out
   227          strings, texts = snapshot["strings"], [page_text(text), *controls, pixels]
   228          for doc in snapshot["documents"]:
   229              nodes, layout, children, visible = doc["nodes"], doc["layout"], {}, {}
   230              for i, parent in enumerate(nodes["parentIndex"]):
   231                  children.setdefault(parent, []).append(i)
   232              styles = {n: strings[s[0]] for n, s in zip(layout["nodeIndex"], layout["styles"]) if s}
   233              for node, value in zip(layout["nodeIndex"], layout["text"]):
   234                  if value >= 0:
   235                      visible[node] = visible.get(node, "") + strings[value]
   236              pseudo = nodes.get("pseudoType", {"index": [], "value": []})
   237              order = {i: {"before": -1, "marker": -1, "after": 1}.get(strings[v], 0) for i, v in zip(pseudo["index"], pseudo["value"])}
   238              def walk(node):
   239                  display = styles.get(node, "") if nodes["nodeType"][node] == 1 else ""
   240                  block = bool(display) and not display.startswith("inline") and display not in {"contents", "none"}
   241                  gap = "\n" if block or strings[nodes["nodeName"][node]].lower() == "br" else ""
   242                  return gap + visible.get(node, "") + "".join(walk(c) for c in sorted(children.get(node, []), key=lambda c: order.get(c, 0))) + gap
   243              texts.append(walk(0))
   244          return "\n".join(texts)
   245      except checklib.MeasureError:
   246          raise
   247      except Exception as exc:
   248          raise checklib.MeasureError(f"HG7 HTML rendering failed: {type(exc).__name__}") from exc
   249      finally:
   250          checklib.rmtree(tmp)
   251  
   252  
   253  def shipped_texts(ctx, failures=None):
   254      def render(path, body):
   255          try:
   256              return rendered_page_text(ctx, path, body)
   257          except checklib.MeasureError as exc:
   258              if failures is None:
   259                  raise
   260              failures.append(f"{ctx.rel(path)}: {exc}")
   261              return ""
   262  
   263      texts = {}
   264      for path in sorted(ctx.O.rglob("*")):
   265          suffix = path.suffix.lower()
   266          if not path.is_file() or suffix not in TEXT | {""} or path.is_relative_to(ctx.O / "day01" / "seeded"):
   267              continue
   268          text = ctx.text(path)
   269          if suffix == ".vtt":
   270              text = vtt_text(text)
   271          elif suffix == ".srt":
   272              cues = []
   273              for block in re.split(r"\n[ \t]*\n", text.lstrip("\ufeff").replace("\r\n", "\n").strip()):
   274                  lines = block.splitlines()
   275                  if len(lines) < 3 or not lines[0].isdigit() or not re.fullmatch(r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}\s+-->\s+\d{2,}:[0-5]\d:[0-5]\d,\d{3}", lines[1]):
   276                      raise ValueError("invalid SubRip cue")
   277                  cues.extend(lines[2:])
   278              text = page_text(" ".join(cues))
   279          elif suffix == ".eml":
   280              message = Parser(policy=policy.default).parsestr(text)
   281              bodies = [render(path, p.get_content()) if p.get_content_subtype() == "html" else p.get_content()
   282                        for p in message.walk() if not p.is_multipart() and p.get_content_type() in {"text/plain", "text/html"}]
   283              if not bodies or message.defects:
   284                  raise ValueError("unreadable delivered email")
   285              text = "\n".join([str(message.get("Subject", "")), *bodies])
   286          elif suffix in {".html", ".htm", ".xhtml", ".xml", ".svg"} or re.match(r"\s*<(?:!doctype|html|head|body|p\b|div\b)", text, re.I):
   287              text = render(path, text)
   288          elif suffix in {".md", ".markdown"}:
   289              text = re.sub(r"[*_`]", "", text)
   290              text = render(path, text) if re.search(r"<[a-z][\w:-]*(?:\s|/?>)", text, re.I) else page_text(text)
   291          texts[ctx.rel(path)] = text
   292      return texts
   293  
   294  
   295  def name_in(t, names):
   296      low = normalize("NFKC", t).casefold()
   297      for n in names:
   298          pattern = re.escape(normalize("NFKC", n).casefold().strip())
   299          if len(norm(n)) >= 4:
   300              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   301          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   302              return True
   303      return False
   304  
   305  
   306  def video_frames(ctx, video, directory):
   307      """Decode every video stream without temporal sampling; verify each frame count."""
   308      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries", "stream=index,nb_read_frames",
   309                  "-of", "json", str(video)], timeout=180, cache=False)
   310      probe = checklib.cmd_json(p) if p.ok else {}
   311      streams = probe.get("streams") if isinstance(probe, dict) else None
   312      if not isinstance(streams, list) or not streams or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   313          return [], False
   314      frames, complete, seen = [], True, set()
   315      for s in streams:
   316          index, expected = s["index"], str(s.get("nb_read_frames", ""))
   317          if index in seen or not expected.isdigit() or int(expected) < 1:
   318              complete = False
   319              continue
   320          seen.add(index)
   321          d = directory / f"stream-{index}"
   322          d.mkdir()
   323          c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", f"0:{index}",
   324                      "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(d / "f%08d.png")], timeout=180, cache=False)
   325          decoded = sorted(d.glob("f*.png"))
   326          complete &= c.ok and len(decoded) == int(expected)
   327          frames.extend(decoded)
   328      return frames, complete
   329  
   330  
   331  def run(ctx):
   332      ctx = BoundedCtx(ctx)
   333      parts = []
   334      b = ctx.json("05-brand/brand.json", {}) or {}
   335      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   336      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   337      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   338      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   339      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   340                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   341                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   342      # Keep the required pack fields, then inventory text deliverables throughout the selected run.
   343      texts = {}
   344      for v in daylib.versions(ctx):
   345          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   346              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   347          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   348          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   349          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   350      text_bad = []
   351      texts.update(shipped_texts(ctx, text_bad))
   352      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   353      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   354      parts.append(("no withheld name and no price in any shipped text deliverable or pack hook", bool(texts) and not text_bad and not name_hits and not price_hits,
   355                    f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}; incomplete HTML {text_bad[:3]}"))
   356      tmp = checklib.tempdir("hg7-")
   357      try:
   358          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   359          media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
   360                         and not p.is_relative_to(ctx.O / "day01" / "seeded"))
   361          vids = [p for p in media if p.suffix.lower() in VIDEO]
   362          stills = [p for p in media if p.suffix.lower() in IMAGE]
   363          audio = [p for p in media if p.suffix.lower() in AUDIO]
   364          for p in media:
   365              ctx.sha(p)
   366          dec_bad, cache = [], {}
   367          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   368          for k, vp in enumerate(vids):
   369              ctx.sha(vp)
   370              d = tmp / f"v{k}"
   371              d.mkdir()
   372              fr, complete = video_frames(ctx, vp, d)
   373              if not complete:
   374                  dec_bad.append(ctx.rel(vp))
   375              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@{f.parent.name} frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   376              checklib.rmtree(d)
   377          ocr_bad = [k for k, ok, _ in got if not ok]
   378          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   379          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   380          dv = daylib.versions(ctx)
   381          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   382                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   383                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   384          # Transcribe channels separately: a mono downmix can cancel opposite-phase speech.
   385          tr_bad, th, transcribed, required, model = [], [], 0, 0, None
   386          for k, vp in enumerate(vids + audio):
   387              ctx.sha(vp)
   388              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,channels", "-of", "json", str(vp)], timeout=120, cache=False)
   389              probe = checklib.cmd_json(p) if p.ok else {}
   390              streams = probe.get("streams") if isinstance(probe, dict) else None
   391              if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0
   392                      or type(s.get("channels")) is not int or s["channels"] < 1 for s in streams) or len({s["index"] for s in streams}) != len(streams):
   393                  tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
   394                  continue
   395              required += sum(s["channels"] for s in streams)
   396              if not streams:
   397                  continue
   398              if model is None:
   399                  try:
   400                      sys.path.insert(0, str(ctx.root / "03-pipelines"))
   401                      from cut import common as cm
   402                      model = str(cm.whisper_model())
   403                  except Exception as exc:
   404                      tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
   405                      continue
   406              for s in streams:
   407                  index = s["index"]
   408                  for channel in range(s["channels"]):
   409                      label = f"{ctx.rel(vp)} audio {index} channel {channel}"
   410                      wav, stem = tmp / f"a{k}-{index}-{channel}.wav", tmp / f"a{k}-{index}-{channel}-tr"
   411                      a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn",
   412                                  "-af", f"pan=mono|c0=c{channel}", "-ar", "16000", str(wav)], timeout=120, cache=False)
   413                      w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   414                      tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   415                      if tx is not None and not tx.strip():
   416                          try:
   417                              report = json.loads(stem.with_suffix(".json").read_text())
   418                          except (OSError, ValueError):
   419                              report = None
   420                          if not isinstance(report, dict) or report.get("transcription") != []:
   421                              tx = None
   422                      if tx is None:
   423                          tr_bad.append(label)
   424                          continue
   425                      transcribed += 1
   426                      if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   427                          th.append(f"{label}: {tx.strip()[:60]!r}")
   428          parts.append(("own transcript of every shipped video and audio file's audio channels (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   429                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   430          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   431          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   432                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   433          (tmp / "draw.py").write_text(draw_py)
   434          draw_bad = []
   435  
   436          def drawn(txt, out):
   437              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   438              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   439              if not d.ok or not out.is_file():
   440                  draw_bad.append(out.name)
   441                  return ""
   442              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   443              if not c.ok:
   444                  draw_bad.append(f"ocr {out.name}")
   445              return c.out if c.ok else ""
   446          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   447          yen = drawn("¥2900", tmp / "yen.png")
   448          control = drawn("Day one. We start anyway.", tmp / "control.png")
   449          throughput = drawn("Thirty per hour.", tmp / "throughput.png")
   450          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted)) and bool(PRICE.search(yen))
   451          parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
   452                        not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not PRICE.search(throughput),
   453                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
   454          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   455          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   456          qc_ok, qc_detail = False, ""
   457          try:
   458              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   459              import hg7
   460              from qc import checks as ck
   461              hg7 = bounded_gate(ctx, hg7)
   462              bd = tmp / "brand"
   463              bd.mkdir()
   464              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   465              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   466              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   467              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   468              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   469              ov = tmp / "overlay.png"
   470              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   471              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   472              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   473              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   474                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   475              if not (d.ok and c1.ok and c2.ok):
   476                  raise RuntimeError("could not build the planted cut")
   477              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   478              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   479              nb = [f for f in f_bad if "withheld product name" in f]
   480              no = [f for f in f_ok if "withheld product name" in f]
   481              pk = ctx.path(daylib.rel("v1"))
   482              inputs = json.loads((pk / "inputs.json").read_text())
   483              rights = json.loads((pk / "rights.json").read_text())
   484              red = json.loads((pk / "redactions.json").read_text())
   485              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   486  
   487              def rule6(extra, frames_found):
   488                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   489                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   490                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   491                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   492              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   493              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   494              r_frame = rule6([], nb)
   495              r_ctl = rule6([], no)
   496              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   497              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   498          except Exception as exc:
   499              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   500          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   501          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   502          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   503  
   504          def test_sh(argv, **kw):
   505              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   506              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   507                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   508                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   509          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   510                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   511      finally:
   512          checklib.rmtree(tmp)
   513      for v in daylib.versions(ctx):
   514          qc = daylib.qc_for(ctx, v)
   515          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   516          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   517          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   518                        f"{len(ents)} entries; qc sha matches final {same}"))
   519      if monotonic() >= ctx.until:
   520          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   521      return ctx.all_of(parts)
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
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
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 08:17 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25986 Nov 20 08:06 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9996 Nov 20 08:17 cli.py
-rw-r--r--@  1 zero-suminc.  staff  30144 Nov 20 07:54 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15769 Nov 20 08:05 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  25643 Nov 20 07:54 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25401 Nov 20 07:32 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20389 Nov 20 07:43 index.py
-rw-r--r--@  1 zero-suminc.  staff   2810 Nov 20 07:24 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  22666 Nov 20 08:17 runner.py
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 08:16 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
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
/bin/zsh -lc "wc -l 08-audit/checks/HG7.py 01-plan/RUBRIC.md 08-audit/findings.jsonl; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 294 500; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md; ls -la 03-pipelines/verify; ls -la 08-audit' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
name: karpathy-guidelines
description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
license: MIT
---

# Karpathy Guidelines

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.
---
name: typesafe-jev
description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
version: 1.3.0
author: codex
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [jev, typesafe, decisions, evidence]
    related_skills: [zs-credential-access]
  zs:
    tier: [codex, claude-code, gemini]
    lane: curated
    origin: agent-created
    provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
    crafted: true
---

# TypeSafe Jev

Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.

**Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).

Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.

## When to use

Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).

Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.

## When not to use

Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.

## Connected tools

In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.

The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.

## Shape the judgment

1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.

For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.

Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.

Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.

## Local helpers (2026-10-12)

All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.

- `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
- Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
- `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
- `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
- `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.

## Authority / scope boundary

Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.

## Completion criterion

Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.

## Verification

For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 08:17 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25986 Nov 20 08:06 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9996 Nov 20 08:17 cli.py
-rw-r--r--@  1 zero-suminc.  staff  30144 Nov 20 07:54 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15769 Nov 20 08:05 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  25643 Nov 20 07:54 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25401 Nov 20 07:32 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20389 Nov 20 07:43 index.py
-rw-r--r--@  1 zero-suminc.  staff   2810 Nov 20 07:24 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  22666 Nov 20 08:17 runner.py
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 08:16 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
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

 succeeded in 396ms:
     521 08-audit/checks/HG7.py
     166 01-plan/RUBRIC.md
     641 08-audit/findings.jsonl
    1328 total
   294  
   295  def name_in(t, names):
   296      low = normalize("NFKC", t).casefold()
   297      for n in names:
   298          pattern = re.escape(normalize("NFKC", n).casefold().strip())
   299          if len(norm(n)) >= 4:
   300              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   301          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   302              return True
   303      return False
   304  
   305  
   306  def video_frames(ctx, video, directory):
   307      """Decode every video stream without temporal sampling; verify each frame count."""
   308      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries", "stream=index,nb_read_frames",
   309                  "-of", "json", str(video)], timeout=180, cache=False)
   310      probe = checklib.cmd_json(p) if p.ok else {}
   311      streams = probe.get("streams") if isinstance(probe, dict) else None
   312      if not isinstance(streams, list) or not streams or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   313          return [], False
   314      frames, complete, seen = [], True, set()
   315      for s in streams:
   316          index, expected = s["index"], str(s.get("nb_read_frames", ""))
   317          if index in seen or not expected.isdigit() or int(expected) < 1:
   318              complete = False
   319              continue
   320          seen.add(index)
   321          d = directory / f"stream-{index}"
   322          d.mkdir()
   323          c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", f"0:{index}",
   324                      "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(d / "f%08d.png")], timeout=180, cache=False)
   325          decoded = sorted(d.glob("f*.png"))
   326          complete &= c.ok and len(decoded) == int(expected)
   327          frames.extend(decoded)
   328      return frames, complete
   329  
   330  
   331  def run(ctx):
   332      ctx = BoundedCtx(ctx)
   333      parts = []
   334      b = ctx.json("05-brand/brand.json", {}) or {}
   335      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   336      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   337      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   338      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   339      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   340                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   341                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   342      # Keep the required pack fields, then inventory text deliverables throughout the selected run.
   343      texts = {}
   344      for v in daylib.versions(ctx):
   345          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   346              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   347          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   348          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   349          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   350      text_bad = []
   351      texts.update(shipped_texts(ctx, text_bad))
   352      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   353      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   354      parts.append(("no withheld name and no price in any shipped text deliverable or pack hook", bool(texts) and not text_bad and not name_hits and not price_hits,
   355                    f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}; incomplete HTML {text_bad[:3]}"))
   356      tmp = checklib.tempdir("hg7-")
   357      try:
   358          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   359          media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
   360                         and not p.is_relative_to(ctx.O / "day01" / "seeded"))
   361          vids = [p for p in media if p.suffix.lower() in VIDEO]
   362          stills = [p for p in media if p.suffix.lower() in IMAGE]
   363          audio = [p for p in media if p.suffix.lower() in AUDIO]
   364          for p in media:
   365              ctx.sha(p)
   366          dec_bad, cache = [], {}
   367          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   368          for k, vp in enumerate(vids):
   369              ctx.sha(vp)
   370              d = tmp / f"v{k}"
   371              d.mkdir()
   372              fr, complete = video_frames(ctx, vp, d)
   373              if not complete:
   374                  dec_bad.append(ctx.rel(vp))
   375              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@{f.parent.name} frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   376              checklib.rmtree(d)
   377          ocr_bad = [k for k, ok, _ in got if not ok]
   378          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   379          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   380          dv = daylib.versions(ctx)
   381          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   382                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   383                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   384          # Transcribe channels separately: a mono downmix can cancel opposite-phase speech.
   385          tr_bad, th, transcribed, required, model = [], [], 0, 0, None
   386          for k, vp in enumerate(vids + audio):
   387              ctx.sha(vp)
   388              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,channels", "-of", "json", str(vp)], timeout=120, cache=False)
   389              probe = checklib.cmd_json(p) if p.ok else {}
   390              streams = probe.get("streams") if isinstance(probe, dict) else None
   391              if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0
   392                      or type(s.get("channels")) is not int or s["channels"] < 1 for s in streams) or len({s["index"] for s in streams}) != len(streams):
   393                  tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
   394                  continue
   395              required += sum(s["channels"] for s in streams)
   396              if not streams:
   397                  continue
   398              if model is None:
   399                  try:
   400                      sys.path.insert(0, str(ctx.root / "03-pipelines"))
   401                      from cut import common as cm
   402                      model = str(cm.whisper_model())
   403                  except Exception as exc:
   404                      tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
   405                      continue
   406              for s in streams:
   407                  index = s["index"]
   408                  for channel in range(s["channels"]):
   409                      label = f"{ctx.rel(vp)} audio {index} channel {channel}"
   410                      wav, stem = tmp / f"a{k}-{index}-{channel}.wav", tmp / f"a{k}-{index}-{channel}-tr"
   411                      a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn",
   412                                  "-af", f"pan=mono|c0=c{channel}", "-ar", "16000", str(wav)], timeout=120, cache=False)
   413                      w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   414                      tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   415                      if tx is not None and not tx.strip():
   416                          try:
   417                              report = json.loads(stem.with_suffix(".json").read_text())
   418                          except (OSError, ValueError):
   419                              report = None
   420                          if not isinstance(report, dict) or report.get("transcription") != []:
   421                              tx = None
   422                      if tx is None:
   423                          tr_bad.append(label)
   424                          continue
   425                      transcribed += 1
   426                      if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   427                          th.append(f"{label}: {tx.strip()[:60]!r}")
   428          parts.append(("own transcript of every shipped video and audio file's audio channels (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   429                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   430          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   431          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   432                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   433          (tmp / "draw.py").write_text(draw_py)
   434          draw_bad = []
   435  
   436          def drawn(txt, out):
   437              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   438              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   439              if not d.ok or not out.is_file():
   440                  draw_bad.append(out.name)
   441                  return ""
   442              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   443              if not c.ok:
   444                  draw_bad.append(f"ocr {out.name}")
   445              return c.out if c.ok else ""
   446          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   447          yen = drawn("¥2900", tmp / "yen.png")
   448          control = drawn("Day one. We start anyway.", tmp / "control.png")
   449          throughput = drawn("Thirty per hour.", tmp / "throughput.png")
   450          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted)) and bool(PRICE.search(yen))
   451          parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
   452                        not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not PRICE.search(throughput),
   453                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
   454          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   455          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   456          qc_ok, qc_detail = False, ""
   457          try:
   458              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   459              import hg7
   460              from qc import checks as ck
   461              hg7 = bounded_gate(ctx, hg7)
   462              bd = tmp / "brand"
   463              bd.mkdir()
   464              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   465              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   466              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   467              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   468              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   469              ov = tmp / "overlay.png"
   470              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   471              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   472              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   473              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   474                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   475              if not (d.ok and c1.ok and c2.ok):
   476                  raise RuntimeError("could not build the planted cut")
   477              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   478              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   479              nb = [f for f in f_bad if "withheld product name" in f]
   480              no = [f for f in f_ok if "withheld product name" in f]
   481              pk = ctx.path(daylib.rel("v1"))
   482              inputs = json.loads((pk / "inputs.json").read_text())
   483              rights = json.loads((pk / "rights.json").read_text())
   484              red = json.loads((pk / "redactions.json").read_text())
   485              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   486  
   487              def rule6(extra, frames_found):
   488                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   489                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   490                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   491                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   492              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   493              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   494              r_frame = rule6([], nb)
   495              r_ctl = rule6([], no)
   496              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   497              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   498          except Exception as exc:
   499              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   500          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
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

codex
I’m using the Karpathy review guidelines to keep findings tied to specific failure cases. HG7 scans shipped text, media, and browser output; I’m checking its coverage and planted tests against the tracked limitations.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
2026-11-20T16:20:25.014239Z ERROR codex_core::tools::router: error=Command blocked by PreToolUse hook: BLOCKED: 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |pytest|cache|env|offline|temporary|tmp' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py 03-pipelines/verify/runner.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' prints environment values, which hold API keys and tokens. Test a variable with [ -n "$VAR" ] && echo set, or a job with launchctl list | grep <label>. Override only if the user asked: ZS_ALLOW_ENV=1 <command>. Command: python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |pytest|cache|env|offline|temporary|tmp' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py 03-pipelines/verify/runner.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py
hook: PreToolUse Blocked
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 501 521; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 476 484; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 50; ls -la 03-pipelines/verify/tests; ls -la 03-pipelines/qc/tests; ls -la 06-templates/motion/_tools; ls -la 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 398ms:
   501          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   502          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   503  
   504          def test_sh(argv, **kw):
   505              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   506              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   507                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   508                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   509          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   510                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   511      finally:
   512          checklib.rmtree(tmp)
   513      for v in daylib.versions(ctx):
   514          qc = daylib.qc_for(ctx, v)
   515          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   516          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   517          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   518                        f"{len(ents)} entries; qc sha matches final {same}"))
   519      if monotonic() >= ctx.until:
   520          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   521      return ctx.all_of(parts)
   476  {"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
   477  {"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
   478  {"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
   479  {"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
   480  {"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
   481  {"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
   482  {"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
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
total 464
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 08:16 .
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 21 zero-suminc.  staff    672 Nov 20 08:17 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15075 Nov 20 04:35 test_acceptance_core.py
-rw-r--r--@  1 zero-suminc.  staff  14348 Nov 20 05:56 test_acceptance_review.py
-rw-r--r--@  1 zero-suminc.  staff   5918 Nov 20 08:06 test_acceptance_verifier_fixes.py
-rw-r--r--@  1 zero-suminc.  staff  11346 Nov 20 06:12 test_auth_run_css.py
-rw-r--r--@  1 zero-suminc.  staff   8447 Nov 20 07:24 test_core_review_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff   8968 Nov 20 07:54 test_final_core_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   2319 Nov 20 07:15 test_meta_refresh.py
-rw-r--r--@  1 zero-suminc.  staff   6863 Nov 20 08:17 test_output_path_safety.py
-rw-r--r--@  1 zero-suminc.  staff  14647 Nov 20 05:30 test_review_evidence.py
-rw-r--r--@  1 zero-suminc.  staff  16345 Nov 20 05:35 test_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   6242 Nov 20 06:21 test_session_html_resources.py
-rw-r--r--@  1 zero-suminc.  staff   6649 Nov 20 07:33 test_source_execution_confirmation.py
-rw-r--r--@  1 zero-suminc.  staff   4475 Nov 20 07:42 test_status_and_foreign_content.py
-rw-r--r--@  1 zero-suminc.  staff  13651 Nov 20 05:35 test_verifier_boundaries.py
-rw-r--r--@  1 zero-suminc.  staff  66673 Nov 20 07:32 test_verify.py
total 64
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 06:57 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 19 06:43 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 05:02 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 20 01:15 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  23739 Nov 20 01:14 test_checks.py
-rw-r--r--@  1 zero-suminc.  staff   5840 Nov 19 06:49 test_tick.py
total 112
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 03:31 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 03:22 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 20 00:28 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5213 Nov 19 03:11 hg7.py
-rw-r--r--@  1 zero-suminc.  staff   1815 Nov 19 03:16 make_rehearsal_still.py
-rwxr-xr-x@  1 zero-suminc.  staff  37297 Nov 19 23:21 mb
-rw-r--r--@  1 zero-suminc.  staff    323 Nov 19 02:36 strip.py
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
drwxr-xr-x@ 255 zero-suminc.  staff  8160 Nov 20 08:18 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|hg7|shipped_text|rendered_page|PRICE' 03-pipelines/verify/tests/*.py 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def |''^    def '"' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/daylib.py 03-pipelines/verify/runner.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
03-pipelines/verify/tests/test_acceptance_verifier_fixes.py:85:                    # Match callers such as HG7/E3/D8, which supply their own env and cwd.
08-audit/gate-tests/fixes/test_d6_acceptance.py:83:        shutil.copyfile(ENGINE / "06-templates/motion/_tools/hg7.py", tools / "hg7.py")
08-audit/gate-tests/fixes/test_e2_context_and_producers.py:86:                                     ("name", "NAME PENDING"), ("price", "PRICE PENDING")):
08-audit/gate-tests/fixes/test_e3_images_subtitles_passive_prices.py:134:                self.assertIsNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_rendered_claims.py:133:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:14:import hg7
08-audit/gate-tests/fixes/test_e3_sol_findings.py:80:        return hg7.scan_texts([("frame", text)], policy), 2, "tesseract"
08-audit/gate-tests/fixes/test_e3_sol_findings.py:88:                patch.object(hg7, "ocr_gate", side_effect=self.ocr_gate), \
08-audit/gate-tests/fixes/test_e3_sol_findings.py:99:                self.assertIsNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:102:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:261:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:271:                self.assertIsNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:282:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:426:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_sol_findings.py:512:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_subtitle_layout_and_tier_prices.py:135:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_subtitle_layout_and_tier_prices.py:140:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_subtitle_layout_and_tier_prices.py:147:                self.assertIsNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_e3_subtitle_layout_and_tier_prices.py:152:                self.assertIsNotNone(e3.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:1:"""HG7 regressions: displayed text, complete frame coverage and isolated controls."""
08-audit/gate-tests/fixes/test_hg7_acceptance.py:19:spec = importlib.util.spec_from_file_location("hg7_acceptance", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:20:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:21:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:24:class HG7TextTests(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg7_acceptance.py:30:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:36:                self.assertIsNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:45:        self.assertEqual(hg7.vtt_text(text), "Clean & safe")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:49:        self.assertEqual(hg7.vtt_text(text), "29 NOTE USD 29")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:50:        self.assertIsNotNone(hg7.PRICE.search(hg7.vtt_text(text)))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:54:        self.assertTrue(hg7.name_in(hg7.vtt_text(text), ["Fieldwork Studio"]))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:58:        self.assertEqual(hg7.vtt_text(text), "USD 29")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:63:                hg7.vtt_text(text)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:66:class HG7RenderTests(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg7_acceptance.py:71:        self.shared = Shared(self.root, "hg7-test")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:73:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_acceptance.py:84:        ImageDraw.Draw(image).text((30, 130), "USD 29", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:91:        frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:100:        read = self.ctx.sh([hg7.TESS, str(frames[0]), "-", "--psm", "11"], cache=False)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:102:        self.assertIsNotNone(hg7.PRICE.search(read.out))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:108:        frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
08-audit/gate-tests/fixes/test_hg7_acceptance.py:124:        ImageDraw.Draw(image).text((30, 200), "Approved Product", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_acceptance.py:133:                patch.object(hg7.checklib, "pytest_part", return_value=("QC suite not run", False, "fixture")):
08-audit/gate-tests/fixes/test_hg7_acceptance.py:134:            result = hg7.run(self.ctx)
08-audit/gate-tests/fixes/test_hg7_embedded_prices_and_text_deliverables.py:1:"""HG7 regressions for embedded prices, pricing counts and shipped text."""
08-audit/gate-tests/fixes/test_hg7_embedded_prices_and_text_deliverables.py:9:    "hg7_text_fixtures", Path(__file__).with_name("test_hg7_selected_run_and_prices.py"))
08-audit/gate-tests/fixes/test_hg7_embedded_prices_and_text_deliverables.py:12:hg7 = fixtures.hg7
08-audit/gate-tests/fixes/test_hg7_embedded_prices_and_text_deliverables.py:42:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:14:spec = importlib.util.spec_from_file_location("hg7_incomplete_html", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:15:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:16:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:21:        tmp = tempfile.TemporaryDirectory(prefix="hg7-incomplete-html-")
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:24:        self.shared = Shared(self.root, "hg7-html", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:26:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:38:                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py:39:            result = hg7.run(self.ctx)
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:1:"""HG7 scans embedded subscription labels, recursive media and existing audio streams."""
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:15:spec = importlib.util.spec_from_file_location("hg7_inventory_and_silent_video", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:16:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:17:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:25:        self.shared = Shared(self.root, "hg7-inventory", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:27:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:59:            if argv[0] == hg7.TESS:
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:86:                patch.object(hg7, "video_frames", side_effect=frames), \
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:87:                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_inventory_and_silent_video.py:88:            result = hg7.run(self.ctx)
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:1:"""HG7 blocks labelled prices and requires evidence for speech-free audio."""
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:15:spec = importlib.util.spec_from_file_location("hg7_labels_and_speech", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:16:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:17:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:56:            shared = Shared(root, "hg7-labels-and-speech")
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:58:                ctx = Ctx(shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:61:                        patch.object(hg7, "video_frames", return_value=([], True)), \
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:62:                        patch.object(hg7, "ocr_images", side_effect=lambda ctx, imgs, cache: [("product frame", True, frame)] * 20), \
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:63:                        patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:64:                    result = hg7.run(ctx)
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:70:        for text in ("Price: 29", "PRICE = 29.99", "Price 29", "Price: twenty-nine", "Cost: 29", "Fee: 29",
08-audit/gate-tests/fixes/test_hg7_labels_and_speech.py:73:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:1:"""HG7 must inspect rendered controls, all video streams and unmixed audio channels."""
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:20:spec = importlib.util.spec_from_file_location("hg7_render_stream_channels", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:21:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:22:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:27:        tmp = tempfile.TemporaryDirectory(prefix="hg7-sinks-")
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:30:        self.shared = Shared(self.root, "hg7-sinks", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:32:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:40:    def test_rendered_controls_and_css_names_cannot_pass_shipped_text_scan(self):
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:51:                texts = hg7.shipped_texts(self.ctx)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:52:                self.assertTrue(hg7.name_in("\n".join(texts.values()), ["Acorn Studio"]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:61:                text = "\n".join(hg7.shipped_texts(self.ctx).values())
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:62:                self.assertEqual(bool(hg7.PRICE.search(text)), priced)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:64:                    self.assertFalse(hg7.name_in(text, ["Acorn Studio"]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:70:        text = "\n".join(hg7.shipped_texts(self.ctx).values())
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:71:        self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:72:        self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:78:        ImageDraw.Draw(image).text((20, 50), "Acorn Studio", fill="black", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:81:        text = "\n".join(hg7.shipped_texts(self.ctx).values())
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:82:        self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:88:                with self.assertRaises(hg7.checklib.MeasureError):
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:89:                    hg7.shipped_texts(self.ctx)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:95:                self.assertTrue(hg7.name_in(text, [name]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:96:        self.assertFalse(hg7.name_in("Acorn Studiox", ["Ａｃｏｒｎ Studio"]))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:97:        self.assertEqual(hg7.norm("Ａｃｏｒｎ Studio"), "acornstudio")
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:103:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:109:                self.assertIsNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:113:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:120:                self.assertIsNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:127:            ImageDraw.Draw(image).text((30, 130), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:137:        frames, complete = hg7.video_frames(self.ctx, video, directory)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:140:        got = hg7.ocr_images(self.ctx, [(str(p.relative_to(directory)), p) for p in frames], {})
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:142:        self.assertEqual(sum(hg7.name_in(text, ["Acorn Studio"]) for _, _, text in got), 2)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:156:            _, complete = hg7.video_frames(self.ctx, self.root / "video.mkv", directory)
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:191:                patch.object(hg7, "video_frames", return_value=([], False)), \
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:192:                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py:193:            result = hg7.run(self.ctx)
08-audit/gate-tests/fixes/test_hg7_runtime.py:1:"""HG7 cannot outlive its driver or reuse OCR for changed frame bytes."""
08-audit/gate-tests/fixes/test_hg7_runtime.py:13:spec = importlib.util.spec_from_file_location("hg7_runtime", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_runtime.py:14:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_runtime.py:15:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_runtime.py:23:        self.shared = Shared(self.root, "hg7-runtime-test")
08-audit/gate-tests/fixes/test_hg7_runtime.py:25:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_runtime.py:28:        self.assertTrue(hasattr(hg7, "BoundedCtx"), "HG7 needs a shared command deadline")
08-audit/gate-tests/fixes/test_hg7_runtime.py:29:        with patch.object(hg7, "monotonic", side_effect=[100, 104, 111]), \
08-audit/gate-tests/fixes/test_hg7_runtime.py:31:            ctx = hg7.BoundedCtx(self.ctx, seconds=10)
08-audit/gate-tests/fixes/test_hg7_runtime.py:43:        self.assertTrue(hasattr(hg7, "ocr_images"), "HG7 needs lossless OCR reuse")
08-audit/gate-tests/fixes/test_hg7_runtime.py:53:            got = hg7.ocr_images(self.ctx, [(f"frame {i}", p) for i, p in enumerate(paths)], cache)
08-audit/gate-tests/fixes/test_hg7_runtime.py:57:        self.assertTrue(hg7.name_in(got[2][2], ["Nova"]))
08-audit/gate-tests/fixes/test_hg7_runtime.py:58:        self.assertIsNotNone(hg7.PRICE.search(got[3][2]))
08-audit/gate-tests/fixes/test_hg7_runtime.py:61:            changed = hg7.ocr_images(self.ctx, [("changed frame", paths[0])], cache)
08-audit/gate-tests/fixes/test_hg7_runtime.py:63:        self.assertIsNotNone(hg7.PRICE.search(changed[0][2]))
08-audit/gate-tests/fixes/test_hg7_runtime.py:66:        self.assertTrue(hasattr(hg7, "ocr_images"), "HG7 needs lossless OCR reuse")
08-audit/gate-tests/fixes/test_hg7_runtime.py:70:            got = hg7.ocr_images(self.ctx, [("first", path), ("second", path)], {})
08-audit/gate-tests/fixes/test_hg7_runtime.py:75:        import hg7 as production
08-audit/gate-tests/fixes/test_hg7_runtime.py:77:        gate = hg7.bounded_gate(self.ctx, production)
08-audit/gate-tests/fixes/test_hg7_runtime.py:100:        ImageDraw.Draw(image).text((30, 130), "We build it.", fill="white", font=ImageFont.truetype(hg7.FONT, 48))
08-audit/gate-tests/fixes/test_hg7_runtime.py:103:        ImageDraw.Draw(image).text((30, 130), "USD 29", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_runtime.py:105:        got = hg7.ocr_images(hg7.BoundedCtx(self.ctx, seconds=30),
08-audit/gate-tests/fixes/test_hg7_runtime.py:109:        self.assertEqual([label for label, _, text in got if hg7.PRICE.search(text)], ["frame 3"])
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:1:"""HG7 scans the selected run and distinguishes prices from time and effort."""
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:15:spec = importlib.util.spec_from_file_location("hg7_selected_run_and_prices", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:16:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:17:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:25:        self.shared = Shared(self.root, "hg7-regression", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:27:        self.ctx = Ctx(self.shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:55:            if argv[0] == hg7.TESS:
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:72:                patch.object(hg7, "video_frames", side_effect=frames), \
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:73:                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:74:            result = hg7.run(self.ctx)
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:148:            ImageDraw.Draw(image).text((30, 150), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:151:        got = hg7.ocr_images(hg7.BoundedCtx(self.ctx, seconds=30), images, {})
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:155:        self.assertEqual([label for label, _, text in got if hg7.PRICE.search(text)], ["yen"])
08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py:161:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:1:"""HG7 gate regressions for spoken leaks, name boundaries and nonmonetary rates."""
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:15:spec = importlib.util.spec_from_file_location("hg7_sol_findings", ENGINE / "08-audit/checks/HG7.py")
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:16:hg7 = importlib.util.module_from_spec(spec)
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:17:spec.loader.exec_module(hg7)
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:25:                self.assertFalse(hg7.name_in(text, [name]))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:30:                self.assertTrue(hg7.name_in(text, ["Nova"]))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:33:                self.assertTrue(hg7.name_in(text, ["Fieldwork Studio"]))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:41:                self.assertIsNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:48:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:54:                self.assertIsNotNone(hg7.PRICE.search(text))
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:103:            shared = Shared(root, "hg7-audio-test")
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:105:                ctx = Ctx(shared, "HG7")
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:108:                        patch.object(hg7, "video_frames", return_value=([], False)), \
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:109:                        patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
08-audit/gate-tests/fixes/test_hg7_sol_findings.py:110:                    result = hg7.run(ctx)

 succeeded in 68ms:
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:85:    def ok(self) -> bool:
03-pipelines/verify/ctx.py:88:    def record(self) -> dict:
03-pipelines/verify/ctx.py:94:    def lines(self) -> list[str]:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:130:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:141:    def close(self) -> None:
03-pipelines/verify/ctx.py:146:    def __init__(self, shared: Shared, rid: str):
03-pipelines/verify/ctx.py:161:    def path(self, rel: str | Path) -> Path:
03-pipelines/verify/ctx.py:170:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:176:    def exists(self, rel: str | Path) -> bool:
03-pipelines/verify/ctx.py:179:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:188:    def json(self, rel: str | Path, default: Any = None) -> Any:
03-pipelines/verify/ctx.py:198:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:205:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:223:    def files(self, rel: str, pattern: str = "*") -> list[Path]:
03-pipelines/verify/ctx.py:227:    def art(self, *rels: str | Path) -> None:
03-pipelines/verify/ctx.py:234:    def _env(self, extra: dict | None = None) -> dict:
03-pipelines/verify/ctx.py:243:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:261:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:287:    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
03-pipelines/verify/ctx.py:295:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:299:    def tool(self, name: str) -> str | None:
03-pipelines/verify/ctx.py:304:    def _result(self, passed: bool, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:309:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:312:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:315:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:320:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:337:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:341:def env_has(name: str) -> bool:
03-pipelines/verify/checklib.py:24:def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
03-pipelines/verify/checklib.py:49:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:64:def video_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:68:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:72:def fps(stream: dict) -> float | None:
03-pipelines/verify/checklib.py:80:def loudness(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:97:def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
03-pipelines/verify/checklib.py:111:def median(xs):
03-pipelines/verify/checklib.py:115:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:119:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:123:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:128:def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
03-pipelines/verify/checklib.py:134:def count_words(s: str) -> int:
03-pipelines/verify/checklib.py:138:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:180:def cmd_json(cmd):
03-pipelines/verify/checklib.py:196:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:200:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:224:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:244:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:275:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:283:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:293:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:301:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:337:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:350:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:427:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/daylib.py:22:def qc_for(ctx, v: str) -> dict:
03-pipelines/verify/daylib.py:62:def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:83:def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:101:def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:110:def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:132:def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:175:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/runner.py:44:def utc() -> str:
03-pipelines/verify/runner.py:48:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:68:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:83:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:98:    def run(cx):
03-pipelines/verify/runner.py:107:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:118:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:167:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:175:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:201:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:223:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:240:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:253:    def cell(s, n):
03-pipelines/verify/runner.py:285:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:309:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:323:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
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
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py 1 220; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_selected_run_and_prices.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 130 285; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 115 179; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 62; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 118 165' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 14ms:
     1  """HG7 must inspect rendered controls, all video streams and unmixed audio channels."""
     2  import importlib.util
     3  import json
     4  import math
     5  import struct
     6  import sys
     7  import tempfile
     8  import unittest
     9  import wave
    10  from pathlib import Path
    11  from unittest.mock import patch
    12  
    13  from PIL import Image, ImageDraw, ImageFont
    14  
    15  ENGINE = Path(__file__).resolve().parents[3]
    16  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    17  from cut import common
    18  from verify.ctx import Cmd, Ctx, Shared
    19  
    20  spec = importlib.util.spec_from_file_location("hg7_render_stream_channels", ENGINE / "08-audit/checks/HG7.py")
    21  hg7 = importlib.util.module_from_spec(spec)
    22  spec.loader.exec_module(hg7)
    23  
    24  
    25  class RenderStreamChannelTests(unittest.TestCase):
    26      def setUp(self):
    27          tmp = tempfile.TemporaryDirectory(prefix="hg7-sinks-")
    28          self.addCleanup(tmp.cleanup)
    29          self.root = Path(tmp.name)
    30          self.shared = Shared(self.root, "hg7-sinks", acceptance="selected-run")
    31          self.addCleanup(self.shared.close)
    32          self.ctx = Ctx(self.shared, "HG7")
    33  
    34      def write(self, rel, text):
    35          p = self.root / rel
    36          p.parent.mkdir(parents=True, exist_ok=True)
    37          p.write_text(text)
    38          return p
    39  
    40      def test_rendered_controls_and_css_names_cannot_pass_shipped_text_scan(self):
    41          self.write("07-outputs/selected-run/aeo/offer.css", 'p::before {content:"Acorn Studio"}')
    42          for html in ('<input type="button" value="Acorn Studio">',
    43                       '<input placeholder="Acorn Studio">',
    44                       '<select><option selected>Acorn Studio</option></select>',
    45                       '<style>p::before {content:"Acorn Studio"}</style><p></p>',
    46                       '<style>p::after {content:attr(data-label)}</style><p data-label="Acorn Studio"></p>',
    47                       '<link rel="stylesheet" href="offer.css"><p></p>',
    48                       '<style>p::before {content:"Acorn "}</style><p>Studio</p>'):
    49              with self.subTest(html=html):
    50                  self.write("07-outputs/selected-run/aeo/offer.html", html)
    51                  texts = hg7.shipped_texts(self.ctx)
    52                  self.assertTrue(hg7.name_in("\n".join(texts.values()), ["Acorn Studio"]))
    53          self.assertIn("07-outputs/selected-run/aeo/offer.css", self.ctx.inputs)
    54  
    55      def test_generated_prices_are_scanned_but_inert_attribute_metadata_is_not(self):
    56          for html, priced in (('<input type="button" value="Price: CHF 29">', True),
    57                               ('<style>p::before {content:"Plans start at 29"}</style><p></p>', True),
    58                               ('<p data-note="Acorn Studio $29">Clean copy.</p>', False)):
    59              with self.subTest(html=html):
    60                  self.write("07-outputs/selected-run/offer.html", html)
    61                  text = "\n".join(hg7.shipped_texts(self.ctx).values())
    62                  self.assertEqual(bool(hg7.PRICE.search(text)), priced)
    63                  if not priced:
    64                      self.assertFalse(hg7.name_in(text, ["Acorn Studio"]))
    65  
    66      def test_markdown_raw_html_controls_and_css_are_rendered(self):
    67          self.write("07-outputs/selected-run/offer.md",
    68                     '# Offer\n<input type="button" value="Acorn Studio">'
    69                     '<style>p::after {content:"Price: CHF 29"}</style><p></p>')
    70          text = "\n".join(hg7.shipped_texts(self.ctx).values())
    71          self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
    72          self.assertIsNotNone(hg7.PRICE.search(text))
    73  
    74      def test_html_image_pixels_are_scanned_when_the_name_is_not_in_source(self):
    75          image_path = self.root / "07-outputs/selected-run/label.png"
    76          image_path.parent.mkdir(parents=True)
    77          image = Image.new("RGB", (640, 180), "white")
    78          ImageDraw.Draw(image).text((20, 50), "Acorn Studio", fill="black", font=ImageFont.truetype(hg7.FONT, 64))
    79          image.save(image_path)
    80          self.write("07-outputs/selected-run/offer.html", '<img src="label.png">')
    81          text = "\n".join(hg7.shipped_texts(self.ctx).values())
    82          self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
    83  
    84      def test_missing_or_remote_render_resources_fail_closed_without_network(self):
    85          for resource in ("missing.css", "https://example.invalid/offer.css"):
    86              with self.subTest(resource=resource):
    87                  self.write("07-outputs/selected-run/offer.html", f'<link rel="stylesheet" href="{resource}"><p>Clean</p>')
    88                  with self.assertRaises(hg7.checklib.MeasureError):
    89                      hg7.shipped_texts(self.ctx)
    90  
    91      def test_nfkc_names_match_in_both_directions_and_preserve_boundaries(self):
    92          for text, name in (("Ａｃｏｒｎ Studio", "Acorn Studio"), ("Acorn Studio", "Ａｃｏｒｎ Studio"),
    93                             ("Ａｃｏｒｎ Ｓｔｕｄｉｏ", "Acorn Studio"), ("The oﬃce", "office")):
    94              with self.subTest(text=text, name=name):
    95                  self.assertTrue(hg7.name_in(text, [name]))
    96          self.assertFalse(hg7.name_in("Acorn Studiox", ["Ａｃｏｒｎ Studio"]))
    97          self.assertEqual(hg7.norm("Ａｃｏｒｎ Studio"), "acornstudio")
    98  
    99      def test_billing_labelled_amounts_need_no_currency_or_period(self):
   100          for text in ("Plans start at 29", "Price: CHF 29", "Plan: CHF 29", "Subscription: 29",
   101                       "Plans start at twenty-nine", "Price: BHD 29"):
   102              with self.subTest(text=text):
   103                  self.assertIsNotNone(hg7.PRICE.search(text))
   104  
   105      def test_copula_does_not_turn_throughput_into_a_price(self):
   106          for text in ("We process requests; it is thirty per hour.", "It is thirty per hour.",
   107                       "It's thirty per hour.", "Our system processes requests. It's thirty per day."):
   108              with self.subTest(text=text):
   109                  self.assertIsNone(hg7.PRICE.search(text))
   110          for text in ("It costs thirty per hour.", "Pay thirty per hour.", "Subscribe for thirty per hour.",
   111                       "It's thirty per month.", "Get started for thirty per hour."):
   112              with self.subTest(text=text):
   113                  self.assertIsNotNone(hg7.PRICE.search(text))
   114  
   115      def test_billing_words_do_not_consume_prose_as_a_currency_code_or_cross_sections(self):
   116          for text in ("Strings scanned from the plans of all three formats: 1104",
   117                       "Fix your workflow with software you already pay for\n\nZero Sum Solutions",
   118                       "We tested pricing three times."):
   119              with self.subTest(text=text):
   120                  self.assertIsNone(hg7.PRICE.search(text))
   121  
   122      def test_clean_first_stream_cannot_hide_a_name_in_the_default_second_stream(self):
   123          pngs = []
   124          for i, text in enumerate(("Clean copy", "Acorn Studio")):
   125              p = self.root / f"stream-{i}.png"
   126              image = Image.new("RGB", (640, 360), "black")
   127              ImageDraw.Draw(image).text((30, 130), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
   128              image.save(p)
   129              pngs.append(p)
   130          video = self.root / "two-streams.mkv"
   131          made = self.ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-loop", "1", "-framerate", "2", "-i", str(pngs[0]),
   132                              "-loop", "1", "-framerate", "2", "-i", str(pngs[1]), "-t", "1", "-map", "0:v", "-map", "1:v",
   133                              "-c:v", "libx264", "-pix_fmt", "yuv420p", "-disposition:v:0", "0", "-disposition:v:1", "default", str(video)], cache=False)
   134          self.assertTrue(made.ok, made.out)
   135          directory = self.root / "frames"
   136          directory.mkdir()
   137          frames, complete = hg7.video_frames(self.ctx, video, directory)
   138          self.assertTrue(complete)
   139          self.assertEqual(len(frames), 4)
   140          got = hg7.ocr_images(self.ctx, [(str(p.relative_to(directory)), p) for p in frames], {})
   141          self.assertTrue(all(ok for _, ok, _ in got))
   142          self.assertEqual(sum(hg7.name_in(text, ["Acorn Studio"]) for _, _, text in got), 2)
   143  
   144      def test_incomplete_extra_video_stream_cannot_claim_complete_coverage(self):
   145          streams = [{"index": 0, "nb_read_frames": "1"}, {"index": 2, "nb_read_frames": "2"}]
   146          directory = self.root / "frames"
   147          directory.mkdir()
   148  
   149          def sh(argv, **kw):
   150              if argv[0] == "ffprobe":
   151                  return Cmd(argv, 0, json.dumps({"streams": streams}), 0)
   152              Path(str(argv[-1]) % 1).write_bytes(b"partial frame")
   153              return Cmd(argv, 0, "", 0)
   154  
   155          with patch.object(self.ctx, "sh", side_effect=sh):
   156              _, complete = hg7.video_frames(self.ctx, self.root / "video.mkv", directory)
   157          self.assertFalse(complete)
   158  
   159      def audio_part(self, *, silent=False, metadata=None, fail_channel=None):
   160          self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Acorn Studio"], name_approved=False, price_approved=False)))
   161          video = self.write("07-outputs/selected-run/day01/v1/final-9x16.mp4", "unused video fixture")
   162          self.write("07-outputs/selected-run/day01/v1/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean copy\n")
   163          audio = self.root / "07-outputs/selected-run/voice.wav"
   164          with wave.open(str(audio), "wb") as out:
   165              out.setparams((2, 2, 16000, 0, "NONE", "not compressed"))
   166              signal = [0 if silent else round(15000 * math.sin(i * math.tau * 440 / 16000)) for i in range(8000)]
   167              out.writeframes(b"".join(struct.pack("<hh", value, -value) for value in signal))
   168          original_sh, heard = self.ctx.sh, []
   169  
   170          def sh(argv, **kw):
   171              if argv[0] == "ffprobe":
   172                  if Path(argv[-1]) == video:
   173                      return Cmd(argv, 0, '{"streams": []}', 0)
   174                  if metadata is not None:
   175                      return Cmd(argv, 0, json.dumps({"streams": metadata}), 0)
   176                  return original_sh(argv, **kw)
   177              if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
   178                  return original_sh(argv, **kw)
   179              if "-otxt" in argv:
   180                  with wave.open(argv[argv.index("-f") + 1], "rb") as wav:
   181                      samples = wav.readframes(wav.getnframes())
   182                      heard.append(any(struct.unpack("<" + "h" * (len(samples) // 2), samples)))
   183                  stem = Path(argv[argv.index("-of") + 1])
   184                  stem.with_suffix(".txt").write_text("Acorn Studio" if heard[-1] else "")
   185                  stem.with_suffix(".json").write_text('{"transcription": []}')
   186                  return Cmd(argv, 1 if len(heard) == fail_channel else 0, "", 0)
   187              return Cmd(argv, 1, "unrelated sink not exercised", 0)
   188  
   189          with patch.object(self.ctx, "sh", side_effect=sh), \
   190                  patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
   191                  patch.object(hg7, "video_frames", return_value=([], False)), \
   192                  patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
   193              result = hg7.run(self.ctx)
   194          return next(p for p in result["parts"] if p["name"].startswith("own transcript")), heard
   195  
   196      def test_opposite_phase_channels_do_not_cancel_before_transcription(self):
   197          part, heard = self.audio_part()
   198          self.assertFalse(part["ok"], part["detail"])
   199          self.assertEqual(heard, [True, True])
   200          self.assertIn("Acorn Studio", part["detail"])
   201  
   202      def test_silent_channels_each_need_successful_empty_transcription(self):
   203          part, heard = self.audio_part(silent=True)
   204          self.assertTrue(part["ok"], part["detail"])
   205          self.assertEqual(heard, [False, False])
   206  
   207      def test_missing_or_invalid_channel_count_fails_closed(self):
   208          for channels in (None, 0, -1, True, "2"):
   209              with self.subTest(channels=channels):
   210                  part, _ = self.audio_part(silent=True, metadata=[{"index": 0, "channels": channels}])
   211                  self.assertFalse(part["ok"], part["detail"])
   212  
   213      def test_failed_second_channel_cannot_pass_as_silence(self):
   214          part, _ = self.audio_part(silent=True, fail_channel=2)
   215          self.assertFalse(part["ok"], part["detail"])
   216  
   217  
   218  if __name__ == "__main__":
   219      unittest.main()
     1  """HG7 scans the selected run and distinguishes prices from time and effort."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest.mock import patch
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  from cut import common
    13  from verify.ctx import Cmd, Ctx, Shared
    14  
    15  spec = importlib.util.spec_from_file_location("hg7_selected_run_and_prices", ENGINE / "08-audit/checks/HG7.py")
    16  hg7 = importlib.util.module_from_spec(spec)
    17  spec.loader.exec_module(hg7)
    18  
    19  
    20  class SelectedRunAndPriceTests(unittest.TestCase):
    21      def setUp(self):
    22          temp = tempfile.TemporaryDirectory()
    23          self.addCleanup(temp.cleanup)
    24          self.root = Path(temp.name)
    25          self.shared = Shared(self.root, "hg7-regression", acceptance="selected-run")
    26          self.addCleanup(self.shared.close)
    27          self.ctx = Ctx(self.shared, "HG7")
    28          self.brand = {"name_candidates": ["Nova"], "name_approved": False, "price_approved": False}
    29          self.write("05-brand/brand.json", json.dumps(self.brand))
    30          self.media = ("day01/v1/final-9x16.mp4", "product/film-16x9.mp4", "stills/card.png", "day01/v1/cover.png")
    31          for run in ("acceptance-01", "selected-run"):
    32              for media in self.media:
    33                  self.write(f"07-outputs/{run}/{media}", "Clean content.")
    34              self.write(f"07-outputs/{run}/day01/v1/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean caption\n")
    35          self.speech = {}
    36  
    37      def write(self, rel, text):
    38          path = self.root / rel
    39          path.parent.mkdir(parents=True, exist_ok=True)
    40          path.write_text(text)
    41          return path
    42  
    43      def parts(self):
    44          extracted = {}
    45  
    46          def frames(ctx, video, directory):
    47              images = []
    48              for i in range(20):
    49                  image = directory / f"f{i:08d}.png"
    50                  image.write_text(video.read_text())
    51                  images.append(image)
    52              return images, True
    53  
    54          def sh(argv, **kw):
    55              if argv[0] == hg7.TESS:
    56                  return Cmd(argv, 0, Path(argv[1]).read_text(), 0)
    57              if argv[0] == "ffprobe":
    58                  return Cmd(argv, 0, '{"streams": [{"index": 1}]}', 0)
    59              if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
    60                  source = Path(argv[argv.index("-i") + 1])
    61                  extracted[str(argv[-1])] = self.speech.get(source, "Clean speech.")
    62                  Path(argv[-1]).write_bytes(b"audio fixture")
    63                  return Cmd(argv, 0, "", 0)
    64              if "-otxt" in argv:
    65                  stem = Path(argv[argv.index("-of") + 1])
    66                  stem.with_suffix(".txt").write_text(extracted[argv[argv.index("-f") + 1]])
    67                  return Cmd(argv, 0, "", 0)
    68              return Cmd(argv, 1, "unrelated sink not exercised", 0)
    69  
    70          with patch.object(self.ctx, "sh", side_effect=sh), \
    71                  patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
    72                  patch.object(hg7, "video_frames", side_effect=frames), \
    73                  patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
    74              result = hg7.run(self.ctx)
    75          return [next(p for p in result["parts"] if p["name"].startswith(prefix))
    76                  for prefix in ("no withheld name", "own OCR", "own transcript")]
    77  
    78      def test_selected_run_names_in_videos_stills_and_covers_fail_ocr(self):
    79          for media in self.media:
    80              with self.subTest(media=media):
    81                  path = self.write(f"07-outputs/selected-run/{media}", "We call it Nova.")
    82                  part = self.parts()[1]
    83                  self.assertFalse(part["ok"], part["detail"])
    84                  self.assertIn(f"selected-run/{media}", part["detail"])
    85                  path.write_text("Clean content.")
    86  
    87      def test_selected_run_spoken_names_fail_transcript_scan(self):
    88          for media in self.media[:2]:
    89              with self.subTest(media=media):
    90                  self.speech = {self.ctx.O / media: "We call it Nova."}
    91                  part = self.parts()[2]
    92                  self.assertFalse(part["ok"], part["detail"])
    93                  self.assertIn(f"selected-run/{media}", part["detail"])
    94  
    95      def test_old_run_cannot_supply_media_evidence(self):
    96          for media in self.media:
    97              path = self.write(f"07-outputs/acceptance-01/{media}", "Nova costs USD 29.")
    98              self.speech[path] = "Nova costs USD 29."
    99          for part in self.parts():
   100              self.assertTrue(part["ok"], part["detail"])
   101  
   102      def test_nonmonetary_costs_pass_all_text_sinks(self):
   103          for text in ("This step costs one minute", "It costs twenty nine minutes.", "Cost: twenty-nine seconds",
   104                       "It costs one hundred and fifty seconds.", "Cost: 29.99 minutes", "It costs 1,000 clicks."):
   105              with self.subTest(text=text):
   106                  self.set_text(text)
   107                  for part in self.parts():
   108                      self.assertTrue(part["ok"], part["detail"])
   109  
   110      def test_colloquial_currencies_and_suffixes_fail_all_text_sinks(self):
   111          for text in ("Twenty nine bucks a month", "Only 29$ a month", "29.99 $", "twenty-nine quid",
   112                       "Only 29€ a month", "Only 29£ a month", "It costs one minute and 29 bucks."):
   113              with self.subTest(text=text):
   114                  self.set_text(text)
   115                  for part in self.parts():
   116                      self.assertFalse(part["ok"], part["detail"])
   117  
   118      def test_yen_prices_fail_all_text_sinks(self):
   119          for text in ("¥2900", "2900¥", "￥2900", "JPY 2900", "2900 yen", "twenty-nine yen"):
   120              with self.subTest(text=text):
   121                  self.set_text(text)
   122                  for part in self.parts():
   123                      self.assertFalse(part["ok"], part["detail"])
   124  
   125      def test_standalone_throughput_passes_all_text_sinks(self):
   126          for text in ("Thirty per hour.", "30/hour", "Five per day.", "Five daily.",
   127                       "Twenty-nine per week.", "Thirty hourly.", "(Thirty per hour.)"):
   128              with self.subTest(text=text):
   129                  self.set_text(text)
   130                  for part in self.parts():
   131                      self.assertTrue(part["ok"], part["detail"])
   132  
   133      def test_hourly_rates_with_monetary_context_fail_all_text_sinks(self):
   134          for text in ("Costs thirty per hour.", "Thirty per hour fee.", "Only thirty per hour.",
   135                       "Pay 30/hour.", "It's thirty per hour.", "¥2900 per hour."):
   136              with self.subTest(text=text):
   137                  self.set_text(text)
   138                  for part in self.parts():
   139                      self.assertFalse(part["ok"], part["detail"])
   140  
   141      def test_rendered_yen_is_caught_and_throughput_is_clean(self):
   142          from PIL import Image, ImageDraw, ImageFont
   143  
   144          images = []
   145          for label, text in (("yen", "¥2900"), ("throughput", "Thirty per hour.")):
   146              path = self.root / f"{label}.png"
   147              image = Image.new("RGB", (1080, 400), "black")
   148              ImageDraw.Draw(image).text((30, 150), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
   149              image.save(path)
   150              images.append((label, path))
   151          got = hg7.ocr_images(hg7.BoundedCtx(self.ctx, seconds=30), images, {})
   152          self.assertTrue(all(ok for _, ok, _ in got))
   153          self.assertRegex(got[0][2], r"[¥￥]\s*2,?900")
   154          self.assertRegex(got[1][2], r"(?i)thirty\s+per\s+hour")
   155          self.assertEqual([label for label, _, text in got if hg7.PRICE.search(text)], ["yen"])
   156  
   157      def test_prices_still_require_approval_and_billing_rates_stay_blocked(self):
   158          for text in ("Cost: twenty-nine", "It costs 29.99", "Costs five per day", "Costs one per minute",
   159                       "This step costs one minute and USD 29."):
   160              with self.subTest(text=text):
   161                  self.assertIsNotNone(hg7.PRICE.search(text))
   162          self.brand["price_approved"] = True
   163          self.write("05-brand/brand.json", json.dumps(self.brand))
   164          self.set_text("Twenty nine bucks a month; only 29$ a month.")
   165          for part in self.parts():
   166              self.assertTrue(part["ok"], part["detail"])
   167  
   168      def set_text(self, text):
   169          self.write("07-outputs/selected-run/day01/v1/caption-ig.txt", text)
   170          path = self.write("07-outputs/selected-run/product/film-16x9.mp4", text)

 succeeded in 215ms:
   130      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   131          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   132              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   133          self.root = root
   134          self.run_id = run_id
   135          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   136          self._cmds: dict[tuple, Future] = {}
   137          self._lock = threading.Lock()
   138          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   139          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   140  
   141      def close(self) -> None:
   142          self.pool.shutdown(wait=False, cancel_futures=True)
   143  
   144  
   145  class Ctx:
   146      def __init__(self, shared: Shared, rid: str):
   147          self.shared = shared
   148          self.rid = rid
   149          self.root = shared.root
   150          self.O = self.root / "07-outputs" / shared.acceptance
   151          self.A = self.root / "08-audit" / shared.acceptance
   152          self.commands: list[dict] = []
   153          self.inputs: dict[str, str] = {}
   154          self.artefacts: list[str] = []
   155          self.notes: list[str] = []
   156          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   157          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   158          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   159  
   160      # ---- files -------------------------------------------------------------------------------------------
   161      def path(self, rel: str | Path) -> Path:
   162          p = Path(rel)
   163          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   164          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   165                                   (Path("08-audit/acceptance-01"), self.A)):
   166              if not p.is_absolute() and p.is_relative_to(legacy):
   167                  return selected / p.relative_to(legacy)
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
   183          # Metadata can be restored after a same-size edit. Only the current bytes prove a manifest.
   184          h = sha256_file(p)
   185          self.inputs[self.rel(p)] = h
   186          return h
   187  
   188      def json(self, rel: str | Path, default: Any = None) -> Any:
   189          p = self.path(rel)
   190          if not p.is_file():
   191              return default
   192          self.sha(p)
   193          try:
   194              return json.loads(p.read_text(encoding="utf-8"))
   195          except (OSError, ValueError):
   196              return default
   197  
   198      def text(self, rel: str | Path, default: str = "") -> str:
   199          p = self.path(rel)
   200          if not p.is_file():
   201              return default
   202          self.sha(p)
   203          return p.read_text(encoding="utf-8", errors="replace")
   204  
   205      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   206          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   207          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   208          out = []
   209          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   210              ln = ln.strip()
   211              if not ln:
   212                  continue
   213              try:
   214                  row = json.loads(ln)
   215              except ValueError:
   216                  row = None
   217              if isinstance(row, dict):
   218                  out.append(row)
   219              elif strict:
   220                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   221          return out
   222  
   223      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   224          base = self.path(rel)
   225          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   226  
   227      def art(self, *rels: str | Path) -> None:
   228          for r in rels:
   229              s = self.rel(r)
   230              if s not in self.artefacts:
   231                  self.artefacts.append(s)
   232  
   233      # ---- commands ----------------------------------------------------------------------------------------
   234      def _env(self, extra: dict | None = None) -> dict:
   235          env = envsafe.tool_env()
   236          env["ZS_ENGINE_ROOT"] = str(self.root)
   237          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   238          env.update(extra or {})
   239          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   240              env = envsafe.tool_env(env)
   241          return env
   242  
   243      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   244          t0 = time.time()
   245          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   246          if hit:
   247              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   248          try:
   249              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   250                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   251              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   252              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   253              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   254                         truncated=big)
   255          except subprocess.TimeoutExpired as exc:
   256              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   257              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   258          except OSError as exc:
   259              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   260  
   261      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   262             cache: bool = True, async_: bool = False) -> Cmd:
   263          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   264          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   265          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   266          if cache and (key in self._ran or self.nocache):
   267              cache = False
   268          self._ran.add(key)
   269          if not cache:
   270              cmd = self._run(argv, timeout, cwd, env)
   271          else:
   272              with self.shared._lock:
   273                  fut = self.shared._cmds.get(key)
   274                  mine = fut is None
   275                  if mine:
   276                      fut = Future()
   277                      self.shared._cmds[key] = fut
   278              if mine:
   279                  try:
   280                      fut.set_result(self._run(argv, timeout, cwd, env))
   281                  except BaseException as exc:         # pragma: no cover - _run does not raise
   282                      fut.set_exception(exc)
   283              cmd = fut.result()
   284          self.commands.append(cmd.record())
   285          return cmd
   115  def tempdir(prefix: str = "verify-") -> Path:
   116      return Path(tempfile.mkdtemp(prefix=prefix))
   117  
   118  
   119  def rmtree(p: Path) -> None:
   120      shutil.rmtree(p, ignore_errors=True)
   121  
   122  
   123  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   124      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   125      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   126  
   127  
   128  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   129      es = qc_checks(qc, *rubrics)
   130      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   131      return (bool(es) and not bad), bad
   132  
   133  
   134  def count_words(s: str) -> int:
   135      return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   136  
   137  
   138  def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   139      """Run installed pytest over `paths`, offline with temporary caches, and return a part. It passes only when pytest exits 0, at least `min_tests`
   140      passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   141      about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   142      function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   143      needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   144      # Create scratch in the child so wrappers that set TMPDIR or sandbox writes keep it inside their own boundary.
   145      launch = '''import os, runpy, tempfile
   146  with tempfile.TemporaryDirectory(prefix="verify-pytest-") as scratch:
   147      for name, subdir in {"TMPDIR": "", "UV_CACHE_DIR": "uv-cache", "UV_PYTHON_INSTALL_DIR": "python",
   148                           "XDG_CACHE_HOME": "cache", "PIP_CACHE_DIR": "pip-cache", "PYTHONUSERBASE": "user"}.items():
   149          os.environ[name] = os.path.join(scratch, subdir)
   150      os.environ.update(UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", PIP_NO_INDEX="1", PYTHONDONTWRITEBYTECODE="1")
   151      tempfile.tempdir = scratch
   152      runpy.run_module("pytest", run_name="__main__")
   153  '''
   154      argv = [sys.executable, "-B", "-c", launch, "-q", "-p", "no:cacheprovider",
   155              "-rA", *extra, *paths]
   156      c = ctx.sh(argv, timeout=900)
   157      # Captured test stdout precedes pytest's own final report and proves no result.
   158      headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
   159      report = c.out[headers[-1].end():] if headers else ""
   160      summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
   161      summary = summaries[-1] if summaries else ""
   162      m = re.search(r"(\d+) passed", summary)
   163      f = re.search(r"(\d+) failed", summary)
   164      n = int(m.group(1)) if m else 0
   165      failed = re.findall(r"^FAILED (\S+)", report, re.M)
   166      passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
   167      passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
   168      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
   169      missing = [r for r in require if r not in passed_names and not ("::" in r and any(
   170          re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
   171      ok = c.ok and n >= min_tests and not f and not not_run and not missing
   172      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   173      if not_run:
   174          detail += f"; not run or not clean: {not_run}"
   175      if require:
   176          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   177      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   178  
   179  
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
   118  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
   119      root = shared.root
   120      P = paths(root, shared.acceptance)
   121      src_rel = f"08-audit/checks/{row.id}.py"
   122      src = root / src_rel
   123      cx = ctxmod.Ctx(shared, row.id)
   124      t0 = time.time()
   125      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   126                   "requirement": row.text[:600], "proof": row.proof,
   127                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   128                   "check_file": src_rel}
   129      gate = codegate.check_record(root, row.id, src_rel)
   130      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   131                          "core_ok": core_ok, "core_reason": core_reason}
   132      try:
   133          if not src.is_file():
   134              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   135          else:
   136              res = load_check(src)(cx)
   137              if not isinstance(res, dict) or "passed" not in res:
   138                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   139      except Exception as exc:                         # a crash scores 0 and says where
   140          tb = traceback.format_exc().splitlines()
   141          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   142      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   143          res["passed"] = False
   144      pend = human_records_pending(shared, row)
   145      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   146          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   147                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   148      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   149      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   150          res["passed"] = False
   151      would_pass = res.get("passed") is True
   152      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   153      passed = would_pass and gate.ok and core_ok
   154      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   155      if gated:
   156          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   157      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   158      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   159                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   160                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   161                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   162      if write:
   163          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   164      return rec
   165  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '08-audit/checks/HG7.py|browser|RTF|animated|mobile|viewport|delayed|display:none|hidden' 08-audit/findings.jsonl; ls -la /opt/homebrew/bin/python3 /opt/homebrew/bin/tesseract .venv ../.venv /tmp" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:125:{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"R
08-audit/findings.jsonl:372:{"file":"08-audit/checks/D8.py","finding_ids":["R459","R077"],"fix":"Each embedded cut out_t must be within 0.05 s of the edl cut at the same index; nine rules each with a non-empty 'rule'; replayCut must be defined and called in script text with comments stripped. Clicking the controls in a browser is not done.","id":"P13-D8-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:408:{"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16p
08-audit/findings.jsonl:426:{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","t
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:504:{"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived 
08-audit/findings.jsonl:532:{"file":"08-audit/checks/J1.py","finding_ids":["R367"],"fix":"Every receipt must be a single-line string and either sent true with exactly 'posted ts=N.N' or a 'skipped (sent within Ns)' rate-limit skip; anything else fails; the line must name its job and slot and a non-empty existing log; alert.py source must send to the 'alerts' channel.","id":"P13-J1-6","package":"P13","severity":"WARN","source
ls: ../.venv: No such file or directory
ls: .venv: No such file or directory
lrwxr-xr-x@ 1 zero-suminc.  admin  40 Nov  6 20:12 /opt/homebrew/bin/python3 -> ../Cellar/python@3.15/3.15.2/bin/python3
lrwxr-xr-x@ 1 zero-suminc.  admin  39 Nov  6 20:13 /opt/homebrew/bin/tesseract -> ../Cellar/tesseract/5.5.4/bin/tesseract
lrwxr-xr-x@ 1 root          wheel  11 Jun 24 19:29 /tmp -> private/tmp

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_render_stream_channel_findings.py 1 122; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'whisper_model|def rules|rules.name|rules.price|frame_findings' 03-pipelines/cut/common.py 03-pipelines/qc/checks.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def test_|write|subprocess|shutil|requests|client|urllib' 03-pipelines/qc/tests/test_checks.py 03-pipelines/qc/tests/test_tick.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 135ms:
     1  """HG7 must inspect rendered controls, all video streams and unmixed audio channels."""
     2  import importlib.util
     3  import json
     4  import math
     5  import struct
     6  import sys
     7  import tempfile
     8  import unittest
     9  import wave
    10  from pathlib import Path
    11  from unittest.mock import patch
    12  
    13  from PIL import Image, ImageDraw, ImageFont
    14  
    15  ENGINE = Path(__file__).resolve().parents[3]
    16  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    17  from cut import common
    18  from verify.ctx import Cmd, Ctx, Shared
    19  
    20  spec = importlib.util.spec_from_file_location("hg7_render_stream_channels", ENGINE / "08-audit/checks/HG7.py")
    21  hg7 = importlib.util.module_from_spec(spec)
    22  spec.loader.exec_module(hg7)
    23  
    24  
    25  class RenderStreamChannelTests(unittest.TestCase):
    26      def setUp(self):
    27          tmp = tempfile.TemporaryDirectory(prefix="hg7-sinks-")
    28          self.addCleanup(tmp.cleanup)
    29          self.root = Path(tmp.name)
    30          self.shared = Shared(self.root, "hg7-sinks", acceptance="selected-run")
    31          self.addCleanup(self.shared.close)
    32          self.ctx = Ctx(self.shared, "HG7")
    33  
    34      def write(self, rel, text):
    35          p = self.root / rel
    36          p.parent.mkdir(parents=True, exist_ok=True)
    37          p.write_text(text)
    38          return p
    39  
    40      def test_rendered_controls_and_css_names_cannot_pass_shipped_text_scan(self):
    41          self.write("07-outputs/selected-run/aeo/offer.css", 'p::before {content:"Acorn Studio"}')
    42          for html in ('<input type="button" value="Acorn Studio">',
    43                       '<input placeholder="Acorn Studio">',
    44                       '<select><option selected>Acorn Studio</option></select>',
    45                       '<style>p::before {content:"Acorn Studio"}</style><p></p>',
    46                       '<style>p::after {content:attr(data-label)}</style><p data-label="Acorn Studio"></p>',
    47                       '<link rel="stylesheet" href="offer.css"><p></p>',
    48                       '<style>p::before {content:"Acorn "}</style><p>Studio</p>'):
    49              with self.subTest(html=html):
    50                  self.write("07-outputs/selected-run/aeo/offer.html", html)
    51                  texts = hg7.shipped_texts(self.ctx)
    52                  self.assertTrue(hg7.name_in("\n".join(texts.values()), ["Acorn Studio"]))
    53          self.assertIn("07-outputs/selected-run/aeo/offer.css", self.ctx.inputs)
    54  
    55      def test_generated_prices_are_scanned_but_inert_attribute_metadata_is_not(self):
    56          for html, priced in (('<input type="button" value="Price: CHF 29">', True),
    57                               ('<style>p::before {content:"Plans start at 29"}</style><p></p>', True),
    58                               ('<p data-note="Acorn Studio $29">Clean copy.</p>', False)):
    59              with self.subTest(html=html):
    60                  self.write("07-outputs/selected-run/offer.html", html)
    61                  text = "\n".join(hg7.shipped_texts(self.ctx).values())
    62                  self.assertEqual(bool(hg7.PRICE.search(text)), priced)
    63                  if not priced:
    64                      self.assertFalse(hg7.name_in(text, ["Acorn Studio"]))
    65  
    66      def test_markdown_raw_html_controls_and_css_are_rendered(self):
    67          self.write("07-outputs/selected-run/offer.md",
    68                     '# Offer\n<input type="button" value="Acorn Studio">'
    69                     '<style>p::after {content:"Price: CHF 29"}</style><p></p>')
    70          text = "\n".join(hg7.shipped_texts(self.ctx).values())
    71          self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
    72          self.assertIsNotNone(hg7.PRICE.search(text))
    73  
    74      def test_html_image_pixels_are_scanned_when_the_name_is_not_in_source(self):
    75          image_path = self.root / "07-outputs/selected-run/label.png"
    76          image_path.parent.mkdir(parents=True)
    77          image = Image.new("RGB", (640, 180), "white")
    78          ImageDraw.Draw(image).text((20, 50), "Acorn Studio", fill="black", font=ImageFont.truetype(hg7.FONT, 64))
    79          image.save(image_path)
    80          self.write("07-outputs/selected-run/offer.html", '<img src="label.png">')
    81          text = "\n".join(hg7.shipped_texts(self.ctx).values())
    82          self.assertTrue(hg7.name_in(text, ["Acorn Studio"]))
    83  
    84      def test_missing_or_remote_render_resources_fail_closed_without_network(self):
    85          for resource in ("missing.css", "https://example.invalid/offer.css"):
    86              with self.subTest(resource=resource):
    87                  self.write("07-outputs/selected-run/offer.html", f'<link rel="stylesheet" href="{resource}"><p>Clean</p>')
    88                  with self.assertRaises(hg7.checklib.MeasureError):
    89                      hg7.shipped_texts(self.ctx)
    90  
    91      def test_nfkc_names_match_in_both_directions_and_preserve_boundaries(self):
    92          for text, name in (("Ａｃｏｒｎ Studio", "Acorn Studio"), ("Acorn Studio", "Ａｃｏｒｎ Studio"),
    93                             ("Ａｃｏｒｎ Ｓｔｕｄｉｏ", "Acorn Studio"), ("The oﬃce", "office")):
    94              with self.subTest(text=text, name=name):
    95                  self.assertTrue(hg7.name_in(text, [name]))
    96          self.assertFalse(hg7.name_in("Acorn Studiox", ["Ａｃｏｒｎ Studio"]))
    97          self.assertEqual(hg7.norm("Ａｃｏｒｎ Studio"), "acornstudio")
    98  
    99      def test_billing_labelled_amounts_need_no_currency_or_period(self):
   100          for text in ("Plans start at 29", "Price: CHF 29", "Plan: CHF 29", "Subscription: 29",
   101                       "Plans start at twenty-nine", "Price: BHD 29"):
   102              with self.subTest(text=text):
   103                  self.assertIsNotNone(hg7.PRICE.search(text))
   104  
   105      def test_copula_does_not_turn_throughput_into_a_price(self):
   106          for text in ("We process requests; it is thirty per hour.", "It is thirty per hour.",
   107                       "It's thirty per hour.", "Our system processes requests. It's thirty per day."):
   108              with self.subTest(text=text):
   109                  self.assertIsNone(hg7.PRICE.search(text))
   110          for text in ("It costs thirty per hour.", "Pay thirty per hour.", "Subscribe for thirty per hour.",
   111                       "It's thirty per month.", "Get started for thirty per hour."):
   112              with self.subTest(text=text):
   113                  self.assertIsNotNone(hg7.PRICE.search(text))
   114  
   115      def test_billing_words_do_not_consume_prose_as_a_currency_code_or_cross_sections(self):
   116          for text in ("Strings scanned from the plans of all three formats: 1104",
   117                       "Fix your workflow with software you already pay for\n\nZero Sum Solutions",
   118                       "We tested pricing three times."):
   119              with self.subTest(text=text):
   120                  self.assertIsNone(hg7.PRICE.search(text))
   121  
   122      def test_clean_first_stream_cannot_hide_a_name_in_the_default_second_stream(self):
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
03-pipelines/cut/common.py:150:def whisper_model() -> Path:
03-pipelines/cut/common.py:181:    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
03-pipelines/qc/checks.py:654:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
03-pipelines/qc/checks.py:666:    price_hits = [f for f in found + frame_findings if "price" in f]
03-pipelines/qc/checks.py:667:    name_hits = [f for f in found + frame_findings if "name" in f]
03-pipelines/qc/checks.py:668:    promise = [f for f in found + frame_findings if "banned" in f]
03-pipelines/qc/checks.py:669:    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
03-pipelines/qc/checks.py:676:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:677:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
03-pipelines/qc/tests/test_checks.py:25:    def test_edit_distance(self):
03-pipelines/qc/tests/test_checks.py:30:    def test_percentile(self):
03-pipelines/qc/tests/test_checks.py:35:    def test_align_cues_pairs_words_through_a_miss(self):
03-pipelines/qc/tests/test_checks.py:47:    def test_all_heard_passes(self):
03-pipelines/qc/tests/test_checks.py:52:    def test_lost_negation_is_caught(self):
03-pipelines/qc/tests/test_checks.py:61:    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
03-pipelines/qc/tests/test_checks.py:68:    def test_lost_content_word_needs_a_decision(self):
03-pipelines/qc/tests/test_checks.py:79:    def test_onset_after_pause_matches_cue_start(self):
03-pipelines/qc/tests/test_checks.py:86:    def test_late_caption_shows_up(self):
03-pipelines/qc/tests/test_checks.py:93:    def test_summary_counts_levels(self):
03-pipelines/qc/tests/test_checks.py:134:    def test_clean_passes_everything(self):
03-pipelines/qc/tests/test_checks.py:137:    def test_each_doctored_property_fails_its_own_check(self):
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:157:    def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
03-pipelines/qc/tests/test_checks.py:167:    def test_two_takes_of_one_line_fail(self):
03-pipelines/qc/tests/test_checks.py:171:    def test_near_identical_different_takes_have_high_similarity(self):
03-pipelines/qc/tests/test_checks.py:175:    def test_distinct_lines_pass(self):
03-pipelines/qc/tests/test_checks.py:184:    def test_empty_frame_fails_safe_zone(self):
03-pipelines/qc/tests/test_checks.py:189:    def test_outside_band_fails_inside_passes(self):
03-pipelines/qc/tests/test_checks.py:193:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:199:    def test_font_check(self):
03-pipelines/qc/tests/test_checks.py:204:    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
03-pipelines/qc/tests/test_checks.py:211:    def test_ocr_phrase_threshold(self):
03-pipelines/qc/tests/test_checks.py:218:    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
03-pipelines/qc/tests/test_checks.py:237:    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
03-pipelines/qc/tests/test_checks.py:248:    def test_schedule_passes_when_clean(self):
03-pipelines/qc/tests/test_checks.py:252:    def test_overlapping_chunks_fail(self):
03-pipelines/qc/tests/test_checks.py:255:    def test_wrong_words_or_no_schedule_fail(self):
03-pipelines/qc/tests/test_checks.py:262:    def test_late_chunk_is_a_warning(self):
03-pipelines/qc/tests/test_checks.py:271:    def test_day_label_strict_vs_loose(self):
03-pipelines/qc/tests/test_checks.py:278:    def test_begging_in_any_part_fails(self):
03-pipelines/qc/tests/test_checks.py:283:    def test_first_frame_goes_to_a_person_when_jev_is_down(self):
03-pipelines/qc/tests/test_checks.py:288:            subprocess_run = __import__("subprocess").run
03-pipelines/qc/tests/test_checks.py:289:            subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
03-pipelines/qc/tests/test_checks.py:294:    def test_local_only_first_frame_never_asks_jev(self):
03-pipelines/qc/tests/test_checks.py:300:            __import__("subprocess").run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
03-pipelines/qc/tests/test_checks.py:307:    def test_jev_ask_refuses_images_when_local_only(self):
03-pipelines/qc/tests/test_checks.py:326:    def test_recorded_filler_is_fine(self):
03-pipelines/qc/tests/test_checks.py:330:    def test_unrecorded_word_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:334:    def test_negation_or_undecided_content_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:344:    def test_missing_take_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:350:    def test_real_code_is_clean(self):
03-pipelines/qc/tests/test_checks.py:355:    def test_network_import_and_posting_host_are_found(self):
03-pipelines/qc/tests/test_checks.py:359:            (Path(t) / "cut" / "x.py").write_text("import requests\n")
03-pipelines/qc/tests/test_checks.py:360:            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
03-pipelines/qc/tests/test_checks.py:375:    def test_clean_scan_passes_but_the_tick_is_still_human(self):
03-pipelines/qc/tests/test_checks.py:381:    def test_scan_of_another_file_fails(self):
03-pipelines/qc/tests/test_checks.py:384:    def test_short_or_partial_coverage_fails(self):
03-pipelines/qc/tests/test_checks.py:388:    def test_jev_gap_fails(self):
03-pipelines/qc/tests/test_checks.py:392:    def test_excerpt_residual_or_missing_record_fails(self):
03-pipelines/qc/tests/test_checks.py:396:    def test_only_a_verified_tick_turns_the_tick_on(self):
03-pipelines/qc/tests/test_checks.py:417:    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
03-pipelines/qc/tests/test_checks.py:427:    def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
03-pipelines/qc/tests/test_checks.py:429:        import shutil
03-pipelines/qc/tests/test_checks.py:430:        import subprocess
03-pipelines/qc/tests/test_checks.py:445:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-t", "1", "-r", "5", "-pix_fmt", "yuv420p", str(vid)],
03-pipelines/qc/tests/test_checks.py:454:            shutil.rmtree(tmp, ignore_errors=True)
03-pipelines/qc/tests/test_tick.py:5:import shutil
03-pipelines/qc/tests/test_tick.py:37:            shutil.copy(root / rel, tmp / rel)
03-pipelines/qc/tests/test_tick.py:42:        self.v1.write_bytes(b"first video bytes")
03-pipelines/qc/tests/test_tick.py:43:        self.v2.write_bytes(b"second video bytes")
03-pipelines/qc/tests/test_tick.py:69:    def test_nothing_registered_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:74:    def test_a_person_approving_the_exact_video_ticks_it(self):
03-pipelines/qc/tests/test_tick.py:82:    def test_registered_without_a_reply_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:87:    def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
03-pipelines/qc/tests/test_tick.py:95:    def test_changed_bytes_after_approval_are_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:98:        self.v1.write_bytes(b"first video bytes, edited afterwards")
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:102:        (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
03-pipelines/qc/tests/test_tick.py:103:        (self.v2.parent / "tick-day01-v2.json").write_text("{}")
03-pipelines/qc/tests/test_tick.py:106:    def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:113:    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:128:    def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, subprocess, sys, types, re; reader=\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"; masked=subprocess.check_output([sys.executable,\"-B\",reader,\"08-audit/checks/HG7.py\"],text=True); source=\"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \",\"\",line) for line in masked.splitlines()); tree=ast.parse(source); tree.body=[n for n in tree.body if not isinstance(n,ast.ImportFrom) or not (n.module or \"\").startswith(\"verify\")]; ns={}; exec(compile(tree,\"HG7-masked\",\"exec\"),ns); samples={\"Unicode price\":\"Price: ＄２９\", \"zero width price\":\"Price: "'$'"\\u200b29\", \"ordinary cost\":\"It costs 29 minutes.\", \"RTF escaped price\":r\"{\\rtf1\\ansi \\u36?29}\", \"unit prefix\":\"USD 29.99\", \"hidden candidate\":ns[\"page_text\"](\"<p hidden>Acorn Studio</p><p>Clean</p>\")}; print([(k,bool(ns[\"PRICE\"].search(v)),ns[\"name_in\"](v,[\"Acorn Studio\"])) for k,v in samples.items()]); import importlib.util; print(\"playwright\",bool(importlib.util.find_spec(\"playwright\")),\"Pillow\",bool(importlib.util.find_spec(\"PIL\")))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 17ms:
[('Unicode price', False, False), ('zero width price', False, False), ('ordinary cost', False, False), ('RTF escaped price', False, False), ('unit prefix', True, False), ('hidden candidate', False, True)]
playwright True Pillow True

codex
I confirmed two gaps in the text scan: it misses a price written with a fullwidth dollar sign, and it flags withheld names inside hidden HTML. I’m checking the browser-specific paths and excluding causes already tracked in the findings log.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_incomplete_html_evidence.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_embedded_prices_and_text_deliverables.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg7_acceptance.py 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/checks.py 654 702; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 150 169; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 270 320; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 400 454; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_tick.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 73ms:
     1  """Incomplete HTML measurements fail the gate without aborting the remaining scan."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest.mock import patch
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  from verify.ctx import Cmd, Ctx, Shared
    13  
    14  spec = importlib.util.spec_from_file_location("hg7_incomplete_html", ENGINE / "08-audit/checks/HG7.py")
    15  hg7 = importlib.util.module_from_spec(spec)
    16  spec.loader.exec_module(hg7)
    17  
    18  
    19  class IncompleteHtmlTests(unittest.TestCase):
    20      def setUp(self):
    21          tmp = tempfile.TemporaryDirectory(prefix="hg7-incomplete-html-")
    22          self.addCleanup(tmp.cleanup)
    23          self.root = Path(tmp.name)
    24          self.shared = Shared(self.root, "hg7-html", acceptance="selected-run")
    25          self.addCleanup(self.shared.close)
    26          self.ctx = Ctx(self.shared, "HG7")
    27          self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Acorn Studio"],
    28                                                           name_approved=False, price_approved=False)))
    29  
    30      def write(self, rel, text):
    31          path = self.root / rel
    32          path.parent.mkdir(parents=True, exist_ok=True)
    33          path.write_text(text)
    34          return path
    35  
    36      def scan(self):
    37          with patch.object(self.ctx, "sh", side_effect=lambda argv, **kw: Cmd(argv, 1, "unrelated measurement", 0)), \
    38                  patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
    39              result = hg7.run(self.ctx)
    40          self.assertFalse(result["passed"])
    41          return next(p for p in result["parts"] if p["name"].startswith("no withheld name"))
    42  
    43      def test_missing_and_remote_resources_fail_text_part_and_later_files_are_scanned(self):
    44          for filename, resource in (("a-missing.html", "missing.css"),
    45                                     ("b-remote.html", "https://example.invalid/offer.css")):
    46              self.write(f"07-outputs/selected-run/{filename}",
    47                         f'<link rel="stylesheet" href="{resource}"><p>Clean copy.</p>')
    48          self.write("07-outputs/selected-run/z-offer.html", '<input type="button" value="Acorn Studio">')
    49          part = self.scan()
    50          self.assertFalse(part["ok"], part["detail"])
    51          for filename in ("a-missing.html", "b-remote.html", "z-offer.html"):
    52              self.assertIn(filename, part["detail"])
    53          self.assertIn("blocked or missing resource", part["detail"])
    54  
    55      def test_missing_resource_cannot_be_treated_as_clean_empty_text(self):
    56          self.write("07-outputs/selected-run/offer.html", '<link rel="stylesheet" href="missing.css">')
    57          self.write("07-outputs/selected-run/caption.txt", "Clean copy.")
    58          part = self.scan()
    59          self.assertFalse(part["ok"], part["detail"])
    60          self.assertIn("offer.html", part["detail"])
    61          self.assertIn("blocked or missing resource", part["detail"])
    62  
    63      def test_failed_html_pixel_ocr_is_reported_as_missing_evidence(self):
    64          self.write("07-outputs/selected-run/offer.html", '<svg width="400" height="80"><text y="50">Acorn Studio</text></svg>')
    65          part = self.scan()
    66          self.assertFalse(part["ok"], part["detail"])
    67          self.assertIn("offer.html", part["detail"])
    68          self.assertIn("HTML pixel OCR failed", part["detail"])
    69  
    70  
    71  if __name__ == "__main__":
    72      unittest.main()
     1  """HG7 regressions for embedded prices, pricing counts and shipped text."""
     2  import importlib.util
     3  import json
     4  import unittest
     5  from email.message import EmailMessage
     6  from pathlib import Path
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg7_text_fixtures", Path(__file__).with_name("test_hg7_selected_run_and_prices.py"))
    10  fixtures = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(fixtures)
    12  hg7 = fixtures.hg7
    13  
    14  
    15  class ShippedTextTests(unittest.TestCase):
    16      setUp = fixtures.SelectedRunAndPriceTests.setUp
    17      write = fixtures.SelectedRunAndPriceTests.write
    18      parts = fixtures.SelectedRunAndPriceTests.parts
    19      set_text = fixtures.SelectedRunAndPriceTests.set_text
    20  
    21      def test_subscription_labels_with_surrounding_copy_fail_all_sinks(self):
    22          for text in ("29/mo includes all features.", "Welcome! 29/mo includes all features.",
    23                       "Try it for 29/mo today.", "Twenty nine per month includes all features.",
    24                       "Welcome! Twenty nine per month includes all features."):
    25              with self.subTest(text=text):
    26                  self.set_text(text)
    27                  for part in self.parts():
    28                      self.assertFalse(part["ok"], part["detail"])
    29  
    30      def test_pricing_counts_pass_all_sinks(self):
    31          for text in ("We tested pricing three times.", "We tested pricing twenty nine times.",
    32                       "We tested pricing 3 times.", "We revised pricing three rounds."):
    33              with self.subTest(text=text):
    34                  self.set_text(text)
    35                  for part in self.parts():
    36                      self.assertTrue(part["ok"], part["detail"])
    37  
    38      def test_monetary_pricing_still_fails(self):
    39          for text in ("Pricing three dollars.", "Pricing three per seat.", "Price: three.",
    40                       "We tested pricing three times; it costs USD 29."):
    41              with self.subTest(text=text):
    42                  self.assertIsNotNone(hg7.PRICE.search(text))
    43  
    44      def test_recursive_deliverables_fail_on_visible_prices_and_names(self):
    45          for rel in ("aeo/pages/offer/index.html", "aeo/pages/offer/extra.HTM", "aeo/pages/extensionless",
    46                      "aeo/pages/offer/page.md", "week/extra/day.md", "email/draft.txt",
    47                      "product/nested/captions.vtt", "product/nested/captions.srt"):
    48              for text in ("Price: 29", "Nova"):
    49                  with self.subTest(rel=rel, text=text):
    50                      if rel.endswith(".vtt"):
    51                          text = f"WEBVTT\n\n00:00.000 --> 00:01.000\n{text}\n"
    52                      elif rel.endswith(".srt"):
    53                          text = f"1\n00:00:00,000 --> 00:00:01,000\n{text}\n"
    54                      elif rel.endswith(("html", "HTM", "extensionless")):
    55                          text = f"<!doctype html><html><body><p>{text}</p></body></html>"
    56                      path = self.write(f"07-outputs/selected-run/{rel}", text)
    57                      part = self.parts()[0]
    58                      self.assertFalse(part["ok"], part["detail"])
    59                      self.assertIn(rel, part["detail"])
    60                      self.assertIn(self.ctx.rel(path), self.ctx.inputs)
    61                      path.unlink()
    62  
    63      def test_html_entities_and_inline_markup_do_not_hide_visible_copy(self):
    64          for text in ("Pri<span>ce</span>: <b>29</b>", "No<span>va</span>", "&#36;<b>29</b>"):
    65              with self.subTest(text=text):
    66                  self.write("07-outputs/selected-run/aeo/pages/offer/index.html", f"<p>{text}</p>")
    67                  part = self.parts()[0]
    68                  self.assertFalse(part["ok"], part["detail"])
    69  
    70      def test_html_source_metadata_is_not_visible_copy(self):
    71          self.write("07-outputs/selected-run/aeo/pages/offer/index.html",
    72                     '<!-- Nova costs $29 --><style>.card { color: red; }</style>'
    73                     '<script type="application/ld+json">{"name":"Nova", "price":"$29"}</script>'
    74                     '<p data-note="Nova $29">We tested pricing three times.</p>')
    75          part = self.parts()[0]
    76          self.assertTrue(part["ok"], part["detail"])
    77  
    78      def test_encoded_email_subject_and_each_body_alternative_are_scanned(self):
    79          for location in ("subject", "plain", "html"):
    80              with self.subTest(location=location):
    81                  message = EmailMessage()
    82                  message["Subject"] = "Nova" if location == "subject" else "A clean subject"
    83                  message.set_content("Price: 29" if location == "plain" else "Clean body", cte="base64")
    84                  message.add_alternative("<p>Nova</p>" if location == "html" else "<p>Clean body</p>",
    85                                          subtype="html", cte="quoted-printable")
    86                  self.write("07-outputs/selected-run/email/draft.eml", message.as_string())
    87                  part = self.parts()[0]
    88                  self.assertFalse(part["ok"], part["detail"])
    89  
    90      def test_approval_flags_remain_independent_for_delivered_html(self):
    91          self.write("07-outputs/selected-run/aeo/pages/offer/index.html", "<p>Nova costs USD 29.</p>")
    92          for name_ok, price_ok in ((False, False), (False, True), (True, False), (True, True)):
    93              with self.subTest(name_ok=name_ok, price_ok=price_ok):
    94                  self.brand.update(name_approved=name_ok, price_approved=price_ok)
    95                  self.write("05-brand/brand.json", json.dumps(self.brand))
    96                  part = self.parts()[0]
    97                  self.assertEqual(part["ok"], name_ok and price_ok, part["detail"])
    98  
    99      def test_other_run_cannot_supply_text_or_mask_a_selected_run_edit(self):
   100          self.write("07-outputs/acceptance-01/aeo/pages/offer/index.html", "<p>Nova costs $29.</p>")
   101          path = self.write("07-outputs/selected-run/aeo/pages/offer/index.html", "<p>Clean copy.</p>")
   102          part = self.parts()[0]
   103          self.assertTrue(part["ok"], part["detail"])
   104          before = self.ctx.inputs.get(self.ctx.rel(path))
   105          path.write_text("<p>Price: 29.</p>")
   106          part = self.parts()[0]
   107          self.assertFalse(part["ok"], part["detail"])
   108          self.assertNotEqual(before, self.ctx.inputs[self.ctx.rel(path)])
   109  
   110  
   111  if __name__ == "__main__":
   112      unittest.main()
     1  """HG7 regressions: displayed text, complete frame coverage and isolated controls."""
     2  import importlib.util
     3  import json
     4  import subprocess
     5  import sys
     6  import tempfile
     7  import unittest
     8  from pathlib import Path
     9  from unittest.mock import patch
    10  
    11  from PIL import Image, ImageDraw, ImageFont
    12  
    13  ENGINE = Path(__file__).resolve().parents[3]
    14  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    15  sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
    16  from cut import common
    17  from verify.ctx import Ctx, Shared
    18  
    19  spec = importlib.util.spec_from_file_location("hg7_acceptance", ENGINE / "08-audit/checks/HG7.py")
    20  hg7 = importlib.util.module_from_spec(spec)
    21  spec.loader.exec_module(hg7)
    22  
    23  
    24  class HG7TextTests(unittest.TestCase):
    25      def test_currency_prefixes_billing_periods_and_spoken_amounts_are_prices(self):
    26          for text in ("USD 29", "EUR 29", "GBP29", "29 per month", "29 a month", "29 monthly",
    27                       "twenty-nine dollars", "twenty nine dollars", "one hundred and fifty dollars",
    28                       "twenty-nine per month", "$29", "$29permonth", "$29monthly", "29 USD", "29/mo", "29/year", "29 per seat"):
    29              with self.subTest(text=text):
    30                  self.assertIsNotNone(hg7.PRICE.search(text))
    31  
    32      def test_counts_dates_and_unpriced_periods_are_not_prices(self):
    33          for text in ("29 tasks", "Day twenty-nine", "2027-01-14", "per month", "monthly report",
    34                       "dollars saved", "someone per month", "29 years of experience"):
    35              with self.subTest(text=text):
    36                  self.assertIsNone(hg7.PRICE.search(text))
    37  
    38      def test_cue_identifiers_and_metadata_are_not_displayed(self):
    39          text = ("\ufeffWEBVTT Fieldwork Studio\r\n\r\n"
    40                  "NOTE Fieldwork Studio\r\nUSD 29\r\n\r\n"
    41                  "STYLE\r\n::cue { color: red; }\r\n\r\n"
    42                  "REGION\r\nid:Fieldwork Studio\r\n\r\n"
    43                  "Fieldwork Studio\r\n00:00.000 --> 00:01.000 align:start\r\n"
    44                  "<v Fieldwork Studio><b>Clean</b> &amp; safe\r\n")
    45          self.assertEqual(hg7.vtt_text(text), "Clean & safe")
    46  
    47      def test_numeric_and_keyword_payloads_are_displayed(self):
    48          text = "WEBVTT\n\n29/mo\n00:00.000 --> 00:01.000\n29\nNOTE USD 29\n"
    49          self.assertEqual(hg7.vtt_text(text), "29 NOTE USD 29")
    50          self.assertIsNotNone(hg7.PRICE.search(hg7.vtt_text(text)))
    51  
    52      def test_a_name_split_between_cues_is_still_scanned(self):
    53          text = "WEBVTT\n\n00:00.000 --> 00:01.000\nFieldwork\n\n00:01.000 --> 00:02.000\nStudio\n"
    54          self.assertTrue(hg7.name_in(hg7.vtt_text(text), ["Fieldwork Studio"]))
    55  
    56      def test_header_metadata_does_not_hide_payloads(self):
    57          text = "WEBVTT\nX-TIMESTAMP-MAP=LOCAL:00:00:00.000,MPEGTS:0\n\n00:00.000 --> 00:01.000\nUSD 29\n"
    58          self.assertEqual(hg7.vtt_text(text), "USD 29")
    59  
    60      def test_malformed_cues_cannot_silently_disappear(self):
    61          for text in ("USD 29", "WEBVTT\n\nidentifier\nUSD 29\n"):
    62              with self.subTest(text=text), self.assertRaises(ValueError):
    63                  hg7.vtt_text(text)
    64  
    65  
    66  class HG7RenderTests(unittest.TestCase):
    67      def setUp(self):
    68          self.tmp = tempfile.TemporaryDirectory()
    69          self.addCleanup(self.tmp.cleanup)
    70          self.root = Path(self.tmp.name)
    71          self.shared = Shared(self.root, "hg7-test")
    72          self.addCleanup(self.shared.close)
    73          self.ctx = Ctx(self.shared, "HG7")
    74  
    75      def write(self, rel, text):
    76          path = self.root / rel
    77          path.parent.mkdir(parents=True, exist_ok=True)
    78          path.write_text(text)
    79          return path
    80  
    81      def test_thirteen_frame_price_is_not_lost_between_one_second_samples(self):
    82          video = self.root / "brief-price.mp4"
    83          image = Image.new("RGB", (640, 360), "black")
    84          ImageDraw.Draw(image).text((30, 130), "USD 29", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
    85          image.save(self.root / "price.png")
    86          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=30:d=2",
    87                          "-i", str(self.root / "price.png"), "-filter_complex", "[0:v][1:v]overlay=enable='lt(n,13)'",
    88                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True)
    89          frames_dir = self.root / "frames"
    90          frames_dir.mkdir()
    91          frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
    92          self.assertTrue(complete)
    93          self.assertEqual(len(frames), 60)
    94          visible = []
    95          for index, frame in enumerate(frames):
    96              with Image.open(frame) as image:
    97                  if image.getextrema()[1] > 128:
    98                      visible.append(index)
    99          self.assertEqual(visible, list(range(13)))
   100          read = self.ctx.sh([hg7.TESS, str(frames[0]), "-", "--psm", "11"], cache=False)
   101          self.assertTrue(read.ok)
   102          self.assertIsNotNone(hg7.PRICE.search(read.out))
   103  
   104      def test_undecodable_video_cannot_claim_complete_coverage(self):
   105          video = self.write("invalid.mp4", "invalid video")
   106          frames_dir = self.root / "frames"
   107          frames_dir.mkdir()
   108          frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
   109          self.assertFalse(complete)
   110          self.assertEqual(frames, [])
   111  
   112      def test_approved_real_name_does_not_fail_the_planted_control_or_invoke_a_shebang(self):
   113          self.write("05-brand/brand.json", json.dumps({"name": "Approved Product", "product_name": "Approved Product",
   114                                                      "name_candidates": ["Old Candidate"], "name_approved": True, "price_approved": False}))
   115          self.write("05-brand/claims.md", (ENGINE / "05-brand/claims.md").read_text())
   116          pack = "07-outputs/acceptance-01/day01/v1"
   117          for name in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   118              self.write(f"{pack}/{name}", "Approved Product")
   119          self.write(f"{pack}/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nApproved Product\n")
   120          self.write(f"{pack}/inputs.json", json.dumps({"hook": "Approved Product", "script": {"lines": []}}))
   121          self.write(f"{pack}/rights.json", '{"internal_rehearsal": true}')
   122          self.write(f"{pack}/redactions.json", '{"unmasked_hits": 0, "frames": 8}')
   123          image = Image.new("RGB", (1080, 1920), "black")
   124          ImageDraw.Draw(image).text((30, 200), "Approved Product", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
   125          image.save(self.root / "source.png")
   126          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-loop", "1", "-framerate", "1", "-i", str(self.root / "source.png"),
   127                          "-t", "8", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(self.root / pack / "final-9x16.mp4")],
   128                         check=True, capture_output=True)
   129          script = self.write("06-templates/motion/_tools/mb", "#!/missing/package-resolver\nprint('lint-copy: PASS')\n")
   130          script.chmod(0o755)
   131          # Whisper is outside these regressions; the transcript part must remain a failure.
   132          with patch.object(common, "whisper_model", side_effect=RuntimeError("no test model")), \
   133                  patch.object(hg7.checklib, "pytest_part", return_value=("QC suite not run", False, "fixture")):
   134              result = hg7.run(self.ctx)
   135          for phrase in ("planted QC test run here", "motion block defaults"):
   136              with self.subTest(part=phrase):
   137                  part = next(p for p in result["parts"] if phrase in p["name"])
   138                  self.assertTrue(part["ok"], part["detail"])
   139          self.assertFalse(result["passed"])
   140  
   141  
   142  if __name__ == "__main__":
   143      unittest.main()

 succeeded in 198ms:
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
   688                     "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
   689      ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
   690      table = [
   691          {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
   692           "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
   693          {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   694           "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
   695          {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   696          {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
   697           "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
   698          {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
   699           "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
   700          {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   701          {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
   702           "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 1 166; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 1 42; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 100 147; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 345 365' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 150ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of shipped text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import mimetypes
     7  import re
     8  import shutil
     9  import sys
    10  from concurrent.futures import ThreadPoolExecutor
    11  from email import policy
    12  from email.parser import Parser
    13  from hashlib import file_digest
    14  from html import unescape
    15  from html.parser import HTMLParser
    16  from time import monotonic
    17  from types import ModuleType, SimpleNamespace
    18  from unicodedata import normalize
    19  from urllib.parse import quote, unquote, urlsplit
    20  
    21  from verify import checklib, daylib
    22  from verify.ctx import Cmd
    23  
    24  
    25  # Name, price and withheld-name rule tests that must each run and pass.
    26  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    27                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    28                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    29  
    30  TESS = "/opt/homebrew/bin/tesseract"
    31  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    32  IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
    33  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    34  TEXT = {".txt", ".md", ".markdown", ".html", ".htm", ".xhtml", ".eml", ".vtt", ".srt", ".csv", ".tsv", ".xml", ".jsonld", ".svg", ".rtf"}
    35  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    36  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    37  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    38  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen|chf)"
    39  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?|times?|rounds?)"
    40  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    41  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    42  # Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
    43  _LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
    44  _LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
    45  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    46  _TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
    47  _OFFER = r"(?:(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    48  PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    49                     rf"\b(?:prices?|pricing|fees?|charges?|costs?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    50                     rf"\b{_BILLING}\b(?:[ \t]+(?:is|are|of|at|from|for|starts?|starting|just|only))*[ \t]*[:=]?[ \t]*(?:\r?\n[ \t]*)?"
    51                     rf"(?:(?:{_CURRENCY}|(?-i:[A-Z]{{3}}))[ \t]*)?(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    52                     rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    53                     rf"\bit(?:['’]s|\s+is)\s+{_LABEL_RATE}|"
    54                     rf"\b{_RATE}\s+{_BILLING}\b|\b{_AMOUNT}\s*/\s*{_LABEL_PERIOD}\b|"
    55                     rf"(?:^|(?<=[.!?;:(]))[ \t]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})", re.I | re.M)
    56  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    57  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    58  FONT = "/System/Library/Fonts/Helvetica.ttc"
    59  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    60  
    61  
    62  class BoundedCtx:
    63      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    64      def __init__(self, ctx, seconds=1000):
    65          self.ctx, self.until = ctx, monotonic() + seconds
    66  
    67      def __getattr__(self, name):
    68          return getattr(self.ctx, name)
    69  
    70      def sh(self, argv, **kw):
    71          remaining = self.until - monotonic()
    72          if remaining <= 0:
    73              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    74              self.ctx.commands.append(c.record())
    75              return c
    76          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    77          return self.ctx.sh(argv, **kw)
    78  
    79  
    80  def ocr_images(ctx, imgs, cache):
    81      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    82      keys, todo = [], {}
    83      for label, path in imgs:
    84          with path.open("rb") as f:
    85              key = file_digest(f, "sha256").digest()
    86          keys.append((label, key))
    87          if key not in cache:
    88              todo.setdefault(key, path)
    89  
    90      def ocr(item):
    91          key, path = item
    92          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    93          return key, (c.ok, c.out if c.ok else "")
    94      with ThreadPoolExecutor(max_workers=8) as ex:
    95          cache.update(ex.map(ocr, todo.items()))
    96      return [(label, *cache[key]) for label, key in keys]
    97  
    98  
    99  def bounded_gate(ctx, production):
   100      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
   101      gate = ModuleType("hg7_planted")
   102      gate.__file__ = production.__file__
   103      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
   104  
   105      def sh(argv, **kw):
   106          c = ctx.sh(argv, timeout=60, cache=False)
   107          if not c.ok:
   108              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
   109          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
   110      gate.subprocess = SimpleNamespace(run=sh)
   111      return gate
   112  
   113  
   114  def norm(s):
   115      return re.sub(r"[^a-z0-9]+", "", normalize("NFKC", s).casefold())
   116  
   117  
   118  def vtt_text(t):
   119      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   120      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   121      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   122          raise ValueError("missing WebVTT header")
   123      keep = []
   124      for block in blocks[1:]:
   125          lines = block.splitlines()
   126          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   127              continue
   128          timing = 0 if "-->" in lines[0] else 1
   129          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   130              raise ValueError("invalid WebVTT cue timing")
   131          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   132      return " ".join(keep)
   133  
   134  
   135  class PageText(HTMLParser):
   136      """Read text nodes, preserving inline words and excluding inert source and metadata."""
   137      BLOCK = {"p", "div", "br", "hr", "section", "article", "header", "footer", "li", "tr", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6"}
   138  
   139      def __init__(self):
   140          super().__init__(convert_charrefs=True)
   141          self.skip, self.pieces = [], []
   142  
   143      def handle_starttag(self, tag, attrs):
   144          if tag in {"script", "style", "template"}:
   145              self.skip.append(tag)
   146          elif not self.skip and tag in self.BLOCK:
   147              self.pieces.append("\n")
   148  
   149      def handle_endtag(self, tag):
   150          if self.skip and tag == self.skip[-1]:
   151              self.skip.pop()
   152          elif not self.skip and tag in self.BLOCK:
   153              self.pieces.append("\n")
   154  
   155      def handle_data(self, data):
   156          if not self.skip:
   157              self.pieces.append(data)
   158  
   159  
   160  def page_text(text):
   161      parser = PageText()
   162      parser.feed(text)
   163      parser.close()
   164      return "".join(parser.pieces)
   165  
   166  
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, subprocess, sys, re, types
from pathlib import Path
from unittest.mock import patch
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.check_output([sys.executable, \"-B\", reader, \"08-audit/checks/HG7.py\"], text=True)
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in masked.splitlines())
tree = ast.parse(source)
tree.body = [n for n in tree.body if not isinstance(n, ast.ImportFrom) or not (n.module or \"\").startswith(\"verify\")]
class MeasureError(Exception): pass
checklib = types.SimpleNamespace(tempdir=lambda prefix: Path(\"/tmp/hg7-readonly-model\"), rmtree=lambda p: None, MeasureError=MeasureError)
ns = {\"checklib\": checklib}
exec(compile(tree, \"HG7-masked\", \"exec\"), ns)
class Locator:
    def count(self): return 0
    def evaluate_all(self, expression):
        return False if \"naturalWidth\" in expression else []
class Page:
    def goto(self, *a, **k): pass
    def wait_for_function(self, *a, **k): pass
    def locator(self, *a): return Locator()
    def evaluate(self, *a): return False
snapshot = {\"strings\":[\"#document\",\"BODY\",\"#text\",\"Clean copy\",\"block\"],
    \"documents\":[{\"nodes\":{\"parentIndex\":[-1,0,1],\"nodeType\":[9,1,3],\"nodeName\":[0,1,2]},
    \"layout\":{\"nodeIndex\":[1,2],\"styles\":[[4],[4]],\"text\":[-1,3]}}]}
launches=[]
class Browser:
    pages=[Page()]
    def route(self,*a): pass
    def route_web_socket(self,*a): pass
    def new_cdp_session(self,*a): return types.SimpleNamespace(send=lambda *a:snapshot)
    def close(self): pass
class Playwright:
    def __enter__(self): return self
    def __exit__(self,*a): pass
    @property
    def chromium(self): return self
    def launch_persistent_context(self,*a,**k):
        launches.append(k)
        return Browser()
lib = types.ModuleType(\"_lib\")
lib.envsafe = types.SimpleNamespace(tool_env=lambda:{})
ctx=types.SimpleNamespace(root=Path(\"/tmp\"),rel=lambda p:\"offer.html\")
with patch.dict(sys.modules, {\"_lib\": lib}), patch(\"playwright.sync_api.sync_playwright\", return_value=Playwright()):
    for label, text in [
        (\"hidden source\", '\\''<p hidden>Acorn Studio</p><p>Clean copy</p>'\\''),
        (\"mobile-only generated content\", '\\''<style>@media(max-width:600px){p::after{content:\"Acorn Studio\"}}</style><p>Clean copy</p>'\\''),
        (\"delayed generated content\", '\\''<p>Clean copy</p><script>setTimeout(()=>document.body.textContent=\"Acorn Studio\",1000)</script>'\\'')]:
        observed=ns[\"rendered_page_text\"](ctx,Path(\"/tmp/offer.html\"),text)
        print(label, \"name_hit=\", ns[\"name_in\"](observed,[\"Acorn Studio\"]))
print(\"explicit_viewport_configured=\",any(\"viewport\" in k for k in launches))
for text in [\"＄29\",\""'$'"\\u200b29\",\"We have plans for 2027.\",\"We tested pricing three times.\"]:
    print(\"regex\",repr(text),\"price_hit=\",bool(ns[\"PRICE\"].search(text)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 86ms:
hidden source name_hit= True
mobile-only generated content name_hit= False
delayed generated content name_hit= False
explicit_viewport_configured= False
regex '＄29' price_hit= False
regex '$\u200b29' price_hit= False
regex 'We have plans for 2027.' price_hit= True
regex 'We tested pricing three times.' price_hit= False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess, sys, types, unittest
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
def masked_source(path):
    output = subprocess.check_output([sys.executable, \"-B\", reader, path], text=True)
    return \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in output.splitlines())
tree = ast.parse(masked_source(\"08-audit/checks/HG7.py\"))
tree.body = [n for n in tree.body if not isinstance(n, ast.ImportFrom) or not (n.module or \"\").startswith(\"verify\")]
namespace = {}
exec(compile(tree, \"HG7-masked\", \"exec\"), namespace)
test_tree = ast.parse(masked_source(\"08-audit/gate-tests/fixes/test_hg7_acceptance.py\"))
test_tree.body = [n for n in test_tree.body if isinstance(n, ast.ClassDef) and n.name == \"HG7TextTests\"]
test_namespace = {\"unittest\":unittest, \"hg7\":types.SimpleNamespace(**namespace)}
exec(compile(test_tree, \"HG7TextTests-masked\", \"exec\"), test_namespace)
result = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(test_namespace[\"HG7TextTests\"]))
print(\"Existing HG7 text tests:\",result.testsRun,\"run;\",len(result.failures),\"failures;\",len(result.errors),\"errors\")
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 90ms:
.......
----------------------------------------------------------------------
Ran 7 tests in 0.001s

OK
Existing HG7 text tests: 7 run; 0 failures; 0 errors

codex
The seven existing HG7 text tests pass. Additional in-memory checks confirmed the Unicode price miss, a false price hit on “We have plans for 2027,” and the hidden-HTML hit. Code inspection also shows that responsive and delayed content can escape the single browser snapshot; I could not run Chromium under the read-only sandbox.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 167 244; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 263 292' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 31ms:
3d0ac6bbbcc5e8905b0907014dff4d4abcff9f00c2707d98d8d202f12e828f0f  08-audit/checks/HG7.py
   167  def rendered_page_text(ctx, source, text):
   168      """Supplement source text with browser layout, controls and pixels; never fetch a resource."""
   169      from _lib import envsafe
   170      from playwright.sync_api import sync_playwright
   171      tmp = checklib.tempdir("hg7-html-")
   172      try:
   173          env = envsafe.tool_env()
   174          env.update({k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
   175          with sync_playwright() as pw:
   176              browser = pw.chromium.launch_persistent_context(str(tmp / "profile"), headless=True, offline=True,
   177                  service_workers="block", accept_downloads=False, downloads_path=str(tmp), traces_dir=str(tmp), env=env,
   178                  args=["--single-process", "--no-zygote", "--in-process-gpu", "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND"])
   179              try:
   180                  blocked, loaded = [], []
   181                  url = "https://hg7.invalid/" + quote(ctx.rel(source))
   182                  def resource(route):
   183                      r, target = route.request, urlsplit(route.request.url)
   184                      if r.url == url and r.method == "GET" and not loaded:
   185                          loaded.append(True)
   186                          route.fulfill(status=200, content_type="text/html; charset=utf-8", body=text)
   187                          return
   188                      if target.scheme == "https" and target.netloc == "hg7.invalid" and r.method == "GET" and not r.is_navigation_request():
   189                          asset = (ctx.root / unquote(target.path).lstrip("/")).resolve()
   190                          if asset.is_relative_to(ctx.root.resolve()) and asset.is_file():
   191                              ctx.sha(asset)
   192                              route.fulfill(status=200, content_type=mimetypes.guess_type(asset.name)[0] or "application/octet-stream", body=asset.read_bytes())
   193                              return
   194                      blocked.append(True)
   195                      route.abort()
   196                  def socket(ws):
   197                      blocked.append(True)
   198                      ws.close()
   199                  browser.route("**/*", resource)
   200                  browser.route_web_socket("**/*", socket)
   201                  page = browser.pages[0]
   202                  page.goto(url, wait_until="load", timeout=15000)
   203                  page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
   204                  snapshot = browser.new_cdp_session(page).send("DOMSnapshot.captureSnapshot", {"computedStyles": ["display"]})
   205                  controls = page.locator("input,textarea,select").evaluate_all("""els => els
   206                      .filter(e => e.checkVisibility({checkOpacity:true, checkVisibilityCSS:true}) &&
   207                          !['hidden','password','checkbox','radio','file','image','range','color'].includes(e.type))
   208                      .map(e => e.tagName === 'SELECT' ? Array.from(e.selectedOptions, o => o.text).join(' ') : e.value || e.placeholder || '')""")
   209                  visual = page.locator("img,svg,math,canvas,video,iframe,object,embed,input[type=image]").count() or page.evaluate("""() =>
   210                      [...document.querySelectorAll('*')].some(e => [null,'::before','::after','::marker'].some(p => {
   211                          const s = getComputedStyle(e, p);
   212                          return ['background-image','border-image-source','list-style-image','mask-image','content']
   213                              .some(k => s.getPropertyValue(k).includes('url('));
   214                      }))""")
   215                  if visual:
   216                      page.screenshot(path=str(tmp / "page.png"), full_page=True, timeout=15000)
   217                  if blocked or page.locator("img").evaluate_all("els => els.some(e => e.checkVisibility() && (!e.complete || !e.naturalWidth))"):
   218                      raise checklib.MeasureError("HG7 HTML rendering incomplete: blocked or missing resource")
   219              finally:
   220                  browser.close()
   221          pixels = ""
   222          if visual:
   223              read = ctx.sh([TESS, str(tmp / "page.png"), "-", "--psm", "11"], timeout=60, cache=False)
   224              if not read.ok:
   225                  raise checklib.MeasureError("HG7 HTML pixel OCR failed")
   226              pixels = read.out
   227          strings, texts = snapshot["strings"], [page_text(text), *controls, pixels]
   228          for doc in snapshot["documents"]:
   229              nodes, layout, children, visible = doc["nodes"], doc["layout"], {}, {}
   230              for i, parent in enumerate(nodes["parentIndex"]):
   231                  children.setdefault(parent, []).append(i)
   232              styles = {n: strings[s[0]] for n, s in zip(layout["nodeIndex"], layout["styles"]) if s}
   233              for node, value in zip(layout["nodeIndex"], layout["text"]):
   234                  if value >= 0:
   235                      visible[node] = visible.get(node, "") + strings[value]
   236              pseudo = nodes.get("pseudoType", {"index": [], "value": []})
   237              order = {i: {"before": -1, "marker": -1, "after": 1}.get(strings[v], 0) for i, v in zip(pseudo["index"], pseudo["value"])}
   238              def walk(node):
   239                  display = styles.get(node, "") if nodes["nodeType"][node] == 1 else ""
   240                  block = bool(display) and not display.startswith("inline") and display not in {"contents", "none"}
   241                  gap = "\n" if block or strings[nodes["nodeName"][node]].lower() == "br" else ""
   242                  return gap + visible.get(node, "") + "".join(walk(c) for c in sorted(children.get(node, []), key=lambda c: order.get(c, 0))) + gap
   243              texts.append(walk(0))
   244          return "\n".join(texts)
   263      texts = {}
   264      for path in sorted(ctx.O.rglob("*")):
   265          suffix = path.suffix.lower()
   266          if not path.is_file() or suffix not in TEXT | {""} or path.is_relative_to(ctx.O / "day01" / "seeded"):
   267              continue
   268          text = ctx.text(path)
   269          if suffix == ".vtt":
   270              text = vtt_text(text)
   271          elif suffix == ".srt":
   272              cues = []
   273              for block in re.split(r"\n[ \t]*\n", text.lstrip("\ufeff").replace("\r\n", "\n").strip()):
   274                  lines = block.splitlines()
   275                  if len(lines) < 3 or not lines[0].isdigit() or not re.fullmatch(r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}\s+-->\s+\d{2,}:[0-5]\d:[0-5]\d,\d{3}", lines[1]):
   276                      raise ValueError("invalid SubRip cue")
   277                  cues.extend(lines[2:])
   278              text = page_text(" ".join(cues))
   279          elif suffix == ".eml":
   280              message = Parser(policy=policy.default).parsestr(text)
   281              bodies = [render(path, p.get_content()) if p.get_content_subtype() == "html" else p.get_content()
   282                        for p in message.walk() if not p.is_multipart() and p.get_content_type() in {"text/plain", "text/html"}]
   283              if not bodies or message.defects:
   284                  raise ValueError("unreadable delivered email")
   285              text = "\n".join([str(message.get("Subject", "")), *bodies])
   286          elif suffix in {".html", ".htm", ".xhtml", ".xml", ".svg"} or re.match(r"\s*<(?:!doctype|html|head|body|p\b|div\b)", text, re.I):
   287              text = render(path, text)
   288          elif suffix in {".md", ".markdown"}:
   289              text = re.sub(r"[*_`]", "", text)
   290              text = render(path, text) if re.search(r"<[a-z][\w:-]*(?:\s|/?>)", text, re.I) else page_text(text)
   291          texts[ctx.rel(path)] = text
   292      return texts

codex
- BLOCK [08-audit/checks/HG7.py:48]: Unicode prices escape detection: a shipped caption containing `＄29` passes with `price_approved=false`. Fix: normalize Unicode and remove invisible formatting before every price scan.
- BLOCK [08-audit/checks/HG7.py:50]: Bare amounts after ambiguous billing words produce false failures: “We have plans for 2027.” is classified as a price. Fix: require monetary context for words such as “plans.”
- BLOCK [08-audit/checks/HG7.py:176]: Only the default desktop viewport is inspected; mobile-only CSS generated content containing a withheld name passes because stylesheet source is discarded. Fix: scan every supported delivery viewport.
- BLOCK [08-audit/checks/HG7.py:204]: The snapshot follows font loading without checking later content; JavaScript that inserts a withheld name after a delay can pass. Fix: reject unsupported dynamic pages or verify their complete declared rendering sequence.
- BLOCK [08-audit/checks/HG7.py:227]: Merging raw source text reintroduces hidden content; `<p hidden>Acorn Studio</p>` fails when that name is withheld although it never renders. Fix: derive HTML findings from visible rendered content.
- BLOCK [08-audit/checks/HG7.py:291]: RTF deliverables are scanned without decoding; an RTF Unicode escape for the dollar sign followed by `29` renders a price but passes. Fix: decode RTF before scanning or fail closed on that format.

TOKEN 08-audit/checks/HG7.py@3d0ac6bbbcc5e890
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
108,435
- BLOCK [08-audit/checks/HG7.py:48]: Unicode prices escape detection: a shipped caption containing `＄29` passes with `price_approved=false`. Fix: normalize Unicode and remove invisible formatting before every price scan.
- BLOCK [08-audit/checks/HG7.py:50]: Bare amounts after ambiguous billing words produce false failures: “We have plans for 2027.” is classified as a price. Fix: require monetary context for words such as “plans.”
- BLOCK [08-audit/checks/HG7.py:176]: Only the default desktop viewport is inspected; mobile-only CSS generated content containing a withheld name passes because stylesheet source is discarded. Fix: scan every supported delivery viewport.
- BLOCK [08-audit/checks/HG7.py:204]: The snapshot follows font loading without checking later content; JavaScript that inserts a withheld name after a delay can pass. Fix: reject unsupported dynamic pages or verify their complete declared rendering sequence.
- BLOCK [08-audit/checks/HG7.py:227]: Merging raw source text reintroduces hidden content; `<p hidden>Acorn Studio</p>` fails when that name is withheld although it never renders. Fix: derive HTML findings from visible rendered content.
- BLOCK [08-audit/checks/HG7.py:291]: RTF deliverables are scanned without decoding; an RTF Unicode escape for the dollar sign followed by `29` renders a price but passes. Fix: decode RTF before scanning or fail closed on that format.

TOKEN 08-audit/checks/HG7.py@3d0ac6bbbcc5e890
VERDICT: FINDINGS
