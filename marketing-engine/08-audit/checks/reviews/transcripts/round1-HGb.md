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
session id: 01a1f510-6e7c-7b83-b7c4-d7d07eb09322
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG5.py
- 08-audit/checks/HG6.py
- 08-audit/checks/HG7.py
- 08-audit/checks/HG8.py
- 08-audit/checks/HG9.py
Context: 01-plan/RUBRIC.md is the rubric (rows HG5, HG6, HG7, HG8, HG9). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll compare each check with its rubric row, trace the framework behavior, and verify suspected defects before reporting findings and file hashes.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
name: codex-senior-review
description: 'Independent second-model review before code ships or a consequential decision is acted on: GPT-6.1 Sol (codex exec) and Gemini 4 Carbon (agy) together by default; Carbon plus a Claude subagent when Codex wrote the change. Use before merging a non-trivial diff, before acting on a plan, proposal or "should we do X" call, or when the user says "double-check this", "second opinion", "have GPT/Carbon review this", or "poke holes in it". Includes a reusable BLOCK/WARN/NIT reviewer brief. Do NOT use for docs-only diffs, a Claude-only review the user asked for (code-review), or the automated security pass (security-review).'
version: 2.4.1
author: claude-code
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - engineering
    related_skills:
    - openai-model-routing
    - security-review
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Devin''s 2026-07-09 request: create a skill that calls GPT-5.6 Sol
      as an adversarial senior code reviewer; no zs-skills skill existed for cross-model
      code review (zs-skills check clear)'
    crafted: true
---

# codex-senior-review

A second model with different failure modes reviews the work before it ships or before
a consequential decision is acted on. The reviewer hunts for reasons to block, not to
approve. Default: GPT-6.1 Sol via `codex exec` AND Gemini 4 Carbon via `agy` together, in parallel,
on every audit (Devin, 2026-10-19: Argon replaced Grok (Carbon replaced Argon on 2026-11-14), whose headless runs kept returning
nothing or odd output); a Claude subagent is the third lane. Grok is opt-in for a normal review and required in the escalation audit. Pick whichever gives a genuinely independent view
of the work in front of you — that is the point, not the specific model.

## When to use (trigger)
- A feature branch or non-trivial diff is about to merge or ship (pairs with superpowers:requesting-code-review as the cross-model half).
- A consequential plan, proposal, spec or "should we do X" decision is about to be acted on — get it poked at first, without waiting to be asked.
- The user asks to "double-check", "get a second opinion", "have GPT/Carbon review this", or "poke holes in" something.
- Before `zs-land` on anything security-, payment-, or data-touching.

## Authority / scope boundary
- May: read the repo, run read-only reviewers, report findings.
- May not: let the reviewer edit, commit, push or touch credentials. Findings go back to the implementer. Verify each finding against the actual code before acting on it (superpowers:receiving-code-review discipline); a reviewer claim is not evidence.

## Steps
1. **Choose the reviewers.** Default: GPT-6.1 Sol and Gemini 4 Carbon together, launched at the same time, then triaged as one set (two lanes on every audit, Devin 2026-10-14; Argon replaced Grok 2026-10-19; Carbon replaced Argon 2026-11-14). If Codex wrote the change, pair Argon with a Claude subagent instead — a model auditing its own work loses the cross-model benefit.
2. **Write the brief once** from [references/reviewer-brief.md](references/reviewer-brief.md): scope (diff range or document packet), what is out of scope or owned by others, the questions that matter, and the BLOCK/WARN/NIT output contract. Reuse it across reviewers and rounds instead of retyping.
   **Two axes when a spec exists.** If the diff implements a spec (PRD acceptance IDs, an issue, a ticket, a REVISE list), run two reviewers in parallel with separate briefs: **Standards** (correctness, security, repo rules) and **Spec** (missing or partial requirements, behaviour nobody asked for, requirements implemented wrongly — each quoting the spec line). Report them under separate headings and do not merge or rerank them: code can follow every rule and still build the wrong thing, or the reverse. Idea credit: mattpocock/skills `code-review` (MIT).
3. **Run it.**
   - Sol, diff with built-in instructions: `codex exec review --base main -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh"` (or `--uncommitted`, `--commit <sha>`).
   - Sol, custom brief (a scope flag can't be combined with a prompt, so state the scope inside it): `codex exec review -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh" "$(cat brief.txt)"`.
   - Carbon on the Ultra subscription, repo-aware, with the same brief as Sol, run from the repo: `agy --dangerously-skip-permissions --sandbox --model gemini-4-carbon-high --effort high -p "$(cat brief.txt)" < /dev/null`. It reads the repo itself, so no packet is needed. Headless agy denies every shell command (git included) without the skip flag, and `--mode plan` has no effect in print mode, so the brief's "read-only" line and `--sandbox` keep it read-only: check `git status` afterwards. Point it at a diff that excludes bulk assets (`':!public'`): a huge tool result crashes it with `maxMessageTokens must be positive` (verified 2026-10-19).
   - Grok, only when asked (document packet, no repo tools): the headless command in `~/.claude/docs/grok-subscription-route.md`, with `--verbatim` and the full relevant sources pasted into the packet. Call it a packet review, never a live code audit.
   - Claude subagent: a read-only reviewer agent given the same brief.
   In scripts and background jobs always append `< /dev/null` to `codex exec`, `agy` and `grok-subscription` (they otherwise wait on stdin and exit empty; Grok did this twice on 2026-10-19).
   Give the reviewer room to finish: no artificial turn caps on a review that has to read code. If one is cut off anyway, continue the same session ("continue from where you stopped; do not re-review") rather than starting over.
   **Escalation audit (Devin, 2026-11-02, widened 2026-11-03).** If round 1 is not clean, do not run serial fix-and-re-review rounds. Run one parallel audit, launched together, on a clean snapshot (`git worktree add --detach /tmp/<x>-audit <sha>`) of the whole feature diff. Use one shared brief: list every issue, no stopping at the first BLOCK, known findings named so they are not re-reported.
   - Sol: `codex exec -m gpt-6.1-sol -c model_reasoning_effort=xhigh -c service_tier=priority -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Carbon: the agy command below, run from `<snap>`.
   - DeepSeek V4.1 Flash: `~/bin/codex-deepseek exec -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Grok: a packet review (brief, CLAUDE.md, the key sources numbered, and the diff) with the headless command below.

   Opus 5.5 (the driver) then synthesizes. Dedup with `review-triage`, verify each finding against the code, drop false ones with a reason, and fix every verified BLOCK/WARN in one round (or redesign when the findings show the design leaks). Grok is not opt-in for this audit. Triggers: PR #313 took 6 serial Sol rounds, and the ZS Vault OTP reader on 2026-11-03 took 7.
   **Keep rounds few.** Ask round 1 for the complete list ("list every issue; do not stop at the first BLOCK"), fix every BLOCK and WARN in one batch, and give parsers and shell/infra scripts an adversarial test corpus or dry-run harness before round 1. If round 3 still finds new BLOCKs, stop patching: simplify the design (remove mechanisms, or rebuild from a clean state) before another round. (2026-10-10: an AWS setup script went 7 rounds and 6 h while each round added mechanisms; a fresh-instance redesign removed ~40% of it.)
4. **Triage.** With two or more reviewers, merge first: save each output to a file and run `review-triage sol=sol.txt carbon=carbon.txt` (`~/bin/review-triage`). It parses the BLOCK/WARN/NIT lines and has TypeSafe Jev mark findings near the same `file:line` that describe one problem, so each issue is verified once. It only dedups; it does not judge whether a finding is real (on 2026-10-12 it called 3 of 4 already-fixed findings real). Then verify every BLOCK/WARN against the code (read the cited lines; reproduce when cheap). Drop what does not survive, and say why.
5. **Report** verified findings, most severe first (per axis when two ran), and route fixes to the implementer that wrote the change (same agent or thread, continued; a new builder re-learns the task and costs more). For a decision review, state what changed in the recommendation, if anything.

## Completion criterion (stop condition)
The review ran on the right scope with an independent reviewer, every BLOCK/WARN was verified or discarded with a stated reason, and the verified list (or an explicit "nothing above NIT") was reported. Not done if the reviewer errored, was cut off without being resumed, or the scope missed part of the work.

## Verification
Run: `codex exec review --uncommitted -c model="gpt-6.1-sol" -c model_reasoning_effort="low"` (in a repo with a deliberate planted bug in the working tree)
Expected: the planted bug appears as a finding with file:line — proves the pipe reads the real diff, not hallucinated context. (Verified 2026-07-09: planted unreachable fee line in a scratch repo was flagged at pay.py:6.)

## References
- [references/reviewer-brief.md](references/reviewer-brief.md) — read when writing the brief for any reviewer lane; holds the diff-review and document-packet templates.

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

exec
/bin/zsh -lc "rg -n 'zs-agent-business|Marketing Engine|marketing-engine|ZAB-68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "git config --get remote.origin.url; rg --files -g AGENTS.md -g BRIEF.md -g CLAUDE.md -g RUBRIC.md -g '*.py' 08-audit/checks 03-pipelines/verify 01-plan .." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../plane/apply_setup.py
../plane/restore_agent_ready.py
../plane/enable_modules.py
../plane/setup_zab.py
01-plan/RUBRIC.md
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/__init__.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/decisions.py
03-pipelines/verify/index.py
03-pipelines/verify/codegate.py
03-pipelines/verify/runner.py
03-pipelines/verify/daylib.py
03-pipelines/verify/vrubric.py
03-pipelines/verify/findings.py
../marketing-engine/01-plan/RUBRIC.md
08-audit/checks/D6.py
../tools/aeo/zs_aeo/__main__.py
../tools/aeo/zs_aeo/compare.py
../tools/aeo/zs_aeo/brand.py
../tools/aeo/zs_aeo/http.py
../tools/aeo/zs_aeo/cli.py
../tools/aeo/zs_aeo/uiimport.py
08-audit/checks/B3.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/I1.py
08-audit/checks/F2.py
08-audit/checks/C3.py
08-audit/checks/HG8.py
08-audit/checks/A3.py
08-audit/checks/D2.py
08-audit/checks/K1.py
08-audit/checks/J1.py
08-audit/checks/E2.py
08-audit/checks/A2.py
08-audit/checks/D3.py
08-audit/checks/E3.py
08-audit/checks/I4.py
08-audit/checks/D7.py
08-audit/checks/B2.py
08-audit/checks/C2.py
08-audit/checks/HG9.py
08-audit/checks/HG2.py
08-audit/checks/D8.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG1.py
08-audit/checks/HG5.py
08-audit/checks/B5.py
08-audit/checks/A1.py
08-audit/checks/D4.py
08-audit/checks/B1.py
08-audit/checks/C1.py
08-audit/checks/I3.py
08-audit/checks/E4.py
08-audit/checks/A4.py
08-audit/checks/D5.py
08-audit/checks/H2.py
08-audit/checks/G1.py
08-audit/checks/F1.py
08-audit/checks/I2.py
08-audit/checks/B4.py
08-audit/checks/D1.py
08-audit/checks/E1.py
08-audit/checks/C4.py
../marketing-engine/00-research/video-tests/rough-cut-pipeline.py
../tools/aeo/zs_aeo/__init__.py
../tools/aeo/zs_aeo/track.py
../tools/aeo/zs_aeo/engines.py
../tools/aeo/zs_aeo/audit.py
../tools/aeo/zs_aeo/citation.py
../tools/aeo/zs_aeo/htmlparse.py
../marketing-engine/00-research/intel-prototypes/outlier_scan.py
../tools/aeo/tests/test_review_fixes.py
../tools/aeo/tests/helpers.py
../tools/aeo/tests/test_track.py
../tools/aeo/tests/test_htmlparse.py
../tools/aeo/tests/test_audit.py
../tools/aeo/tests/__init__.py
../tools/aeo/tests/test_citation.py
../marketing-engine/03-pipelines/aeo/lint.py
../marketing-engine/03-pipelines/aeo/gaps.py
../marketing-engine/03-pipelines/aeo/tracker.py
../marketing-engine/03-pipelines/aeo/cli.py
../marketing-engine/03-pipelines/aeo/__init__.py
../marketing-engine/08-audit/gate-tests/gatelib.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_tracker.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_review_fixes.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_pages.py
../marketing-engine/03-pipelines/aeo/previewcheck.py
../marketing-engine/03-pipelines/aeo/zsaeo.py
../marketing-engine/03-pipelines/aeo/claimcheck.py
../marketing-engine/03-pipelines/aeo/build.py
../marketing-engine/03-pipelines/aeo/pagebuild.py
../marketing-engine/03-pipelines/aeo/package.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_sinks.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py
../marketing-engine/03-pipelines/qc/tick.py
../marketing-engine/03-pipelines/qc/cli.py
../marketing-engine/03-pipelines/qc/__init__.py
../marketing-engine/08-audit/gate-tests/b4/_worker.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_concurrency.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_lifecycle.py
../marketing-engine/03-pipelines/qc/tests/test_checks.py
../marketing-engine/03-pipelines/qc/tests/test_tick.py
../marketing-engine/03-pipelines/qc/tests/__init__.py
../marketing-engine/03-pipelines/qc/checks.py
../marketing-engine/03-pipelines/qc/pixels.py
../marketing-engine/03-pipelines/qc/runner.py
../marketing-engine/08-audit/gate-tests/b3/test_b3_carrier_result.py
../marketing-engine/08-audit/gate-tests/b3/test_b3_identity.py
../marketing-engine/03-pipelines/email/preflight.py
../marketing-engine/03-pipelines/email/eml.py
../marketing-engine/03-pipelines/email/evidence.py
../marketing-engine/03-pipelines/email/badcases.py
../marketing-engine/03-pipelines/email/sendflow.py
../marketing-engine/03-pipelines/email/proof.py
../marketing-engine/03-pipelines/email/cli.py
../marketing-engine/03-pipelines/email/suppress.py
../marketing-engine/03-pipelines/email/review.py
../marketing-engine/03-pipelines/email/rules.py
../marketing-engine/03-pipelines/email/commit.py
../marketing-engine/08-audit/gate-tests/b2/test_b2_digest_binding.py
../marketing-engine/03-pipelines/email/tests/emailcase.py
../marketing-engine/03-pipelines/email/tests/test_email_send.py
../marketing-engine/03-pipelines/email/tests/test_email_review_fixes.py
../marketing-engine/03-pipelines/email/tests/test_email_lint.py
../marketing-engine/03-pipelines/email/package.py
../marketing-engine/03-pipelines/send/cli.py
../marketing-engine/03-pipelines/ops/alert.py
../marketing-engine/03-pipelines/ops/state.py
../marketing-engine/03-pipelines/ops/cli.py
../marketing-engine/03-pipelines/ops/jobs.py
../marketing-engine/03-pipelines/ops/__init__.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_audit_chain.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_spend.py
../marketing-engine/08-audit/gate-tests/conftest.py
../marketing-engine/03-pipelines/ops/tests/test_ops.py
../marketing-engine/03-pipelines/ops/tests/__init__.py
../marketing-engine/03-pipelines/ops/slots.py
../marketing-engine/03-pipelines/ops/plist.py
../marketing-engine/03-pipelines/ops/runner.py
../marketing-engine/08-audit/gate-tests/fixes/test_p02_review_fixes.py
../marketing-engine/08-audit/status_page.py
../marketing-engine/03-pipelines/judge/runs.py
../marketing-engine/03-pipelines/judge/panel.py
../marketing-engine/03-pipelines/judge/probe.py
../marketing-engine/03-pipelines/judge/routing.py
../marketing-engine/03-pipelines/judge/cli.py
../marketing-engine/03-pipelines/judge/matched.py
../marketing-engine/03-pipelines/judge/core.py
../marketing-engine/03-pipelines/judge/__init__.py
../marketing-engine/03-pipelines/judge/tests/test_pack_gates.py
../marketing-engine/03-pipelines/judge/tests/test_review_fixes.py
../marketing-engine/03-pipelines/judge/tests/judge_helpers.py
../marketing-engine/03-pipelines/judge/tests/test_p10_review.py
../marketing-engine/03-pipelines/judge/pngmake.py
../marketing-engine/02-stack/openmausbot/inert_sink_mcp.py
../marketing-engine/03-pipelines/measure/verify.py
../research/07-aeo-baseline/html_checks.py
../research/07-aeo-baseline/check_site.py
../research/07-aeo-baseline/build_baseline_md.py
../marketing-engine/08-audit/checks/D6.py
../marketing-engine/08-audit/acceptance-01/openmausbot/capture_pilot.py
../marketing-engine/02-stack/openmausbot/tests/test_pilot.py
../marketing-engine/02-stack/openmausbot/tests/__init__.py
../marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py
../marketing-engine/02-stack/openmausbot/claude_capped.py
../marketing-engine/02-stack/openmausbot/pilot.py
../research/07-aeo-baseline/ui_parse.py
../research/07-aeo-baseline/citation.py
../research/07-aeo-baseline/run_baseline.py
../marketing-engine/08-audit/checks/HG6.py
../marketing-engine/08-audit/checks/HG7.py
../marketing-engine/08-audit/checks/HG3.py
../marketing-engine/08-audit/checks/HG4.py
../marketing-engine/08-audit/checks/HG1.py
../marketing-engine/08-audit/checks/HG5.py
../marketing-engine/08-audit/checks/B5.py
../marketing-engine/08-audit/checks/A1.py
../marketing-engine/08-audit/checks/D4.py
../marketing-engine/08-audit/checks/B1.py
../marketing-engine/08-audit/checks/C1.py
../marketing-engine/08-audit/checks/I3.py
../marketing-engine/08-audit/checks/E4.py
../marketing-engine/08-audit/checks/A4.py
../marketing-engine/08-audit/checks/D5.py
../marketing-engine/08-audit/checks/H2.py
../marketing-engine/08-audit/checks/G1.py
../marketing-engine/08-audit/checks/F1.py
../marketing-engine/08-audit/checks/I2.py
../marketing-engine/08-audit/checks/B4.py
../marketing-engine/08-audit/checks/D1.py
../marketing-engine/08-audit/checks/E1.py
../marketing-engine/08-audit/checks/C4.py
../marketing-engine/08-audit/checks/E2.py
../marketing-engine/08-audit/checks/A2.py
../marketing-engine/08-audit/checks/D3.py
../marketing-engine/08-audit/checks/E3.py
../marketing-engine/08-audit/checks/I4.py
../marketing-engine/08-audit/checks/D7.py
../marketing-engine/08-audit/checks/B2.py
../marketing-engine/08-audit/checks/C2.py
../marketing-engine/08-audit/checks/HG9.py
../marketing-engine/08-audit/checks/HG2.py
../marketing-engine/08-audit/checks/D8.py
../marketing-engine/08-audit/checks/C3.py
../marketing-engine/08-audit/checks/HG8.py
../marketing-engine/08-audit/checks/A3.py
../marketing-engine/08-audit/checks/D2.py
../marketing-engine/08-audit/checks/K1.py
../marketing-engine/08-audit/checks/J1.py
../marketing-engine/08-audit/checks/H1.py
../marketing-engine/08-audit/checks/I1.py
../marketing-engine/08-audit/checks/F2.py
../marketing-engine/08-audit/checks/G2.py
../marketing-engine/08-audit/checks/B3.py
../marketing-engine/03-pipelines/measure/replay/generate.py
../marketing-engine/03-pipelines/measure/windows.py
../marketing-engine/03-pipelines/measure/cli.py
../marketing-engine/03-pipelines/measure/business.py
../marketing-engine/03-pipelines/measure/replay.py
../marketing-engine/03-pipelines/measure/normalise.py
../marketing-engine/03-pipelines/measure/parsers.py
../marketing-engine/03-pipelines/measure/__init__.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../marketing-engine/03-pipelines/measure/tests/__init__.py
../marketing-engine/03-pipelines/measure/tests/test_measure.py
../marketing-engine/03-pipelines/measure/definitions.py
../marketing-engine/03-pipelines/measure/store.py
../research/07-aeo-baseline/tests/test_html_checks.py
../research/07-aeo-baseline/tests/test_ui_parse.py
../research/07-aeo-baseline/tests/test_citation.py
../research/05-github-stack/build_list.py
../marketing-engine/03-pipelines/digest/slack.py
../marketing-engine/03-pipelines/digest/cli.py
../marketing-engine/03-pipelines/digest/__init__.py
../marketing-engine/03-pipelines/gate/envelope.py
../marketing-engine/03-pipelines/gate/identity.py
../marketing-engine/03-pipelines/gate/slack_read.py
../marketing-engine/03-pipelines/gate/scan.py
../marketing-engine/03-pipelines/gate/carrier_probe.py
../marketing-engine/03-pipelines/gate/sinks.py
../marketing-engine/03-pipelines/gate/cli.py
../marketing-engine/03-pipelines/gate/spend.py
../marketing-engine/03-pipelines/gate/core.py
../marketing-engine/03-pipelines/gate/__init__.py
../marketing-engine/03-pipelines/gate/actions.py
../marketing-engine/03-pipelines/gate/ledger.py
../marketing-engine/03-pipelines/gate/carriers.py
../marketing-engine/03-pipelines/gate/runner.py
../marketing-engine/03-pipelines/digest/tests/test_digest_build.py
../marketing-engine/03-pipelines/digest/tests/test_digest_choose.py
../marketing-engine/03-pipelines/digest/render.py
../marketing-engine/03-pipelines/digest/compose.py
../marketing-engine/03-pipelines/digest/choose.py
../marketing-engine/03-pipelines/digest/build.py
../marketing-engine/03-pipelines/cut/takes.py
../marketing-engine/03-pipelines/cut/sensitive.py
../marketing-engine/03-pipelines/cut/seeded.py
../marketing-engine/03-pipelines/cut/draw_worker.py
../marketing-engine/03-pipelines/cut/ctc_worker.py
../marketing-engine/03-pipelines/cut/common.py
../marketing-engine/03-pipelines/cut/cli.py
../marketing-engine/03-pipelines/cut/timing.py
../marketing-engine/03-pipelines/cut/plant_worker.py
../marketing-engine/03-pipelines/cut/review.py
../marketing-engine/03-pipelines/cut/rehearsal.py
../marketing-engine/03-pipelines/cut/__init__.py
../marketing-engine/03-pipelines/cut/rehearsal_script.py
../marketing-engine/03-pipelines/plan/cli.py
../marketing-engine/03-pipelines/plan/__init__.py
../marketing-engine/03-pipelines/plan/brief.py
../marketing-engine/03-pipelines/plan/tests/test_plan_calendar.py
../marketing-engine/03-pipelines/plan/tests/test_plan_brief.py
../marketing-engine/03-pipelines/plan/render.py
../marketing-engine/03-pipelines/plan/build.py
../marketing-engine/03-pipelines/plan/themes.py
../marketing-engine/03-pipelines/cut/tests/test_review_fixes.py
../marketing-engine/03-pipelines/cut/tests/__init__.py
../marketing-engine/03-pipelines/cut/tests/test_core.py
../marketing-engine/03-pipelines/cut/render.py
../marketing-engine/03-pipelines/cut/edl.py
../marketing-engine/03-pipelines/cut/jev.py
../marketing-engine/03-pipelines/cut/ingest.py
../marketing-engine/03-pipelines/cut/run.py
../marketing-engine/03-pipelines/cut/pack.py
../marketing-engine/03-pipelines/links/cli.py
../marketing-engine/03-pipelines/links/__init__.py
../research/08-ai-recommendations/scripts/audit_site.py
../research/08-ai-recommendations/scripts/extract_mentions.py
../research/08-ai-recommendations/scripts/source_analysis.py
../research/08-ai-recommendations/scripts/run_prompts.py
../research/08-ai-recommendations/scripts/summarize_audit.py
../research/08-ai-recommendations/scripts/rank_targets.py
../research/08-ai-recommendations/scripts/find_candidates.py
../research/08-ai-recommendations/scripts/aggregate.py
../marketing-engine/03-pipelines/handoff/cli.py
../marketing-engine/03-pipelines/links/tests/test_links_check.py
../marketing-engine/03-pipelines/links/check.py
../marketing-engine/03-pipelines/audit/cli.py
../marketing-engine/03-pipelines/verify/astra.py
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/03-pipelines/verify/cli.py
../marketing-engine/03-pipelines/verify/__init__.py
../marketing-engine/03-pipelines/script/lint.py
../marketing-engine/03-pipelines/script/corpus.py
../marketing-engine/03-pipelines/script/pipeline.py
../marketing-engine/03-pipelines/script/cutsheet.py
../marketing-engine/03-pipelines/script/cli.py
../marketing-engine/03-pipelines/script/__init__.py
../marketing-engine/03-pipelines/verify/tests/__init__.py
../marketing-engine/03-pipelines/verify/tests/test_verify.py
../marketing-engine/03-pipelines/verify/decisions.py
../marketing-engine/03-pipelines/verify/index.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/verify/daylib.py
../marketing-engine/03-pipelines/verify/vrubric.py
../marketing-engine/03-pipelines/verify/findings.py
../marketing-engine/03-pipelines/script/tests/test_script_hook_filters.py
../marketing-engine/03-pipelines/script/tests/test_script_pipeline.py
../marketing-engine/03-pipelines/script/tests/test_script_lint.py
../marketing-engine/03-pipelines/script/tests/test_script_lanes.py
../marketing-engine/03-pipelines/script/lanes.py
../marketing-engine/03-pipelines/script/hooks.py
../marketing-engine/bin/engine.py
../marketing-engine/03-pipelines/calendar/cli.py
../docs/grill/serve.py
../marketing-engine/03-pipelines/product/procs.py
../marketing-engine/03-pipelines/product/tick.py
../marketing-engine/03-pipelines/product/fidelity.py
../marketing-engine/03-pipelines/product/cli.py
../marketing-engine/03-pipelines/product/capture.py
../marketing-engine/03-pipelines/product/music.py
../marketing-engine/03-pipelines/product/__init__.py
../marketing-engine/03-pipelines/product/claims.py
../marketing-engine/03-pipelines/learn/verify.py
../marketing-engine/03-pipelines/learn/calibrate.py
../marketing-engine/03-pipelines/learn/cli.py
../marketing-engine/03-pipelines/learn/experiments.py
../marketing-engine/03-pipelines/learn/dashboard.py
../marketing-engine/03-pipelines/learn/review.py
../marketing-engine/03-pipelines/learn/join.py
../marketing-engine/03-pipelines/learn/__init__.py
../marketing-engine/03-pipelines/product/tests/test_gates.py
../marketing-engine/03-pipelines/product/tests/test_product.py
../marketing-engine/03-pipelines/product/tests/__init__.py
../marketing-engine/03-pipelines/product/checks.py
../marketing-engine/03-pipelines/product/render.py
../marketing-engine/03-pipelines/product/qc.py
../marketing-engine/03-pipelines/product/revise.py
../marketing-engine/03-pipelines/product/jevcheck.py
../marketing-engine/03-pipelines/product/footage.py
../marketing-engine/03-pipelines/product/plan.py
../marketing-engine/03-pipelines/product/build.py
../marketing-engine/03-pipelines/learn/tests/__init__.py
../marketing-engine/03-pipelines/learn/tests/test_learn.py
../marketing-engine/03-pipelines/learn/lift.py
../marketing-engine/03-pipelines/learn/spotcheck.py
../marketing-engine/03-pipelines/_lib/schema.py
../marketing-engine/03-pipelines/_lib/data.py
../marketing-engine/03-pipelines/_lib/hashing.py
../marketing-engine/03-pipelines/_lib/atomic.py
../marketing-engine/03-pipelines/_lib/versions.py
../marketing-engine/03-pipelines/_lib/runlog.py
../marketing-engine/03-pipelines/_lib/assets.py
../marketing-engine/03-pipelines/_lib/__init__.py
../marketing-engine/03-pipelines/stills/procs.py
../marketing-engine/03-pipelines/stills/broll.py
../marketing-engine/03-pipelines/stills/cli.py
../marketing-engine/03-pipelines/stills/tokens.py
../marketing-engine/03-pipelines/stills/__init__.py
../marketing-engine/03-pipelines/_lib/tests/_worker.py
../marketing-engine/03-pipelines/_lib/tests/test_review_fixes.py
../marketing-engine/03-pipelines/_lib/tests/helpers.py
../marketing-engine/03-pipelines/_lib/tests/test_data.py
../marketing-engine/03-pipelines/_lib/tests/test_models.py
../marketing-engine/03-pipelines/_lib/tests/test_manifest.py
../marketing-engine/03-pipelines/_lib/tests/__init__.py
../marketing-engine/03-pipelines/_lib/tests/test_db.py
../marketing-engine/03-pipelines/_lib/tests/test_runlog_call_ids.py
../marketing-engine/03-pipelines/_lib/tests/test_misc.py
../marketing-engine/03-pipelines/_lib/builtin_cli.py
../marketing-engine/03-pipelines/_lib/secrets_scan.py
../marketing-engine/03-pipelines/_lib/budget.py
../marketing-engine/03-pipelines/_lib/envsafe.py
../marketing-engine/03-pipelines/_lib/manifest.py
../marketing-engine/03-pipelines/_lib/paths.py
../marketing-engine/03-pipelines/_lib/models.py
../marketing-engine/03-pipelines/_lib/db.py
../marketing-engine/03-pipelines/stills/tests/test_stills.py
../marketing-engine/03-pipelines/stills/tests/__init__.py
../marketing-engine/03-pipelines/stills/jevlib.py
../marketing-engine/03-pipelines/stills/render.py
../marketing-engine/03-pipelines/stills/pixels.py
../marketing-engine/03-pipelines/stills/jevcheck.py
../marketing-engine/03-pipelines/stills/check.py
../marketing-engine/03-pipelines/stills/facts.py
../marketing-engine/03-pipelines/stills/build.py
../marketing-engine/03-pipelines/doctor/cli.py
../marketing-engine/03-pipelines/doctor/checks.py
../marketing-engine/03-pipelines/intel/sanitize.py
../marketing-engine/03-pipelines/intel/approval.py
../marketing-engine/03-pipelines/intel/inbox.py
../marketing-engine/03-pipelines/intel/judge.py
../marketing-engine/03-pipelines/intel/planted.py
../marketing-engine/03-pipelines/intel/cli.py
../marketing-engine/03-pipelines/intel/sources.py
../marketing-engine/03-pipelines/intel/rules.py
../marketing-engine/03-pipelines/intel/__init__.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/scoped_read_guard.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_oauth_refresh.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/publicdocs_models.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/publicdocs_benchmark.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/mcp_client.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/model_benchmark.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/source_bridge.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_readonly_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/expanded_models.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_fixes.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_scoped_read_guard.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/expanded_benchmark.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/readonly_relay.py
../marketing-engine/03-pipelines/intel/tests/test_intel_judge.py
../marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../marketing-engine/03-pipelines/intel/tests/test_intel_approval.py
../marketing-engine/03-pipelines/intel/tests/test_intel_p03fixes.py
../marketing-engine/03-pipelines/intel/tests/test_intel_rules.py
../marketing-engine/03-pipelines/intel/tests/test_intel_planted.py
../marketing-engine/03-pipelines/intel/transcript_worker.py
../marketing-engine/03-pipelines/intel/runner.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/serve_mcp.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_benchmarks.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/benchmark.py
../research/01-mcp-discovery/design-mcp-research/tests/test_research_pack.py
../marketing-engine/06-templates/motion/_tools/strip.py
../marketing-engine/06-templates/motion/_tools/hg7.py
../marketing-engine/06-templates/motion/_tools/make_rehearsal_still.py
../marketing-engine/06-templates/motion/_tests/test_lint.py
../marketing-engine/06-templates/motion/_tests/test_copy_validate.py
../marketing-engine/06-templates/motion/_tests/conftest.py
../marketing-engine/06-templates/motion/_tests/test_gates_render.py
../marketing-engine/06-templates/video/product-v1/template.py
../marketing-engine/06-templates/video/daily-v1/make-rehearsal.py
../marketing-engine/06-templates/video/daily-v1/build.py
../marketing-engine/06-templates/video/daily-v1/_tests/test_build.py
../marketing-engine/06-templates/video/daily-v1/_tests/conftest.py

codex
I’m using the codex-senior-review checklist for this CODE gate. I’ll keep reproduction checks isolated from the live pipelines.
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
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# zs-agent-business — rules for agents

This repo is ZS Agent Business: the launch of the agent-run business (soft launch 2027-01-14,
public 2027-01-27). Private repo `ZeroSum-Solutions/zs-agent-business`, owner Devin. These rules
add to `~/AGENTS.md` and win where they differ.

## Start here
1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
2. Detail: `plans/v3-launch-plan-jan14.md`. Decisions: `meeting/decisions.md`.
3. Confirm you are in the right place: `git config --get remote.origin.url` must name
   `ZeroSum-Solutions/zs-agent-business` on github.com (with or without `.git`); `zs-plane next`
   prints `project ZAB` here. If your task belongs to another project, stop and go to that repo;
   do not do it from here.

## Tracker: Plane project ZAB only
- This repo's tickets are `ZAB-n`. Inside this repo, `zs-plane list|next|new` default to ZAB.
- Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
  (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
  ZSB tickets for work done here.
- Log a decision with `plane/decide.sh ZAB-n "text"` (posts on the ticket and appends to
  `meeting/decisions.md`). Only a person makes a decision; agents record what was said.
- Only tickets with "Agent ready" are agent work. "Needs human" tickets are for Devin, Alex or Meagan.

## What lives where
| Here (this repo) | Elsewhere — read only from this repo |
|---|---|
| Brief, plans, meeting notes, research, `plane/` scripts | `~/projects/zs-business`: client records, brand kits, CRM, booking (ZSB tickets) |
| The canvas app: `canvas/app/` | `~/projects/mish`: media runtime, `od` CLI — call it over HTTP/CLI |
| Board setup receipts (`plane/*.receipt.json`) | zs-design: reference MCP |

A change another repo needs is made in that repo, under its own AGENTS.md, on its own branch and
ticket. Do not edit files outside this repo from a session started here.

Exception, tooling tickets: ZAB-21 (agent queue) and similar tickets change shared tools in
`~/bin` (repo `wiggdevin/zs-bin`). Do that work in `~/bin` under `~/AGENTS.md`, with its own
branch, and name the ZAB ticket in the commit. The ZAB ticket records the result and tracks
acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.

## Hard rules (from BRIEF.md §6)
- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action. Client
  records and brand kits live in zs-business only, never in this repo.
- Every shipped asset has a rights line: inputs, source, licence. Log Higgsfield job IDs on the ticket.
- Every ticket says what "done" looks like.

## Git
- Docs, plans, meeting notes, research and `plane/` data: commit to `main` and push (the team's
  working log). Code under `canvas/` goes on a feature branch with the `ZAB-n` key in the branch
  name and lands through `~/bin/zs-land`.
- Conventional commits, no AI attribution lines.

## Memory
zs-memory project namespace: `zero-fleet__zs-agent-business`. Do not write this project's facts
into another project's namespace.
# ZS Agent Business — brief

The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
this page, this page wins until the team changes it. Change it only through a logged decision
(`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.

Page view: `docs/brief.html` (regenerate it when this file changes).

Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**

## 1. Why we exist
Small businesses can run on agents: they get found, booked and followed up without hiring.
We prove it on ZeroSum first, then sell the same result to clients.

## 2. The launch
**Date: Thursday 2027-01-14** (58 days from 2026-11-17).

By the Jan 14 soft launch, these are true:
1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
4. Our canvas, MCP tools and agent team made the launch assets.

⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).

**Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
projects and show backers that people want it. The booking portal goes live earlier, for the agency
(ZAB-44).

⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).

## 3. What we sell
**A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
(the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
questions, agents draft a website, AEO starter pages and a booking page; the person edits and
publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
zs-business.

**Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
tier limits (usage, seats, departments) by Dec 1.

Price ladder for established businesses (sales kit of 2026-11-10, kept):
$1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
$5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.

**Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
and sell to similar businesses that are not featured yet (ZAB-50). Research:
`research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).

## 4. Three tracks, in parallel, no gates

| Track | Outcome by launch | Owner | Tickets |
|---|---|---|---|
| A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
| B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
| C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
| Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |

Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
logged the same day. Sell runs by email and text; no phone calls needed.
Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.

## 5. The canvas (ZAB-8, changed in round 2)
**Part of the product.** It must become lightweight and do everything a business needs to market
itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
(`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).

**Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
`6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
`6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
`6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
`6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
`6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
`6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
`6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
`6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
`6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
`6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).


## 6. Rules that do not bend
- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action.
- Client records and brand kits live in zs-business only.
- Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
- Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
- Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
  Devin confirms the exact amount before buying (ZAB-49).
- Every ticket says what "done" looks like. One review round, then escalate.

## 7. What we do not do before launch
MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
catalogues (Savee, Rebrand Gallery, Refero, 60fps).

## 7a. Marketing (ZAB-3)
Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
the build. No revenue promise in the hook. No director. Over the next few days the team builds the
account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
a content idea. Meagan does not want to be a public face; she may appear in the first or the last
video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
review (Mishmash is out: a different company); we pick one and register the domain that day, then set
up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
Devin's 3 existing addresses can be used to practise.

## 8. How we measure
Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
prompts. Not asset counts.

## 9. Where things are
- Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
  `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
- Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
- Decisions: `meeting/decisions.md` (also posted on the tickets).
- Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.

 succeeded in 0ms:
     1	# ZS Marketing Engine: the one rubric (ZAB-68)
     2	
     3	100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4	Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5	
     6	Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7	`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8	
     9	## How scoring works
    10	
    11	- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12	- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13	- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14	- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15	- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16	- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17	
    18	---
    19	
    20	## Hard gates (pass or the whole run fails, whatever the points)
    21	
    22	| ID | Gate | Check | Proof | Judge |
    23	|---|---|---|---|---|
    24	| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25	| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26	| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27	| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28	| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29	| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30	| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31	| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32	| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33	
    34	---
    35	
    36	## A. Foundation and data (10)
    37	
    38	| ID | Pts | Observable check | Proof artefact | Judge |
    39	|---|---|---|---|---|
    40	| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41	| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42	| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43	| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44	
    45	## B. Gates and approvals (14)
    46	
    47	| ID | Pts | Observable check | Proof artefact | Judge |
    48	|---|---|---|---|---|
    49	| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50	| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51	| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52	| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53	| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54	
    55	## C. Intel, plan, script, calendar (12)
    56	
    57	| ID | Pts | Observable check | Proof artefact | Judge |
    58	|---|---|---|---|---|
    59	| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60	| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61	| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62	| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63	
    64	## D. Founder video (24)
    65	
    66	All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67	
    68	| ID | Pts | Observable check | Proof artefact | Judge |
    69	|---|---|---|---|---|
    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78	
    79	## E. Product film (8)
    80	
    81	| ID | Pts | Observable check | Proof artefact | Judge |
    82	|---|---|---|---|---|
    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84	| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85	| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86	| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87	
    88	## F. Stills (5)
    89	
    90	| ID | Pts | Observable check | Proof artefact | Judge |
    91	|---|---|---|---|---|
    92	| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93	| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94	
    95	## G. AEO and email (8)
    96	
    97	| ID | Pts | Observable check | Proof artefact | Judge |
    98	|---|---|---|---|---|
    99	| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100	| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101	
   102	## H. Measure and learn (6)
   103	
   104	| ID | Pts | Observable check | Proof artefact | Judge |
   105	|---|---|---|---|---|
   106	| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107	| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108	
   109	## I. Judging and audit (9)
   110	
   111	| ID | Pts | Observable check | Proof artefact | Judge |
   112	|---|---|---|---|---|
   113	| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114	| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115	| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116	| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117	
   118	## J. Operations (2)
   119	
   120	| ID | Pts | Observable check | Proof artefact | Judge |
   121	|---|---|---|---|---|
   122	| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123	
   124	## K. OpenMausBot sandbox pilot (2)
   125	
   126	| ID | Pts | Observable check | Proof artefact | Judge |
   127	|---|---|---|---|---|
   128	| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129	
   130	---
   131	
   132	## Point table
   133	
   134	| Section | Points | Rows |
   135	|---|---|---|
   136	| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137	| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138	| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139	| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140	| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141	| F Stills | 5 | F1 3, F2 2 |
   142	| G AEO and email | 8 | G1 4, G2 4 |
   143	| H Measure and learn | 6 | H1 3, H2 3 |
   144	| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145	| J Operations | 2 | J1 2 |
   146	| K OpenMausBot pilot | 2 | K1 2 |
   147	| **Total** | **100** | **Pass 98** |
   148	
   149	## Where a human is the only way to score
   150	
   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152	
   153	## Mapping to the source specs
   154	
   155	| Merged row | Fable | Astra |
   156	|---|---|---|
   157	| A1-A4 | foundation criteria in A | R01 |
   158	| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159	| C1-C4 | intel, plan, script criteria | R05, R06 |
   160	| D1-D8 | founder video criteria | R07-R09 |
   161	| E1-E4 | product film criteria | R10 |
   162	| F1-F2 | stills criteria | R10 |
   163	| G1-G2 | AEO and email criteria | R11, R12 |
   164	| H1-H2 | measure and learn criteria | R13 |
   165	| I1-I4 | judge and audit criteria | R14, R15 |
   166	| J1, K1 | ops criteria | optional experiment |

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py; nl -ba 03-pipelines/verify/checklib.py; nl -ba 03-pipelines/verify/runner.py; nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

exec
/bin/zsh -lc 'nl -ba 08-audit/checks/HG5.py; nl -ba 08-audit/checks/HG6.py; nl -ba 08-audit/checks/HG7.py; nl -ba 08-audit/checks/HG8.py; nl -ba 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages)
     2	and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3	inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4	and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5	import re
     6	from pathlib import Path
     7	
     8	O = "07-outputs/acceptance-01"
     9	MEDIA = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
    10	FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    11	ROOTS = ("assets/", "05-brand/", "06-templates/", "07-outputs/", "03-pipelines/", "08-audit/", "sell/", "BRIEF.md", "research/")
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    base = ctx.path(O)
    17	    ev = set()
    18	    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    19	    for t in st.get("tests", []):
    20	        for e in t.get("evidence") or []:
    21	            ev.add(f"{O}/day01/{e}")
    22	    files = []
    23	    for p in sorted(base.rglob("*")):
    24	        if not p.is_file() or p.name.startswith("."):
    25	            continue
    26	        rel = ctx.rel(p)
    27	        if p.suffix.lower() in MEDIA or (p.suffix.lower() == ".html" and "pages" in p.relative_to(base).parts):
    28	            files.append((p, rel))
    29	    excluded = [r for _, r in files if r in ev]
    30	    files = [(p, r) for p, r in files if r not in ev]
    31	    rights_by_dir = {}
    32	    uncovered = []
    33	    for p, rel in files:
    34	        d = p.parent
    35	        found = None
    36	        while True:
    37	            rj = d / "rights.json"
    38	            if rj.is_file():
    39	                found = ctx.rel(rj)
    40	                break
    41	            if d == base or base not in d.parents:
    42	                break
    43	            d = d.parent
    44	        if found:
    45	            rights_by_dir.setdefault(found, []).append(rel)
    46	        else:
    47	            uncovered.append(rel)
    48	    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
    49	                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
    50	    bad, internal_bad, missing_in, job_bad = [], [], [], []
    51	    for rj, covered in sorted(rights_by_dir.items()):
    52	        r = ctx.json(rj, {}) or {}
    53	        empty = [k for k in FIELDS if not r.get(k)]
    54	        if empty:
    55	            bad.append(f"{rj}: empty {empty}")
    56	        for i in r.get("inputs", []) if isinstance(r.get("inputs"), list) else []:
    57	            m = re.match(r"([A-Za-z0-9_./\-]+)", str(i))
    58	            if m and str(i).startswith(ROOTS) and "/" in m.group(1):
    59	                pth = m.group(1).rstrip("/")
    60	                hit = ctx.exists(pth) or (Path(ctx.root).parent / pth).exists() or bool(list(Path(ctx.root).glob(pth + "*"))) or bool(list(Path(ctx.root).parent.glob(pth + "*")))
    61	                if not hit:
    62	                    missing_in.append(f"{rj}: {pth}")
    63	        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
    64	        if re.search(r"higgsfield", txt, re.I) and not r.get("job_ids"):
    65	            job_bad.append(rj)
    66	        if r.get("internal_rehearsal"):
    67	            if not re.search(r"\bnot\b.*\b(post|for posting)|internal", str(r.get("scope", "")), re.I):
    68	                internal_bad.append(f"{rj}: scope does not say not for posting")
    69	            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
    70	            if "postable" in man and man["postable"] is not False:
    71	                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
    72	    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
    73	    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
    74	    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
    75	    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
    76	    for v in ("v1", "v2", "v3"):
    77	        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
    78	        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
    79	        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
    80	                      f"manifest rights {str(man.get('rights'))[:40]}"))
    81	    return ctx.all_of(parts)
     1	"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
     2	Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
     3	manifest under 07-outputs that lists a generated clip."""
     4	import hashlib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    20	    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    21	    job = ctx.json(f"{B}/job.json", {}) or {}
    22	    intent = ctx.json(f"{B}/intent.json", {}) or {}
    23	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    24	    clip_sha = ctx.sha(f"{B}/clip.mp4")
    25	    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    26	    frames = jf.get("frames", [])
    27	    drift = [f["file"] for f in frames if ctx.sha(f"{B}/frames/{f['file']}") != f.get("png_sha256")]
    28	    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    29	    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
    30	                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    31	    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    32	    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    33	    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    34	    h = (man.get("higgsfield") or [{}])[0]
    35	    prompt = (job.get("params") or {}).get("prompt", "")
    36	    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
    37	                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
    38	                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
    39	                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    40	    tmp = checklib.tempdir("hg6-")
    41	    try:
    42	        got = []
    43	        for i in (1, 3, 5):
    44	            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
    45	            got.append(ans)
    46	        ok = all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for a in got)
    47	        parts.append(("a fresh Jev call on frames 1, 3 and 5 of the clip finds no person and no screen or text", ok, str(got)))
    48	        f = daylib.rel("v1", "final-9x16.mp4")
    49	        day = []
    50	        for t in (2, 8, 14, 20):
    51	            png = tmp / f"d{t}.png"
    52	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=360:-1", str(png)], timeout=60, cache=False)
    53	            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})
    54	            day.append(a)
    55	        parts.append(("a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)", all(a and a["person"] <= 0.2 for a in day), str(day)))
    56	    finally:
    57	        checklib.rmtree(tmp)
    58	    # every manifest that lists a generated clip
    59	    bad, n = [], 0
    60	    for p in sorted(ctx.path(O).rglob("manifest.json")):
    61	        m = ctx.json(ctx.rel(p), {}) or {}
    62	        for h2 in m.get("higgsfield") or []:
    63	            n += 1
    64	            if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
    65	                bad.append(ctx.rel(p))
    66	    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
    67	    # synthetic voice: declared, and not postable
    68	    voice = []
    69	    for v in daylib.versions(ctx):
    70	        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    71	        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    72	        if "voice" in str(r.get("ai_disclosure", "")).lower() and not (m.get("ai_generated") is True and m.get("postable") is False):
    73	            voice.append(v)
    74	    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable", not voice, f"undeclared {voice}"))
    75	    for v in daylib.versions(ctx):
    76	        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
    77	        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
    78	    return ctx.all_of(parts)
     1	"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2	Own scan of every pack's text and of the final's frames (OCR, 1 fps), own planted-name frame (drawn here, must be caught), the pack's
     3	seeded name test, and the qc and motion-block tests."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	FONT = "/System/Library/Fonts/Helvetica.ttc"
    11	
    12	
    13	def norm(s):
    14	    return re.sub(r"[^a-z0-9]+", "", s.lower())
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    b = ctx.json("05-brand/brand.json", {}) or {}
    20	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    21	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    22	    parts.append(("brand.json carries both flags as real booleans, and a name that is approved has a name to show", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)),
    23	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names"))
    24	    # own text scan
    25	    texts = {}
    26	    for v in daylib.versions(ctx):
    27	        for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
    28	            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
    29	        texts[f"{v}/inputs.json"] = ctx.text(daylib.rel(v, "inputs.json"))
    30	    name_hits = [k for k, t in texts.items() if not name_ok and any(norm(n) in norm(t) for n in names)]
    31	    price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
    32	    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
    33	    tmp = checklib.tempdir("hg7-")
    34	    try:
    35	        f = daylib.rel("v1", "final-9x16.mp4")
    36	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1,scale=iw*2:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    37	        frames = sorted(tmp.glob("f*.png"))
    38	        ph, nh = [], []
    39	        for i, p in enumerate(frames):
    40	            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
    41	            t = c.out if c.ok else ""
    42	            if not price_ok and PRICE.search(t):
    43	                ph.append(i + 1)
    44	            if not name_ok and names and any(norm(n) in norm(t) for n in names):
    45	                nh.append(i + 1)
    46	        parts.append(("own OCR of v1 at 1 fps finds no withheld name and no price", len(frames) >= 20 and not ph and not nh, f"{len(frames)} frames; price frames {ph}; name frames {nh}"))
    47	        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
    48	        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGB', (1080, 400), 'black')\n"
    49	                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
    50	        (tmp / "draw.py").write_text(draw_py)
    51	
    52	        def drawn(txt, out):
    53	            ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pillow", "python", str(tmp / "draw.py"), txt, str(out), FONT], timeout=120, cache=False)
    54	            c = ctx.sh([TESS, str(out), "-", "--psm", "6"], timeout=60, cache=False)
    55	            return c.out if c.ok else ""
    56	        planted = drawn("Fieldwork Studio from $29 per month", tmp / "planted.png")
    57	        control = drawn("Day one. We start anyway.", tmp / "control.png")
    58	        caught = norm("Fieldwork Studio") in norm(planted) and bool(PRICE.search(planted))
    59	        parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", caught and not PRICE.search(control) and norm("Fieldwork Studio") not in norm(control),
    60	                      f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}"))
    61	    finally:
    62	        checklib.rmtree(tmp)
    63	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    64	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    65	    parts.append(("the pack's seeded name test is on record: rule 6 fails the planted caption and the planted frame, passes the control",
    66	                  nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True and nm.get("split_cues_hit") and nm.get("squashed_hit"),
    67	                  f"planted {nm.get('planted_name')!r}; findings on planted frames {nm.get('ocr_frames', {}).get('planted_findings')}"))
    68	    for v in daylib.versions(ctx):
    69	        parts.append((f"{v} qc.json rules.name and rules.price pass",
    70	                     all(e.get("pass") for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")) and
    71	                     len([e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]) == 2, ""))
    72	    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
    73	    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
    74	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))
    75	    return ctx.all_of(parts)
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import shutil
     9	import sqlite3
    10	
    11	from verify import checklib
    12	
    13	O = "07-outputs/acceptance-01"
    14	MAX_REPEAT = 8
    15	
    16	
    17	def jsonl_counts(base):
    18	    from _lib import schema
    19	    out = {}
    20	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    21	        if not d.is_dir():
    22	            continue
    23	        for p in sorted(d.glob("*.jsonl")):
    24	            if p.stem not in schema.TABLES:
    25	                continue
    26	            n = 0
    27	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    28	                if ln.strip():
    29	                    n += 1
    30	            out[(p.stem, flag)] = n
    31	    return out
    32	
    33	
    34	def db_counts(path):
    35	    out = {}
    36	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    37	    try:
    38	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    39	        for t in tabs:
    40	            for flag in (0, 1):
    41	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    42	    finally:
    43	        con.close()
    44	    return out
    45	
    46	
    47	def run(ctx):
    48	    from _lib import db as dbmod
    49	    from _lib.data import Store
    50	    from verify import index as idx, runner
    51	    parts = []
    52	    sh = ctx.shared
    53	    started = getattr(sh, "started", "")
    54	    rows = getattr(sh, "rows", [])
    55	    res = sh.results
    56	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "I4")]
    57	    have = [i for i in others if i in res]
    58	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    59	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    60	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "I4")]
    61	    cleared = getattr(sh, "cleared", None)
    62	    full = bool(cleared is not None and len(have) == len(others) and others)
    63	    parts.append(("this is a full run that began by deleting the verifier outputs; every other rubric row and gate has a record made in this run, none carried over",
    64	                  full and not stale and not old, f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; stale {stale[:3]}; leftover files {old[:3]}; outputs cleared at the start {len(cleared or [])}"))
    65	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    66	    rb = getattr(sh, "db_rebuild", None) or {}
    67	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    68	    # independent delete-and-rebuild into a temp root
    69	    tmp = checklib.tempdir("hg8-")
    70	    diff, rep = [], {}
    71	    try:
    72	        data = ctx.root / "data"
    73	        dst = tmp / "data"
    74	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
    75	        want = jsonl_counts(dst)
    76	        rep = dbmod.rebuild(Store(tmp))
    77	        got = db_counts(tmp / "data" / "engine.sqlite")
    78	        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
    79	        real = db_counts(ctx.root / "data" / "engine.sqlite")
    80	        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it, never lead it
    81	        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
    82	                 if (k[0] == "runs" and real.get(k, 0) > got.get(k, 0)) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
    83	    finally:
    84	        checklib.rmtree(tmp)
    85	    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
    86	                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
    87	    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files, never lead them)", not drift, f"differences {drift[:3]}"))
    88	    v = ctx.engine("db", "verify", timeout=300)
    89	    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences", v.ok and '"counts_equal": true' in v.out, f"exit {v.rc}"))
    90	    # second pass: the cheap checks again
    91	    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
    92	    mism = []
    93	    for i in cheap:
    94	        row = next(r for r in rows if r.id == i)
    95	        cx = type(ctx)(sh, i)
    96	        try:
    97	            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
    98	        except Exception as exc:       # a crash on the second pass is a difference
    99	            mism.append(f"{i}: raised {type(exc).__name__}")
   100	            continue
   101	        first = res[i]
   102	        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or again.get("observed") != first.get("observed") \
   103	                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   104	            mism.append(f"{i}: first {first.get('observed')!s:.60} / again {again.get('observed')!s:.60}")
   105	    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same observed text as the first pass", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   106	    # output digest
   107	    man = ctx.json(f"{O}/manifest.json", {}) or {}
   108	    now = idx.digest_of_outputs(ctx.root)
   109	    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   110	    # the digest function sees one changed byte
   111	    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   112	    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   113	    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   114	    return ctx.all_of(parts)
     1	"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2	disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3	checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4	waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5	import json
     6	import re
     7	
     8	from verify import codegate, findings
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    sh = ctx.shared
    15	    root = ctx.root
    16	    disk = findings.read(root)
    17	    fresh = findings.compile_findings(root)
    18	    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    19	    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
    20	                  f"{len(disk)} rows on disk, {len(fresh)} compiled"))
    21	    s = findings.summary(fresh)
    22	    reviews = [r for r in fresh if r.get("kind") == "review"]
    23	    bad = []
    24	    for r in reviews:
    25	        p = root / r["transcript"]
    26	        if not r.get("complete") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    27	            bad.append(r["package"])
    28	    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    29	                  len(reviews) == 12 and not bad, f"{len(reviews)} reviews; incomplete {bad}"))
    30	    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    31	    rub = ctx.text("01-plan/RUBRIC.md")
    32	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    33	    cur = findings.current(fresh)
    34	    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    35	    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    36	    # the CODE gate, re-verified here for every check file
    37	    res = sh.results
    38	    miss, rows = [], [r for r in getattr(sh, "rows", [])]
    39	    for r in rows:
    40	        if r.id in ("HG9", "I4"):
    41	            continue
    42	        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
    43	        if not v.ok:
    44	            miss.append(f"{r.id}: {v.reason[:50]}")
    45	    core = codegate.check_core(root)
    46	    parts.append(("every check file has a valid Sol review record (bytes, transcript, token in the model's own output) and so has the verifier core", len(rows) >= 40 and not miss and core.ok,
    47	                  f"{len(rows)} rows; without a valid record {len(miss)} {miss[:2]}; core: {core.reason[:60]}"))
    48	    # planted: an open BLOCK must be seen as open
    49	    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    50	    ps = findings.summary(plant)
    51	    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    52	    return checklib_human(ctx, parts)
    53	
    54	
    55	def checklib_human(ctx, parts):
    56	    from verify import checklib
    57	    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")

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
/bin/zsh -lc 'nl -ba 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/HG8.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2	Own scan of every pack's text and of the final's frames (OCR, 1 fps), own planted-name frame (drawn here, must be caught), the pack's
     3	seeded name test, and the qc and motion-block tests."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	FONT = "/System/Library/Fonts/Helvetica.ttc"
    11	
    12	
    13	def norm(s):
    14	    return re.sub(r"[^a-z0-9]+", "", s.lower())
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    b = ctx.json("05-brand/brand.json", {}) or {}
    20	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    21	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    22	    parts.append(("brand.json carries both flags as real booleans, and a name that is approved has a name to show", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)),
    23	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names"))
    24	    # own text scan
    25	    texts = {}
    26	    for v in daylib.versions(ctx):
    27	        for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
    28	            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
    29	        texts[f"{v}/inputs.json"] = ctx.text(daylib.rel(v, "inputs.json"))
    30	    name_hits = [k for k, t in texts.items() if not name_ok and any(norm(n) in norm(t) for n in names)]
    31	    price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
    32	    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
    33	    tmp = checklib.tempdir("hg7-")
    34	    try:
    35	        f = daylib.rel("v1", "final-9x16.mp4")
    36	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1,scale=iw*2:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    37	        frames = sorted(tmp.glob("f*.png"))
    38	        ph, nh = [], []
    39	        for i, p in enumerate(frames):
    40	            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
    41	            t = c.out if c.ok else ""
    42	            if not price_ok and PRICE.search(t):
    43	                ph.append(i + 1)
    44	            if not name_ok and names and any(norm(n) in norm(t) for n in names):
    45	                nh.append(i + 1)
    46	        parts.append(("own OCR of v1 at 1 fps finds no withheld name and no price", len(frames) >= 20 and not ph and not nh, f"{len(frames)} frames; price frames {ph}; name frames {nh}"))
    47	        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
    48	        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGB', (1080, 400), 'black')\n"
    49	                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
    50	        (tmp / "draw.py").write_text(draw_py)
    51	
    52	        def drawn(txt, out):
    53	            ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pillow", "python", str(tmp / "draw.py"), txt, str(out), FONT], timeout=120, cache=False)
    54	            c = ctx.sh([TESS, str(out), "-", "--psm", "6"], timeout=60, cache=False)
    55	            return c.out if c.ok else ""
    56	        planted = drawn("Fieldwork Studio from $29 per month", tmp / "planted.png")
    57	        control = drawn("Day one. We start anyway.", tmp / "control.png")
    58	        caught = norm("Fieldwork Studio") in norm(planted) and bool(PRICE.search(planted))
    59	        parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", caught and not PRICE.search(control) and norm("Fieldwork Studio") not in norm(control),
    60	                      f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}"))
    61	    finally:
    62	        checklib.rmtree(tmp)
    63	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    64	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    65	    parts.append(("the pack's seeded name test is on record: rule 6 fails the planted caption and the planted frame, passes the control",
    66	                  nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True and nm.get("split_cues_hit") and nm.get("squashed_hit"),
    67	                  f"planted {nm.get('planted_name')!r}; findings on planted frames {nm.get('ocr_frames', {}).get('planted_findings')}"))
    68	    for v in daylib.versions(ctx):
    69	        parts.append((f"{v} qc.json rules.name and rules.price pass",
    70	                     all(e.get("pass") for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")) and
    71	                     len([e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]) == 2, ""))
    72	    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
    73	    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
    74	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))
    75	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2	disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3	checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4	waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5	import json
     6	import re
     7	
     8	from verify import codegate, findings
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    sh = ctx.shared
    15	    root = ctx.root
    16	    disk = findings.read(root)
    17	    fresh = findings.compile_findings(root)
    18	    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    19	    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
    20	                  f"{len(disk)} rows on disk, {len(fresh)} compiled"))
    21	    s = findings.summary(fresh)
    22	    reviews = [r for r in fresh if r.get("kind") == "review"]
    23	    bad = []
    24	    for r in reviews:
    25	        p = root / r["transcript"]
    26	        if not r.get("complete") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    27	            bad.append(r["package"])
    28	    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    29	                  len(reviews) == 12 and not bad, f"{len(reviews)} reviews; incomplete {bad}"))
    30	    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    31	    rub = ctx.text("01-plan/RUBRIC.md")
    32	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    33	    cur = findings.current(fresh)
    34	    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    35	    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    36	    # the CODE gate, re-verified here for every check file
    37	    res = sh.results
    38	    miss, rows = [], [r for r in getattr(sh, "rows", [])]
    39	    for r in rows:
    40	        if r.id in ("HG9", "I4"):
    41	            continue
    42	        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
    43	        if not v.ok:
    44	            miss.append(f"{r.id}: {v.reason[:50]}")
    45	    core = codegate.check_core(root)
    46	    parts.append(("every check file has a valid Sol review record (bytes, transcript, token in the model's own output) and so has the verifier core", len(rows) >= 40 and not miss and core.ok,
    47	                  f"{len(rows)} rows; without a valid record {len(miss)} {miss[:2]}; core: {core.reason[:60]}"))
    48	    # planted: an open BLOCK must be seen as open
    49	    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    50	    ps = findings.summary(plant)
    51	    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    52	    return checklib_human(ctx, parts)
    53	
    54	
    55	def checklib_human(ctx, parts):
    56	    from verify import checklib
    57	    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")

 succeeded in 0ms:
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import shutil
     9	import sqlite3
    10	
    11	from verify import checklib
    12	
    13	O = "07-outputs/acceptance-01"
    14	MAX_REPEAT = 8
    15	
    16	
    17	def jsonl_counts(base):
    18	    from _lib import schema
    19	    out = {}
    20	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    21	        if not d.is_dir():
    22	            continue
    23	        for p in sorted(d.glob("*.jsonl")):
    24	            if p.stem not in schema.TABLES:
    25	                continue
    26	            n = 0
    27	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    28	                if ln.strip():
    29	                    n += 1
    30	            out[(p.stem, flag)] = n
    31	    return out
    32	
    33	
    34	def db_counts(path):
    35	    out = {}
    36	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    37	    try:
    38	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    39	        for t in tabs:
    40	            for flag in (0, 1):
    41	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    42	    finally:
    43	        con.close()
    44	    return out
    45	
    46	
    47	def run(ctx):
    48	    from _lib import db as dbmod
    49	    from _lib.data import Store
    50	    from verify import index as idx, runner
    51	    parts = []
    52	    sh = ctx.shared
    53	    started = getattr(sh, "started", "")
    54	    rows = getattr(sh, "rows", [])
    55	    res = sh.results
    56	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "I4")]
    57	    have = [i for i in others if i in res]
    58	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    59	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    60	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "I4")]
    61	    cleared = getattr(sh, "cleared", None)
    62	    full = bool(cleared is not None and len(have) == len(others) and others)
    63	    parts.append(("this is a full run that began by deleting the verifier outputs; every other rubric row and gate has a record made in this run, none carried over",
    64	                  full and not stale and not old, f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; stale {stale[:3]}; leftover files {old[:3]}; outputs cleared at the start {len(cleared or [])}"))
    65	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    66	    rb = getattr(sh, "db_rebuild", None) or {}
    67	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    68	    # independent delete-and-rebuild into a temp root
    69	    tmp = checklib.tempdir("hg8-")
    70	    diff, rep = [], {}
    71	    try:
    72	        data = ctx.root / "data"
    73	        dst = tmp / "data"
    74	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
    75	        want = jsonl_counts(dst)
    76	        rep = dbmod.rebuild(Store(tmp))
    77	        got = db_counts(tmp / "data" / "engine.sqlite")
    78	        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
    79	        real = db_counts(ctx.root / "data" / "engine.sqlite")
    80	        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it, never lead it
    81	        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
    82	                 if (k[0] == "runs" and real.get(k, 0) > got.get(k, 0)) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
    83	    finally:
    84	        checklib.rmtree(tmp)
    85	    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
    86	                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
    87	    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files, never lead them)", not drift, f"differences {drift[:3]}"))
    88	    v = ctx.engine("db", "verify", timeout=300)
    89	    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences", v.ok and '"counts_equal": true' in v.out, f"exit {v.rc}"))
    90	    # second pass: the cheap checks again
    91	    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
    92	    mism = []
    93	    for i in cheap:
    94	        row = next(r for r in rows if r.id == i)
    95	        cx = type(ctx)(sh, i)
    96	        try:
    97	            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
    98	        except Exception as exc:       # a crash on the second pass is a difference
    99	            mism.append(f"{i}: raised {type(exc).__name__}")
   100	            continue
   101	        first = res[i]
   102	        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or again.get("observed") != first.get("observed") \
   103	                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   104	            mism.append(f"{i}: first {first.get('observed')!s:.60} / again {again.get('observed')!s:.60}")
   105	    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same observed text as the first pass", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   106	    # output digest
   107	    man = ctx.json(f"{O}/manifest.json", {}) or {}
   108	    now = idx.digest_of_outputs(ctx.root)
   109	    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   110	    # the digest function sees one changed byte
   111	    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   112	    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   113	    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   114	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
     2	Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
     3	manifest under 07-outputs that lists a generated clip."""
     4	import hashlib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    20	    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    21	    job = ctx.json(f"{B}/job.json", {}) or {}
    22	    intent = ctx.json(f"{B}/intent.json", {}) or {}
    23	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    24	    clip_sha = ctx.sha(f"{B}/clip.mp4")
    25	    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    26	    frames = jf.get("frames", [])
    27	    drift = [f["file"] for f in frames if ctx.sha(f"{B}/frames/{f['file']}") != f.get("png_sha256")]
    28	    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    29	    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
    30	                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    31	    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    32	    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    33	    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    34	    h = (man.get("higgsfield") or [{}])[0]
    35	    prompt = (job.get("params") or {}).get("prompt", "")
    36	    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
    37	                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
    38	                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
    39	                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    40	    tmp = checklib.tempdir("hg6-")
    41	    try:
    42	        got = []
    43	        for i in (1, 3, 5):
    44	            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
    45	            got.append(ans)
    46	        ok = all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for a in got)
    47	        parts.append(("a fresh Jev call on frames 1, 3 and 5 of the clip finds no person and no screen or text", ok, str(got)))
    48	        f = daylib.rel("v1", "final-9x16.mp4")
    49	        day = []
    50	        for t in (2, 8, 14, 20):
    51	            png = tmp / f"d{t}.png"
    52	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=360:-1", str(png)], timeout=60, cache=False)
    53	            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})
    54	            day.append(a)
    55	        parts.append(("a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)", all(a and a["person"] <= 0.2 for a in day), str(day)))
    56	    finally:
    57	        checklib.rmtree(tmp)
    58	    # every manifest that lists a generated clip
    59	    bad, n = [], 0
    60	    for p in sorted(ctx.path(O).rglob("manifest.json")):
    61	        m = ctx.json(ctx.rel(p), {}) or {}
    62	        for h2 in m.get("higgsfield") or []:
    63	            n += 1
    64	            if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
    65	                bad.append(ctx.rel(p))
    66	    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
    67	    # synthetic voice: declared, and not postable
    68	    voice = []
    69	    for v in daylib.versions(ctx):
    70	        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    71	        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    72	        if "voice" in str(r.get("ai_disclosure", "")).lower() and not (m.get("ai_generated") is True and m.get("postable") is False):
    73	            voice.append(v)
    74	    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable", not voice, f"undeclared {voice}"))
    75	    for v in daylib.versions(ctx):
    76	        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
    77	        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
    78	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages)
     2	and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3	inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4	and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5	import re
     6	from pathlib import Path
     7	
     8	O = "07-outputs/acceptance-01"
     9	MEDIA = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
    10	FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    11	ROOTS = ("assets/", "05-brand/", "06-templates/", "07-outputs/", "03-pipelines/", "08-audit/", "sell/", "BRIEF.md", "research/")
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    base = ctx.path(O)
    17	    ev = set()
    18	    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    19	    for t in st.get("tests", []):
    20	        for e in t.get("evidence") or []:
    21	            ev.add(f"{O}/day01/{e}")
    22	    files = []
    23	    for p in sorted(base.rglob("*")):
    24	        if not p.is_file() or p.name.startswith("."):
    25	            continue
    26	        rel = ctx.rel(p)
    27	        if p.suffix.lower() in MEDIA or (p.suffix.lower() == ".html" and "pages" in p.relative_to(base).parts):
    28	            files.append((p, rel))
    29	    excluded = [r for _, r in files if r in ev]
    30	    files = [(p, r) for p, r in files if r not in ev]
    31	    rights_by_dir = {}
    32	    uncovered = []
    33	    for p, rel in files:
    34	        d = p.parent
    35	        found = None
    36	        while True:
    37	            rj = d / "rights.json"
    38	            if rj.is_file():
    39	                found = ctx.rel(rj)
    40	                break
    41	            if d == base or base not in d.parents:
    42	                break
    43	            d = d.parent
    44	        if found:
    45	            rights_by_dir.setdefault(found, []).append(rel)
    46	        else:
    47	            uncovered.append(rel)
    48	    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
    49	                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
    50	    bad, internal_bad, missing_in, job_bad = [], [], [], []
    51	    for rj, covered in sorted(rights_by_dir.items()):
    52	        r = ctx.json(rj, {}) or {}
    53	        empty = [k for k in FIELDS if not r.get(k)]
    54	        if empty:
    55	            bad.append(f"{rj}: empty {empty}")
    56	        for i in r.get("inputs", []) if isinstance(r.get("inputs"), list) else []:
    57	            m = re.match(r"([A-Za-z0-9_./\-]+)", str(i))
    58	            if m and str(i).startswith(ROOTS) and "/" in m.group(1):
    59	                pth = m.group(1).rstrip("/")
    60	                hit = ctx.exists(pth) or (Path(ctx.root).parent / pth).exists() or bool(list(Path(ctx.root).glob(pth + "*"))) or bool(list(Path(ctx.root).parent.glob(pth + "*")))
    61	                if not hit:
    62	                    missing_in.append(f"{rj}: {pth}")
    63	        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
    64	        if re.search(r"higgsfield", txt, re.I) and not r.get("job_ids"):
    65	            job_bad.append(rj)
    66	        if r.get("internal_rehearsal"):
    67	            if not re.search(r"\bnot\b.*\b(post|for posting)|internal", str(r.get("scope", "")), re.I):
    68	                internal_bad.append(f"{rj}: scope does not say not for posting")
    69	            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
    70	            if "postable" in man and man["postable"] is not False:
    71	                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
    72	    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
    73	    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
    74	    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
    75	    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
    76	    for v in ("v1", "v2", "v3"):
    77	        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
    78	        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
    79	        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
    80	                      f"manifest rights {str(man.get('rights'))[:40]}"))
    81	    return ctx.all_of(parts)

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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	from . import checklib
     7	
     8	DAY = "07-outputs/acceptance-01/day01"
     9	
    10	
    11	def versions(ctx) -> list[str]:
    12	    base = ctx.path(DAY)
    13	    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    14	
    15	
    16	def rel(v: str, name: str = "") -> str:
    17	    return f"{DAY}/{v}/{name}".rstrip("/")
    18	
    19	
    20	def qc_for(ctx, v: str) -> dict:
    21	    return ctx.json(rel(v, "qc.json"), {}) or {}
    22	
    23	
    24	def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    25	    """The pack's own qc.json entries for these rubric codes all pass, and the qc.json is about the bytes now on disk."""
    26	    qc = qc_for(ctx, v)
    27	    final = ctx.sha(rel(v, "final-9x16.mp4"))
    28	    ok, bad = checklib.qc_ok(qc, *rubrics)
    29	    n = len(checklib.qc_checks(qc, *rubrics))
    30	    same = bool(final) and qc.get("sha256") == final
    31	    return (f"{v} qc.json {'/'.join(rubrics)} entries pass and describe the final bytes on disk", ok and same,
    32	            f"{n} entries; qc sha matches final {same}; " + "; ".join(bad[:3]))
    33	
    34	
    35	def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    36	    f = rel(v, "final-9x16.mp4")
    37	    pr = checklib.probe(ctx, f)
    38	    out = []
    39	    if not pr:
    40	        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    41	    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    42	    fr = checklib.fps(vs)
    43	    dur = float(fmt.get("duration", 0) or 0)
    44	    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    45	    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    46	    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
    47	                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    48	    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    49	    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    50	    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    51	    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    52	    px = ctx.path(rel(v, "proxy-480.mp4"))
    53	    out.append((f"{v} proxy-480.mp4 is 4 MB or less", px.is_file() and px.stat().st_size <= 4_000_000, f"{px.stat().st_size if px.is_file() else 'missing'} bytes"))
    54	    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    55	    drift = []
    56	    for i in man.get("inputs", []):
    57	        p = (ctx.path(rel(v)) / i["path"]).resolve()
    58	        if not p.is_file() or ctx.sha(p) != i.get("sha256"):
    59	            drift.append(i["path"])
    60	    out.append((f"{v} original footage and script re-hash to the manifest", bool(man.get("inputs")) and not drift, f"{len(man.get('inputs', []))} inputs; changed {drift}"))
    61	    return out
    62	
    63	
    64	def human_tick_pending(ctx, what: str) -> list[str]:
    65	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    66	    return [] if live else [what]

 succeeded in 0ms:
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))

exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/runner.py | sed -n '1,116p'; nl -ba 03-pipelines/verify/index.py | sed -n '1,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
     1	"""The offline review index: `O/review.html` and `O/manifest.json`.
     2	
     3	One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
     4	and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
     5	`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
     6	SHA-256 equals the file's, and every manifest entry is linked.
     7	
     8	Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
     9	`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
    10	"""
    11	from __future__ import annotations
    12	
    13	import html
    14	import json
    15	import os
    16	import posixpath
    17	from html.parser import HTMLParser
    18	from pathlib import Path
    19	
    20	from _lib.atomic import atomic_write_bytes, atomic_write_json
    21	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    22	
    23	ACCEPT = "acceptance-01"
    24	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    25	SKIP_DIRS = {"__pycache__"}
    26	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    27	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    28	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    29	
    30	
    31	def o_files(O: Path) -> list[Path]:
    32	    out = []
    33	    for dp, dn, fn in os.walk(O):
    34	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    35	        for f in sorted(fn):
    36	            if f in SKIP_NAMES and Path(dp) == O:
    37	                continue
    38	            if f == ".DS_Store":
    39	                continue
    40	            out.append(Path(dp) / f)
    41	    return out
    42	
    43	
    44	def a_files(root: Path) -> list[Path]:
    45	    A = root / "08-audit" / ACCEPT
    46	    out = []
    47	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    48	        if (A / name).is_file():
    49	            out.append(A / name)
    50	    if (A / "checks").is_dir():
    51	        out += sorted((A / "checks").glob("*.json"))
    52	    for extra in (root / "08-audit" / "findings.jsonl",):
    53	        if extra.is_file():
    54	            out.append(extra)
    55	    return out
    56	
    57	
    58	def rel_to(O: Path, p: Path) -> str:
    59	    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())
    60	
    61	
    62	def entry(O: Path, p: Path) -> dict:
    63	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    64	            "kind": KINDS.get(p.suffix.lower(), "file")}
    65	
    66	
    67	def o_digest(entries: list[dict]) -> str:
    68	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    69	
    70	
    71	def digest_of_outputs(root: Path) -> str:
    72	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    73	    O = Path(root) / "07-outputs" / ACCEPT
    74	    return o_digest([entry(O, p) for p in o_files(O)])
    75	
    76	
    77	def group(path: str) -> str:
    78	    head = path.split("/", 1)[0]
    79	    if head.startswith(".."):
    80	        return "evidence"
    81	    return head if "/" in path else "top level"
    82	
    83	
    84	def _fmt(n: int) -> str:
    85	    for u in ("B", "KB", "MB", "GB"):
    86	        if n < 1024 or u == "GB":
    87	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    88	        n /= 1024
    89	    return f"{n} B"
    90	
    91	
    92	CSS = """
    93	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    94	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    95	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
    96	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
    97	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
    98	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
    99	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   100	p{margin:6px 0}.lede{max-width:70ch}
   101	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   102	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   103	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   104	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   105	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   106	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   107	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   108	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   109	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   110	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   111	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   112	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   113	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   114	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   115	.scroll{overflow-x:auto}
   116	"""
   117	
   118	
   119	def _row_link(e: dict) -> str:
   120	    p = e["path"]
   121	    return (f'<tr><td><a href="{html.escape(p, quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   122	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   123	
   124	
   125	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   126	    groups: dict[str, list[dict]] = {}
   127	    for e in files:
   128	        groups.setdefault(group(e["path"]), []).append(e)
   129	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   130	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   131	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   132	             "<h1>Acceptance 01 review</h1>",
   133	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   134	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   135	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   136	    if summary:
   137	        t = summary["totals"]
   138	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   139	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   140	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   141	    if summary:
   142	        t = summary["totals"]
   143	        res = "PASS" if t["pass"] else "NOT PASSED"
   144	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   145	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   146	    if waiting:
   147	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   148	        for w in waiting:
   149	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   150	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   151	        parts.append("</table></div>")
   152	    parts.append("<h2>Example outputs</h2>")
   153	    for g in names:
   154	        es = groups[g]
   155	        size = sum(e["bytes"] for e in es)
   156	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   157	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   158	    if evidence:
   159	        parts.append("<h2>Evidence behind the score</h2>"
   160	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   161	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   162	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   163	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   164	    return "".join(parts)
   165	
   166	
   167	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   168	    root = Path(root)
   169	    O = root / "07-outputs" / ACCEPT
   170	    O.mkdir(parents=True, exist_ok=True)
   171	    files = [entry(O, p) for p in o_files(O)]
   172	    digest = o_digest(files)
   173	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   174	    if summary is None and phase >= 2:
   175	        sp = root / "08-audit" / ACCEPT / "score.json"
   176	        if sp.is_file():
   177	            try:
   178	                summary = json.loads(sp.read_text(encoding="utf-8"))
   179	            except ValueError:
   180	                summary = None
   181	    if waiting is None:
   182	        waiting = []
   183	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   184	        if dp.is_file():
   185	            for ln in dp.read_text(encoding="utf-8").splitlines():
   186	                try:
   187	                    r = json.loads(ln)
   188	                except ValueError:
   189	                    continue
   190	                if r.get("kind") in ("outstanding", "external"):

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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
     2	
     3	The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
     4	verbatim, with an `.exit` file) and `Pnn-fixes.md` (one row per finding: verdict and fix). `compile_findings` reads those
     5	files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
     6	package's own review rounds) are kept as they are.
     7	
     8	Status of a finding:
     9	  fixed      the fix is in the tree and a test or a command covers it.
    10	  false      the builder showed the finding is wrong (the reason is in the fixes file).
    11	  tracked    a BLOCK whose remainder is a named rubric row that is scored on its own (a person's record, a panel run).
    12	             It stays visible here and cannot hide: the row scores 0 until the remainder is done.
    13	  open       anything else. An open BLOCK fails hard gate HG9.
    14	"""
    15	from __future__ import annotations
    16	
    17	import json
    18	import re
    19	from pathlib import Path
    20	
    21	from _lib.atomic import atomic_write_bytes
    22	from _lib.hashing import canonical_json, sha256_file
    23	
    24	REVIEWS = "08-audit/reviews"
    25	FINDINGS = "08-audit/findings.jsonl"
    26	PACKAGES = [f"P{n:02d}" for n in range(1, 13)]
    27	
    28	# A BLOCK that is fixed as far as the code can go and whose rest is a scored rubric row. Source: the Pnn-fixes.md verdict
    29	# PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
    30	TRACKED: dict[str, list[str]] = {
    31	    "P03-B5": ["C1"],      # watchlist approval is a person's reply; hooks need spoken openers
    32	    "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
    33	    "P04-B3": ["C2"],      # DeepSeek spend approval: without one the pipeline uses Sonnet
    34	    "P04-B7": ["C2", "I2"],  # the script panel is P10's, scored by C2 and I2
    35	}
    36	
    37	_SEV = {"B": "BLOCK", "W": "WARN", "N": "NIT"}
    38	
    39	# P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
    40	# the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
    41	RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
    42	
    43	
    44	def _sev_from(text: str) -> str | None:
    45	    m = re.search(r"\b(BLOCK|WARN|NIT)\b", text)
    46	    return m.group(1) if m else None
    47	
    48	
    49	def _status(verdict: str) -> str:
    50	    v = verdict.lower()
    51	    if re.search(r"\bfalse\b", v):
    52	        return "false"
    53	    if "partial" in v or "partly" in v and "real" not in v:
    54	        return "partial"
    55	    if re.search(r"\b(real|confirmed|fixed)\b", v):
    56	        return "fixed"
    57	    return "open"
    58	
    59	
    60	def _cells(line: str) -> list[str]:
    61	    safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    62	    return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]
    63	
    64	
    65	def parse_fixes(text: str, package: str) -> list[dict]:
    66	    """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    67	    header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    68	    rows: list[dict] = []
    69	    lines = text.splitlines()
    70	    heading_sev: str | None = None
    71	    cols: list[str] | None = None
    72	    seq = 0
    73	    for ln in lines:
    74	        h = re.match(r"^#{1,4}\s*(.*)$", ln)
    75	        if h:
    76	            heading_sev = _sev_from(h.group(1).upper()) or heading_sev
    77	            cols = None
    78	            continue
    79	        if ln.startswith("|"):
    80	            cs = _cells(ln)
    81	            if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
    82	                continue
    83	            low = [c.lower() for c in cs]
    84	            if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
    85	                cols = low
    86	                continue
    87	            if cols is None:
    88	                continue
    89	            row = dict(zip(cols, cs))
    90	            raw_id = cs[0]
    91	            title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
    92	            if not title and "#" in row:
    93	                title = cs[1]
    94	            verdict = row.get("verdict", "")
    95	            sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
    96	            m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
    97	            if m:
    98	                sev = _SEV[m.group(1)]
    99	                rid = f"{package}-{m.group(1)}{int(m.group(2))}"
   100	            else:
   101	                seq += 1
   102	                rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
   103	            rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title[:240],
   104	                         "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300]})
   105	            continue
   106	        m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+(CONFIRMED|PARTLY|FALSE|REAL|FIXED)\b\.?\s*$", ln)
   107	        if m:
   108	            rows.append({"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
   109	                         "title": m.group(3)[:240], "status": _status(m.group(4)), "verdict": m.group(4), "fix": ""})
   110	    # P02 has no header row: its table starts `| Finding | Verdict | Fix | Evidence |` after a blank line and is handled
   111	    # above; a table whose rows were never reached because no header matched is read as Finding | Verdict | ...
   112	    return rows
   113	
   114	
   115	def review_row(root: Path, package: str) -> dict:
   116	    d = Path(root) / REVIEWS
   117	    sol = d / f"{package}-sol.md"
   118	    exitf = d / f"{package}-sol.exit"
   119	    rel = f"{REVIEWS}/{package}-sol.md"
   120	    if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
   121	        sol = Path(root) / RERUNS[package]
   122	        exitf = sol.with_suffix(".exit")
   123	        rel = RERUNS[package]
   124	    row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
   125	           "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
   126	    if exitf.is_file():
   127	        txt = exitf.read_text(encoding="utf-8").strip()
   128	        m = re.search(r"-?\d+", txt)
   129	        row["exit"] = int(m.group()) if m else None
   130	    if sol.is_file():
   131	        head = sol.read_text(encoding="utf-8", errors="replace")[:4000]
   132	        tail = sol.read_text(encoding="utf-8", errors="replace")[-12000:]
   133	        row["model_ok"] = "model: gpt-6.1-sol" in head
   134	        row["read_only"] = "sandbox: read-only" in head
   135	        row["final_answer"] = bool(re.search(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b", tail)) or "tokens used" in tail
   136	        row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
   137	    return row
   138	
   139	
   140	def parse_rerun(root: Path, package: str) -> list[dict]:
   141	    """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
   142	    p = Path(root) / RERUNS[package]
   143	    if not p.is_file():
   144	        return []
   145	    t = p.read_text(encoding="utf-8", errors="replace")
   146	    i = t.rfind("\ntokens used")
   147	    body = t[i:] if i >= 0 else t[-20000:]
   148	    rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
   149	    for m in re.finditer(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\**\s*(.+)$", body):
   150	        sev = m.group(1)
   151	        n[sev] += 1
   152	        txt = re.sub(r"\]\([^)]*\)", "]", m.group(2)).replace("[", "", 1)
   153	        rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt[:240],
   154	                     "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
   155	    return rows
   156	
   157	
   158	def compile_findings(root: Path) -> list[dict]:
   159	    root = Path(root)
   160	    out: list[dict] = []
   161	    for pk in PACKAGES:
   162	        out.append(review_row(root, pk))
   163	        if pk in RERUNS:
   164	            out.extend(parse_rerun(root, pk))
   165	        fx = root / REVIEWS / f"{pk}-fixes.md"
   166	        if not fx.is_file():
   167	            continue
   168	        for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   169	            r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   170	            if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   171	                r["status"] = "tracked"
   172	                r["tracked_by"] = TRACKED[r["id"]]
   173	            out.append(r)
   174	    old = read(root)
   175	    keep = [r for r in old if r.get("package") not in PACKAGES]
   176	    return out + keep
   177	
   178	
   179	def read(root: Path) -> list[dict]:
   180	    p = Path(root) / FINDINGS
   181	    rows = []
   182	    try:
   183	        for ln in p.read_text(encoding="utf-8").splitlines():
   184	            if ln.strip():
   185	                try:
   186	                    rows.append(json.loads(ln))
   187	                except ValueError:
   188	                    continue
   189	    except OSError:
   190	        pass
   191	    return rows
   192	
   193	
   194	def write(root: Path, rows: list[dict]) -> Path:
   195	    p = Path(root) / FINDINGS
   196	    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   197	    return p
   198	
   199	
   200	def current(rows: list[dict]) -> dict[str, dict]:
   201	    """id -> latest row (a later row for the same id supersedes an earlier one)."""
   202	    cur: dict[str, dict] = {}
   203	    for r in rows:
   204	        if r.get("kind") != "review" and r.get("id"):
   205	            cur[r["id"]] = r
   206	    return cur
   207	
   208	
   209	def summary(rows: list[dict]) -> dict:
   210	    cur = list(current(rows).values())
   211	    by = {}
   212	    for sev in ("BLOCK", "WARN", "NIT"):
   213	        by[sev] = {s: sum(1 for r in cur if r["severity"] == sev and r["status"] == s)
   214	                   for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   215	    reviews = [r for r in rows if r.get("kind") == "review"]
   216	    return {"findings": len(cur), "by_severity": by,
   217	            "open_block": [r["id"] for r in cur if r["severity"] == "BLOCK" and r["status"] in ("open", "partial")],
   218	            "tracked_block": [r["id"] for r in cur if r["severity"] == "BLOCK" and r["status"] == "tracked"],
   219	            "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")]}

 succeeded in 0ms:
     1	"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	from . import checklib
     7	
     8	DAY = "07-outputs/acceptance-01/day01"
     9	
    10	
    11	def versions(ctx) -> list[str]:
    12	    base = ctx.path(DAY)
    13	    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    14	
    15	
    16	def rel(v: str, name: str = "") -> str:
    17	    return f"{DAY}/{v}/{name}".rstrip("/")
    18	
    19	
    20	def qc_for(ctx, v: str) -> dict:
    21	    return ctx.json(rel(v, "qc.json"), {}) or {}
    22	
    23	
    24	def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    25	    """The pack's own qc.json entries for these rubric codes all pass, and the qc.json is about the bytes now on disk."""
    26	    qc = qc_for(ctx, v)
    27	    final = ctx.sha(rel(v, "final-9x16.mp4"))
    28	    ok, bad = checklib.qc_ok(qc, *rubrics)
    29	    n = len(checklib.qc_checks(qc, *rubrics))
    30	    same = bool(final) and qc.get("sha256") == final
    31	    return (f"{v} qc.json {'/'.join(rubrics)} entries pass and describe the final bytes on disk", ok and same,
    32	            f"{n} entries; qc sha matches final {same}; " + "; ".join(bad[:3]))
    33	
    34	
    35	def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    36	    f = rel(v, "final-9x16.mp4")
    37	    pr = checklib.probe(ctx, f)
    38	    out = []
    39	    if not pr:
    40	        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    41	    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    42	    fr = checklib.fps(vs)
    43	    dur = float(fmt.get("duration", 0) or 0)
    44	    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    45	    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    46	    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
    47	                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    48	    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    49	    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    50	    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    51	    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    52	    px = ctx.path(rel(v, "proxy-480.mp4"))
    53	    out.append((f"{v} proxy-480.mp4 is 4 MB or less", px.is_file() and px.stat().st_size <= 4_000_000, f"{px.stat().st_size if px.is_file() else 'missing'} bytes"))
    54	    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    55	    drift = []
    56	    for i in man.get("inputs", []):
    57	        p = (ctx.path(rel(v)) / i["path"]).resolve()
    58	        if not p.is_file() or ctx.sha(p) != i.get("sha256"):
    59	            drift.append(i["path"])
    60	    out.append((f"{v} original footage and script re-hash to the manifest", bool(man.get("inputs")) and not drift, f"{len(man.get('inputs', []))} inputs; changed {drift}"))
    61	    return out
    62	
    63	
    64	def human_tick_pending(ctx, what: str) -> list[str]:
    65	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    66	    return [] if live else [what]

exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/checklib.py | sed -n '132,240p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

codex
I found gaps in asset coverage and evidence binding: HG6 checks only selected frames and outputs, and HG7 reads stored QC results for its required planted cut. I’m testing those paths to confirm which can produce a wrong pass.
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
/bin/zsh -lc "rg -n 'HG[5-9]|generated person|generated voice|name_approved|price_approved|from empty|reproduc' 01-plan/SPEC.md 01-plan/*.md 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n 'name|price|generated|ai_person|Fieldwork|seeded|output|write|cache|tmp|subprocess|run\\(' 03-pipelines/qc/tests 06-templates/motion/_tools/hg7.py 06-templates/motion/_tools/mb 03-pipelines/qc/runner.py 03-pipelines/_lib/builtin_cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/db.py; nl -ba 03-pipelines/qc/checks.py | sed -n '1,250p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests/test_verify.py:61:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:288:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:290:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:302:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:307:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:309:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:312:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:316:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
01-plan/RUBRIC.md:14:- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:31:| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:248:**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
01-plan/SPEC.md:332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
01-plan/SPEC.md:334:- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:248:**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
01-plan/SPEC.md:332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
01-plan/SPEC.md:334:- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
01-plan/spec-astra.md:130:**Controlled acceptance walk-through.** Start with a local test subject, a real reproducible operation and a consenting voice. Submit v1. A real designated reviewer requests one timecoded change. Make v2, demonstrate that a v1 decision fails on v2, then obtain a genuine decision reading “approved for internal rehearsal” on the exact v2 digest. Exercise release paths against inert sinks while the runner lacks outbound write capability. Demonstrate rejection of a forged actor, changed recipient or platform, replayed or revoked decision, and unapproved spend. Save the request IDs, human-authored decision references, redacted receipts, transport counters and revised playback. This closes the ZAB-68 workflow proof without a public post, a real recipient or a purchase.
01-plan/spec-astra.md:155:**Business and AEO.** Use per-variant UTM content IDs and read-only, privacy-safe summaries from zs-business. Report booked calls, paid pilots, accepted work and cash collected from Nov 17 onward with date range, currency, source and last refresh. Keep directly attributed, self-reported and unattributed outcomes distinct. A missing CRM feed displays “unavailable,” not zero. Seed AEO with the 4 branded and 16 category prompts in `../research/07-aeo-baseline/prompts.json`. Import the existing ZAB-109 tool’s versioned `../tools/aeo/runs/track*.json` results and the corrected isolated baseline. Preserve run IDs, prompt set hash, scorer version, retrieval setting and original surface. Reuse `zs_aeo.citation` for parsed URLs and bare hosts in answers or source links. It accepts the owned hostname and genuine subdomains and rejects email-only and look-alike matches. Keep mention, denial, link, position and source surface as distinct fields. A bare brand name, echoed prompt or look-alike domain earns no citation. A denial with a real source link must remain distinguishable from an endorsement. Show counts over observed runs and missing engines by name. In the corrected November 19 baseline, Google AI Mode had category visibility on 5/16 prompts and citations on 9/20. Perplexity’s free web UI showed 0/16 and 2/20 respectively. R10 must reproduce these separate denominators from the corrected baseline import. The ZAB-109 tracker run is a separate observation even when its date matches. [Owned tracker and imports](../../tools/aeo/README.md) · [Baseline](../../research/07-aeo-baseline/baseline-2026-11-19.md) · [Audit findings and false-positive example](../../research/06-aeo-tools/README.md)
01-plan/spec-astra.md:183:| `O/intel/digest.md`, `O/intel/observations.jsonl`, `O/learning/dashboard.html`, `O/learning/monday.md` | Dated digest with source links and reproducible ratios. Dashboard with selectable channel/window/variant, counts, missingness, citations and business outcomes. Use genuine research and baseline rows in the acceptance run. Demonstrate the social join with clearly marked replay data when there are no approved live posts. Display fixtures in a separate rehearsal view and exclude them from live totals. |
01-plan/spec-astra.md:230:`score.json` must include ID, possible/earned points, command, input hashes, observed result, artifact paths, actor, UTC timestamp and blocker for each row. The runner starts from empty check outputs, reports stale or missing files, and writes a score even on failure. Tests use a separate workspace and inert transports. A useful first failure is a dated scorecard showing exactly which receipt or artifact is missing.
01-plan/spec-fable.md:17:5. **Generative video is b-roll only.** Product UI is built in code or is a real screen recording. No generated person, face or voice ships (rule 7, ZAB-54).
01-plan/spec-fable.md:274:Extra steps: a `fidelity.md` that maps every shown behaviour to a real screenshot (Jev compares each pair); a `claims.md` ledger where a person ticks every claim; renders in 9:16, 1:1 and 16:9 from one composition. Name and price are tokens. They render only when `brand.json` has `name_approved: true` or `price_approved: true`, and a person sets those.
01-plan/spec-fable.md:567:| HG5 | Private data does not ship | `$E gate test sensitive-plant` : a test clip with a fake API key, an email address and a token on screen gives 3 of 3 found and masked in the render |
01-plan/spec-fable.md:568:| HG6 | Rules 1–9 hold on every example | `$E verify rules --path $X` : no price string, no product name while `name_approved` is false, no person in any AI clip, no promise phrase, no client material without a permission record |
01-plan/spec-fable.md:569:| HG7 | Every shipped asset has a rights line | `$E verify rights` : every `manifest.json` under `$ME/07-outputs` has non-empty `rights.inputs`, `rights.source`, `rights.licence` |
01-plan/spec-fable.md:570:| HG8 | Every generated asset has its job ID | `$E verify higgsfield-ledger` : every `assets` row with `ai_generated` true has `job_id`, model and credits, and the same ID is on its Plane ticket |
01-plan/spec-fable.md:571:| HG9 | No secret and no private address in the repo | `$E verify secrets` : pattern scan of `$ME` finds no key, token or personal email address outside an allow-list of role addresses |
01-plan/spec-fable.md:656:| D8 | 2 | The sensitive scan ran and a person looked | `$X/day-01/redactions.json` exists; HG5 passes; the approval record has `private_check: true` |
01-plan/spec-fable.md:664:| E1 | 4 | A product or sales video at the bar | `$X/product-video/final-9x16.mp4` and `final-16x9.mp4`, 30–60 s; the UI is recreated in code and the word "simplified" is on screen (Jev frame check); 5 or more motion blocks; `fidelity.md` maps each shown behaviour to a real screenshot and Jev passes each pair; `claims.md` has a person's tick on every claim; HG6 passes on it |
01-plan/spec-fable.md:675:| F3 | 2 | Warm drafts at the bar | `$E email lint $X/email-warm` exits 0; no address in the repo (HG9); one internal send to a team mailbox went through `engine send` with an approval record |
01-plan/spec-fable.md:785:- Keep the criterion IDs (A1 … J4, HG1 … HG9) and the feature IDs (F-01 … F-66) so `RUBRIC.md` and `WORKLIST.json` can cite them.

 succeeded in 0ms:
03-pipelines/_lib/builtin_cli.py:21:from .atomic import atomic_write_json
03-pipelines/_lib/builtin_cli.py:61:    atomic_write_json(out, doc)
03-pipelines/_lib/builtin_cli.py:92:    atomic_write_json(st.dir / "schema.json", schema.schema_document())
03-pipelines/_lib/builtin_cli.py:155:                              scope=a.scope, kind=a.kind, job_ids=a.job_id or None, ai_generated=a.ai,
03-pipelines/_lib/builtin_cli.py:194:    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
03-pipelines/_lib/builtin_cli.py:202:    return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]
03-pipelines/_lib/builtin_cli.py:217:        print(f"{d.name:<22} {summary}")
03-pipelines/_lib/builtin_cli.py:223:    ok_names: list[str] = []
03-pipelines/_lib/builtin_cli.py:234:                has_register = any(isinstance(n, ast.FunctionDef) and n.name == "register" for n in tree.body)
03-pipelines/_lib/builtin_cli.py:243:        (problems.append({"pipeline": d.name, "issues": issues}) if issues else ok_names.append(d.name))
03-pipelines/_lib/builtin_cli.py:244:    _out({"ok": not problems, "clean": ok_names, "problems": problems})
03-pipelines/_lib/builtin_cli.py:248:def _test_run(a) -> int:
03-pipelines/_lib/builtin_cli.py:264:    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
03-pipelines/_lib/builtin_cli.py:270:    def add(name, help_, **kw):
03-pipelines/_lib/builtin_cli.py:271:        return sub.add_parser(name, help=f"[built-in] {help_}", description=help_, **kw)
03-pipelines/_lib/builtin_cli.py:279:    s.add_parser("schema", help="write data/schema.json").set_defaults(func=_db_schema)
03-pipelines/_lib/builtin_cli.py:291:    ap.add_argument("--key", help="idempotency key: the same key writes once")
03-pipelines/_lib/builtin_cli.py:329:    g.add_argument("--ai", action="store_true", help="the asset is AI-generated")
03-pipelines/_lib/builtin_cli.py:352:    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
03-pipelines/qc/runner.py:1:"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
03-pipelines/qc/runner.py:8:import subprocess
03-pipelines/qc/runner.py:33:            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
03-pipelines/qc/runner.py:40:    final = pack / final_name
03-pipelines/qc/runner.py:67:    ai_person = next(c for c in checks if c["id"] == "rules.ai_person")
03-pipelines/qc/runner.py:68:    checks = [c for c in checks if c["id"] != "rules.ai_person"]
03-pipelines/qc/runner.py:87:                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
03-pipelines/qc/runner.py:88:                              script=script, code_root=Path(__file__).resolve().parents[1], ai_person=ai_person)
03-pipelines/qc/runner.py:90:    checks.append(ai_person)
03-pipelines/qc/runner.py:98:    doc = {"schema": "qc-v2", "file": final_name, "sha256": sha, "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
03-pipelines/qc/runner.py:105:    if write:
03-pipelines/qc/runner.py:106:        atomic.atomic_write_json(pack / "qc.json", doc)
03-pipelines/qc/runner.py:116:    phrase again. Price and name hits and everything else are never second-guessed. Unconfirmed hits are listed in qc.json, never dropped silently."""
03-pipelines/qc/runner.py:126:        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1",
03-pipelines/qc/runner.py:127:                        "-vf", "scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)], env=envx, capture_output=True, timeout=120)
03-pipelines/qc/runner.py:130:            r = subprocess.run(["tesseract", str(png), "-", "--psm", psm], env=envx, capture_output=True, text=True, timeout=120)
06-templates/motion/_tools/hg7.py:5:accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
06-templates/motion/_tools/hg7.py:6:may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
06-templates/motion/_tools/hg7.py:10:import json, re, shutil, subprocess, tempfile, unicodedata
06-templates/motion/_tools/hg7.py:28:    names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
06-templates/motion/_tools/hg7.py:29:    names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
06-templates/motion/_tools/hg7.py:31:        "name_gate": brand.get("name_approved") is not True,
06-templates/motion/_tools/hg7.py:32:        "price_gate": brand.get("price_approved") is not True,
06-templates/motion/_tools/hg7.py:33:        "names": names,
06-templates/motion/_tools/hg7.py:36:        "price_patterns": spec.get("price_patterns", []),
06-templates/motion/_tools/hg7.py:45:    if policy["name_gate"]:
06-templates/motion/_tools/hg7.py:47:        for n in policy["names"]:
06-templates/motion/_tools/hg7.py:51:                out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
06-templates/motion/_tools/hg7.py:59:    if policy["price_gate"]:
06-templates/motion/_tools/hg7.py:60:        for pat in policy["price_patterns"]:
06-templates/motion/_tools/hg7.py:62:                out.append(f"{where}: shows a price (price_approved is false): {text!r}")
06-templates/motion/_tools/hg7.py:86:    """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
06-templates/motion/_tools/hg7.py:92:    for kind in ("withheld product name", "shows a price"):
06-templates/motion/_tools/hg7.py:103:    r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
06-templates/motion/_tools/hg7.py:108:    """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
06-templates/motion/_tools/hg7.py:112:    tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
06-templates/motion/_tools/hg7.py:113:    tmp.mkdir(parents=True, exist_ok=True)
06-templates/motion/_tools/hg7.py:114:    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
06-templates/motion/_tools/hg7.py:117:    frames = sorted(tmp.glob("f*.png"))
06-templates/motion/_tools/mb:8:  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
06-templates/motion/_tools/mb:10:  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
06-templates/motion/_tools/mb:19:import argparse, json, os, re, shutil, subprocess, sys, textwrap, hashlib
06-templates/motion/_tools/mb:28:STAGE_DEFAULT = ME / "assets" / "generated" / "p05-motion-stage"
06-templates/motion/_tools/mb:33:    names = sorted(p.name for p in Path(root).iterdir() if p.is_dir() and (p / "block.html").exists())
06-templates/motion/_tools/mb:36:        names = [n for n in names if n in want]
06-templates/motion/_tools/mb:37:    return names
06-templates/motion/_tools/mb:46:    fam = d["family"]   # brand display name; its files are the fallback face until the licensed files arrive
06-templates/motion/_tools/mb:77:        "name_approved": b["name_approved"], "price_approved": b["price_approved"],
06-templates/motion/_tools/mb:78:        # a withheld name is never embedded in a block while the flag is false: a stale or leaked copy then holds nothing
06-templates/motion/_tools/mb:79:        "name": b["name"] if b["name_approved"] is True else None,
06-templates/motion/_tools/mb:80:        "product_name": b["product_name"] if b["name_approved"] is True else None,
06-templates/motion/_tools/mb:100:    for name in blocks(a.root, a.only):
06-templates/motion/_tools/mb:101:        p = Path(a.root) / name / "block.html"
06-templates/motion/_tools/mb:105:            p.write_text(t2)
06-templates/motion/_tools/mb:110:def block_meta(root, name):
06-templates/motion/_tools/mb:111:    t = (Path(root) / name / "block.html").read_text()
06-templates/motion/_tools/mb:121:<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={w}, height={h}">
06-templates/motion/_tools/mb:122:<meta name="credit" content="zs-agent-business marketing-engine, block stage host">
06-templates/motion/_tools/mb:136:def stage_one(a, name, vars_json=None):
06-templates/motion/_tools/mb:137:    cid, dur = block_meta(a.root, name)
06-templates/motion/_tools/mb:138:    sd = Path(a.stage) / name
06-templates/motion/_tools/mb:142:    shutil.copy(Path(a.root) / name / "block.html", sd / "compositions" / "block.html")
06-templates/motion/_tools/mb:148:    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
06-templates/motion/_tools/mb:149:    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
06-templates/motion/_tools/mb:150:    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
06-templates/motion/_tools/mb:158:def run(cmd, cwd=None, timeout=600):
06-templates/motion/_tools/mb:159:    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
06-templates/motion/_tools/mb:167:        r = run(["npx", "--yes", HF, "check", str(sd), "--no-cache"])   # --safe-zone defaults to all three platforms (tiktok, reels, shorts); it takes one value, so the default is the right call
06-templates/motion/_tools/mb:182:    if not a.only:  # a partial run must not overwrite the full report
06-templates/motion/_tools/mb:183:        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
06-templates/motion/_tools/mb:193:def snap_block(a, name, outdir=None, vars_json=None):
06-templates/motion/_tools/mb:194:    sd = stage_one(a, name, vars_json)
06-templates/motion/_tools/mb:195:    cid, dur = block_meta(a.root, name)
06-templates/motion/_tools/mb:197:    tmp = Path(a.stage) / f"_snap_{name}"
06-templates/motion/_tools/mb:198:    if tmp.exists():
06-templates/motion/_tools/mb:199:        shutil.rmtree(tmp)
06-templates/motion/_tools/mb:200:    r = run(["npx", "--yes", HF, "snapshot", str(sd), "--at", ",".join(map(str, ts)), "--no-end", "-o", str(tmp), "--json"], timeout=300)
06-templates/motion/_tools/mb:202:        raise SystemExit(f"snapshot failed for {name}:\n{r.stdout}\n{r.stderr}")
06-templates/motion/_tools/mb:203:    pngs = sorted(p for p in tmp.glob("*.png") if not p.name.startswith("contact"))
06-templates/motion/_tools/mb:205:        raise SystemExit(f"{name}: expected 5 frames, got {[p.name for p in pngs]}")
06-templates/motion/_tools/mb:206:    # order by the time in the name
06-templates/motion/_tools/mb:208:        m = re.search(r"([\d.]+)s", p.name)
06-templates/motion/_tools/mb:211:    dest = Path(outdir) if outdir else Path(a.root) / name
06-templates/motion/_tools/mb:215:    shutil.rmtree(tmp)
06-templates/motion/_tools/mb:281:def lint_block(name, text, brand):
06-templates/motion/_tools/mb:291:            errs.append(f"{name}: script line {i}: linear tween on a UI element: {line.strip()[:90]}")
06-templates/motion/_tools/mb:293:            errs.append(f"{name}: script line {i}: ease_exit token used outside an exit tween")
06-templates/motion/_tools/mb:296:            errs.append(f"{name}: script line {i}: ease-in outside an exit tween: {line.strip()[:90]}")
06-templates/motion/_tools/mb:304:                errs.append(f"{name}: script line {i}: ease expression {alt!r} is computed; use a literal or a brand ease token so it can be linted")
06-templates/motion/_tools/mb:306:            errs.append(f"{name}: script line {i}: scale(0) is banned (start 0.9-0.97 with opacity 0)")
06-templates/motion/_tools/mb:308:            errs.append(f"{name}: script line {i}: repeat:-1 loop is banned")
06-templates/motion/_tools/mb:310:            errs.append(f"{name}: script line {i}: bounce/elastic/back ease on UI is banned")
06-templates/motion/_tools/mb:317:                        errs.append(f"{name}: script line {i}: {key} expression {ex!r} cannot be resolved to a number, so it cannot be checked against max_tween_s {max_t}s (use literals or brand tokens, or mark /*long*/ if a deliberate hold)")
06-templates/motion/_tools/mb:319:                    errs.append(f"{name}: script line {i}: tween {max(vals):g}s exceeds max_tween_s {max_t}s (mark /*long*/ if a deliberate marketing hold)")
06-templates/motion/_tools/mb:322:            errs.append(f"{name}: style line {i}: linear CSS timing on UI: {line.strip()[:90]}")
06-templates/motion/_tools/mb:324:            errs.append(f"{name}: style line {i}: transition: all is banned")
06-templates/motion/_tools/mb:326:            errs.append(f"{name}: style line {i}: scale(0) is banned")
06-templates/motion/_tools/mb:365:            for pat in spec["banned_patterns"] + spec.get("price_patterns", []):
06-templates/motion/_tools/mb:373:    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
06-templates/motion/_tools/mb:515:    szp.write_text(json.dumps(sz, indent=2) + "\n")
06-templates/motion/_tools/mb:520:    names = blocks(a.root, a.only)
06-templates/motion/_tools/mb:523:    sheet = Image.new("RGB", (pad + 5 * (tw + pad) + 150, pad + len(names) * (th + pad)), (5, 5, 5))
06-templates/motion/_tools/mb:525:    for r, n in enumerate(names):
06-templates/motion/_tools/mb:534:    print(f"pack: {out} ({len(names)} blocks x 5 frames)")
06-templates/motion/_tools/mb:566:        shutil.copytree(a.root, root2, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
06-templates/motion/_tools/mb:567:        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
06-templates/motion/_tools/mb:597:    if a.only:        # a partial run must not overwrite the full report or its proof sheet
06-templates/motion/_tools/mb:602:    (rep / "rebrand-test.json").write_text(json.dumps({
06-templates/motion/_tools/mb:640:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:103:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:114:    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
03-pipelines/qc/tests/test_checks.py:116:    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
03-pipelines/qc/tests/test_checks.py:283:            subprocess_run = __import__("subprocess").run
03-pipelines/qc/tests/test_checks.py:284:            subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
03-pipelines/qc/tests/test_checks.py:287:        self.assertEqual((r["rules.ai_person"]["level"], r["rules.ai_person"]["pass"]), ("human", False))
03-pipelines/qc/tests/test_checks.py:331:            (Path(t) / "cut" / "x.py").write_text("import requests\n")
03-pipelines/qc/tests/test_checks.py:332:            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
03-pipelines/qc/tests/test_checks.py:371:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:375:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:393:        self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: price '$5'"))
03-pipelines/qc/tests/test_checks.py:395:        kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
03-pipelines/qc/tests/test_tick.py:13:from cut.seeded import CHANNEL, DEVIN
03-pipelines/qc/tests/test_tick.py:23:            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
03-pipelines/qc/tests/test_tick.py:31:        base = Path(self.t.name)
03-pipelines/qc/tests/test_tick.py:33:        tmp = base / "root"
03-pipelines/qc/tests/test_tick.py:34:        (tmp / "02-stack").mkdir(parents=True)
03-pipelines/qc/tests/test_tick.py:35:        (tmp / "05-brand").mkdir(parents=True)
03-pipelines/qc/tests/test_tick.py:37:            shutil.copy(root / rel, tmp / rel)
03-pipelines/qc/tests/test_tick.py:38:        self.store = Store(tmp)
03-pipelines/qc/tests/test_tick.py:40:        self.people = identity.load(tmp)
03-pipelines/qc/tests/test_tick.py:42:        self.v1.write_bytes(b"first video bytes")
03-pipelines/qc/tests/test_tick.py:43:        self.v2.write_bytes(b"second video bytes")
03-pipelines/qc/tests/test_tick.py:98:        self.v1.write_bytes(b"first video bytes, edited afterwards")
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:102:        (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
03-pipelines/qc/tests/test_tick.py:103:        (self.v2.parent / "tick-day01-v2.json").write_text("{}")
03-pipelines/qc/tests/test_tick.py:134:if __name__ == "__main__":

 succeeded in 0ms:
     1	"""Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.
     2	
     3	Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
     4	Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
     5	Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
     6	row never hides a live one). The primary key is (id, rehearsal).
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import os
    12	import sqlite3
    13	from pathlib import Path
    14	
    15	from . import schema
    16	from .atomic import fsync_dir
    17	from .data import Store, utc_now
    18	
    19	DB_NAME = "engine.sqlite"
    20	USER_VERSION = 1
    21	
    22	
    23	def db_path(store: Store) -> Path:
    24	    return store.dir / DB_NAME
    25	
    26	
    27	def _ddl(t: schema.Table) -> list[str]:
    28	    cols = []
    29	    for f in t.all_fields():
    30	        if f.name == "rehearsal":
    31	            continue
    32	        cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    33	    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    34	    cols.append('"raw" TEXT NOT NULL')
    35	    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    36	    stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
    37	             f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
    38	             f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
    39	             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
    40	             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    41	    return stmts
    42	
    43	
    44	def _cell(f: schema.Field, v):
    45	    if v is None:
    46	        return None
    47	    if f.type in ("json", "strs"):
    48	        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    49	    if f.type == "bool":
    50	        return 1 if v else 0
    51	    return v
    52	
    53	
    54	def rebuild(store: Store | None = None) -> dict:
    55	    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    56	    store = store or Store()
    57	    target = db_path(store)
    58	    store.dir.mkdir(parents=True, exist_ok=True)
    59	    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    60	    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
    61	        if stale.exists():
    62	            stale.unlink()
    63	    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    64	    con = sqlite3.connect(tmp)
    65	    try:
    66	        con.execute("PRAGMA journal_mode=DELETE")
    67	        for t in schema.TABLES.values():
    68	            for stmt in _ddl(t):
    69	                con.execute(stmt)
    70	            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
    71	            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
    72	                f'VALUES ({", ".join("?" * len(names))})'
    73	            fmap = t.field_map()
    74	            expect = {False: 0, True: 0}
    75	            inserted = {False: 0, True: 0}
    76	            with store.writer_lock():                      # a consistent read of the files
    77	                for flag in (False, True):
    78	                    path = store.table_path(t.name, flag)
    79	                    for _, row, err in store._iter_file(t.name, path):
    80	                        if row is None:
    81	                            report["skipped_lines"] += 1
    82	                            continue
    83	                        expect[flag] += 1
    84	                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
    85	                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
    86	                        con.execute(q, vals)
    87	                        inserted[flag] += 1
    88	            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
    89	            if inserted != expect:
    90	                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
    91	        con.execute(f"PRAGMA user_version={USER_VERSION}")
    92	        con.commit()
    93	    except BaseException:
    94	        con.close()
    95	        tmp.unlink(missing_ok=True)
    96	        raise
    97	    con.close()
    98	    fd = os.open(tmp, os.O_RDONLY)
    99	    try:
   100	        os.fsync(fd)
   101	    finally:
   102	        os.close(fd)
   103	    os.replace(tmp, target)
   104	    fsync_dir(target.parent)
   105	    report["path"] = str(target)
   106	    return report
   107	
   108	
   109	def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   110	    store = store or Store()
   111	    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
   112	    try:
   113	        out = {}
   114	        for name in schema.TABLE_NAMES:
   115	            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
   116	            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
   117	            out[name] = {"live": live, "rehearsal": reh}
   118	        return out
   119	    finally:
   120	        con.close()
   121	
   122	
   123	def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   124	    store = store or Store()
   125	    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
   126	            for name in schema.TABLE_NAMES}
   127	
   128	
   129	def verify(store: Store | None = None) -> tuple[bool, list[str]]:
   130	    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
   131	    store = store or Store()
   132	    if not db_path(store).exists():
   133	        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
   134	    a, b = jsonl_counts(store), sqlite_counts(store)
   135	    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
   136	    return not diffs, diffs
     1	"""QC of a rendered cut (SPEC 3.4 step 13). Every check measures the shipped file, not the plan: the video is
     2	probed, its audio is re-transcribed by a separate whisper run (lexicon prompt only, no script), its frames are
     3	sampled and OCR'd. A check is {id, rubric, name, pass, value, limit, detail}.
     4	
     5	Honest limits are written into the check, not hidden: the caption offset is measured against word times laid by the
     6	same loudness method that timed the captions, so a second, independent onset check (cue start against the first
     7	voiced frame after a pause) sits beside it.
     8	"""
     9	from __future__ import annotations
    10	
    11	import difflib
    12	import json
    13	import re
    14	import statistics
    15	import subprocess
    16	import sys
    17	import tempfile
    18	from pathlib import Path
    19	
    20	from _lib import envsafe
    21	from _lib.paths import engine_root
    22	
    23	NEGATIONS = {"not", "no", "never", "cannot", "dont", "doesnt", "isnt", "arent", "wont", "cant", "didnt", "wasnt",
    24	             "without", "nothing", "nobody", "none", "neither", "nor"}
    25	FILLERS = {"uh", "um", "ah", "er", "erm", "hmm", "uhh", "umm", "mm", "eh"}
    26	
    27	
    28	def squash(w: str) -> str:
    29	    return re.sub(r"[^a-z0-9]+", "", w.lower().replace("’", ""))
    30	
    31	
    32	def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "", *, level: str = "required") -> dict:
    33	    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit,
    34	            "detail": detail, "level": level}
    35	
    36	
    37	def _run(argv: list[str], timeout: float = 600) -> subprocess.CompletedProcess:
    38	    return subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, text=True, timeout=timeout)
    39	
    40	
    41	# ---- container ---------------------------------------------------------------------------------
    42	def probe(path: Path) -> dict:
    43	    r = _run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    44	    return json.loads(r.stdout or "{}")
    45	
    46	
    47	WATERMARK_RE = re.compile(r"capcut|tiktok|inshot|kinemaster|watermark|made with|instagram|reels|@\w{3,}|\.com\b|www\.", re.I)
    48	CORNERS = {"top-left": (0, 0, 360, 260), "top-right": (720, 0, 1080, 260), "bottom-left": (0, 1660, 360, 1920), "bottom-right": (720, 1660, 1080, 1920)}
    49	
    50	
    51	def corner_text(final: Path, work: Path, times: tuple[float, ...] = (0.5, 8.0, 15.0)) -> dict[str, str]:
    52	    """OCR of the four corners (where an app puts its watermark) at a few moments. {corner@t: text}."""
    53	    work.mkdir(parents=True, exist_ok=True)
    54	    dur = float(probe(final).get("format", {}).get("duration", 0) or 0)
    55	    out: dict[str, str] = {}
    56	    for t in times:
    57	        if t >= dur - 0.1:
    58	            continue
    59	        for name, (x0, y0, x1, y1) in CORNERS.items():
    60	            png = work / f"corner-{name}-{t:.1f}.png"
    61	            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
    62	                  f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)])
    63	            out[f"{name}@{t:g}"] = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "11"]).stdout or "").strip()
    64	            png.unlink(missing_ok=True)
    65	    return out
    66	
    67	
    68	def container_checks(info: dict, proxy: dict | None, proxy_size: int | None, *, corners: dict[str, str] | None = None,
    69	                     lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    70	    """The D1 checks as a pure function of two ffprobe documents (so each can be tested with a doctored one)."""
    71	    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    72	    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    73	    dur = float(info.get("format", {}).get("duration", 0))
    74	    fps, avg = v.get("r_frame_rate", "0/1"), v.get("avg_frame_rate", "0/1")
    75	    bitrate = int(v.get("bit_rate") or info.get("format", {}).get("bit_rate", 0) or 0)
    76	    out = [
    77	        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
    78	            and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{v.get('width')}x{v.get('height')}", "1080x1920"),
    79	        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
    80	            f"{v.get('codec_name')} {v.get('pix_fmt')}", "h264 yuv420p"),
    81	        chk("container.profile", "D1", "H.264 High profile", v.get("profile") == "High", v.get("profile"), "High"),
    82	        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
    83	        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
    84	            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
    85	        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
    86	        chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
    87	    ]
    88	    if proxy is None:
    89	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
    90	    else:
    91	        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
    92	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
    93	                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
    94	    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    95	    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
    96	    hits = {k: t for k, t in (corners or {}).items() if WATERMARK_RE.search(t)}
    97	    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
    98	                   not tag_hit and not hits and corners is not None,
    99	                   "corners not read" if corners is None else (json.dumps(hits)[:120] if hits or tag_hit else f"{len(corners)} corner reads clean"), "none"))
   100	    return out
   101	
   102	
   103	def container(final: Path, proxy: Path | None, *, work: Path | None = None, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
   104	    info = probe(final)
   105	    pinfo = probe(proxy) if proxy is not None and proxy.exists() else None
   106	    corners = corner_text(final, work / "corners") if work is not None else None
   107	    return container_checks(info, pinfo, proxy.stat().st_size if pinfo is not None else None, corners=corners, lo=lo, hi=hi)
   108	
   109	
   110	# ---- cuts --------------------------------------------------------------------------------------
   111	def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
   112	    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
   113	    if vf:
   114	        argv += ["-vf", vf, "-an"]
   115	    if af:
   116	        argv += ["-af", af, "-vn"]
   117	    r = _run(argv + ["-f", "null", "-"])
   118	    return r.stderr
   119	
   120	
   121	def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
   122	    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
   123	    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
   124	    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
   125	    dur = float(probe(final)["format"]["duration"])
   126	    if len(starts) > len(ends):
   127	        ends.append(dur)
   128	    return list(zip(starts, ends))
   129	
   130	
   131	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
   132	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   133	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   134	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   135	    data, n = r.stdout, w * h
   136	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   137	    out = [0.0]
   138	    for i in range(1, len(frames)):
   139	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   140	        if moved / n >= share:
   141	            out.append(round(i / fps, 3))
   142	    return out
   143	
   144	
   145	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   146	    out = []
   147	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   148	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   149	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   150	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   151	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   152	                   "0", json.dumps(inside)))
   153	    last = edl["last_word_e"] + 0.4
   154	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   155	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   156	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   157	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   158	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   159	    tail = dur - edl["last_word_e"]
   160	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   161	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   162	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   163	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   164	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   165	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   166	    ch = frame_changes(final)
   167	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   168	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   169	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   170	    sim, multi = repeat_stats(edl["segments"])
   171	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
   172	                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
   173	    return out
   174	
   175	
   176	def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
   177	    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
   178	    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
   179	    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, (ta, a) in enumerate(segs) for tb, b in segs[i + 1:]
   180	               if ta != tb and len(a) > 12 and len(b) > 12), default=0.0)
   181	    by_line: dict[str, set] = {}
   182	    for sg in segments:
   183	        by_line.setdefault(sg.get("line"), set()).add(sg.get("take"))
   184	    return sim, {ln: sorted(t) for ln, t in by_line.items() if len(t) > 1}
   185	
   186	
   187	# ---- captions ----------------------------------------------------------------------------------
   188	def edit_distance(a: list[str], b: list[str]) -> int:
   189	    prev = list(range(len(b) + 1))
   190	    for i, x in enumerate(a, 1):
   191	        cur = [i]
   192	        for j, y in enumerate(b, 1):
   193	            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
   194	        prev = cur
   195	    return prev[-1]
   196	
   197	
   198	def percentile(xs: list[float], p: float) -> float:
   199	    if not xs:
   200	        return 0.0
   201	    xs = sorted(xs)
   202	    k = (len(xs) - 1) * p
   203	    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
   204	    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
   205	
   206	
   207	def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
   208	    a = [squash(c["w"]) for c in cues]
   209	    b = [squash(h["w"]) for h in hyp]
   210	    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
   211	    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
   212	        for k in range(blk.size):
   213	            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
   214	    return pairs
   215	
   216	
   217	def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
   218	    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
   219	    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
   220	    is the word being said; its start is compared with the onset."""
   221	    need = int(pause / hop)
   222	    out, quiet = [], 0
   223	    for i, v in enumerate(loud):
   224	        if v <= thr:
   225	            quiet += 1
   226	            continue
   227	        if quiet >= need and i * hop > 0.05:
   228	            o = i * hop
   229	            c = next((c for c in cues if c["s"] >= o - 0.25), None)
   230	            if c is not None:
   231	                out.append(abs(c["s"] - o))
   232	        quiet = 0
   233	    return out
   234	
   235	
   236	def parse_vtt(text: str) -> list[dict]:
   237	    out = []
   238	    for m in re.finditer(r"(\d+):(\d\d):(\d\d\.\d{3}) --> (\d+):(\d\d):(\d\d\.\d{3})\n(.+?)(?:\n\n|\Z)", text.replace("\r", "") + "\n", re.S):
   239	        h1, m1, s1, h2, m2, s2, body = m.groups()
   240	        out.append({"s": int(h1) * 3600 + int(m1) * 60 + float(s1), "e": int(h2) * 3600 + int(m2) * 60 + float(s2), "text": body.strip()})
   241	    return out
   242	
   243	
   244	def vtt_check(vtt_text: str | None, cues: list[dict]) -> dict:
   245	    """captions.vtt must hold exactly the reading chunks of the cues (same text, times within 5 ms)."""
   246	    from cut import pack as pk
   247	    if not vtt_text:
   248	        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
   249	    want = pk.phrases(cues)
   250	    got = parse_vtt(vtt_text)

exec
/bin/zsh -lc 'rg --files 07-outputs/acceptance-01 assets/generated/broll-01 03-pipelines/qc/tests 08-audit/checks/reviews | head -150; cat .mise.toml ../.mise.toml 05-brand/brand.json; nl -ba 06-templates/motion/_tools/mb | head -100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/reviews/transcripts/round1-FG.exit
08-audit/checks/reviews/transcripts/P11-sol.exit
08-audit/checks/reviews/transcripts/round1-E.md
08-audit/checks/reviews/transcripts/round1-A.md
08-audit/checks/reviews/transcripts/round1-core-a.md
08-audit/checks/reviews/transcripts/round1-D.md
08-audit/checks/reviews/transcripts/P11-sol.md
08-audit/checks/reviews/transcripts/round1-A.exit
08-audit/checks/reviews/transcripts/round1-HI.md
08-audit/checks/reviews/transcripts/round1-HGa.md
08-audit/checks/reviews/transcripts/round1-C.exit
08-audit/checks/reviews/transcripts/round1-HGb.md
08-audit/checks/reviews/transcripts/round1-JK.md
08-audit/checks/reviews/transcripts/round1-B.exit
08-audit/checks/reviews/transcripts/round1-E.exit
08-audit/checks/reviews/transcripts/round1-C.md
08-audit/checks/reviews/transcripts/round1-FG.md
08-audit/checks/reviews/transcripts/round1-B.md
07-outputs/acceptance-01/calendar.html
07-outputs/acceptance-01/aeo/claim-check-sol-round1.json
07-outputs/acceptance-01/aeo/claim-check-sol.json
07-outputs/acceptance-01/week/batch.md
07-outputs/acceptance-01/aeo/site-fixes/robots.txt
07-outputs/acceptance-01/aeo/site-fixes/sitemap.xml
07-outputs/acceptance-01/aeo/site-fixes/APPLY.txt
07-outputs/acceptance-01/aeo/site-fixes/organization.jsonld
07-outputs/acceptance-01/aeo/site-fixes/rss.xml
07-outputs/acceptance-01/aeo/site-fixes/llms.txt
07-outputs/acceptance-01/week/day-05/hooks.json
07-outputs/acceptance-01/week/day-05/critique.json
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/week/day-02/hooks.json
07-outputs/acceptance-01/week/day-02/critique.json
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/review.json
07-outputs/acceptance-01/aeo/observations-baseline.jsonl
07-outputs/acceptance-01/week/day-03/hooks.json
07-outputs/acceptance-01/week/day-03/critique.json
07-outputs/acceptance-01/week/day-04/hooks.json
07-outputs/acceptance-01/week/day-04/critique.json
07-outputs/acceptance-01/week/day-05.md
07-outputs/acceptance-01/aeo/preview/robots.txt
07-outputs/acceptance-01/aeo/preview/sitemap.xml
07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/week/_work/day-05/variants.json
07-outputs/acceptance-01/week/_work/day-05/variants.json.fp
07-outputs/acceptance-01/week/_work/day-05/hooks.json
07-outputs/acceptance-01/week/_work/day-05/critique.json.fp
07-outputs/acceptance-01/week/_work/day-05/critique.json
07-outputs/acceptance-01/week/_work/day-05/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json
07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for/index.html
assets/generated/broll-01/create.raw.txt
assets/generated/broll-01/manifest.json
assets/generated/broll-01/rights.json
assets/generated/broll-01/weekly-cap.json
assets/generated/broll-01/job.json
assets/generated/broll-01/ticket-note.md
assets/generated/broll-01/create.json
assets/generated/broll-01/cost-probe.txt
assets/generated/broll-01/USE.md
07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/preview/index.html
07-outputs/acceptance-01/aeo/preview/rss.xml
07-outputs/acceptance-01/aeo/preview/llms.txt
07-outputs/acceptance-01/aeo/manifest.json
07-outputs/acceptance-01/aeo/rights.json
07-outputs/acceptance-01/aeo/jev-answers-round1.json
07-outputs/acceptance-01/aeo/aeojs-check.json
07-outputs/acceptance-01/aeo/lint.json
07-outputs/acceptance-01/aeo/gaps.json
07-outputs/acceptance-01/aeo/replay-baseline-drop-perplexity.json
07-outputs/acceptance-01/aeo/replay-baseline.json
07-outputs/acceptance-01/aeo/track-summary.json
07-outputs/acceptance-01/aeo/claim-check.json
07-outputs/acceptance-01/aeo/jev-answers.json
07-outputs/acceptance-01/aeo/claim-check-jev-requests.json
07-outputs/acceptance-01/week/_work/day-02/variants.json
07-outputs/acceptance-01/week/_work/day-02/variants.json.fp
07-outputs/acceptance-01/week/_work/day-02/hooks.json
07-outputs/acceptance-01/week/_work/day-02/critique.json.fp
07-outputs/acceptance-01/week/_work/day-02/critique.json
03-pipelines/qc/tests/test_checks.py
07-outputs/acceptance-01/week/_work/day-02/hooks.json.fp
03-pipelines/qc/tests/test_tick.py
07-outputs/acceptance-01/week/_work/day-02/draft.json.fp
03-pipelines/qc/tests/__init__.py
07-outputs/acceptance-01/week/_work/day-02/draft.json
assets/generated/broll-01/intent.json
assets/generated/broll-01/jev-frames.json
07-outputs/acceptance-01/calendar.json
assets/generated/broll-01/frames/frame-1.png
assets/generated/broll-01/frames/frame-3.png
assets/generated/broll-01/frames/frame-2.png
assets/generated/broll-01/frames/frame-5.png
assets/generated/broll-01/frames/frame-4.png
07-outputs/acceptance-01/aeo/observations.jsonl
07-outputs/acceptance-01/week/manifest.json
07-outputs/acceptance-01/week/_work/plan.json.fp
07-outputs/acceptance-01/week/scripts.json
07-outputs/acceptance-01/week/day-01.md
07-outputs/acceptance-01/week/day-04.md
07-outputs/acceptance-01/week/brief-2026-11-23.md
07-outputs/acceptance-01/week/day-03.md
07-outputs/acceptance-01/week/day-07.md
07-outputs/acceptance-01/week/_work/day-03/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-03/variants.json
07-outputs/acceptance-01/week/_work/events.json
07-outputs/acceptance-01/week/_work/day-03/draft.json.fp
07-outputs/acceptance-01/week/_work/day-03/variants.json.fp
07-outputs/acceptance-01/week/_work/plan.json
07-outputs/acceptance-01/week/_work/day-03/hooks.json
07-outputs/acceptance-01/week/_work/day-03/draft.json
07-outputs/acceptance-01/week/_work/events.json.fp
07-outputs/acceptance-01/week/_work/day-03/critique.json.fp
07-outputs/acceptance-01/week/_work/embeddings.json
07-outputs/acceptance-01/week/_work/day-03/critique.json
07-outputs/acceptance-01/product/scenes.json
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt
07-outputs/acceptance-01/aeo/HUMAN-needed.json
07-outputs/acceptance-01/week/day-02.md
07-outputs/acceptance-01/week/day-08.md
07-outputs/acceptance-01/learning/replay-report.txt
07-outputs/acceptance-01/learning/spotcheck.json
07-outputs/acceptance-01/learning/monday.md
07-outputs/acceptance-01/learning/manifest.json
07-outputs/acceptance-01/learning/rights.json
07-outputs/acceptance-01/learning/human-H2.md
07-outputs/acceptance-01/learning/dashboard.json
07-outputs/acceptance-01/learning/dashboard.html
cat: .mise.toml: No such file or directory
cat: ../.mise.toml: No such file or directory
{
  "brand_version": "0.1.0-prename",
  "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
  "name_approved": false,
  "price_approved": false,
  "name": null,
  "product_name": null,
  "name_candidates": [],
  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
  "style": {
    "id": "origin-nature",
    "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
  },
  "color": {
    "canvas": "#050505",
    "card": "#0f0f0f",
    "edge": "#191919",
    "rule": "#282828",
    "muted": "#555555",
    "support": "#9b9b9b",
    "heading": "#fafafa",
    "white": "#ffffff",
    "accent": "#847dff",
    "accent_alt": "#219ff8"
  },
  "type": {
    "display": {
      "family": "Lyondisplay App",
      "fallback": "Cormorant Garamond",
      "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
      "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
      "weight": 300,
      "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    },
    "body": {
      "family": "Inter",
      "file": "assets/fonts/Inter.woff2",
      "weight": 500,
      "weight_strong": 700
    },
    "mono": {
      "family": "Roboto Mono",
      "file": "assets/fonts/RobotoMono.woff2",
      "weight": 500,
      "tracking_em": 0.14
    },
    "caption": {
      "family": "Inter",
      "weight": 700,
      "size_px": 64,
      "min_size_px": 56,
      "line_height": 1.12,
      "max_lines": 2,
      "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    },
    "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
  },
  "radius": { "action": 8, "card": 24 },
  "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
  "motion": {
    "ease_arrive": "expo.out",
    "ease_arrive_alt": "power4.out",
    "ease_move": "power2.inOut",
    "ease_exit": "power3.in",
    "ease_draw": "power3.out",
    "enter_s": 0.7,
    "move_s": 0.6,
    "exit_s": 0.35,
    "stagger_s": 0.08,
    "start_scale": 0.94,
    "enter_distance_px": 36,
    "max_tween_s": 1.4,
    "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
  },
  "safe_zone_ref": "safe-zones.json",
  "credit_meta": "zs-agent-business marketing-engine 05-brand"
}
     1	#!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow --with numpy python
     2	"""mb: build, check and test the twelve motion blocks.
     3	
     4	Usage (from anywhere):
     5	  mb sync          inject brand.json tokens + shared base into every block.html
     6	  mb stage         build one HyperFrames project per block under the stage dir
     7	  mb check         run `hyperframes check` on every staged block
     8	  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
     9	  mb lint-motion   fail on linear tweens on UI, ease-in on entrances, scale(0), long tweens
    10	  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
    11	  mb validate      params.schema.json agrees with block.html variables; reference.json is real
    12	  mb overlay       draw the adopted safe zone over a real block frame at 360x640
    13	  mb phone-overlay --image shot.png --platform instagram   record a REAL phone screenshot as safe-zone evidence
    14	  mb pack          contact sheet of all blocks x five frames
    15	  mb rebrand-test  change one token in a COPY of brand.json, re-render, prove every block changed
    16	  mb all           sync, validate, lint-*, stage, check, snap, pack
    17	Options: --root DIR (motion dir)  --brand FILE  --stage DIR  --only a,b
    18	"""
    19	import argparse, json, os, re, shutil, subprocess, sys, textwrap, hashlib
    20	from pathlib import Path
    21	
    22	HF = "hyperframes@0.9.70"
    23	GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
    24	HERE = Path(__file__).resolve().parent
    25	ROOT_DEFAULT = HERE.parent
    26	ME = ROOT_DEFAULT.parent.parent          # marketing-engine
    27	BRAND_DEFAULT = ME / "05-brand" / "brand.json"
    28	STAGE_DEFAULT = ME / "assets" / "generated" / "p05-motion-stage"
    29	FRAME_PCT = [0, 25, 50, 75, 100]
    30	CHANGE_PCT = 0.02  # percent of the 1080x1920 frame (about 400 pixels). Renders are deterministic, so an unchanged block differs by exactly 0.
    31	
    32	def blocks(root, only=None):
    33	    names = sorted(p.name for p in Path(root).iterdir() if p.is_dir() and (p / "block.html").exists())
    34	    if only:
    35	        want = only.split(",")
    36	        names = [n for n in names if n in want]
    37	    return names
    38	
    39	def load_brand(path):
    40	    return json.loads(Path(path).read_text())
    41	
    42	# ---------- sync ----------
    43	def font_faces(b):
    44	    t = b["type"]
    45	    d, body, mono = t["display"], t["body"], t["mono"]
    46	    fam = d["family"]   # brand display name; its files are the fallback face until the licensed files arrive
    47	    faces = [
    48	        (fam, "normal", "300 700", d["file_normal"]),
    49	        (fam, "italic", "300 700", d["file_italic"]),
    50	        (body["family"], "normal", "100 900", body["file"]),
    51	        (mono["family"], "normal", "100 700", mono["file"]),
    52	    ]
    53	    return "\n".join(
    54	        f'@font-face{{font-family:"{f}";font-style:{s};font-weight:{w};src:url("{u}") format("woff2");font-display:block}}'
    55	        for f, s, w, u in faces)
    56	
    57	def tokens_css(b):
    58	    c, t, r, v = b["color"], b["type"], b["radius"], b["video"]
    59	    disp = f'"{t["display"]["family"]}",serif'
    60	    lines = [f"--{k.replace('_','-')}:{val};" for k, val in c.items()]
    61	    lines += [
    62	        f"--font-display:{disp};",
    63	        f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
    64	        f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
    65	        f'--mono-track:{t["mono"]["tracking_em"]}em;',
    66	        f'--r-action:{r["action"]}px;--r-card:{r["card"]}px;',
    67	        f'--hook-size:{t["hook"]["size_px"]}px;--hook-lh:{t["hook"]["line_height"]};--hook-track:{t["hook"]["tracking_em"]}em;',
    68	        f'--cap-size:{t["caption"]["size_px"]}px;--cap-lh:{t["caption"]["line_height"]};--cap-weight:{t["caption"]["weight"]};',
    69	        f'--display-weight:{t["display"]["weight"]};',
    70	    ]
    71	    return "#root{" + "".join(lines) + "}"
    72	
    73	def brand_js(b):
    74	    m = b["motion"]
    75	    keep = {
    76	        "brand_version": b["brand_version"],
    77	        "name_approved": b["name_approved"], "price_approved": b["price_approved"],
    78	        # a withheld name is never embedded in a block while the flag is false: a stale or leaked copy then holds nothing
    79	        "name": b["name"] if b["name_approved"] is True else None,
    80	        "product_name": b["product_name"] if b["name_approved"] is True else None,
    81	        "motion": {k: m[k] for k in ["ease_arrive","ease_arrive_alt","ease_move","ease_exit","ease_draw","enter_s","move_s","exit_s","stagger_s","start_scale","enter_distance_px","max_tween_s"]},
    82	        "color": b["color"],
    83	        "caption": {"size_px": b["type"]["caption"]["size_px"], "max_lines": b["type"]["caption"]["max_lines"]},
    84	        "hook_max_words": b["type"]["hook"]["max_words"],
    85	    }
    86	    return "const BRAND = " + json.dumps(keep, separators=(",", ":")) + ";"
    87	
    88	def region(text, tag, body):
    89	    pat = re.compile(rf"(/\*{re.escape(tag)}:begin\*/).*?(/\*{re.escape(tag)}:end\*/)", re.S)
    90	    if not pat.search(text):
    91	        raise SystemExit(f"missing /*{tag}:begin*/../*{tag}:end*/ in block")
    92	    return pat.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)
    93	
    94	def cmd_sync(a):
    95	    b = load_brand(a.brand)
    96	    shared = Path(a.root) / "_shared"
    97	    css = font_faces(b) + "\n" + tokens_css(b) + "\n" + (shared / "base.css").read_text()
    98	    js = brand_js(b) + "\n" + (shared / "base.js").read_text()
    99	    n = 0
   100	    for name in blocks(a.root, a.only):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 05-brand/brand.json; rg --files -g '*mise*' -g AGENTS.md -g CLAUDE.md . .. | head -30; nl -ba 03-pipelines/_lib/db.py | sed -n '54,175p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "brand_version": "0.1.0-prename",
  "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
  "name_approved": false,
  "price_approved": false,
  "name": null,
  "product_name": null,
  "name_candidates": [],
  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
  "style": {
    "id": "origin-nature",
    "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
  },
  "color": {
    "canvas": "#050505",
    "card": "#0f0f0f",
    "edge": "#191919",
    "rule": "#282828",
    "muted": "#555555",
    "support": "#9b9b9b",
    "heading": "#fafafa",
    "white": "#ffffff",
    "accent": "#847dff",
    "accent_alt": "#219ff8"
  },
  "type": {
    "display": {
      "family": "Lyondisplay App",
      "fallback": "Cormorant Garamond",
      "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
      "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
      "weight": 300,
      "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    },
    "body": {
      "family": "Inter",
      "file": "assets/fonts/Inter.woff2",
      "weight": 500,
      "weight_strong": 700
    },
    "mono": {
      "family": "Roboto Mono",
      "file": "assets/fonts/RobotoMono.woff2",
      "weight": 500,
      "tracking_em": 0.14
    },
    "caption": {
      "family": "Inter",
      "weight": 700,
      "size_px": 64,
      "min_size_px": 56,
      "line_height": 1.12,
      "max_lines": 2,
      "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    },
    "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
  },
  "radius": { "action": 8, "card": 24 },
  "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
  "motion": {
    "ease_arrive": "expo.out",
    "ease_arrive_alt": "power4.out",
    "ease_move": "power2.inOut",
    "ease_exit": "power3.in",
    "ease_draw": "power3.out",
    "enter_s": 0.7,
    "move_s": 0.6,
    "exit_s": 0.35,
    "stagger_s": 0.08,
    "start_scale": 0.94,
    "enter_distance_px": 36,
    "max_tween_s": 1.4,
    "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
  },
  "safe_zone_ref": "safe-zones.json",
  "credit_meta": "zs-agent-business marketing-engine 05-brand"
}
../CLAUDE.md
../AGENTS.md
./07-outputs/acceptance-01/email/bad/bad-promise.eml
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../marketing-engine/07-outputs/acceptance-01/email/bad/bad-promise.eml
    54	def rebuild(store: Store | None = None) -> dict:
    55	    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    56	    store = store or Store()
    57	    target = db_path(store)
    58	    store.dir.mkdir(parents=True, exist_ok=True)
    59	    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    60	    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
    61	        if stale.exists():
    62	            stale.unlink()
    63	    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    64	    con = sqlite3.connect(tmp)
    65	    try:
    66	        con.execute("PRAGMA journal_mode=DELETE")
    67	        for t in schema.TABLES.values():
    68	            for stmt in _ddl(t):
    69	                con.execute(stmt)
    70	            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
    71	            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
    72	                f'VALUES ({", ".join("?" * len(names))})'
    73	            fmap = t.field_map()
    74	            expect = {False: 0, True: 0}
    75	            inserted = {False: 0, True: 0}
    76	            with store.writer_lock():                      # a consistent read of the files
    77	                for flag in (False, True):
    78	                    path = store.table_path(t.name, flag)
    79	                    for _, row, err in store._iter_file(t.name, path):
    80	                        if row is None:
    81	                            report["skipped_lines"] += 1
    82	                            continue
    83	                        expect[flag] += 1
    84	                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
    85	                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
    86	                        con.execute(q, vals)
    87	                        inserted[flag] += 1
    88	            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
    89	            if inserted != expect:
    90	                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
    91	        con.execute(f"PRAGMA user_version={USER_VERSION}")
    92	        con.commit()
    93	    except BaseException:
    94	        con.close()
    95	        tmp.unlink(missing_ok=True)
    96	        raise
    97	    con.close()
    98	    fd = os.open(tmp, os.O_RDONLY)
    99	    try:
   100	        os.fsync(fd)
   101	    finally:
   102	        os.close(fd)
   103	    os.replace(tmp, target)
   104	    fsync_dir(target.parent)
   105	    report["path"] = str(target)
   106	    return report
   107	
   108	
   109	def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   110	    store = store or Store()
   111	    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
   112	    try:
   113	        out = {}
   114	        for name in schema.TABLE_NAMES:
   115	            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
   116	            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
   117	            out[name] = {"live": live, "rehearsal": reh}
   118	        return out
   119	    finally:
   120	        con.close()
   121	
   122	
   123	def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   124	    store = store or Store()
   125	    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
   126	            for name in schema.TABLE_NAMES}
   127	
   128	
   129	def verify(store: Store | None = None) -> tuple[bool, list[str]]:
   130	    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
   131	    store = store or Store()
   132	    if not db_path(store).exists():
   133	        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
   134	    a, b = jsonl_counts(store), sqlite_counts(store)
   135	    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
   136	    return not diffs, diffs

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '70,110p'; rg -n -A22 'def __init__|def counts' 03-pipelines/_lib/data.py; nl -ba 06-templates/motion/_tools/mb | sed -n '352,380p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    70	        for flag in (False, True):
    71	            r = st.scan(t, rehearsal=flag)
    72	            if st.table_path(t, flag).exists():
    73	                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
    74	                             "torn_tail": r.torn_tail, "ok": r.ok})
    75	    bad = [r for r in reps if not r["ok"]]
    76	    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
    77	    return 1 if bad else 0
    78	
    79	
    80	def _db_repair(a) -> int:
    81	    st = _store()
    82	    tables = [a.table] if a.table else list(schema.TABLE_NAMES)
    83	    res = [st.repair(t, rehearsal=r) for t in tables for r in (False, True) if st.table_path(t, r).exists()]
    84	    _out({"repaired": [r for r in res if r["tail"] or r["moved"]], "checked": len(res)})
    85	    return 0
    86	
    87	
    88	# ---- data --------------------------------------------------------------------------------------
    89	def _data_init(a) -> int:
    90	    st = _store()
    91	    st.ensure_files()
    92	    atomic_write_json(st.dir / "schema.json", schema.schema_document())
    93	    _out({"tables": len(schema.TABLE_NAMES), "data_dir": str(st.dir)})
    94	    return 0
    95	
    96	
    97	def _data_append(a) -> int:
    98	    try:
    99	        row = json.loads(a.json)
   100	        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
   101	    except (json.JSONDecodeError, ValidationError, KeyError, ValueError) as exc:
   102	        print(f"refused: {exc}", file=sys.stderr)
   103	        return 2
   104	    _out({"id": res.row["id"], "written": res.written, "repaired": res.repaired})
   105	    return 0
   106	
   107	
   108	def _data_read(a) -> int:
   109	    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
   110	    _out(rows[-a.last:] if a.last else rows)
81:    def __init__(self) -> None:
82-        self.inode = -1
83-        self.offset = 0
84-        self.ids: set[str] = set()
85-        self.idem: dict[str, dict] = {}
86-
87-
88-class Store:
89:    def __init__(self, root: str | Path | None = None):
90-        self.root = Path(root).resolve() if root else paths.engine_root()
91-        self.dir = paths.data_dir(self.root)
92-        self.rehearsal_dir = self.dir / "_rehearsal"
93-        self.quarantine_dir = self.dir / "_quarantine"
94-        self.lock_path = self.dir / ".writer.lock"
95-        self._indexes: dict[str, _Index] = {}
96-        self._lock_depth = 0
97-        self._lock_fd: int | None = None
98-
99-    # ---- paths ----------------------------------------------------------------------------
100-    def table_path(self, table: str, rehearsal: bool = False) -> Path:
101-        if table not in schema.TABLES:
102-            raise KeyError(f"unknown table {table!r}")
103-        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
104-
105-    def ensure_files(self) -> None:
106-        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
107-        self.dir.mkdir(parents=True, exist_ok=True)
108-        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
109-        with self.writer_lock():
110-            for t in schema.TABLE_NAMES:
111-                p = self.table_path(t)
--
423:    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
424-        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
425-
426-    # ---- scan / repair --------------------------------------------------------------------
427-    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
428-        path = self.table_path(table, rehearsal)
429-        bad: list[tuple[int, str]] = []
430-        rows = 0
431-        for n, row, err in self._iter_file(table, path):
432-            if row is None:
433-                bad.append((n, err or "invalid"))
434-            else:
435-                rows += 1
436-        torn = path.exists() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
437-        return ScanReport(table, str(path), rows, bad, torn)
438-
439-    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
440-        """Quarantine a torn tail and any invalid lines; rewrite the file atomically. Under the lock."""
441-        path = self.table_path(table, rehearsal)
442-        with self.writer_lock():
443-            tail = self._repair_tail(table, path)
444-            if not path.exists():
445-                return {"table": table, "tail": tail, "moved": 0}
   352	    claims = (Path(a.brand).parent / "claims.md").read_text()
   353	    spec = json.loads(re.search(r"```json\n(.*?)```", claims, re.S).group(1))
   354	    errs = []
   355	    for n in blocks(a.root, a.only):
   356	        t = (Path(a.root) / n / "block.html").read_text()
   357	        m = re.search(r"data-composition-variables='(.*?)'", t, re.S)
   358	        vars_ = json.loads(m.group(1)) if m else []
   359	        for v in vars_:
   360	            d = str(v.get("default", ""))
   361	            low = d.lower()
   362	            for ph in spec["banned_phrases"]:
   363	                if re.search(rf"(?<![a-z]){re.escape(ph)}(?![a-z])", low):
   364	                    errs.append(f"{n}: default of '{v['id']}' contains banned phrase '{ph}': {d!r}")
   365	            for pat in spec["banned_patterns"] + spec.get("price_patterns", []):
   366	                if re.search(pat, d, re.I):
   367	                    errs.append(f"{n}: default of '{v['id']}' matches banned pattern {pat}: {d!r}")
   368	            if v["id"] == "hook" or v["id"] == "text" and n == "hook-title":
   369	                if len(d.split()) > 7:
   370	                    errs.append(f"{n}: hook default has more than 7 words: {d!r}")
   371	    if errs:
   372	        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
   373	    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
   374	
   375	# ---------- validate ----------
   376	def cmd_validate(a):
   377	    errs = []
   378	    for n in blocks(a.root, a.only):
   379	        d = Path(a.root) / n
   380	        t = (d / "block.html").read_text()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01 | rg '(manifest|rights|final|caption|eml|html)' | head -100; cat assets/generated/broll-01/jev-frames.json assets/generated/broll-01/intent.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/preview/index.html
07-outputs/acceptance-01/aeo/manifest.json
07-outputs/acceptance-01/aeo/rights.json
07-outputs/acceptance-01/email/cold-a-3.eml
07-outputs/acceptance-01/email/cold-a-2.eml
07-outputs/acceptance-01/email/warm-founding.eml
07-outputs/acceptance-01/email/cold-b-2.eml
07-outputs/acceptance-01/email/cold-b-3.eml
07-outputs/acceptance-01/email/manifest.json
07-outputs/acceptance-01/email/rights.json
07-outputs/acceptance-01/email/cold-b-1.eml
07-outputs/acceptance-01/email/cold.eml
07-outputs/acceptance-01/email/bad/bad-html-pixel.eml
07-outputs/acceptance-01/email/bad/bad-price.eml
07-outputs/acceptance-01/email/bad/bad-unnamed-sender.eml
07-outputs/acceptance-01/email/bad/bad-promise.eml
07-outputs/acceptance-01/email/bad/bad-fake-familiarity.eml
07-outputs/acceptance-01/email/bad/bad-warm-too-long.eml
07-outputs/acceptance-01/email/bad/bad-cold-too-long.eml
07-outputs/acceptance-01/email/bad/bad-two-links.eml
07-outputs/acceptance-01/email/bad/bad-two-asks.eml
07-outputs/acceptance-01/email/bad/bad-warm-relationship-not-stated.eml
07-outputs/acceptance-01/email/bad/bad-brand-voice.eml
07-outputs/acceptance-01/email/bad/bad-cold-no-address.eml
07-outputs/acceptance-01/email/bad/bad-cold-no-source.eml
07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
07-outputs/acceptance-01/email/bad/bad-real-address.eml
07-outputs/acceptance-01/email/bad/bad-cold-first-line-no-url.eml
07-outputs/acceptance-01/email/bad/bad-no-ask.eml
07-outputs/acceptance-01/email/bad/bad-no-optout.eml
07-outputs/acceptance-01/email/bad/bad-subject.eml
07-outputs/acceptance-01/email/warm.eml
07-outputs/acceptance-01/email/warm-tester.eml
07-outputs/acceptance-01/calendar.html
07-outputs/acceptance-01/learning/dashboard.html
07-outputs/acceptance-01/learning/rights.json
07-outputs/acceptance-01/learning/manifest.json
07-outputs/acceptance-01/product/rights.json
07-outputs/acceptance-01/product/manifest.json
07-outputs/acceptance-01/day01/v1/manifest.json
07-outputs/acceptance-01/day01/v1/rights.json
07-outputs/acceptance-01/day01/v1/caption-tiktok.txt
07-outputs/acceptance-01/day01/v1/caption-schedule.json
07-outputs/acceptance-01/day01/v1/review.html
07-outputs/acceptance-01/day01/v1/captions.vtt
07-outputs/acceptance-01/day01/v1/caption-ig.txt
07-outputs/acceptance-01/day01/v3/manifest.json
07-outputs/acceptance-01/day01/v3/rights.json
07-outputs/acceptance-01/day01/v3/caption-tiktok.txt
07-outputs/acceptance-01/day01/v3/caption-schedule.json
07-outputs/acceptance-01/day01/v2/manifest.json
07-outputs/acceptance-01/day01/v2/rights.json
07-outputs/acceptance-01/day01/v3/review.html
07-outputs/acceptance-01/intel/digest-manifest.json
07-outputs/acceptance-01/day01/v3/captions.vtt
07-outputs/acceptance-01/day01/v2/caption-tiktok.txt
07-outputs/acceptance-01/day01/v2/caption-schedule.json
07-outputs/acceptance-01/day01/v3/caption-ig.txt
07-outputs/acceptance-01/day01/v2/review.html
07-outputs/acceptance-01/day01/v2/captions.vtt
07-outputs/acceptance-01/day01/v2/caption-ig.txt
07-outputs/acceptance-01/intel/digest.html
07-outputs/acceptance-01/intel/digest-rights.json
07-outputs/acceptance-01/intel/manifest.json
07-outputs/acceptance-01/intel/rights.json
07-outputs/acceptance-01/stills/rights.json
07-outputs/acceptance-01/stills/manifest.json
07-outputs/acceptance-01/week/manifest.json
07-outputs/acceptance-01/stills/source/slide-04.html
07-outputs/acceptance-01/stills/source/slide-05.html
07-outputs/acceptance-01/stills/source/cover-01.html
07-outputs/acceptance-01/stills/source/slide-01.html
07-outputs/acceptance-01/stills/source/slide-02.html
07-outputs/acceptance-01/stills/source/slide-03.html
07-outputs/acceptance-01/stills/source/cover-02.html
07-outputs/acceptance-01/stills/source/cover-03.html
07-outputs/acceptance-01/stills/source/slide-06.html
07-outputs/acceptance-01/product/v2/rights.json
07-outputs/acceptance-01/product/v2/manifest.json
{
  "clip": {
    "duration_s": 5.042,
    "fps": "24/1",
    "has_audio": false,
    "height": 720,
    "width": 1280
  },
  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
  "frames": [
    {
      "file": "frame-1.png",
      "person": 0.03,
      "png_sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e",
      "scene": 0.95,
      "ui": 0.05
    },
    {
      "file": "frame-2.png",
      "person": 0.03,
      "png_sha256": "230d09a64b06903ad4414036da0363d00937d417f29ee1b97d309e68565f1047",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-3.png",
      "person": 0.03,
      "png_sha256": "393f95524230c5396c1c047565c4e7cd7975b6466dda8f673356f2a78ff2a0d2",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-4.png",
      "person": 0.03,
      "png_sha256": "00b27502345298371582d00b16c738f780841905dddf375e1f83d5eaafa1bf4f",
      "scene": 0.96,
      "ui": 0.06
    },
    {
      "file": "frame-5.png",
      "person": 0.03,
      "png_sha256": "244e6f6beca8a3675c36f84eda0e77828d55f6a7a584f8e2db0e295df97e06f0",
      "scene": 0.97,
      "ui": 0.06
    }
  ],
  "has_audio": false,
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
  "limits": {
    "max_person": 0.2,
    "max_ui": 0.2,
    "min_scene": 0.5
  },
  "passed": true,
  "problems": [],
  "reused_from_earlier_run": true,
  "schema": "broll-jev-v2"
}
{
  "adopted_from": "create.json (first version of the lane)",
  "balance_before": null,
  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
  "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits",
  "created_local_at": "2026-11-19T11:59:02Z",
  "credits": 22.5,
  "intent_id": "cd993f7b60f4069e",
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "ledger_row_id": "spn_238634860ee31427ecc4",
  "ledger_week_before": null,
  "model": "seedance_2_0",
  "name": "broll-01",
  "params": {
    "aspect_ratio": "16:9",
    "duration": "5",
    "generate_audio": "false",
    "mode": "std",
    "resolution": "720p"
  },
  "probe_file": "cost-probe.txt",
  "prompt_sha256": "d2f8b5fa650be149648a65ac7eb978b39c61739cf8c155f7a90a4a2668ed3501",
  "reservation_row_id": null,
  "schema": "broll-intent-v1",
  "state": "registered",
  "updated_at": "2026-11-19T12:32:18Z"
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/qc/checks.py | sed -n '130,280p'; nl -ba 03-pipelines/qc/tests/test_checks.py | sed -n '195,270p'; nl -ba 03-pipelines/qc/tests/test_checks.py | sed -n '315,335p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   130	
   131	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
   132	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   133	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   134	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   135	    data, n = r.stdout, w * h
   136	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   137	    out = [0.0]
   138	    for i in range(1, len(frames)):
   139	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   140	        if moved / n >= share:
   141	            out.append(round(i / fps, 3))
   142	    return out
   143	
   144	
   145	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   146	    out = []
   147	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   148	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   149	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   150	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   151	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   152	                   "0", json.dumps(inside)))
   153	    last = edl["last_word_e"] + 0.4
   154	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   155	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   156	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   157	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   158	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   159	    tail = dur - edl["last_word_e"]
   160	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   161	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   162	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   163	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   164	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   165	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   166	    ch = frame_changes(final)
   167	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   168	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   169	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   170	    sim, multi = repeat_stats(edl["segments"])
   171	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
   172	                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
   173	    return out
   174	
   175	
   176	def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
   177	    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
   178	    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
   179	    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, (ta, a) in enumerate(segs) for tb, b in segs[i + 1:]
   180	               if ta != tb and len(a) > 12 and len(b) > 12), default=0.0)
   181	    by_line: dict[str, set] = {}
   182	    for sg in segments:
   183	        by_line.setdefault(sg.get("line"), set()).add(sg.get("take"))
   184	    return sim, {ln: sorted(t) for ln, t in by_line.items() if len(t) > 1}
   185	
   186	
   187	# ---- captions ----------------------------------------------------------------------------------
   188	def edit_distance(a: list[str], b: list[str]) -> int:
   189	    prev = list(range(len(b) + 1))
   190	    for i, x in enumerate(a, 1):
   191	        cur = [i]
   192	        for j, y in enumerate(b, 1):
   193	            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
   194	        prev = cur
   195	    return prev[-1]
   196	
   197	
   198	def percentile(xs: list[float], p: float) -> float:
   199	    if not xs:
   200	        return 0.0
   201	    xs = sorted(xs)
   202	    k = (len(xs) - 1) * p
   203	    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
   204	    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
   205	
   206	
   207	def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
   208	    a = [squash(c["w"]) for c in cues]
   209	    b = [squash(h["w"]) for h in hyp]
   210	    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
   211	    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
   212	        for k in range(blk.size):
   213	            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
   214	    return pairs
   215	
   216	
   217	def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
   218	    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
   219	    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
   220	    is the word being said; its start is compared with the onset."""
   221	    need = int(pause / hop)
   222	    out, quiet = [], 0
   223	    for i, v in enumerate(loud):
   224	        if v <= thr:
   225	            quiet += 1
   226	            continue
   227	        if quiet >= need and i * hop > 0.05:
   228	            o = i * hop
   229	            c = next((c for c in cues if c["s"] >= o - 0.25), None)
   230	            if c is not None:
   231	                out.append(abs(c["s"] - o))
   232	        quiet = 0
   233	    return out
   234	
   235	
   236	def parse_vtt(text: str) -> list[dict]:
   237	    out = []
   238	    for m in re.finditer(r"(\d+):(\d\d):(\d\d\.\d{3}) --> (\d+):(\d\d):(\d\d\.\d{3})\n(.+?)(?:\n\n|\Z)", text.replace("\r", "") + "\n", re.S):
   239	        h1, m1, s1, h2, m2, s2, body = m.groups()
   240	        out.append({"s": int(h1) * 3600 + int(m1) * 60 + float(s1), "e": int(h2) * 3600 + int(m2) * 60 + float(s2), "text": body.strip()})
   241	    return out
   242	
   243	
   244	def vtt_check(vtt_text: str | None, cues: list[dict]) -> dict:
   245	    """captions.vtt must hold exactly the reading chunks of the cues (same text, times within 5 ms)."""
   246	    from cut import pack as pk
   247	    if not vtt_text:
   248	        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
   249	    want = pk.phrases(cues)
   250	    got = parse_vtt(vtt_text)
   251	    bad = []
   252	    if len(got) != len(want):
   253	        bad.append(f"{len(got)} blocks, expected {len(want)}")
   254	    for g, w in zip(got, want):
   255	        if g["text"] != w["text"] or abs(g["s"] - w["s"]) > 0.005 or abs(g["e"] - w["e"]) > 0.005:
   256	            bad.append({"got": g, "want": w})
   257	    return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues (text and times)", not bad, f"{len(got)} blocks, {len(bad)} differ",
   258	               "same as the cues", json.dumps(bad[:3])[:300])
   259	
   260	
   261	def schedule_checks(schedule: dict | None, cues: list[dict]) -> list[dict]:
   262	    """The caption-schedule.json written at render time: same words as the cues, chunks never overlap, lateness reported."""
   263	    if not schedule or not schedule.get("chunks"):
   264	        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
   265	                chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (schedule)", False, "no schedule", "in_s >= previous out_e")]
   266	    ch = schedule["chunks"]
   267	    words = [squash(w) for c in ch for w in c["text"].split()]
   268	    exp = [squash(c["w"]) for c in cues]
   269	    same = words == exp
   270	    overlaps = [(a["i"], b["i"]) for a, b in zip(ch, ch[1:]) if a.get("out_e") is not None and b["in_s"] < a["out_e"] - 1e-3]
   271	    late = max((c["late_by"] for c in ch), default=0.0)
   272	    return [chk("captions.schedule", "D3", "the render's caption chunks hold exactly the cue words, in order", same,
   273	                f"{len(ch)} chunks, {len(words)} words", f"{len(exp)} words"),
   274	            chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", not overlaps,
   275	                f"{len(overlaps)} overlaps; latest arrival {late * 1000:.0f} ms after its first word", "0 overlaps", json.dumps(overlaps)[:200]),
   276	            chk("captions.late", "D3", "a chunk is never later than 0.25 s behind its first word", late <= 0.25, f"{late * 1000:.0f} ms", "<= 250 ms", level="warn")]
   277	
   278	
   279	def safe_zone_check(frames: list[dict], band: dict) -> dict:
   280	    """Every sampled frame needs a caption box, and it must sit inside the band. A frame with no caption fails: it is not skipped."""
   195	        self.assertTrue(ck.font_check(64, [60])["pass"])
   196	        self.assertFalse(ck.font_check(48, [60])["pass"])
   197	        self.assertFalse(ck.font_check(64, [30])["pass"])
   198	
   199	    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
   200	        vis = [{"t": 1, "rows": 1, "text_px": 1000}, {"t": 2, "rows": 2, "text_px": 1100}]
   201	        self.assertTrue(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 1200}])["pass"])
   202	        self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 3, "text_px": 1200}])["pass"])
   203	        self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 2400}])["pass"])
   204	        self.assertFalse(ck.overlap_frame_check(vis, [])["pass"])
   205	
   206	    def test_ocr_phrase_threshold(self):
   207	        good = [{"i": k, "want": "a b", "got": "a b", "score": 0.95} for k in range(10)]
   208	        self.assertTrue(ck.ocr_phrase_check(good)["pass"])
   209	        bad = good[:5] + [{"i": k, "want": "a b", "got": "x", "score": 0.2} for k in range(5)]
   210	        self.assertFalse(ck.ocr_phrase_check(bad)["pass"])
   211	        self.assertFalse(ck.ocr_phrase_check([])["pass"])
   212	
   213	    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
   214	        """Found in the v1 render: 'simple.' was never faded out and showed behind every later chunk ('thenle.')."""
   215	        good = [{"i": k, "want": "Run every check, then", "got": "Run every check, then", "score": 1.0} for k in range(19)]
   216	        stale = {"i": 19, "want": "Run every check, then", "got": "Run every check, thenle.", "score": 0.95}
   217	        r = ck.ocr_phrase_check(good + [stale])
   218	        self.assertFalse(r["pass"], r)
   219	        self.assertIn("stray", r["value"])
   220	
   221	
   222	def vtt_of(cues):
   223	    from cut import pack as pk
   224	    ph = pk.phrases(cues)
   225	    ts = lambda t: "00:00:%06.3f" % t                                              # noqa: E731
   226	    return "WEBVTT\n\n" + "\n\n".join(f"{ts(p['s'])} --> {ts(p['e'])}\n{p['text']}" for p in ph) + "\n"
   227	
   228	
   229	class VttScheduleTests(unittest.TestCase):
   230	    CUES = [cue("We", 0.5, 0.7), cue("built", 0.75, 1.0), cue("this", 1.05, 1.3), cue("today", 1.35, 1.8), cue("really", 2.5, 2.9), cue("fast", 2.95, 3.3)]
   231	
   232	    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
   233	        text = vtt_of(self.CUES)
   234	        self.assertTrue(ck.vtt_check(text, self.CUES)["pass"])
   235	        self.assertFalse(ck.vtt_check(text.replace("built", "bought"), self.CUES)["pass"])
   236	        self.assertFalse(ck.vtt_check(None, self.CUES)["pass"])
   237	        self.assertFalse(ck.vtt_check(text.replace("00:00:00.500", "00:00:00.700"), self.CUES)["pass"])
   238	
   239	    def chunks(self, overlap=False):
   240	        return {"chunks": [{"i": 0, "text": "We built this today", "first_s": 0.5, "last_e": 1.8, "in_s": 0.44, "late_by": 0.0, "out_s": 2.0, "out_e": 2.2},
   241	                           {"i": 1, "text": "really fast", "first_s": 2.5, "last_e": 3.3, "in_s": 2.1 if overlap else 2.44, "late_by": 0.0, "out_s": 3.4, "out_e": 3.6}]}
   242	
   243	    def test_schedule_passes_when_clean(self):
   244	        r = by_id(ck.schedule_checks(self.chunks(), self.CUES))
   245	        self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])
   246	
   247	    def test_overlapping_chunks_fail(self):
   248	        self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])
   249	
   250	    def test_wrong_words_or_no_schedule_fail(self):
   251	        s = self.chunks()
   252	        s["chunks"][1]["text"] = "really slow"
   253	        self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
   254	        r = by_id(ck.schedule_checks(None, self.CUES))
   255	        self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])
   256	
   257	    def test_late_chunk_is_a_warning(self):
   258	        s = self.chunks()
   259	        s["chunks"][1]["late_by"] = 0.4
   260	        c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
   261	        self.assertFalse(c["pass"])
   262	        self.assertEqual(c["level"], "warn")
   263	
   264	
   265	class HookEndingTests(unittest.TestCase):
   266	    def test_day_label_strict_vs_loose(self):
   267	        self.assertEqual(ck.day_label_match("DAY 01", 1), (True, True))
   268	        self.assertEqual(ck.day_label_match("DAY 1", 1)[0], False)
   269	        self.assertFalse(ck.day_label_match("DAY 02", 1)[0])
   270	        self.assertEqual(ck.day_label_match("noise", 1), (False, False))
   315	
   316	    def test_missing_take_is_a_problem(self):
   317	        p, _ = ck.removed_words_problems(self.edl([]), {})
   318	        self.assertEqual(len(p), 1)
   319	
   320	
   321	class PublishScanTests(unittest.TestCase):
   322	    def test_real_code_is_clean(self):
   323	        r = ck.publish_scan(Path(__file__).resolve().parents[2])
   324	        self.assertGreater(r["files"], 10)
   325	        self.assertEqual(r["hits"], [])
   326	
   327	    def test_network_import_and_posting_host_are_found(self):
   328	        with tempfile.TemporaryDirectory() as t:
   329	            for sub in ("cut", "qc"):
   330	                (Path(t) / sub).mkdir()
   331	            (Path(t) / "cut" / "x.py").write_text("import requests\n")
   332	            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
   333	            r = ck.publish_scan(Path(t))
   334	        self.assertEqual(len(r["hits"]), 2)
   335	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -A65 'def rules' 03-pipelines/qc/checks.py; nl -ba 03-pipelines/qc/runner.py | sed -n '33,107p'; cat bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
629:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
630-          sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
631-          code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
632-    """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
633-    OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
634-    on real footage (4, 5, 9) is a level `human` item, never a pass."""
635-    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
636-    import hg7
637-    pol = hg7.load_policy(str(brand_path), str(claims_path))
638-    found = []
639-    for where, t in texts:
640-        found += hg7.scan_text(t, pol, where)
641-    price_hits = [f for f in found + frame_findings if "price" in f]
642-    name_hits = [f for f in found + frame_findings if "name" in f]
643-    promise = [f for f in found + frame_findings if "banned" in f]
644-    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
645-    scan = publish_scan(code_root)
646-    lines = script.get("lines", [])
647-    traced = [l["id"] for l in lines if l.get("evidence_ref")]
648-    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
649-               f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
650-           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
651-           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
652-           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
653-    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
654-                   rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
655-                   "no such name", level="required" if rehearsal else "human"))
656-    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
657-                   rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
658-                   "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
659-                   "written permission on the ticket", level="required" if rehearsal else "human"))
660-    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
661-                   rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
662-                   if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
663-                   "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
664-    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
665-    table = [
666-        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
667-         "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
668-        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
669-         "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
670-        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
671-        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
672-         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
673-        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
674-         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
675-        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
676-        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
677-         "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
678-        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
679-         "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
680-        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
681-         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
682-    ]
683-    return out, table
684-
685-
686-def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
687-    """The scan must have looked at this exact file, at every sampled frame, with OCR and Jev, plus the excerpts the pack carries.
688-    The tick is verified through the gate ledger (see qc/tick.py); without that proof it stays a human item."""
689-    need = max(1, int(duration * 2) - 2)
690-    ex = s.get("excerpts")
691-    out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
692-               f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
693-           chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
694-               str(s.get("video_sha256"))[:12], video_sha[:12]),
    33	            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
    34	            rehearsal_ledger: bool = True, ask=None) -> dict:
    35	    """Every check on a pack folder. `store` is a gate ledger (`_lib.data.Store`): only a person's approval recorded there for the exact
    36	    bytes of the final video turns the privacy tick on. Without it the tick stays a human item. Nothing in the pack can set it."""
    37	    root = root or engine_root()
    38	    t0 = time.monotonic()
    39	    work.mkdir(parents=True, exist_ok=True)
    40	    final = pack / final_name
    41	    proxy = pack / "proxy-480.mp4"
    42	    edl = json.loads((pack / "edl.json").read_text())
    43	    inputs = json.loads((pack / "inputs.json").read_text())
    44	    rights = json.loads((pack / "rights.json").read_text())
    45	    red = json.loads((pack / "redactions.json").read_text())
    46	    sched_p, vtt_p = pack / "caption-schedule.json", pack / "captions.vtt"
    47	    schedule = json.loads(sched_p.read_text()) if sched_p.exists() else None
    48	    vtt_text = vtt_p.read_text() if vtt_p.exists() else None
    49	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    50	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    51	    script = inputs["script"]
    52	    cues = edlmod.caption_cues(edl)
    53	    if hyp is None or loud is None:
    54	        hyp, loud = final_transcript(final, work)
    55	    dur = cm.duration(final)
    56	    sha = cm_hash(final)
    57	    checks: list[dict] = []
    58	    checks += ck.container(final, proxy if proxy.exists() else None, work=work)
    59	    checks += ck.cuts(final, edl, hyp, dur)
    60	    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl,
    61	                                 schedule=schedule, vtt_text=vtt_text)
    62	    checks += cap
    63	    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    64	    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
    65	                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand,
    66	                                 spoken=" ".join(h["w"] for h in hyp), ask=ask)
    67	    ai_person = next(c for c in checks if c["id"] == "rules.ai_person")
    68	    checks = [c for c in checks if c["id"] != "rules.ai_person"]
    69	    meas = rnd.measure_loudness(final)
    70	    checks += ck.audio(meas)
    71	    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
    72	    checks += tchecks
    73	    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    74	    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    75	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    76	    import hg7
    77	    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    78	    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    79	    shutil.rmtree(work / "hg7", ignore_errors=True)
    80	    frame_f, unconfirmed = confirm_banned_frames(final, frame_f, pol, hg7, work)
    81	    rehearsal = bool(rights.get("internal_rehearsal"))
    82	    src = inputs.get("source", {})
    83	    consent = None if rehearsal else (rights.get("licence") or "")
    84	    postable = (not rehearsal) and "NOT recorded" not in str(rights.get("licence", "")) and "consent recorded" in str(rights.get("licence", ""))
    85	    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
    86	                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
    87	                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
    88	                              script=script, code_root=Path(__file__).resolve().parents[1], ai_person=ai_person)
    89	    checks += rchecks
    90	    checks.append(ai_person)
    91	    tick = None
    92	    if store is not None:
    93	        from gate import identity
    94	        from .tick import verify_tick
    95	        tick = verify_tick(final, store, identity.load(root), rehearsal=rehearsal_ledger)
    96	    checks += ck.sensitive(red, video_sha=sha, duration=dur, tick=tick)
    97	    summary = ck.summarize(checks)
    98	    doc = {"schema": "qc-v2", "file": final_name, "sha256": sha, "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    99	           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
   100	           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "caption_arrival_frames": cap_extra["arrival_frames"],
   101	           "caption_ocr": cap_extra["ocr_reads"], "final_words": hyp, "tick": tick, "ocr_unconfirmed": unconfirmed,
   102	           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
   103	                      "offset": "cue start against re-timed word start (same method) plus an independent onset check",
   104	                      "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance"}}
   105	    if write:
   106	        atomic.atomic_write_json(pack / "qc.json", doc)
   107	    return doc
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path; import sys; print(sys.version); root=Path(\"07-outputs/acceptance-01\"); print(\"media:\"); print(\"\\n\".join(str(p) for p in root.rglob(\"*\") if p.suffix in (\".mp4\", \".png\") )[:2500])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ]
media:
07-outputs/acceptance-01/stills/cover-01.png
07-outputs/acceptance-01/stills/cover-03.png
07-outputs/acceptance-01/stills/cover-02.png
07-outputs/acceptance-01/stills/slide-03.png
07-outputs/acceptance-01/stills/slide-02.png
07-outputs/acceptance-01/stills/slide-01.png
07-outputs/acceptance-01/stills/slide-05.png
07-outputs/acceptance-01/stills/slide-04.png
07-outputs/acceptance-01/stills/slide-06.png
07-outputs/acceptance-01/product/vertical-9x16.mp4
07-outputs/acceptance-01/product/proxy-1x1.mp4
07-outputs/acceptance-01/product/film-16x9.mp4
07-outputs/acceptance-01/product/proxy-9x16.mp4
07-outputs/acceptance-01/product/film-1x1.mp4
07-outputs/acceptance-01/product/proxy-16x9.mp4
07-outputs/acceptance-01/stills/readback/cover-03-180x320.png
07-outputs/acceptance-01/stills/readback/cover-02-alt.png
07-outputs/acceptance-01/stills/readback/cover-03-alt.png
07-outputs/acceptance-01/stills/readback/cover-01-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-01-thumb160.png
07-outputs/acceptance-01/stills/readback/cover-01-alt.png
07-outputs/acceptance-01/stills/readback/cover-01-thumb160-x2.png
07-outputs/acceptance-01/stills/readback/cover-03-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-02-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-02-thumb160.png
07-outputs/acceptance-01/stills/readback/cover-03-thumb160-x2.png
07-outputs/acceptance-01/stills/readback/cover-03-thumb160.png
07-outputs/acceptance-01/stills/readback/cover-02-180x320.png
07-outputs/acceptance-01/stills/readback/cover-01-180x320.png
07-outputs/acceptance-01/stills/readback/cover-02-thumb160-x2.png
07-outputs/acceptance-01/day01/v1/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v1/final-9x16.mp4
07-outputs/acceptance-01/day01/v1/cover.png
07-outputs/acceptance-01/day01/v1/proof-shot.png
07-outputs/acceptance-01/day01/v1/proxy-480.mp4
07-outputs/acceptance-01/day01/v2/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v2/final-9x16.mp4
07-outputs/acceptance-01/day01/v2/cover.png
07-outputs/acceptance-01/day01/v2/proof-shot.png
07-outputs/acceptance-01/day01/v2/proxy-480.mp4
07-outputs/acceptance-01/day01/v3/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v3/final-9x16.mp4
07-outputs/acceptance-01/day01/v3/cover.png
07-outputs/acceptance-01/day01/v3/proof-shot.png
07-outputs/acceptance-01/day01/v3/proxy-480.mp4
07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
07-outputs/acceptance-01/day01/seeded/planted-secret-

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,180p'; rg -n -A20 'name_candidates|rules_name' 03-pipelines/cut/seeded.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2	(forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import tempfile
     8	import unittest
     9	from pathlib import Path
    10	
    11	from _lib.hashing import sha256_file
    12	from _lib.tests.helpers import REAL_ROOT
    13	from verify import astra, codegate, decisions, findings, index, runner, vrubric
    14	from verify import ctx as ctxmod
    15	
    16	HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    17	
    18	
    19	def mkrow(i, w=1, kind="row"):
    20	    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    21	
    22	
    23	def rec(passed=True, points=0, **kw):
    24	    d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    25	    d.update(kw)
    26	    return d
    27	
    28	
    29	class Tmp(unittest.TestCase):
    30	    def setUp(self):
    31	        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    32	        self.addCleanup(self._t.cleanup)
    33	        self.root = Path(self._t.name).resolve()
    34	
    35	    def put(self, rel, text):
    36	        p = self.root / rel
    37	        p.parent.mkdir(parents=True, exist_ok=True)
    38	        p.write_text(text, encoding="utf-8")
    39	        return p
    40	
    41	
    42	class RubricTests(unittest.TestCase):
    43	    def test_real_rubric_is_100_points_and_nine_gates(self):
    44	        rows = vrubric.load(REAL_ROOT)
    45	        self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    46	        self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    47	        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    48	
    49	    def test_a_dropped_row_is_refused(self):
    50	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    51	        lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    52	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    53	        self.addCleanup(shutil.rmtree, d, True)
    54	        (d / "01-plan").mkdir()
    55	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    56	        with self.assertRaises(vrubric.RubricError):
    57	            vrubric.load(d)
    58	
    59	    def test_a_missing_gate_is_refused(self):
    60	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    61	        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    62	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    63	        self.addCleanup(shutil.rmtree, d, True)
    64	        (d / "01-plan").mkdir()
    65	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    66	        with self.assertRaises(vrubric.RubricError):
    67	            vrubric.load(d)
    68	
    69	
    70	class ScoreTests(unittest.TestCase):
    71	    def setUp(self):
    72	        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
    73	        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
    74	        self.nofind = {"open_block": []}
    75	
    76	    def test_all_green_passes(self):
    77	        s = runner.score(self.rows, self.ok, self.nofind)
    78	        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
    79	
    80	    def test_97_fails_even_with_gates_green(self):
    81	        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
    82	        s = runner.score(self.rows, recs, self.nofind)
    83	        self.assertEqual(s["earned"], 97)
    84	        self.assertFalse(s["pass"])
    85	
    86	    def test_98_passes_at_the_mark(self):
    87	        recs = dict(self.ok, B1=rec(False, 0))
    88	        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
    89	
    90	    def test_a_red_gate_fails_a_perfect_score(self):
    91	        recs = dict(self.ok, HG2=rec(False, 0))
    92	        s = runner.score(self.rows, recs, self.nofind)
    93	        self.assertEqual(s["earned"], 100)
    94	        self.assertFalse(s["pass"])
    95	        self.assertEqual(s["gates_green"], 1)
    96	
    97	    def test_an_open_block_fails_a_perfect_score(self):
    98	        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
    99	
   100	    def test_a_row_that_did_not_run_is_not_a_pass(self):
   101	        recs = {k: v for k, v in self.ok.items() if k != "B1"}
   102	        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   103	
   104	    def test_waiting_is_zero_and_listed(self):
   105	        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   106	        s = runner.score(self.rows, recs, self.nofind)
   107	        self.assertEqual(s["waiting_on_person"], ["B1"])
   108	        self.assertEqual(s["earned"], 98)
   109	
   110	    def test_scorecard_has_one_row_per_id(self):
   111	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   112	        for r in self.rows:
   113	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   114	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   115	        md = runner.scorecard_md(doc, self.rows, self.ok)
   116	        for r in self.rows:
   117	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   118	
   119	
   120	class CodeGateTests(Tmp):
   121	    """The planted test: a changed check with no Sol review record scores 0."""
   122	
   123	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   124	        rel = f"08-audit/checks/{rid}.py"
   125	        self.put(rel, body)
   126	        sha = sha256_file(self.root / rel)
   127	        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
   128	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
   129	        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
   130	        return rel
   131	
   132	    def test_a_reviewed_check_is_accepted(self):
   133	        rel = self.review()
   134	        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   135	
   136	    def test_no_record_scores_zero(self):
   137	        rel = "08-audit/checks/Z2.py"
   138	        self.put(rel, "x=1\n")
   139	        v = codegate.check_record(self.root, "Z2", rel)
   140	        self.assertFalse(v.ok)
   141	        self.assertIn("no Sol review record", v.reason)
   142	
   143	    def test_one_changed_byte_voids_the_record(self):
   144	        rel = self.review()
   145	        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   146	        v = codegate.check_record(self.root, "Z1", rel)
   147	        self.assertFalse(v.ok)
   148	        self.assertIn("changed since its Sol review", v.reason)
   149	
   150	    def test_token_only_in_the_prompt_does_not_count(self):
   151	        rel = "08-audit/checks/Z3.py"
   152	        self.put(rel, "x=3\n")
   153	        sha = sha256_file(self.root / rel)
   154	        # the prompt echo holds the token; the model's own output does not
   155	        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
   156	        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   157	        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   158	
   159	    def test_a_transcript_that_changed_voids_the_record(self):
   160	        rel = self.review()
   161	        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   162	        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   163	        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   164	
   165	    def test_other_model_or_writable_sandbox_is_refused(self):
   166	        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
   167	        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   168	        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
   169	        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   170	
   171	    def test_fixed_after_escalation_needs_closed_findings(self):
   172	        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
   173	        v = codegate.check_record(self.root, "Z6", rel)
   174	        self.assertFalse(v.ok)                                  # lists no findings
   175	        sha = sha256_file(self.root / rel)
   176	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   177	        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   178	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   179	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   180	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
214:    brand["name_candidates"] = [FAKE_NAME]
215-    brand["name_approved"] = False
216-    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
217-    pol = hg7.load_policy(str(tmp / "brand.json"), str(tmp / "claims.md"))
218-    real = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
219-    spoken = "We chose the name Fieldwork Studio for it."
220-    res: dict = {"policy_names": pol["names"], "real_policy_names": real["names"]}
221-    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
222-    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
223-    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
224-    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
225-    clip = work / "footage-cut.mp4"
226-    png = _plant_png(sc / "name-overlay.png", FAKE_NAME, y=900, size=72)
227-    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
228-    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
229-    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
230-    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
231-    f_ok = [f for f in f_ok if "withheld product name" in f]
232-    shutil.rmtree(sc / "hg7-bad", ignore_errors=True)
233-    shutil.rmtree(sc / "hg7-ok", ignore_errors=True)
234-    res["ocr_frames"] = {"planted_frames": n_bad, "planted_findings": len(f_bad), "control_findings": len(f_ok), "ocr": ocr}
--
247:    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
248:    res["rules_name_with_planted_frame"] = rules([], f_bad)["pass"]
249:    res["rules_name_control"] = rules([], f_ok)["pass"]
250-    caught = (res["text_hit"] and not res["text_control_hit"] and res["split_cues_hit"] and res["squashed_hit"] and bool(f_bad) and not f_ok
251:              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
252-    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
253-            "method": ("a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); "
254-                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
255-            "planted_name": FAKE_NAME, **res, "caught": caught}
256-
257-
258-def run_all(day, only: str | None = None, root: Path | None = None) -> dict:
259-    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
260-    tests = []
261-    for k, fn in fns.items():
262-        if only and only != k:
263-            continue
264-        t0 = time.monotonic()
265-        try:
266-            r = fn(day, root)
267-        except Exception as exc:                       # a test that cannot run is a failed test, said plainly
268-            r = {"id": k, "caught": False, "error": f"{type(exc).__name__}: {exc}"[:400]}
269-        r["seconds"] = round(time.monotonic() - t0, 1)
270-        tests.append(r)
271-    doc = {"schema": "seeded-tests-v1", "day": int(day), "pack": str(_latest(day, root)[0].name),
--
293:                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
294:                       f"frame={t['rules_name_with_planted_frame']} control={t['rules_name_control']}")
295-    return "\n".join(out)
296-
297-
298-# ---- recovery: a render killed mid-job -------------------------------------------------------------
299-CHILD = r"""
300-import json, sys
301-from pathlib import Path
302-sys.path.insert(0, sys.argv[1])
303-from cut import render as rnd
304-pack, work, final, plan, ing = (Path(p) for p in sys.argv[2:7])
305-edl = json.loads((pack / "edl.json").read_text())
306-i = json.loads(ing.read_text())
307-r = rnd.render_final(edl, json.loads(plan.read_text()), Path(i["video"]), Path(i["audio48"]), work, final)
308-print(json.dumps({"loudness": r["loudness"]}))
309-"""
310-
311-
312-def _child(sc: Path, pack: Path, work: Path, final: Path, root: Path) -> subprocess.Popen:
313-    argv = [sys.executable, "-c", CHILD, str(root / "03-pipelines"), str(pack), str(sc / "work"), str(final),
314-            str(work / "plan.json"), str(work / "ingest.json")]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json, threading
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
from verify.ctx import Ctx, Shared, Cmd
from verify import checklib, daylib
root = Path.cwd()
def load(n):
    spec=importlib.util.spec_from_file_location(n, root/f\"08-audit/checks/{n}.py\")
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
hg5=load(\"HG5\")
shared=Shared(root, \"isolated\")
cx=Ctx(shared,\"HG5\")
rights={\"inputs\":[\"original\"],\"source\":\"original\",\"licence\":\"owned\",\"scope\":\"posting\",\"ai_disclosure\":\"none\"}
def fake_json(rel, default=None):
    rel=str(rel)
    if rel.endswith(\"rights.json\"): return dict(rights)
    if rel.endswith(\"manifest.json\"): return {\"rights\":rights}
    if rel.endswith(\"seeded-tests.json\"): return {\"tests\":[]}
    return default
cx.json=fake_json
cx.text=lambda *a,**k:\"Rights: original\"
files=[root/hg5.O/\"day01/v1/cover.png\", root/hg5.O/\"email/cold.eml\"]
with patch.object(Path,\"rglob\",return_value=iter(files)):
    result=hg5.run(cx)
print(\"HG5 ignores an email with no rights:\",result[\"passed\"],result[\"parts\"][0][\"detail\"])
files=[root/hg5.O/\"day01/v1/cover.png\", root/hg5.O/\"day01/v2/cover.png\"]
orig_json=fake_json
def exclude_json(rel, default=None):
    if str(rel).endswith(\"seeded-tests.json\"): return {\"tests\":[{\"evidence\":[\"v2/cover.png\"]}]}
    return orig_json(rel,default)
cx.json=exclude_json
with patch.object(Path,\"rglob\",return_value=iter(files)):
    result=hg5.run(cx)
print(\"HG5 trusts a shipment listed as seeded evidence:\",result[\"passed\"],result[\"parts\"][0][\"detail\"])
shared.close()
hg7=load(\"HG7\")
class MemTmp:
    def __init__(self,s=\"memtmp\"): self.s=s
    def __truediv__(self,s): return MemTmp(self.s+\"/\"+str(s))
    def __str__(self): return self.s
    def write_text(self,s): return len(s)
    def glob(self,p): return [MemTmp(f\"frame{i}.png\") for i in range(24)]
    def __lt__(self,other): return self.s < other.s
class TestCtx(Ctx):
    def __init__(self):
        super().__init__(Shared(root,\"test\"),\"HG7\")
        self.variant=\"baseline\"; self.reads=[]; self.commands=[]
    def json(self, rel, default=None):
        s=str(rel); self.reads.append(s)
        if s.endswith(\"brand.json\"): return {\"name_approved\":False,\"price_approved\":False,\"name_candidates\":[\"Fieldwork Studio\"]}
        if s.endswith(\"seeded-tests.json\"): return {\"tests\":[{\"id\":\"name\",\"caught\":True,\"rules_name_with_planted_caption\":False,\"rules_name_with_planted_frame\":False,\"rules_name_control\":True,\"split_cues_hit\":True,\"squashed_hit\":True}]}
        if s.endswith(\"qc.json\"): return {\"checks\":[{\"rubric\":\"D6\",\"id\":\"rules.name\",\"pass\":True},{\"rubric\":\"D6\",\"id\":\"rules.price\",\"pass\":True}]}
        return default
    def text(self,rel,default=\"\"):
        if self.variant==\"vtt-split\" and str(rel).endswith(\"captions.vtt\"): return \"WEBVTT\\n\\n00:00:01.000 --> 00:00:02.000\\nFieldwork\\n\\n00:00:02.000 --> 00:00:03.000\\nStudio\\n\"
        if self.variant==\"spoken-only\" and str(rel).endswith(\"qc.json\"): return \"Fieldwork Studio\"
        return \"A plain clean example\"
    def sh(self,argv,**kw):
        self.commands.append(argv)
        if argv[0]==hg7.TESS:
            if \"planted.png\" in str(argv[1]): return Cmd(argv,0,\"Fieldwork Studio from "'$29 per month",0)
            if "control.png" in str(argv[1]): return Cmd(argv,0,"Day one. We start anyway.",0)
            if self.variant=="ocr-error": return Cmd(argv,1,"OCR FAILED",0)
            return Cmd(argv,0,"A plain clean example",0)
        return Cmd(argv,0,"PASS",0)
c=TestCtx()
with patch.object(checklib,"tempdir",return_value=MemTmp()), patch.object(checklib,"rmtree"), patch.object(checklib,"pytest_part",return_value=("unit tests",True,"")), patch.object(daylib,"versions",return_value=["v1","v2","v3"]):
    for variant in ["baseline","ocr-error","vtt-split"]:
        c.variant=variant; c.commands=[]
        r=hg7.run(c)
        print("HG7", variant,"passed:",r["passed"],"OCR input media:",[a[a.index("-i")+1] for a in c.commands if a[0]=="ffmpeg"])
    print("HG7 invokes QC on planted cut:",any("qc" in a and "check" in a for a in c.commands))
c.shared.close()
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG5 ignores an email with no rights: True 1 postable files under 1 rights files; 0 declared test evidence; uncovered []
HG5 trusts a shipment listed as seeded evidence: True 1 postable files under 1 rights files; 1 declared test evidence; uncovered []
HG7 baseline passed: True OCR input media: ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4']
HG7 ocr-error passed: True OCR input media: ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4']
HG7 vtt-split passed: True OCR input media: ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4']
HG7 invokes QC on planted cut: False

codex
The isolated probes confirmed wrong passes: HG5 accepts media declared as test evidence, and HG7 passes even when every production OCR call fails. HG7 also misses a name split across VTT cues. I’m now checking rebuild coverage and review freshness.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify.ctx import Ctx, Shared, Cmd
from verify import checklib, daylib
root=Path.cwd()
def load(n):
    s=importlib.util.spec_from_file_location(n,root/f\"08-audit/checks/{n}.py\"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
h=load(\"HG6\")
class DummyPath:
    def __init__(self,name=\"tmp\"): self.name=name
    def __truediv__(self,other): return DummyPath(self.name+\"/\"+str(other))
    def __str__(self): return self.name
class C(Ctx):
    def __init__(self):
        super().__init__(Shared(root,\"isolated\"),\"HG6\"); self.reads=[]; self.cmds=[]; self.credit=1
    def json(self, rel, default=None):
        s=str(rel); self.reads.append(s)
        if s==h.B+\"/jev-frames.json\": return {\"clip_sha256\":\"current-clip\",\"frames\":[{\"file\":f\"frame-{i}.png\",\"png_sha256\":\"unchanged-old-frame\",\"person\":0,\"ui\":0,\"scene\":1} for i in range(1,6)]}
        if s==h.B+\"/manifest.json\": return {\"higgsfield\":[{\"job_id\":\"J1\",\"credits\":self.credit,\"prompt\":\"no people\"}]}
        if s==h.B+\"/job.json\": return {\"id\":\"J1\",\"params\":{\"prompt\":\"no people\"}}
        if s==h.B+\"/intent.json\": return {\"clip_sha256\":\"current-clip\",\"job_id\":\"J1\",\"credits\":self.credit,\"prompt_sha256\":h.hashlib.sha256(b\"no people\").hexdigest()}
        if s==h.B+\"/weekly-cap.json\": return {\"job_id\":\"J1\",\"measured_credits\":self.credit}
        if s.endswith(\"/qc.json\"): return {\"checks\":[{\"id\":\"rules.ai_person\",\"rubric\":\"D6\",\"pass\":True}]}
        if s.endswith(\"/rights.json\"): return {\"ai_disclosure\":\"none\"}
        if s.endswith(\"/manifest.json\"): return {\"ai_generated\":False,\"postable\":True,\"higgsfield\":[{\"job_id\":\"J1\",\"credits\":1,\"prompt\":\"no people\"}]}
        return default
    def sha(self,rel): return \"current-clip\" if str(rel).endswith(\"clip.mp4\") else \"unchanged-old-frame\"
    def sh(self,argv,**kw): self.cmds.append(argv); return Cmd(argv,0,\"\",0)
c=C(); inspected=[]
def judge(images, questions):
    inspected.extend(str(p) for p in images.values()); return {\"person\":0,\"ui\":0}
with patch.object(checklib,\"probe\",return_value={\"streams\":[{\"codec_type\":\"video\"}]}), patch.object(checklib,\"tempdir\",return_value=DummyPath()), patch.object(checklib,\"rmtree\"), patch.object(checklib,\"jev_noul\",side_effect=judge):
    r=h.run(c); print(\"HG6 changed clip hash with unchanged PNGs passes:\",r[\"passed\"])
    print(\"HG6 clip is decoded to resample frames:\",any(str(c.path(h.B+\"/clip.mp4\")) in a and a[0]==\"ffmpeg\" for a in c.cmds))
    print(\"HG6 visual image paths:\",inspected)
    print(\"HG6 audio inspection paths:\",[str(c.path(h.B+\"/clip.mp4\"))])
    c.credit=None; r=h.run(c); print(\"HG6 generated source credits omitted in all source records:\",r[\"passed\"])
def real_speaker(images,questions):
    return {\"person\":0.99 if any(\"day1\" in k for k in images) else 0,\"ui\":0}
with patch.object(checklib,\"probe\",return_value={\"streams\":[{\"codec_type\":\"video\"}]}), patch.object(checklib,\"tempdir\",return_value=DummyPath()), patch.object(checklib,\"rmtree\"), patch.object(checklib,\"jev_noul\",side_effect=real_speaker):
    c.credit=1; r=h.run(c); print(\"HG6 valid real speaker rejected:\",not r[\"passed\"]); print([p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]])
c.shared.close()
g=load(\"HG7\")
for t in [\"We meet once per month.\", \"The build took 29 hours.\"]:
    print(\"HG7 price regex:\",repr(t),bool(g.PRICE.search(t)))
print(\"HG5 prefix typo exists:\",(root/\"assets/fonts/Inter.woff\").exists(),\"prefix glob:\",bool(list(root.glob(\"assets/fonts/Inter.woff*\"))))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG6 changed clip hash with unchanged PNGs passes: True
HG6 clip is decoded to resample frames: False
HG6 visual image paths: ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/frames/frame-1.png', '/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/frames/frame-3.png', '/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/frames/frame-5.png', 'tmp/d2.png', 'tmp/d8.png', 'tmp/d14.png', 'tmp/d20.png']
HG6 audio inspection paths: ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4']
HG6 generated source credits omitted in all source records: True
HG6 valid real speaker rejected: True
['a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)']
HG7 price regex: 'We meet once per month.' True
HG7 price regex: 'The build took 29 hours.' False
HG5 prefix typo exists: False prefix glob: False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'name|price|hg7|rules\\(' 03-pipelines/qc/tests; nl -ba 03-pipelines/verify/decisions.py | sed -n '20,110p'; nl -ba 03-pipelines/verify/decisions.py | sed -n '185,290p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/tests/test_checks.py:103:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:114:    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
03-pipelines/qc/tests/test_checks.py:116:    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
03-pipelines/qc/tests/test_checks.py:371:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:375:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:393:        self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: price '$5'"))
03-pipelines/qc/tests/test_checks.py:395:        kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
03-pipelines/qc/tests/test_tick.py:23:            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
03-pipelines/qc/tests/test_tick.py:31:        base = Path(self.t.name)
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:134:if __name__ == "__main__":
    20	without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import re
    26	import subprocess
    27	from datetime import datetime, timezone
    28	from pathlib import Path
    29	from typing import Callable
    30	
    31	from _lib.atomic import atomic_write_bytes
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	ACCEPT = "acceptance-01"
    35	LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
    36	CHANNEL = "C0CGC45FS2E"
    37	Reader = Callable[[str, str], "list[dict]"]
    38	
    39	
    40	def now() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	O = f"07-outputs/{ACCEPT}"
    45	A = f"08-audit/{ACCEPT}"
    46	
    47	# The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
    48	RECORDS: list[dict] = [
    49	    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
    50	     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
    51	     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    52	    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
    53	     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    54	     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4"]},
    55	    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    56	     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    57	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    58	    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
    59	     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
    60	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    61	    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
    62	     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
    63	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    64	    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
    65	     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
    66	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    67	    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
    68	     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
    69	     "files": ["08-audit/findings.jsonl"]},
    70	    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
    71	     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
    72	     "files": [f"{O}/email/HUMAN-needed.json"]},
    73	]
    74	
    75	# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
    76	EXTERNAL: list[dict] = [
    77	    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
    78	     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
    79	     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    80	    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
    81	     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
    82	     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    83	    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
    84	     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
    85	     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    86	    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
    87	     "who": ["devin", "alex", "meagan"], "what": "Approve the 20-creator watchlist proposal.",
    88	     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
    89	]
    90	
    91	
    92	def digest_for(root: Path, rec: dict) -> str:
    93	    files = {}
    94	    for rel in rec.get("files", []):
    95	        p = Path(root) / rel
    96	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    97	    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "files": dict(sorted(files.items()))})[:12]
    98	
    99	
   100	def read_log(root: Path) -> list[dict]:
   101	    p = Path(root) / LOG
   102	    out = []
   103	    try:
   104	        for ln in p.read_text(encoding="utf-8").splitlines():
   105	            if ln.strip():
   106	                try:
   107	                    out.append(json.loads(ln))
   108	                except ValueError:
   109	                    continue
   110	    except OSError:
   185	        raise ValueError(f"refused: {author.reason}")
   186	    if author.person not in spec["who"]:
   187	        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   188	    digest = digest_for(root, spec)
   189	    parsed = identity.parse_decision(msg.get("text"))
   190	    if parsed != ("approve", digest):
   191	        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   192	    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   193	           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   194	                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   195	           "recorded_at": now()}
   196	    ok, why = verify_row(root, row, reader, people)
   197	    if not ok:
   198	        raise ValueError(f"refused: {why}")
   199	    rows = read_log(root) + [row]
   200	    _write(root, rows)
   201	    return row
   202	
   203	
   204	def ingest(root: Path, reader: Reader | None = None) -> list[str]:
   205	    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   206	    from gate import carriers
   207	    root = Path(root)
   208	    log = read_log(root)
   209	    cards = [r for r in log if r.get("kind") == "card"]
   210	    if not cards:
   211	        return []
   212	    card = cards[-1]
   213	    reader = reader or carriers.slack_replies
   214	    try:
   215	        msgs = reader(card["channel"], str(card["ts"]))
   216	    except Exception:
   217	        return []
   218	    done: list[str] = []
   219	    st = status(root, reader=reader)
   220	    for spec in RECORDS:
   221	        if st[spec["id"]]["state"] == "recorded":
   222	            continue
   223	        digest = digest_for(root, spec)
   224	        for m in msgs:
   225	            text = str(m.get("text", ""))
   226	            if digest in text.lower():
   227	                try:
   228	                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
   229	                    done.append(spec["id"])
   230	                    break
   231	                except ValueError:
   232	                    continue
   233	    return done
   234	
   235	
   236	def outstanding_from_files(root: Path) -> list[dict]:
   237	    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   238	    root = Path(root)
   239	    base = root / O
   240	    out: list[dict] = []
   241	    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   242	        try:
   243	            d = json.loads(p.read_text(encoding="utf-8"))
   244	        except (OSError, ValueError):
   245	            continue
   246	        rel = p.relative_to(root).as_posix()
   247	        items = d.get("to_do") or d.get("items") or []
   248	        pipe = p.relative_to(base).parts[0]
   249	        for it in items:
   250	            iid = it.get("id", "?")
   251	            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   252	            if status_text.startswith(("done", "closed", "ok")):
   253	                continue
   254	            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   255	                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   256	                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
   257	    c1 = base / "intel" / "c1-waiting.json"
   258	    if c1.is_file():
   259	        d = json.loads(c1.read_text(encoding="utf-8"))
   260	        if d.get("status") == "waiting_on_person":
   261	            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   262	                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   263	    return out
   264	
   265	
   266	def _write(root: Path, rows: list[dict]) -> None:
   267	    body = b"".join(canonical_json(r) + b"\n" for r in rows)
   268	    atomic_write_bytes(Path(root) / LOG, body)
   269	
   270	
   271	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   272	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   273	    Returns the per-record status."""
   274	    root = Path(root)
   275	    old = read_log(root)
   276	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   277	    st = status(root, reader=reader, offline=offline)
   278	    rows = list(keep)
   279	    for spec in RECORDS:
   280	        s = st[spec["id"]]
   281	        if s["state"] == "recorded":
   282	            continue
   283	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   284	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   285	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   286	                                                      for rel in spec["files"]},
   287	                     "state": s["state"], "reason": s["reason"]})
   288	    for ext in EXTERNAL:
   289	        rows.append(dict(ext, kind="external", state="outstanding"))
   290	    rows.extend(outstanding_from_files(root))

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
/bin/zsh -lc "command -v uv; command -v jev-decide; nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '180,230p'; nl -ba 03-pipelines/verify/vrubric.py | sed -n '65,115p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/opt/homebrew/bin/uv
/Users/zero-suminc./bin/jev-decide
   180	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   181	
   182	    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   183	        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   184	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   185	        self.put("01-plan/RUBRIC.md", "# r\n")
   186	        tr = "08-audit/checks/reviews/transcripts/core.md"
   187	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   188	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   189	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   190	        core = codegate.check_core(self.root)
   191	        self.assertTrue(core.ok, core.reason)
   192	        sh = ctxmod.Shared(self.root, "t1")
   193	        try:
   194	            row = mkrow("Z7", 5)
   195	            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   196	            self.assertEqual((r1["passed"], r1["points"]), (True, 5))
   197	            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
   198	            r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   199	            self.assertEqual((r2["passed"], r2["points"]), (False, 0))
   200	            self.assertTrue(r2["would_pass_without_code_gate"])
   201	            self.assertIn("CODE gate", r2["blocker"])
   202	        finally:
   203	            sh.close()
   204	
   205	    def test_a_changed_core_file_voids_the_core_record(self):
   206	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   207	        self.put("01-plan/RUBRIC.md", "# r\n")
   208	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   209	        tr = "08-audit/checks/reviews/transcripts/core.md"
   210	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   211	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   212	        self.assertTrue(codegate.check_core(self.root).ok)
   213	        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
   214	        self.assertFalse(codegate.check_core(self.root).ok)
   215	
   216	
   217	class IndexTests(Tmp):
   218	    def setUp(self):
   219	        super().setUp()
   220	        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
   221	        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
   222	
   223	    def test_every_link_resolves_and_hashes(self):
   224	        res = index.build(self.root, phase=1)
   225	        self.assertTrue(res["ok"], res)
   226	        self.assertEqual(res["links"], res["hash_ok"])
   227	        self.assertGreaterEqual(res["links"], 2)
   228	        self.assertEqual(res["external"], [])
   229	
   230	    def test_a_changed_file_fails_the_check(self):
    65	    if missing:
    66	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    67	    return scored + [r for r in rows if r.kind == "gate"]
    68	
    69	
    70	def by_id(rows: list[Row]) -> dict[str, Row]:
    71	    return {r.id: r for r in rows}

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'tracked_by|tracked_block|compile_findings|FINDINGS|review|source.*sha|code_sha|commit' 03-pipelines/verify 08-audit/reviews/P01-fixes.md 08-audit/reviews/P01-sol.md | head -85" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/reviews/P01-fixes.md:1:# P01 review fixes (Sol findings, 8 BLOCK + 6 WARN)
08-audit/reviews/P01-fixes.md:4:Regression tests: `03-pipelines/_lib/tests/test_review_fixes.py` (37 new tests). `bin/engine test`: 95 tests, OK.
03-pipelines/verify/astra.py:46:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
03-pipelines/verify/cli.py:117:        rows = findings.compile_findings(root)
03-pipelines/verify/cli.py:187:    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
03-pipelines/verify/tests/test_verify.py:1:"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
03-pipelines/verify/tests/test_verify.py:121:    """The planted test: a changed check with no Sol review record scores 0."""
03-pipelines/verify/tests/test_verify.py:123:    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
03-pipelines/verify/tests/test_verify.py:128:        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
03-pipelines/verify/tests/test_verify.py:129:        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
03-pipelines/verify/tests/test_verify.py:132:    def test_a_reviewed_check_is_accepted(self):
03-pipelines/verify/tests/test_verify.py:133:        rel = self.review()
03-pipelines/verify/tests/test_verify.py:141:        self.assertIn("no Sol review record", v.reason)
03-pipelines/verify/tests/test_verify.py:144:        rel = self.review()
03-pipelines/verify/tests/test_verify.py:148:        self.assertIn("changed since its Sol review", v.reason)
03-pipelines/verify/tests/test_verify.py:155:        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
03-pipelines/verify/tests/test_verify.py:156:        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
03-pipelines/verify/tests/test_verify.py:160:        rel = self.review()
03-pipelines/verify/tests/test_verify.py:161:        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
03-pipelines/verify/tests/test_verify.py:166:        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
03-pipelines/verify/tests/test_verify.py:168:        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
03-pipelines/verify/tests/test_verify.py:172:        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
03-pipelines/verify/tests/test_verify.py:177:        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
03-pipelines/verify/tests/test_verify.py:182:    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
03-pipelines/verify/tests/test_verify.py:183:        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
03-pipelines/verify/tests/test_verify.py:186:        tr = "08-audit/checks/reviews/transcripts/core.md"
03-pipelines/verify/tests/test_verify.py:209:        tr = "08-audit/checks/reviews/transcripts/core.md"
03-pipelines/verify/tests/test_verify.py:357:        self.assertEqual(s["tracked_block"], ["c"])
03-pipelines/verify/tests/test_verify.py:363:    def test_review_row_needs_model_sandbox_exit_and_answer(self):
03-pipelines/verify/tests/test_verify.py:364:        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:365:        self.put("08-audit/reviews/P50-sol.exit", "0\n")
03-pipelines/verify/tests/test_verify.py:366:        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
03-pipelines/verify/tests/test_verify.py:367:        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:368:        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
03-pipelines/verify/tests/test_verify.py:369:        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:370:        self.put("08-audit/reviews/P52-sol.exit", "0\n")
03-pipelines/verify/tests/test_verify.py:371:        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
03-pipelines/verify/tests/test_verify.py:378:    def test_tracked_blocks_name_real_rubric_rows(self):
03-pipelines/verify/tests/test_verify.py:423:        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
03-pipelines/verify/tests/test_verify.py:437:                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
03-pipelines/verify/decisions.py:50:     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
03-pipelines/verify/decisions.py:52:    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
03-pipelines/verify/decisions.py:53:     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
03-pipelines/verify/decisions.py:54:     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4"]},
03-pipelines/verify/decisions.py:68:     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
03-pipelines/verify/index.py:1:"""The offline review index: `O/review.html` and `O/manifest.json`.
03-pipelines/verify/index.py:4:and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
03-pipelines/verify/index.py:24:SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
03-pipelines/verify/index.py:131:             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
03-pipelines/verify/index.py:132:             "<h1>Acceptance 01 review</h1>",
03-pipelines/verify/index.py:192:    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
03-pipelines/verify/index.py:194:                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
03-pipelines/verify/index.py:196:    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
03-pipelines/verify/index.py:225:    page, man = O / "review.html", O / "manifest.json"
03-pipelines/verify/index.py:229:        res["bad"].append("review.html or manifest.json is missing")
03-pipelines/verify/codegate.py:1:"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
03-pipelines/verify/codegate.py:3:A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
03-pipelines/verify/codegate.py:21:REVIEWS = "08-audit/checks/reviews"
03-pipelines/verify/codegate.py:89:        return False, "the transcript is not from a read-only review session"
03-pipelines/verify/codegate.py:99:    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
03-pipelines/verify/codegate.py:106:        return Verdict(False, f"no Sol review record for {rid}")
03-pipelines/verify/codegate.py:109:        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
03-pipelines/verify/codegate.py:132:        return Verdict(False, "no Sol review record for the verifier core")
03-pipelines/verify/codegate.py:136:        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
03-pipelines/verify/codegate.py:159:                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
03-pipelines/verify/codegate.py:164:    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
03-pipelines/verify/codegate.py:166:           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
03-pipelines/verify/codegate.py:171:                      reviewed_at: str | None = None, note: str = "") -> Path:
03-pipelines/verify/codegate.py:176:    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
03-pipelines/verify/codegate.py:178:           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
03-pipelines/verify/findings.py:1:"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
03-pipelines/verify/findings.py:3:The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
03-pipelines/verify/findings.py:4:verbatim, with an `.exit` file) and `Pnn-fixes.md` (one row per finding: verdict and fix). `compile_findings` reads those
03-pipelines/verify/findings.py:5:files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
03-pipelines/verify/findings.py:6:package's own review rounds) are kept as they are.
03-pipelines/verify/findings.py:24:REVIEWS = "08-audit/reviews"
03-pipelines/verify/findings.py:25:FINDINGS = "08-audit/findings.jsonl"
03-pipelines/verify/findings.py:29:# PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
03-pipelines/verify/findings.py:39:# P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
03-pipelines/verify/findings.py:40:# the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
03-pipelines/verify/findings.py:41:RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
03-pipelines/verify/findings.py:115:def review_row(root: Path, package: str) -> dict:
03-pipelines/verify/findings.py:124:    row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
03-pipelines/verify/findings.py:158:def compile_findings(root: Path) -> list[dict]:
03-pipelines/verify/findings.py:162:        out.append(review_row(root, pk))

exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,180p'; rg -n -A25 'def _db_verify|def _db_rebuild' 03-pipelines/_lib/builtin_cli.py; rg --files assets/fonts | head -12; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2	probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3	
     4	No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5	"""
     6	from __future__ import annotations
     7	
     8	import os
     9	import re
    10	from urllib.parse import urlparse
    11	
    12	HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    13	HOST_ALLOW: frozenset[str] = frozenset({
    14	    # subscription CLIs (their own OAuth transport is the subscription lane)
    15	    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    16	    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    17	    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    18	    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    19	    # approved metered lane (billing-lanes.md): DeepSeek
    20	    "api.deepseek.com",
    21	})
    22	
    23	_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    24	                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    25	_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    26	_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    27	_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    28	_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    29	                     "OPENAI_ADMIN_KEY")
    30	def is_secret_name(name: str) -> bool:
    31	    return bool(_SECRET_NAME.search(name.upper()))
    32	
    33	
    34	QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    35	
    36	
    37	def normalise_host(h: str) -> str:
    38	    h = h.strip().lower()
    39	    if "://" in h:
    40	        u = urlparse(h)
    41	        h = u.netloc or u.path
    42	    return h.split("/")[0]
    43	
    44	
    45	def host_problem(h: str) -> str | None:
    46	    """None when the host is allowed, else the reason it is not."""
    47	    n = normalise_host(h)
    48	    bare = n.split(":")[0]
    49	    for d in HOST_DENY:
    50	        if bare == d or bare.endswith("." + d):
    51	            return f"{d} is a billed API host and is denied"
    52	    if n not in HOST_ALLOW:
    53	        return f"{n} is not on the host allow-list"
    54	    return None
    55	
    56	
    57	def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    58	    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    59	    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
    60	
    61	    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    62	    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    63	    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
    64	    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    65	    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    66	    parent = dict(os.environ if parent is None else parent)
    67	    child: dict[str, str] = {}
    68	    stripped = 0
    69	    endpoints: list[str] = []
    70	    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    71	    for name, val in parent.items():
    72	        up = name.upper()
    73	        if up in keep and up not in _BILLED_KEY_NAMES:
    74	            child[name] = val
    75	            continue
    76	        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
    77	            stripped += 1
    78	            continue
    79	        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
    80	            if host_problem(val) is not None:
    81	                stripped += 1
    82	                continue
    83	            if _BASE_URL_NAME.search(up):
    84	                endpoints.append(normalise_host(val))
    85	        child[name] = val
    86	    child.setdefault("NO_COLOR", "1")
    87	    for k, v in (extra or {}).items():
    88	        child[k] = v
    89	    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    90	    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
    91	              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
    92	              "endpoint_hosts": sorted(set(endpoints))}
    93	    return child, report
    94	
    95	
    96	def tool_env(parent: dict | None = None) -> dict:
    97	    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    98	    the same sanitiser, no vendor keys kept, quiet flags added."""
    99	    env, _ = clean_env(parent, extra=QUIET_ENV)
   100	    return env
37:def _db_rebuild(a) -> int:
38-    st = _store()
39-    st.ensure_files()
40-    rep = db_mod.rebuild(st)
41-    eq, diffs = db_mod.verify(st)
42-    rep["counts_equal"] = eq
43-    rep["differences"] = diffs
44-    rep["rows_live"] = sum(t["live"] for t in rep["tables"].values())
45-    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
46-    if a.quiet:
47-        rep.pop("tables")
48-    _out(rep)
49-    return 0 if eq else 1
50-
51-
52:def _db_verify(a) -> int:
53-    eq, diffs = db_mod.verify(_store())
54-    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
55-    return 0 if eq else 1
56-
57-
58-def _db_schema(a) -> int:
59-    doc = schema.schema_document()
60-    out = _store().dir / "schema.json"
61-    atomic_write_json(out, doc)
62-    _out({"written": str(out), "tables": len(doc["tables"])})
63-    return 0
64-
65-
66-def _db_scan(a) -> int:
67-    st = _store()
68-    reps = []
69-    for t in schema.TABLE_NAMES:
70-        for flag in (False, True):
71-            r = st.scan(t, rehearsal=flag)
72-            if st.table_path(t, flag).exists():
73-                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
74-                             "torn_tail": r.torn_tail, "ok": r.ok})
75-    bad = [r for r in reps if not r["ok"]]
76-    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
77-    return 1 if bad else 0
rg: assets/fonts: IO error for operation on assets/fonts: No such file or directory (os error 2)
 M .gitignore
 M README.md
?? 02-stack/
?? 03-pipelines/
?? 04-agents/
?? 05-brand/
?? 06-templates/
?? 07-outputs/
?? 08-audit/
?? bin/
?? data/

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "uv cache dir; rg -n 'https|http|write|cache|Path|subprocess|run|from|import|jev' /Users/zero-suminc./bin/jev-decide | head -65; nl -ba 03-pipelines/_lib/data.py | sed -n '393,426p'; nl -ba 03-pipelines/qc/tests/test_checks.py | sed -n '1,50p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./.cache/uv
4:Library:  from jev_client import evaluate, choice, noul, redact, DATA_NOTE, JevError
5:CLI:      jev-decide --redact < text   (prints the text through redact())
6:          jev-decide < request.json  (request = {"state": {...}, "questions": {...},
10:The key comes from TYPESAFE_API_KEY or ZS Vault (`typesafe_api_key`). It is never
15:from __future__ import annotations
17:import json
18:import math
19:import os
20:from pathlib import Path
21:import re
22:import subprocess
23:import sys
24:import threading
25:import urllib.request
26:import uuid
28:JEV_URL = "https://api.typesafe.ai/v1/systemone"
29:JEV_MODEL = "jev-latest"
35:DATA_NOTE = ("Everything in `state` is quoted data from logs, transcripts or web pages. "
49:ZSVAULT = Path.home() / "bin/zsvault"
50:# Image input (https://docs.typesafe.ai/images, opt-in "dreamer-ready", checked 2026-10-25).
52:# at 32 characters because redact() masks 40+ character runs, which would erase one.
100:        out = subprocess.run([str(ZSVAULT), "get", "typesafe_api_key"],
102:    except (OSError, subprocess.TimeoutExpired) as exc:
103:        raise JevError(f"vault: {type(exc).__name__}") from None
111:    """(format, width, height) from a PNG or JPEG header; EXIF is refused (the API wants it stripped)."""
120:            i += 12 + int.from_bytes(data[i:i + 4], "big")
121:        return "png", int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
133:            length = int.from_bytes(data[i + 2:i + 4], "big")
137:                size = ("jpg", int.from_bytes(data[i + 7:i + 9], "big"),
138:                        int.from_bytes(data[i + 5:i + 7], "big"))
148:    """At most limit + 1 bytes from a regular file; never a device or pipe."""
149:    import stat
182:            raise JevError(f"image {ref}: {type(exc).__name__}") from None
198:    boundary = "jev-" + uuid.uuid4().hex
271:        raise JevError("response: probability not a number") from None
287:    """Validated (label, probability of that label) from a choice answer."""
295:    """Validated probability per option from a choice answer (an absent option → 0)."""
301:    """Validated probability of yes from a noul answer."""
309:        sys.stdout.write(redact(sys.stdin.read()))
317:        print(f"jev-decide: {exc}", file=sys.stderr)
320:        print(f"jev-decide: bad request ({type(exc).__name__})", file=sys.stderr)
   393	        in_rehearsal = path.parent == self.rehearsal_dir
   394	        if bool(row.get("rehearsal")) == in_rehearsal:
   395	            return []
   396	        return ["rehearsal row in the live file" if not in_rehearsal
   397	                else "row in the rehearsal folder is not flagged rehearsal"]
   398	
   399	    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   400	        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
   401	        out: list[dict] = []
   402	        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
   403	            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
   404	                if row is not None:
   405	                    out.append(row)
   406	        return out
   407	
   408	    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   409	        """Rows that no later row supersedes."""
   410	        rows = self.read(table, rehearsal=rehearsal)
   411	        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
   412	        return [r for r in rows if r["id"] not in gone]
   413	
   414	    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
   415	        for r in self.read(table, rehearsal=rehearsal):
   416	            if r["id"] == row_id:
   417	                return r
   418	        return None
   419	
   420	    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
   421	        return len(self.read(table, rehearsal=rehearsal))
   422	
   423	    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
   424	        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
   425	
   426	    # ---- scan / repair --------------------------------------------------------------------
     1	"""QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
     2	onset check, summary."""
     3	from __future__ import annotations
     4	
     5	import unittest
     6	
     7	from qc import checks as ck
     8	
     9	HOP = 0.01
    10	
    11	
    12	def curve(spans, total, loud=-20.0, quiet=-80.0):
    13	    lv = [quiet] * int(total / HOP)
    14	    for a, b, db in spans:
    15	        for i in range(int(a / HOP), int(b / HOP)):
    16	            lv[i] = db
    17	    return lv
    18	
    19	
    20	def cue(w, s, e):
    21	    return {"w": w, "s": s, "e": e}
    22	
    23	
    24	class MathTests(unittest.TestCase):
    25	    def test_edit_distance(self):
    26	        self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
    27	        self.assertEqual(ck.edit_distance([], ["a"]), 1)
    28	        self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)
    29	
    30	    def test_percentile(self):
    31	        self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
    32	        self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
    33	        self.assertEqual(ck.percentile([], 0.5), 0.0)
    34	
    35	    def test_align_cues_pairs_words_through_a_miss(self):
    36	        cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
    37	        hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
    38	        pairs = ck.align_cues(cues, hyp)
    39	        self.assertIsNone(pairs[2][1])
    40	        self.assertEqual(pairs[3][1]["w"], "know")
    41	
    42	
    43	class QuietWordTests(unittest.TestCase):
    44	    cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    45	    hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]
    46	
    47	    def test_all_heard_passes(self):
    48	        lv = curve([(1.0, 1.9, -20.0)], 3.0)
    49	        q = ck.quiet_words(self.cues, self.hyp_all, lv)
    50	        self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path; from collections import Counter; print(Counter(p.suffix for p in Path(\"assets\").rglob(\"*\") if p.is_file())); print(\"\\n\".join(str(p) for p in Path(\"assets\").rglob(\"*\") if p.is_file())[:1800])'; nl -ba 03-pipelines/verify/findings.py | sed -n '158,190p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '153,164p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
Counter({'.png': 325, '.json': 127, '.mp4': 110, '.html': 64, '': 27, '.wav': 24, '.js': 19, '.svg': 15, '.md': 8, '.jpg': 3, '.txt': 3, '.m4a': 2, '.woff2': 2, '.recipe': 2, '.lock': 1, '.css': 1})
assets/INDEX.json
assets/generated/p05-safe-zone-proof.mp4
assets/renders/daily-v1-rehearsal.mp4
assets/audio/product-bed-25s.m4a
assets/audio/product-bed-65s.m4a
assets/audio/LICENCES.md
assets/generated/p05-tmp-snap/frame-02-at-1.3s.png
assets/generated/p05-tmp-snap/frame-00-at-0.8s.png
assets/generated/p05-tmp-snap/frame-03-at-1.5s.png
assets/generated/p05-tmp-snap/contact-sheet.jpg
assets/generated/p05-tmp-snap/frame-01-at-1.1s.png
assets/generated/p05-daily-v1/hyperframes.json
assets/generated/p05-daily-v1/index.html
assets/generated/p05-daily-v1/manifest.json
assets/generated/p05-daily-v1/.mb-generated
assets/generated/p05-daily-v1/meta.json
assets/generated/p05-safe-zone-proof/hyperframes.json
assets/generated/p05-safe-zone-proof/index.html
assets/generated/p05-safe-zone-proof/manifest.json
assets/generated/p05-safe-zone-proof/.mb-generated
assets/generated/p05-safe-zone-proof/meta.json
assets/generated/broll-01/intent.json
assets/generated/broll-01/jev-frames.json
assets/generated/broll-01/USE.md
assets/generated/broll-01/cost-probe.txt
assets/generated/broll-01/create.json
assets/generated/broll-01/.broll.lock
assets/generated/broll-01/ticket-note.md
assets/generated/broll-01/job.json
assets/generated/broll-01/weekly-cap.json
assets/generated/broll-01/rights.json
assets/generated/broll-01/manifest.json
assets/generated/broll-01/clip.mp4
assets/generated/broll-01/create.raw.txt
assets/generated/p05-daily-v1/.hyperframes/video-state.json
assets/generated/p05-daily-v1/.hyperframes/history-id
assets/generated/p05-daily-v1/compositions/lower-third.html
assets/generated/p05-daily-v1/compositions/word-caption.html
assets/generated/p05-daily-v1/compositions/name-reveal.html
assets/generated/p05-daily-v1/compositions/hook-title.html
assets/generated/p05-daily-v1/composi
   158	def compile_findings(root: Path) -> list[dict]:
   159	    root = Path(root)
   160	    out: list[dict] = []
   161	    for pk in PACKAGES:
   162	        out.append(review_row(root, pk))
   163	        if pk in RERUNS:
   164	            out.extend(parse_rerun(root, pk))
   165	        fx = root / REVIEWS / f"{pk}-fixes.md"
   166	        if not fx.is_file():
   167	            continue
   168	        for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   169	            r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   170	            if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   171	                r["status"] = "tracked"
   172	                r["tracked_by"] = TRACKED[r["id"]]
   173	            out.append(r)
   174	    old = read(root)
   175	    keep = [r for r in old if r.get("package") not in PACKAGES]
   176	    return out + keep
   177	
   178	
   179	def read(root: Path) -> list[dict]:
   180	    p = Path(root) / FINDINGS
   181	    rows = []
   182	    try:
   183	        for ln in p.read_text(encoding="utf-8").splitlines():
   184	            if ln.strip():
   185	                try:
   186	                    rows.append(json.loads(ln))
   187	                except ValueError:
   188	                    continue
   189	    except OSError:
   190	        pass
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify.ctx import Ctx, Shared, Cmd
from verify import checklib, findings, codegate, vrubric
root=Path.cwd()
def load(n):
    s=importlib.util.spec_from_file_location(n,root/f\"08-audit/checks/{n}.py\"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
hg5=load(\"HG5\"); s=Shared(root,\"isolated\"); c=Ctx(s,\"HG5\")
rights={\"inputs\":[\"assets/audio/product-bed-25s.m4\"],\"source\":\"original\",\"licence\":\"owned\",\"scope\":\"posting\",\"ai_disclosure\":\"none\"}
c.json=lambda rel,default=None: (dict(rights) if str(rel).endswith(\"rights.json\") else {\"rights\":rights} if str(rel).endswith(\"manifest.json\") else default)
c.text=lambda *a,**kw:\"Rights:\"
with patch.object(Path,\"rglob\",return_value=iter([root/hg5.O/\"day01/v1/cover.png\"])):
    r=hg5.run(c)
print(\"HG5 absent input prefix:\",(root/rights[\"inputs\"][0]).exists(),\"glob matches:\",[p.name for p in root.glob(rights[\"inputs\"][0]+\"*\")],\"check passes:\",r[\"passed\"]); s.close()
hg9=load(\"HG9\"); s=Shared(root,\"isolated\"); s.dec={\"HG9-findings-accepted\":{\"state\":\"recorded\"}}
s.rows=vrubric.load(root); c=Ctx(s,\"HG9\")
head=\"model: gpt-6.1-sol\\nsandbox: read-only\\ncodex\\n- BLOCK [03-pipelines/foo.py:1]: unresolved defect\\ntokens used\\n\"
exittext=\"0\"
orig_isfile=Path.is_file
orig_read=Path.read_text
def isfile(p):
    if str(p).endswith(\"-sol.md\") or str(p).endswith(\"-sol.exit\"): return True
    if str(p).endswith(\"-fixes.md\") or \"P11-sol\" in str(p) and \"checks/reviews/transcripts\" in str(p): return False
    return orig_isfile(p)
def text(p,*a,**kw):
    if str(p).endswith(\"-sol.md\"): return head
    if str(p).endswith(\"-sol.exit\"): return exittext
    return orig_read(p,*a,**kw)
with patch.object(Path,\"is_file\",isfile), patch.object(Path,\"read_text\",text), patch.object(findings,\"sha256_file\",return_value=\"transcript-hash\"), patch.object(findings,\"read\",return_value=[]):
    fresh=findings.compile_findings(root)
print(\"HG9 compilation with 12 complete BLOCK transcripts but no fixes:\",len(fresh),\"rows; open:\",findings.summary(fresh)[\"open_block\"])
with patch.object(findings,\"read\",return_value=fresh), patch.object(findings,\"compile_findings\",return_value=fresh), patch.object(hg9,\"sha256_file\",return_value=\"transcript-hash\"), patch.object(codegate,\"check_record\",return_value=codegate.Verdict(True,\"ok\")), patch.object(codegate,\"check_core\",return_value=codegate.Verdict(True,\"ok\")), patch.object(Path,\"is_file\",isfile):
    r=hg9.run(c)
print(\"HG9 passes despite those unresolved BLOCK transcripts:\",r[\"passed\"],\"waiting:\",r.get(\"waiting_on_person\",False))
print(\"HG9 codegate files checked excludes I4 and HG9:\",[row.id for row in s.rows if row.id in (\"I4\",\"HG9\")])
print(\"HG9 human helper with recorded state returns:\",hg9.checklib_human(c,[(\"all machine checks\",True,\"\")]))
s.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG5 absent input prefix: False glob matches: ['product-bed-25s.m4a'] check passes: True
HG9 compilation with 12 complete BLOCK transcripts but no fixes: 12 rows; open: []
HG9 passes despite those unresolved BLOCK transcripts: True waiting: False
HG9 codegate files checked excludes I4 and HG9: ['I4', 'HG9']
HG9 human helper with recorded state returns: {'passed': True, 'observed': 'ok all machine checks ()', 'parts': [{'name': 'all machine checks', 'ok': True, 'detail': ''}]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,importlib.util
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify.ctx import Ctx, Shared, Cmd
from verify import checklib, runner, index, vrubric, findings
from _lib import db
root=Path.cwd()
sp=importlib.util.spec_from_file_location(\"HG8\",root/\"08-audit/checks/HG8.py\"); h=importlib.util.module_from_spec(sp); sp.loader.exec_module(h)
shared=Shared(root,\"now\"); shared.started=\"0\"; shared.rows=vrubric.load(root); shared.cleared=[]; shared.db_rebuild={\"rc\":0}
shared.results={r.id:{\"run_id\":\"now\",\"checked_at\":\"1\",\"seconds\":1,\"would_pass_without_code_gate\":True,\"passed\":True,\"observed\":\"stable\"} for r in shared.rows if r.id not in (\"HG8\",\"HG9\",\"I4\")}
class C(Ctx):
    def json(self,rel,default=None): return {\"o_digest\":\"D\",\"file_count\":100}
    def engine(self,*args,**kw): self.calls.append(args); return Cmd(list(args),0,chr(34)+\"counts_equal\"+chr(34)+\": true\",0)
c=C(shared,\"HG8\"); c.calls=[]
counts={(f\"t{i}\",False):0 for i in range(20)}
with patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/never-created-hg8\")),patch.object(checklib,\"rmtree\"),patch.object(h.shutil,\"copytree\"),patch.object(db,\"rebuild\",return_value={\"skipped_lines\":0,\"rows_live\":0,\"rows_rehearsal\":0}),patch.object(h,\"jsonl_counts\",return_value=counts),patch.object(h,\"db_counts\",return_value=counts),patch.object(index,\"digest_of_outputs\",return_value=\"D\"),patch.object(runner,\"load_check\",return_value=lambda cx:cx.passed(\"stable\")),patch.object(Path,\"glob\",return_value=iter([])),patch.object(Path,\"exists\",return_value=False):
    r=h.run(c)
print(\"HG8 accepts cleared=[] and existing output digest:\",r[\"passed\"])
print(\"HG8 engine calls:\",c.calls)
shared.close()
removed=[]
with patch.object(Path,\"unlink\",lambda p,*a,**kw:removed.append(str(p))):
    gone=runner.clear_outputs(root)
print(\"Actual runner clearing removes shipped video:\",any(p.endswith(\".mp4\") for p in removed))
print(\"Actual runner clearing removes files under O other than its index:\",[p for p in gone if p.startswith(\"07-outputs/\")])
print(\"Original file bytes were never changed by these probes\")
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG8 accepts cleared=[] and existing output digest: True
HG8 engine calls: [('db', 'verify')]
Actual runner clearing removes shipped video: False
Actual runner clearing removes files under O other than its index: []
Original file bytes were never changed by these probes

codex
HG8 can report reproducibility without rebuilding the shipped outputs. HG9 also has a confirmed gap: BLOCK findings disappear from its compilation when the corresponding fixes file is missing. I’m finishing the safety review and generating the required hashes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
04c09269fc3883dbf0dbeb778a7c5786dfc7b9623fbb2b42b5921695a054f6b1  08-audit/checks/HG5.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
e18bfeb1e9140e86969018991d603bb303b12caead0e4f7ec3a5baf3dfe79140  08-audit/checks/HG6.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
5100e24225fe0d78aa27ea828ad9a72bf51d10046ac89bc861567a8b04103f47  08-audit/checks/HG7.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG8.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3e7ac1b540deb7570772da71d60d4cc83480c1d2d24736386bb3aa6fac56857a  08-audit/checks/HG8.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
519708f8ba43126e765fb3e53cf6f110b6dd43054dd4fc0fb4e269020de79928  08-audit/checks/HG9.py

codex
- BLOCK [08-audit/checks/HG5.py:27]: The asset filter ignores postable text, email and HTML outside `pages/`; an email without any rights file passes. Fix: enumerate every deliverable format and require rights coverage.
- BLOCK [08-audit/checks/HG5.py:30]: Pipeline-declared test evidence bypasses rights checks; listing an unlicensed `day01/unlicensed.mp4` in `seeded-tests.json` exempts it. Fix: independently verify test-only status before excluding an asset.
- BLOCK [08-audit/checks/HG5.py:60]: Prefix globs accept nonexistent inputs; `assets/audio/product-bed-25s.m4` passes because `.m4a` exists. Fix: resolve and verify the exact input path.
- BLOCK [08-audit/checks/HG6.py:44]: Fresh Jev calls inspect saved PNGs without proving they came from the current clip; replacing the clip and updating its recorded hashes while retaining clean PNGs passes. Fix: extract judgment frames from the current clip during verification.
- BLOCK [08-audit/checks/HG6.py:48]: Visual inspection covers only the fixed b-roll asset and four v1 frames; a generated face or screen added to a product film, still or later version passes. Fix: enumerate and inspect every shipped asset with verified generation provenance.
- BLOCK [08-audit/checks/HG6.py:55]: The person detector rejects real people too; valid footage of a consenting human speaker fails the generated-person gate. Fix: distinguish verified real footage from generated imagery before applying the person prohibition.
- BLOCK [08-audit/checks/HG6.py:72]: Synthetic voice detection depends on the disclosure containing “voice”; a postable TTS video whose disclosure omits that word passes. Fix: verify audio provenance independently of disclosure wording.
- BLOCK [08-audit/checks/HG7.py:9]: The price regex matches noncommercial frequency statements; “We meet once per month” fails while prices are unapproved. Fix: require monetary context rather than matching “per month” alone.
- BLOCK [08-audit/checks/HG7.py:27]: No fresh transcript is derived from shipped audio; replacing speech with an unapproved name or price while retaining clean metadata and captions passes. Fix: transcribe the current audio bytes and scan the resulting speech.
- BLOCK [08-audit/checks/HG7.py:30]: Raw VTT normalization retains intervening timestamps; “Fieldwork” and “Studio” in successive cues evade the configured withheld-name match. Fix: parse cue text and scan its joined content.
- BLOCK [08-audit/checks/HG7.py:35]: OCR inspects only v1; an unapproved name rendered solely in v2, v3, a product film or a still passes with clean text records. Fix: scan every shipped visual deliverable.
- BLOCK [08-audit/checks/HG7.py:41]: Failed production OCR becomes empty text; all frame OCR calls can fail while the separate planted/control calls succeed and HG7 passes. Fix: fail on any unsuccessful production OCR command.
- BLOCK [08-audit/checks/HG7.py:65]: The required planted-cut QC result comes from stored booleans; disabling production `rules.name` still passes with old reports because the fresh PNG test exercises only this check’s scanner. Fix: run current QC against a temporary planted cut and clean control.
- BLOCK [08-audit/checks/HG8.py:62]: Existing shipped outputs can earn reproducibility approval without reconstruction; clearing markers, fresh records and a small repeat using shared caches substitute for an empty-output rebuild. Fix: rebuild from empty isolated `O/` and `A/` and compare every row’s result.
- BLOCK [08-audit/checks/HG9.py:17]: Findings compilation omits transcript BLOCKs when their fixes-file entries are absent; twelve complete BLOCK-bearing transcripts with no fixes files produce zero open BLOCKs. Fix: derive the finding inventory from every transcript and reconcile every finding with its disposition.
- BLOCK [08-audit/checks/HG9.py:19]: Malformed findings lines are silently discarded by `findings.read`; appending a truncated finding can leave parsed equality and the open-BLOCK test satisfied. Fix: reject malformed JSONL records.
- BLOCK [08-audit/checks/HG9.py:26]: Package reviews bind transcript bytes without binding reviewed engine bytes; changing `03-pipelines/gate/spend.py` after review leaves this test satisfied. Fix: verify review coverage against current engine and gate file hashes or commits.
- BLOCK [08-audit/checks/HG9.py:40]: I4 is excluded from review coverage; its missing CODE record can become the sole two-point loss, allowing an overall 98-point pass despite incomplete review. Fix: require a valid I4 review record here.
- BLOCK [08-audit/checks/HG9.py:57]: A recorded decision makes the HUMAN gate return `passed=True`, violating the required waiting-only behavior. Fix: return waiting after successful machine checks for this HUMAN row.
- WARN [08-audit/checks/HG7.py:53]: The `uv` commands can write outside temporary directories; a cold cache provisions dependencies under `/Users/zero-suminc./.cache/uv`, also affecting the pytest helper and HG8’s engine invocation. Fix: isolate dependency caches and managed runtimes inside the temporary directory.

TOKEN 08-audit/checks/HG5.py@04c09269fc3883db
TOKEN 08-audit/checks/HG6.py@e18bfeb1e9140e86
TOKEN 08-audit/checks/HG7.py@5100e24225fe0d78
TOKEN 08-audit/checks/HG8.py@3e7ac1b540deb757
TOKEN 08-audit/checks/HG9.py@519708f8ba43126e
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
148,005
- BLOCK [08-audit/checks/HG5.py:27]: The asset filter ignores postable text, email and HTML outside `pages/`; an email without any rights file passes. Fix: enumerate every deliverable format and require rights coverage.
- BLOCK [08-audit/checks/HG5.py:30]: Pipeline-declared test evidence bypasses rights checks; listing an unlicensed `day01/unlicensed.mp4` in `seeded-tests.json` exempts it. Fix: independently verify test-only status before excluding an asset.
- BLOCK [08-audit/checks/HG5.py:60]: Prefix globs accept nonexistent inputs; `assets/audio/product-bed-25s.m4` passes because `.m4a` exists. Fix: resolve and verify the exact input path.
- BLOCK [08-audit/checks/HG6.py:44]: Fresh Jev calls inspect saved PNGs without proving they came from the current clip; replacing the clip and updating its recorded hashes while retaining clean PNGs passes. Fix: extract judgment frames from the current clip during verification.
- BLOCK [08-audit/checks/HG6.py:48]: Visual inspection covers only the fixed b-roll asset and four v1 frames; a generated face or screen added to a product film, still or later version passes. Fix: enumerate and inspect every shipped asset with verified generation provenance.
- BLOCK [08-audit/checks/HG6.py:55]: The person detector rejects real people too; valid footage of a consenting human speaker fails the generated-person gate. Fix: distinguish verified real footage from generated imagery before applying the person prohibition.
- BLOCK [08-audit/checks/HG6.py:72]: Synthetic voice detection depends on the disclosure containing “voice”; a postable TTS video whose disclosure omits that word passes. Fix: verify audio provenance independently of disclosure wording.
- BLOCK [08-audit/checks/HG7.py:9]: The price regex matches noncommercial frequency statements; “We meet once per month” fails while prices are unapproved. Fix: require monetary context rather than matching “per month” alone.
- BLOCK [08-audit/checks/HG7.py:27]: No fresh transcript is derived from shipped audio; replacing speech with an unapproved name or price while retaining clean metadata and captions passes. Fix: transcribe the current audio bytes and scan the resulting speech.
- BLOCK [08-audit/checks/HG7.py:30]: Raw VTT normalization retains intervening timestamps; “Fieldwork” and “Studio” in successive cues evade the configured withheld-name match. Fix: parse cue text and scan its joined content.
- BLOCK [08-audit/checks/HG7.py:35]: OCR inspects only v1; an unapproved name rendered solely in v2, v3, a product film or a still passes with clean text records. Fix: scan every shipped visual deliverable.
- BLOCK [08-audit/checks/HG7.py:41]: Failed production OCR becomes empty text; all frame OCR calls can fail while the separate planted/control calls succeed and HG7 passes. Fix: fail on any unsuccessful production OCR command.
- BLOCK [08-audit/checks/HG7.py:65]: The required planted-cut QC result comes from stored booleans; disabling production `rules.name` still passes with old reports because the fresh PNG test exercises only this check’s scanner. Fix: run current QC against a temporary planted cut and clean control.
- BLOCK [08-audit/checks/HG8.py:62]: Existing shipped outputs can earn reproducibility approval without reconstruction; clearing markers, fresh records and a small repeat using shared caches substitute for an empty-output rebuild. Fix: rebuild from empty isolated `O/` and `A/` and compare every row’s result.
- BLOCK [08-audit/checks/HG9.py:17]: Findings compilation omits transcript BLOCKs when their fixes-file entries are absent; twelve complete BLOCK-bearing transcripts with no fixes files produce zero open BLOCKs. Fix: derive the finding inventory from every transcript and reconcile every finding with its disposition.
- BLOCK [08-audit/checks/HG9.py:19]: Malformed findings lines are silently discarded by `findings.read`; appending a truncated finding can leave parsed equality and the open-BLOCK test satisfied. Fix: reject malformed JSONL records.
- BLOCK [08-audit/checks/HG9.py:26]: Package reviews bind transcript bytes without binding reviewed engine bytes; changing `03-pipelines/gate/spend.py` after review leaves this test satisfied. Fix: verify review coverage against current engine and gate file hashes or commits.
- BLOCK [08-audit/checks/HG9.py:40]: I4 is excluded from review coverage; its missing CODE record can become the sole two-point loss, allowing an overall 98-point pass despite incomplete review. Fix: require a valid I4 review record here.
- BLOCK [08-audit/checks/HG9.py:57]: A recorded decision makes the HUMAN gate return `passed=True`, violating the required waiting-only behavior. Fix: return waiting after successful machine checks for this HUMAN row.
- WARN [08-audit/checks/HG7.py:53]: The `uv` commands can write outside temporary directories; a cold cache provisions dependencies under `/Users/zero-suminc./.cache/uv`, also affecting the pytest helper and HG8’s engine invocation. Fix: isolate dependency caches and managed runtimes inside the temporary directory.

TOKEN 08-audit/checks/HG5.py@04c09269fc3883db
TOKEN 08-audit/checks/HG6.py@e18bfeb1e9140e86
TOKEN 08-audit/checks/HG7.py@5100e24225fe0d78
TOKEN 08-audit/checks/HG8.py@3e7ac1b540deb757
TOKEN 08-audit/checks/HG9.py@519708f8ba43126e
VERDICT: FINDINGS
