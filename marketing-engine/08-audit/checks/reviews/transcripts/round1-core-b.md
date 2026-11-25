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
session id: 01a1f511-2316-76e0-8182-a736751a8775
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 03-pipelines/verify/daylib.py
- 03-pipelines/verify/decisions.py
- 03-pipelines/verify/findings.py
- 03-pipelines/verify/index.py
- 03-pipelines/verify/runner.py
- 03-pipelines/verify/vrubric.py
- 01-plan/RUBRIC.md
Context: 01-plan/RUBRIC.md is the rubric (rows core). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll check the verifier against the rubric, validate any findings with focused probes, and hash each reviewed file. I’ll keep the review read-only.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/.system/../using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
cat: /Users/zero-suminc./.codex/skills/.system/../using-superpowers/SKILL.md: No such file or directory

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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc "git config --get remote.origin.url && git status --short && rg --files -g AGENTS.md -g BRIEF.md -g CLAUDE.md -g '*test*' -g 'RUBRIC.md' -g 'daylib.py' -g 'decisions.py' -g 'findings.py' -g 'index.py' -g 'runner.py' -g 'vrubric.py' -g 'ctx.py' -g 'checklib.py' -g 'codegate.py' . .. ../.." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
../../zab68-marketing-engine/CLAUDE.md
../../zab68-marketing-engine/AGENTS.md
../../zab68-marketing-engine/BRIEF.md
../CLAUDE.md
../AGENTS.md
../BRIEF.md
./01-plan/RUBRIC.md
../../zab68-marketing-engine/marketing-engine/01-plan/RUBRIC.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html
../../zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py
../../zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py
./02-stack/openmausbot/tests/test_pilot.py
./02-stack/openmausbot/tests/test_pilot_fixes.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_sinks.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b1/test_b1_sinks.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_concurrency.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_lifecycle.py
../marketing-engine/02-stack/openmausbot/tests/test_pilot.py
../marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b4/test_b4_concurrency.py
../../zab68-marketing-engine/canvas/connectors/connectors.test.mjs
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b4/test_b4_lifecycle.py
../../zab68-marketing-engine/canvas/connectors/client.test.mjs
../marketing-engine/08-audit/gate-tests/b3/test_b3_carrier_result.py
../marketing-engine/08-audit/gate-tests/b3/test_b3_identity.py
./03-pipelines/aeo/tests/test_aeo_tracker.py
./03-pipelines/aeo/tests/test_aeo_review_fixes.py
./03-pipelines/aeo/tests/test_aeo_pages.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b3/test_b3_carrier_result.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b3/test_b3_identity.py
../canvas/connectors/connectors.test.mjs
../canvas/connectors/client.test.mjs
../marketing-engine/08-audit/gate-tests/b2/test_b2_digest_binding.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_tracker.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_pages.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b2/test_b2_digest_binding.py
../marketing-engine/08-audit/gate-tests/conftest.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_audit_chain.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_spend.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b5/test_b5_audit_chain.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b5/test_b5_spend.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/conftest.py
./03-pipelines/qc/tests/test_checks.py
./03-pipelines/qc/tests/test_tick.py
./03-pipelines/qc/runner.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_tracker.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_review_fixes.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_pages.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/fixes/test_p02_review_fixes.py
../marketing-engine/08-audit/gate-tests/fixes/test_p02_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_checks.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_tick.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/qc/runner.py
../marketing-engine/03-pipelines/product/tests/test_gates.py
../marketing-engine/03-pipelines/product/tests/test_product.py
./03-pipelines/digest/tests/test_digest_build.py
./03-pipelines/digest/tests/test_digest_choose.py
../marketing-engine/03-pipelines/qc/tests/test_checks.py
../marketing-engine/03-pipelines/qc/tests/test_tick.py
../marketing-engine/03-pipelines/qc/runner.py
./03-pipelines/email/tests/test_email_send.py
./03-pipelines/email/tests/test_email_review_fixes.py
./03-pipelines/email/tests/test_email_lint.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_send.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_lint.py
../marketing-engine/03-pipelines/_lib/tests/test_review_fixes.py
../marketing-engine/03-pipelines/_lib/tests/test_data.py
../marketing-engine/03-pipelines/_lib/tests/test_models.py
../marketing-engine/03-pipelines/_lib/tests/test_manifest.py
../marketing-engine/03-pipelines/_lib/tests/test_db.py
../marketing-engine/03-pipelines/_lib/tests/test_runlog_call_ids.py
../marketing-engine/03-pipelines/_lib/tests/test_misc.py
./03-pipelines/plan/tests/test_plan_calendar.py
./03-pipelines/plan/tests/test_plan_brief.py
../marketing-engine/03-pipelines/email/tests/test_email_send.py
../marketing-engine/03-pipelines/email/tests/test_email_review_fixes.py
../marketing-engine/03-pipelines/email/tests/test_email_lint.py
./03-pipelines/ops/tests/test_ops.py
./03-pipelines/ops/runner.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py
../marketing-engine/06-templates/motion/_tests/test_lint.py
../marketing-engine/06-templates/motion/_tests/test_copy_validate.py
../marketing-engine/06-templates/motion/_tests/conftest.py
../marketing-engine/06-templates/motion/_tests/test_gates_render.py
../../zab68-marketing-engine/tools/aeo/tests/test_review_fixes.py
../../zab68-marketing-engine/tools/aeo/tests/test_track.py
./03-pipelines/verify/ctx.py
./03-pipelines/verify/checklib.py
../marketing-engine/03-pipelines/ops/tests/test_ops.py
../marketing-engine/03-pipelines/ops/runner.py
../marketing-engine/03-pipelines/digest/tests/test_digest_build.py
../marketing-engine/03-pipelines/digest/tests/test_digest_choose.py
./03-pipelines/verify/tests/test_verify.py
./03-pipelines/verify/decisions.py
./03-pipelines/verify/index.py
./03-pipelines/verify/codegate.py
./03-pipelines/verify/runner.py
./03-pipelines/verify/daylib.py
./03-pipelines/verify/vrubric.py
./03-pipelines/verify/findings.py
../../zab68-marketing-engine/tools/aeo/tests/test_htmlparse.py
../../zab68-marketing-engine/tools/aeo/tests/test_audit.py
../../zab68-marketing-engine/tools/aeo/tests/test_citation.py
./03-pipelines/judge/tests/test_pack_gates.py
./03-pipelines/judge/tests/test_review_fixes.py
./03-pipelines/judge/tests/test_p10_review.py
../tools/aeo/tests/test_review_fixes.py
../tools/aeo/tests/test_track.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_pack_gates.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_p10_review.py
../tools/aeo/tests/test_htmlparse.py
../tools/aeo/tests/test_audit.py
../tools/aeo/tests/test_citation.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_lint.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_copy_validate.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/conftest.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_gates_render.py
../marketing-engine/03-pipelines/judge/tests/test_pack_gates.py
../marketing-engine/03-pipelines/judge/tests/test_review_fixes.py
../marketing-engine/03-pipelines/judge/tests/test_p10_review.py
../marketing-engine/03-pipelines/plan/tests/test_plan_calendar.py
../marketing-engine/03-pipelines/plan/tests/test_plan_brief.py
./03-pipelines/learn/tests/test_learn.py
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/06-templates/motion/_reports/rebrand-test.json
../marketing-engine/03-pipelines/verify/tests/test_verify.py
../marketing-engine/03-pipelines/verify/decisions.py
../marketing-engine/03-pipelines/verify/index.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/verify/daylib.py
../marketing-engine/03-pipelines/verify/vrubric.py
../marketing-engine/03-pipelines/verify/findings.py
./03-pipelines/measure/tests/test_measure.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/measure/tests/test_measure.py
./03-pipelines/stills/tests/test_stills.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_reports/rebrand-test.json
./03-pipelines/gate/runner.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/gate/runner.py
../marketing-engine/03-pipelines/measure/tests/test_measure.py
../marketing-engine/03-pipelines/learn/tests/test_learn.py
./03-pipelines/intel/tests/test_intel_judge.py
./03-pipelines/intel/tests/test_intel_runner.py
./03-pipelines/intel/tests/test_intel_approval.py
./03-pipelines/intel/tests/test_intel_p03fixes.py
./03-pipelines/intel/tests/test_intel_rules.py
./03-pipelines/intel/tests/test_intel_planted.py
./03-pipelines/intel/runner.py
../marketing-engine/03-pipelines/gate/runner.py
./03-pipelines/cut/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/cut/tests/test_review_fixes.py
./03-pipelines/cut/tests/test_core.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/cut/tests/test_core.py
../marketing-engine/03-pipelines/stills/tests/test_stills.py
../marketing-engine/06-templates/video/daily-v1/_tests/test_build.py
../marketing-engine/03-pipelines/cut/tests/test_review_fixes.py
../marketing-engine/03-pipelines/cut/tests/test_core.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/links/tests/test_links_check.py
../marketing-engine/03-pipelines/intel/tests/test_intel_judge.py
../marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../marketing-engine/03-pipelines/intel/tests/test_intel_approval.py
../marketing-engine/03-pipelines/intel/tests/test_intel_p03fixes.py
../marketing-engine/03-pipelines/intel/tests/test_intel_rules.py
../marketing-engine/03-pipelines/intel/tests/test_intel_planted.py
../marketing-engine/03-pipelines/intel/runner.py
./03-pipelines/links/tests/test_links_check.py
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/test_build.py
../marketing-engine/03-pipelines/links/tests/test_links_check.py
../marketing-engine/06-templates/video/daily-v1/_tests/pytest.ini
../marketing-engine/06-templates/video/daily-v1/_tests/conftest.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_hook_filters.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_pipeline.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_lint.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_lanes.py
../marketing-engine/03-pipelines/script/tests/test_script_hook_filters.py
../marketing-engine/03-pipelines/script/tests/test_script_pipeline.py
../marketing-engine/03-pipelines/script/tests/test_script_lint.py
../marketing-engine/03-pipelines/script/tests/test_script_lanes.py
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/pytest.ini
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/conftest.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_gates.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_product.py
./03-pipelines/script/tests/test_script_hook_filters.py
./03-pipelines/script/tests/test_script_pipeline.py
./03-pipelines/script/tests/test_script_lint.py
./03-pipelines/script/tests/test_script_lanes.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_data.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_models.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_manifest.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_db.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_runlog_call_ids.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_misc.py
./03-pipelines/product/tests/test_gates.py
./03-pipelines/product/tests/test_product.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
./06-templates/motion/_reports/rebrand-test.json
./03-pipelines/_lib/tests/test_review_fixes.py
./03-pipelines/_lib/tests/test_data.py
./03-pipelines/_lib/tests/test_models.py
./03-pipelines/_lib/tests/test_manifest.py
./03-pipelines/_lib/tests/test_db.py
./03-pipelines/_lib/tests/test_runlog_call_ids.py
./03-pipelines/_lib/tests/test_misc.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/digest/tests/test_digest_build.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/digest/tests/test_digest_choose.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/plan/tests/test_plan_calendar.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/plan/tests/test_plan_brief.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/ctx.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py
./06-templates/motion/_tests/test_lint.py
./06-templates/motion/_tests/test_copy_validate.py
./06-templates/motion/_tests/conftest.py
./06-templates/motion/_tests/test_gates_render.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/tests/test_verify.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/decisions.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/index.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/codegate.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/runner.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/daylib.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/vrubric.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py
./06-templates/video/daily-v1/_tests/test_build.py
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_html_checks.py
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_ui_parse.py
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_citation.py
./06-templates/video/daily-v1/_tests/pytest.ini
../../zab68-marketing-engine/marketing-engine/03-pipelines/learn/tests/test_learn.py
./06-templates/video/daily-v1/_tests/conftest.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_oauth_refresh.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_readonly_relay.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_relay.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_fixes.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_workflow.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_workflow.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_scoped_read_guard.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_benchmarks.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_oauth_refresh.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_readonly_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_fixes.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_scoped_read_guard.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/stills/tests/test_stills.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/test_research_pack.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_benchmarks.py
./07-outputs/acceptance-01/email/src/warm-tester.json
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_judge.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_approval.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_p03fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_rules.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_planted.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/runner.py
./07-outputs/acceptance-01/email/warm-tester.eml
../research/07-aeo-baseline/tests/test_html_checks.py
../research/07-aeo-baseline/tests/test_ui_parse.py
../research/07-aeo-baseline/tests/test_citation.py
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/src/warm-tester.json
../research/01-mcp-discovery/design-mcp-research/tests/test_research_pack.py
../marketing-engine/07-outputs/acceptance-01/email/src/warm-tester.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/warm-tester.eml
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/seeded-tests.json
../marketing-engine/07-outputs/acceptance-01/day01/seeded-tests.json
../marketing-engine/07-outputs/acceptance-01/email/warm-tester.eml
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/recovery-test.json
../marketing-engine/07-outputs/acceptance-01/day01/recovery-test.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/planted-test.json
../marketing-engine/07-outputs/acceptance-01/intel/planted-test.json
../../zab68-marketing-engine/marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html
./07-outputs/acceptance-01/day01/seeded-tests.json
./07-outputs/acceptance-01/day01/recovery-test.json
./00-research/video-tests/hyperframes-captioned-test.index.html
./07-outputs/acceptance-01/intel/planted-test.json
./08-audit/gate-tests/b1/test_b1_sinks.py
./08-audit/gate-tests/b1/test_b1_no_publish.py
./08-audit/gate-tests/fixes/test_p02_review_fixes.py
./08-audit/gate-tests/b4/test_b4_concurrency.py
./08-audit/gate-tests/b4/test_b4_lifecycle.py
./08-audit/gate-tests/b3/test_b3_carrier_result.py
./08-audit/gate-tests/b3/test_b3_identity.py
./08-audit/gate-tests/b2/test_b2_digest_binding.py
./08-audit/gate-tests/b5/test_b5_audit_chain.py
./08-audit/gate-tests/b5/test_b5_spend.py
./08-audit/gate-tests/conftest.py

codex
I’m using the code review guidelines to focus on defects that affect the score and to verify each finding against a concrete input.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md && cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
## Subagent dispatch requires multi-agent support

Add to your Codex config (`~/.codex/config.toml`):

```toml
[features]
multi_agent = true
```

This enables the multi-agent tools that skills like
`dispatching-parallel-agents` and `subagent-driven-development` use.
Which tools you get depends on the multi-agent version your model
preset selects (current presets run V2; older ones run V1). Trust your
actual tool list over any table — including this one — when they
disagree.

- **Spawning:** give children a clean context with
  `spawn_agent {fork_turns: "none"}`; the default `"all"` copies your
  entire transcript into the child. On Codex 0.145+, role files under
  `~/.codex/agents/` attach to isolated forks via `agent_type`.
  Full-history forks accept `model` and `reasoning_effort` overrides
  (only `agent_type` is refused there) — isolated forks are the SDD
  default for context hygiene, not because overrides require them.
- **Fix rounds:** resume the implementer with `followup_task` — it
  delivers your message, triggers a turn, and transparently reloads a
  child the harness evicted. Never dispatch a fresh implementer on the
  theory that a spawned agent cannot be messaged again; on V2 it
  always can.
- **Lifecycle:** V2 has no `close_agent`. Finished children are
  evicted automatically when slots are needed; leaving them unclosed
  costs nothing. Only V1 sessions have `close_agent` — there, close
  reviewers when their review returns, and close each implementer
  after its task's review passes.
- **Model names:** never copy a model name from a skill, table, or old
  session into `spawn_agent` without checking it against your current
  spawn allowlist — V2 accepts only V2-capable presets and hard-errors
  on the rest.

## Waiting on children

`wait_agent` is an event subscription, not a poll: a long wait wakes
the moment a child produces mailbox activity, with the same latency as
a short one. Short-timeout polling buys nothing and costs a tool call —
and a context rebill — per poll. In measured sessions, roughly
two-thirds of all wait calls were short polls that timed out.

- While you still have local work, do not wait at all. A completed
  child's final answer is pushed into your mailbox and arrives with
  your next turn.
- When you are genuinely idle with children outstanding, wait in
  bounded stretches: `wait_agent` with `timeout_ms` 300000-600000
  (5-10 minutes). After each stretch — wake or timeout — post one
  status line, run `list_agents`, and chase any child that finished
  without reporting. Never stack polls shorter than five minutes; the
  event subscription wakes a bounded stretch just as fast as a short
  one.
- Completion mail cannot wake an idle controller (it is delivered
  without triggering a turn); covering that idle window is
  `wait_agent`'s only job. A stretch that times out with no activity
  is your cue to reconcile, not to shorten the next stretch.

## Model routing on spawns

Every `spawn_agent` you issue — including when you are yourself a
spawned child running a fan-out — sets `model` AND `reasoning_effort`
explicitly, per the Model Selection rules of the skill you are
executing. Setting `model` alone is a trap: the child's effort
silently resets to that model's default, not to yours.

Ask your human partner to add a machine-level backstop to
`~/.codex/config.toml` so any spawn that slips through still routes to
a deliberate tier instead of silently inheriting the session's most
expensive model:

```toml
[agents]
default_subagent_model = "<a mid-tier model from your spawn allowlist>"
default_subagent_reasoning_effort = "medium"
```

## Environment Detection

Skills that create worktrees or finish branches should detect their
environment with read-only git commands before proceeding:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

- `GIT_DIR != GIT_COMMON` → already in a linked worktree (skip creation)
- `BRANCH` empty → detached HEAD (cannot branch/push/PR from sandbox)

See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
Step 1 for how each skill uses these signals.

## Codex App Finishing

When the sandbox blocks branch/push operations (detached HEAD in an
externally managed worktree), the agent commits all work and informs
the user to use the App's native controls:

- **"Create branch"** — names the branch, then commit/push/PR via App UI
- **"Hand off to local"** — transfers work to the user's local checkout

The agent can still run tests, stage files, and output suggested branch
names, commit messages, and PR descriptions for the user to copy.

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/index.py && nl -ba 03-pipelines/verify/runner.py && nl -ba 03-pipelines/verify/vrubric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat ../BRIEF.md && cat ../AGENTS.md && cat ../CLAUDE.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
@AGENTS.md

 succeeded in 0ms:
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
   191	                    waiting.append(r)
   192	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   193	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   194	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   195	    atomic_write_json(O / "manifest.json", manifest)
   196	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   197	    return check(root)
   198	
   199	
   200	class _Links(HTMLParser):
   201	    def __init__(self):
   202	        super().__init__()
   203	        self.links: list[tuple[str, str | None]] = []
   204	        self.external: list[str] = []
   205	        self.scripts = 0
   206	
   207	    def handle_starttag(self, tag, attrs):
   208	        d = dict(attrs)
   209	        if tag == "script":
   210	            self.scripts += 1
   211	        for k in ("href", "src"):
   212	            v = d.get(k)
   213	            if not v:
   214	                continue
   215	            if v.startswith(("http://", "https://", "//")):
   216	                self.external.append(v)
   217	            elif not v.startswith("#"):
   218	                self.links.append((v, d.get("data-sha256")))
   219	
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res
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
     1	"""The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.
     2	
     3	RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
     4	scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	from dataclasses import dataclass
    10	from pathlib import Path
    11	
    12	PASS_MARK = 98
    13	GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
    14	_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Row:
    19	    id: str
    20	    weight: int            # 0 for a hard gate
    21	    kind: str              # "row" | "gate"
    22	    section: str           # "A".."K" or "HG"
    23	    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    24	    proof: str
    25	    text: str
    26	
    27	    @property
    28	    def methods(self) -> tuple[str, ...]:
    29	        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    30	
    31	
    32	class RubricError(ValueError):
    33	    pass
    34	
    35	
    36	def load(root: Path) -> list[Row]:
    37	    p = Path(root) / "01-plan" / "RUBRIC.md"
    38	    try:
    39	        lines = p.read_text(encoding="utf-8").splitlines()
    40	    except OSError as exc:
    41	        raise RubricError(f"cannot read {p}: {exc}") from exc
    42	    rows: list[Row] = []
    43	    seen: set[str] = set()
    44	    for ln in lines:
    45	        m = _ROW.match(ln)
    46	        if not m:
    47	            continue
    48	        rid, rest = m.group(1), [c.strip() for c in m.group(2).split("|")]
    49	        if rid in seen:
    50	            raise RubricError(f"duplicate rubric id {rid}")
    51	        seen.add(rid)
    52	        if rid.startswith("HG"):
    53	            if len(rest) < 4:
    54	                raise RubricError(f"gate row {rid} has too few columns")
    55	            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    56	        else:
    57	            if len(rest) < 4 or not rest[0].isdigit():
    58	                raise RubricError(f"row {rid} has no point value")
    59	            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    60	    scored = [r for r in rows if r.kind == "row"]
    61	    total = sum(r.weight for r in scored)
    62	    if total != 100:
    63	        raise RubricError(f"rubric rows add up to {total}, not 100")
    64	    missing = [g for g in GATE_IDS if g not in seen]
    65	    if missing:
    66	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    67	    return scored + [r for r in rows if r.kind == "gate"]
    68	
    69	
    70	def by_id(rows: list[Row]) -> dict[str, Row]:
    71	    return {r.id: r for r in rows}

exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/*.py 03-pipelines/verify/tests/test_verify.py 01-plan/RUBRIC.md && nl -ba 03-pipelines/verify/daylib.py && nl -ba 03-pipelines/verify/decisions.py && nl -ba 03-pipelines/verify/findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       0 03-pipelines/verify/__init__.py
     250 03-pipelines/verify/astra.py
     235 03-pipelines/verify/checklib.py
     192 03-pipelines/verify/cli.py
     179 03-pipelines/verify/codegate.py
     270 03-pipelines/verify/ctx.py
      66 03-pipelines/verify/daylib.py
     318 03-pipelines/verify/decisions.py
     219 03-pipelines/verify/findings.py
     264 03-pipelines/verify/index.py
     245 03-pipelines/verify/runner.py
      71 03-pipelines/verify/vrubric.py
     447 03-pipelines/verify/tests/test_verify.py
     166 01-plan/RUBRIC.md
    2922 total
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
     1	"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2	
     3	`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4	
     5	  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6	  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7	  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8	  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9	                this file lists it so one list shows everything still waiting.
    10	
    11	A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12	checks, fail closed, that the message
    13	  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14	  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15	    file it binds (changing one byte of a bound file voids the record),
    16	  * has the same text hash it had when it was recorded, and
    17	  * comes from a person this record allows (`who`).
    18	The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19	writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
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
   111	        pass
   112	    return out
   113	
   114	
   115	def _people(root: Path) -> dict:
   116	    from gate import identity
   117	    return identity.load(Path(root))
   118	
   119	
   120	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   121	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   122	    from gate import carriers, identity
   123	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   124	    if spec is None:
   125	        return False, "no such record id in this verifier"
   126	    try:
   127	        people = people or _people(root)
   128	    except Exception as exc:
   129	        return False, f"people.json unreadable: {exc}"
   130	    digest = digest_for(root, spec)
   131	    if row.get("digest") != digest:
   132	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   133	    ev = row.get("evidence") or {}
   134	    person = row.get("person")
   135	    if person not in spec["who"]:
   136	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   137	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   138	    if not ok:
   139	        return False, why
   140	    me = identity.person_by_slack(people, str(ev.get("user")))
   141	    if me is None or me["id"] != person:
   142	        return False, "the message author is not the recorded person"
   143	    return True, "re-verified on Slack"
   144	
   145	
   146	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   147	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   148	    root = Path(root)
   149	    log = read_log(root)
   150	    out: dict[str, dict] = {}
   151	    for spec in RECORDS:
   152	        digest = digest_for(root, spec)
   153	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   154	        if not rows:
   155	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   156	            continue
   157	        row = rows[-1]
   158	        if offline:
   159	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   160	            continue
   161	        ok, why = verify_row(root, row, reader)
   162	        if ok:
   163	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   164	        else:
   165	            state = "unverified" if "could not read" in why else "invalid"
   166	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   167	    return out
   168	
   169	
   170	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   171	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   172	    from gate import carriers, identity
   173	    root = Path(root)
   174	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   175	    if spec is None:
   176	        raise ValueError(f"unknown record id {rec_id}")
   177	    people = _people(root)
   178	    reader = reader or carriers.slack_replies
   179	    msgs = reader(channel, thread_ts)
   180	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   181	    if msg is None:
   182	        raise ValueError("that message is not in the thread")
   183	    author = identity.classify(people, "slack_thread", msg)
   184	    if not author.ok:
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
   291	    _write(root, rows)
   292	    return st
   293	
   294	
   295	def card_text(root: Path) -> str:
   296	    st = status(Path(root), offline=True)
   297	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   298	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   299	    for spec in RECORDS:
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/*.py 03-pipelines/verify/tests/test_verify.py 01-plan/RUBRIC.md && nl -ba 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       0 03-pipelines/verify/__init__.py
     250 03-pipelines/verify/astra.py
     235 03-pipelines/verify/checklib.py
     192 03-pipelines/verify/cli.py
     179 03-pipelines/verify/codegate.py
     270 03-pipelines/verify/ctx.py
      66 03-pipelines/verify/daylib.py
     318 03-pipelines/verify/decisions.py
     219 03-pipelines/verify/findings.py
     264 03-pipelines/verify/index.py
     245 03-pipelines/verify/runner.py
      71 03-pipelines/verify/vrubric.py
     447 03-pipelines/verify/tests/test_verify.py
     166 01-plan/RUBRIC.md
    2922 total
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/decisions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2	
     3	`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4	
     5	  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6	  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7	  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8	  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9	                this file lists it so one list shows everything still waiting.
    10	
    11	A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12	checks, fail closed, that the message
    13	  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14	  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15	    file it binds (changing one byte of a bound file voids the record),
    16	  * has the same text hash it had when it was recorded, and
    17	  * comes from a person this record allows (`who`).
    18	The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19	writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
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
   111	        pass
   112	    return out
   113	
   114	
   115	def _people(root: Path) -> dict:
   116	    from gate import identity
   117	    return identity.load(Path(root))
   118	
   119	
   120	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   121	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   122	    from gate import carriers, identity
   123	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   124	    if spec is None:
   125	        return False, "no such record id in this verifier"
   126	    try:
   127	        people = people or _people(root)
   128	    except Exception as exc:
   129	        return False, f"people.json unreadable: {exc}"
   130	    digest = digest_for(root, spec)
   131	    if row.get("digest") != digest:
   132	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   133	    ev = row.get("evidence") or {}
   134	    person = row.get("person")
   135	    if person not in spec["who"]:
   136	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   137	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   138	    if not ok:
   139	        return False, why
   140	    me = identity.person_by_slack(people, str(ev.get("user")))
   141	    if me is None or me["id"] != person:
   142	        return False, "the message author is not the recorded person"
   143	    return True, "re-verified on Slack"
   144	
   145	
   146	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   147	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   148	    root = Path(root)
   149	    log = read_log(root)
   150	    out: dict[str, dict] = {}
   151	    for spec in RECORDS:
   152	        digest = digest_for(root, spec)
   153	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   154	        if not rows:
   155	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   156	            continue
   157	        row = rows[-1]
   158	        if offline:
   159	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   160	            continue
   161	        ok, why = verify_row(root, row, reader)
   162	        if ok:
   163	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   164	        else:
   165	            state = "unverified" if "could not read" in why else "invalid"
   166	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   167	    return out
   168	
   169	
   170	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   171	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   172	    from gate import carriers, identity
   173	    root = Path(root)
   174	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   175	    if spec is None:
   176	        raise ValueError(f"unknown record id {rec_id}")
   177	    people = _people(root)
   178	    reader = reader or carriers.slack_replies
   179	    msgs = reader(channel, thread_ts)
   180	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   181	    if msg is None:
   182	        raise ValueError("that message is not in the thread")
   183	    author = identity.classify(people, "slack_thread", msg)
   184	    if not author.ok:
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
   291	    _write(root, rows)
   292	    return st
   293	
   294	
   295	def card_text(root: Path) -> str:
   296	    st = status(Path(root), offline=True)
   297	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   298	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   299	    for spec in RECORDS:
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/findings.py && nl -ba 03-pipelines/verify/index.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
   191	                    waiting.append(r)
   192	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   193	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   194	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   195	    atomic_write_json(O / "manifest.json", manifest)
   196	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   197	    return check(root)
   198	
   199	
   200	class _Links(HTMLParser):
   201	    def __init__(self):
   202	        super().__init__()
   203	        self.links: list[tuple[str, str | None]] = []
   204	        self.external: list[str] = []
   205	        self.scripts = 0
   206	
   207	    def handle_starttag(self, tag, attrs):
   208	        d = dict(attrs)
   209	        if tag == "script":
   210	            self.scripts += 1
   211	        for k in ("href", "src"):
   212	            v = d.get(k)
   213	            if not v:
   214	                continue
   215	            if v.startswith(("http://", "https://", "//")):
   216	                self.external.append(v)
   217	            elif not v.startswith("#"):
   218	                self.links.append((v, d.get("data-sha256")))
   219	
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

codex
I found two areas that need probes: Day 1 helpers rely on the pack’s own QC entries, and finding status comes from prose in fix notes. I’m checking whether either can produce a wrong pass.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py && nl -ba 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/tests/test_verify.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
   231	        index.build(self.root, phase=1)
   232	        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
   233	        self.assertFalse(index.check(self.root)["ok"])
   234	
   235	    def test_a_deleted_file_fails_the_check(self):
   236	        index.build(self.root, phase=1)
   237	        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
   238	        res = index.check(self.root)
   239	        self.assertFalse(res["ok"])
   240	        self.assertTrue(any("no such file" in b for b in res["bad"]))
   241	
   242	    def test_a_new_unlisted_file_fails_the_check(self):
   243	        index.build(self.root, phase=1)
   244	        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
   245	        self.assertFalse(index.check(self.root)["ok"])
   246	
   247	    def test_digest_moves_with_one_byte_and_not_with_order(self):
   248	        e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   249	        e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   250	        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
   251	        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
   252	
   253	    def test_the_index_files_are_not_part_of_the_digest(self):
   254	        d1 = index.digest_of_outputs(self.root)
   255	        index.build(self.root, phase=1)
   256	        self.assertEqual(d1, index.digest_of_outputs(self.root))
   257	
   258	    def test_evidence_links_resolve_by_relative_path(self):
   259	        self.put("08-audit/findings.jsonl", "{}\n")
   260	        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
   261	        res = index.build(self.root, phase=2)
   262	        self.assertTrue(res["ok"], res)
   263	        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
   264	        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
   265	
   266	
   267	class DecisionTests(Tmp):
   268	    CH, TH = "C0CGC45FS2E", "100.1"
   269	
   270	    def setUp(self):
   271	        super().setUp()
   272	        self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
   273	        self.put("08-audit/findings.jsonl", "{}\n")
   274	        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   275	        self.digest = decisions.digest_for(self.root, spec)
   276	        self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
   277	
   278	    def reader(self, msgs):
   279	        return lambda ch, th: msgs
   280	
   281	    def msg(self, text=None, **kw):
   282	        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
   283	        m.update(kw)
   284	        return m
   285	
   286	    def test_a_real_reply_is_recorded_and_reverified(self):
   287	        rd = self.reader([self.msg()])
   288	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   289	        st = decisions.status(self.root, rd)
   290	        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
   291	
   292	    def test_forgeries_are_refused(self):
   293	        cases = {
   294	            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
   295	            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
   296	            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
   297	            "joined": self.msg(subtype="channel_join"),
   298	        }
   299	        for name, m in cases.items():
   300	            with self.subTest(name):
   301	                with self.assertRaises(ValueError):
   302	                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
   303	        self.assertEqual(decisions.read_log(self.root), [])
   304	
   305	    def test_a_file_changed_after_the_record_voids_it(self):
   306	        rd = self.reader([self.msg()])
   307	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   308	        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
   309	        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
   310	
   311	    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
   312	        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
   313	               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
   314	        decisions._write(self.root, [row])
   315	        st = decisions.status(self.root, self.reader([self.msg()]))
   316	        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
   317	
   318	    def test_a_person_not_allowed_for_the_record_is_refused(self):
   319	        # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   320	        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   321	        dg = decisions.digest_for(self.root, spec)
   322	        with self.assertRaises(ValueError):
   323	            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   324	
   325	    def test_unknown_record_id_is_refused(self):
   326	        with self.assertRaises(ValueError):
   327	            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   328	
   329	
   330	FIXES = """# P99 fixes
   331	
   332	| # | Finding | Verdict | Fix | Evidence |
   333	|---|---|---|---|---|
   334	| B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   335	| B2 | A wrong claim | False (BLOCK) | none | none |
   336	| B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   337	| W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   338	"""
   339	
   340	
   341	class FindingsTests(Tmp):
   342	    def test_parse_fixes_reads_severity_and_status(self):
   343	        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   344	        self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   345	        self.assertEqual(rows["P99-B1"]["status"], "fixed")
   346	        self.assertEqual(rows["P99-B2"]["status"], "false")
   347	        self.assertEqual(rows["P99-B3"]["status"], "partial")
   348	        self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   349	        self.assertIn("|", rows["P99-W1"]["title"])
   350	
   351	    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   352	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   353	                {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   354	                {"id": "e", "severity": "WARN", "status": "open"}]
   355	        s = findings.summary(rows)
   356	        self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   357	        self.assertEqual(s["tracked_block"], ["c"])
   358	
   359	    def test_a_later_row_supersedes_an_earlier_one(self):
   360	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   361	        self.assertEqual(findings.summary(rows)["open_block"], [])
   362	
   363	    def test_review_row_needs_model_sandbox_exit_and_answer(self):
   364	        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   365	        self.put("08-audit/reviews/P50-sol.exit", "0\n")
   366	        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   367	        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   368	        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   369	        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   370	        self.put("08-audit/reviews/P52-sol.exit", "0\n")
   371	        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   372	
   373	    def test_rerun_bullets_become_open_findings(self):
   374	        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   375	        rows = findings.parse_rerun(self.root, "P11")
   376	        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   377	
   378	    def test_tracked_blocks_name_real_rubric_rows(self):
   379	        ids = {r.id for r in vrubric.load(REAL_ROOT)}
   380	        for k, v in findings.TRACKED.items():
   381	            self.assertTrue(set(v) <= ids, k)
   382	
   383	
   384	class AstraTests(Tmp):
   385	    def test_parse_answer_and_independence(self):
   386	        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   387	        self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   388	        self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   389	        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   390	        self.assertEqual(len(astra.independence(tx)), 1)
   391	        self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   392	
   393	    def rows(self):
   394	        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   395	
   396	    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   397	        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   398	        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   399	        c = astra.compare(res, data, self.rows())
   400	        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   401	        self.assertEqual((c["code"], c["astra"]), (5, 0))
   402	
   403	    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   404	        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   405	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   406	        c = astra.compare(res, data, self.rows())
   407	        self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   408	
   409	    def test_a_difference_without_a_code_reason_is_unexplained(self):
   410	        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   411	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   412	        c = astra.compare(res, data, self.rows()[:2])
   413	        self.assertEqual(c["unexplained"], ["A1"])
   414	
   415	    def test_a_waiting_row_is_explained_by_the_person(self):
   416	        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   417	        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   418	        c = astra.compare(res, data, self.rows()[:1])
   419	        self.assertEqual(c["unexplained"], [])
   420	        self.assertIn("Meagan", c["differences"][0]["why_code"])
   421	
   422	    def test_a_code_gate_zero_is_explained_by_the_gate(self):
   423	        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
   424	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
   425	        c = astra.compare(res, data, self.rows()[:1])
   426	        self.assertIn("CODE gate", c["differences"][0]["why_code"])
   427	
   428	    def test_read_returns_none_for_a_missing_scorecard(self):
   429	        self.assertIsNone(astra.read(self.root))
   430	        self.put(astra.OUT, "# x\n\n```json\n{\"schema\": \"astra-v1\"}\n```\n")
   431	        self.assertEqual(astra.read(self.root)["schema"], "astra-v1")
   432	
   433	
   434	class ClearTests(Tmp):
   435	    def test_clear_outputs_deletes_only_verifier_outputs(self):
   436	        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
   437	                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
   438	            self.put(rel, "{}")
   439	        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
   440	        keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
   441	        gone = runner.clear_outputs(self.root)
   442	        self.assertEqual(len(gone), 5)
   443	        self.assertTrue(keep.is_file() and keep2.is_file())
   444	
   445	
   446	if __name__ == "__main__":
   447	    unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/D1.py && nl -ba 08-audit/checks/D2.py && nl -ba 08-audit/checks/D3.py && nl -ba 08-audit/checks/D4.py && nl -ba 08-audit/checks/D5.py && nl -ba 08-audit/checks/D6.py && nl -ba 08-audit/checks/D8.py && nl -ba 08-audit/checks/HG9.py && nl -ba 08-audit/checks/HG8.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged."""
     2	from verify import daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    vs = daylib.versions(ctx)
     8	    parts.append(("Day 1 has v1, v2 and v3 pack folders", vs[:3] == ["v1", "v2", "v3"], str(vs)))
     9	    for v in vs:
    10	        parts.extend(daylib.container_parts(ctx, v))
    11	        parts.append(daylib.qc_part(ctx, v, "D1"))
    12	    return ctx.all_of(parts)
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of v1, then the pack's own qc.json entries and the other versions' entries."""
     3	import difflib
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	
     9	def silences(lines):
    10	    out, start = [], None
    11	    for ln in lines:
    12	        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
    13	        if m:
    14	            start = float(m.group(1))
    15	        m = re.search(r"silence_end:\s*([\d.]+)", ln)
    16	        if m and start is not None:
    17	            out.append((start, float(m.group(1))))
    18	            start = None
    19	    return out
    20	
    21	
    22	def run(ctx):
    23	    parts = []
    24	    f = daylib.rel("v1", "final-9x16.mp4")
    25	    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
    26	    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
    27	    last_word = float(edl.get("last_word_e", 0) or 0)
    28	    cuts = [c["out_t"] for c in edl.get("cuts", [])]
    29	
    30	    def mean_db(extra):
    31	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    32	        m = re.search(r"mean_volume:\s*(-?[\d.]+)", c.out)
    33	        return float(m.group(1)) if m else None
    34	
    35	    whole = mean_db([])
    36	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    37	    loud = [t for t, v in levels.items() if v is None or whole is None or v > whole - 30]
    38	    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    39	                  f"file mean {whole} dB; cut levels {levels}; too loud at {loud}"))
    40	    longest = max([b - a for a, b in sil if a < last_word] or [0])
    41	    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
    42	    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    43	                  all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    44	    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    45	    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
    46	    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    47	    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
    48	    segs = edl.get("segments", [])
    49	    texts = [" ".join(w["w"] for w in s.get("words", [])).lower() for s in segs]
    50	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    51	    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
    52	    for v in daylib.versions(ctx):
    53	        parts.append(daylib.qc_part(ctx, v, "D2"))
    54	    return ctx.all_of(parts)
     1	"""D3: captions. Re-checks the VTT against the edited word list (WER), cue sanity, coverage of the last sentence, and line count;
     2	timing, safe zone, font and contrast come from qc.json entries that are bound to the final's SHA-256."""
     3	import re
     4	
     5	from verify import checklib, daylib
     6	
     7	
     8	def ts(s):
     9	    h, m, sec = s.split(":")
    10	    return int(h) * 3600 + int(m) * 60 + float(sec)
    11	
    12	
    13	def cues(text):
    14	    out = []
    15	    for blk in re.split(r"\n\s*\n", text.strip()):
    16	        lines = [l for l in blk.splitlines() if l.strip()]
    17	        for i, l in enumerate(lines):
    18	            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
    19	            if m:
    20	                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
    21	                break
    22	    return out
    23	
    24	
    25	def wer(ref, hyp):
    26	    d = list(range(len(hyp) + 1))
    27	    for i, r in enumerate(ref, 1):
    28	        prev, d[0] = d[0], i
    29	        for j, h in enumerate(hyp, 1):
    30	            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    31	            prev, d[j] = d[j], cur
    32	    return d[len(hyp)] / max(1, len(ref))
    33	
    34	
    35	def norm(s):
    36	    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    37	
    38	
    39	def run(ctx):
    40	    parts = []
    41	    for v in daylib.versions(ctx):
    42	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    43	        cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
    44	        ref = [w for s in edl.get("segments", []) for w in norm(" ".join(x["w"] for x in s.get("words", [])))]
    45	        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    46	        e = wer(ref, hyp)
    47	        parts.append((f"{v} caption words against the edited word list: WER 2% or less", bool(ref) and e <= 0.02, f"{e:.3%} over {len(ref)} words, {len(cs)} cues"))
    48	        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
    49	        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
    50	        last = float(edl.get("last_word_e", 0) or 0)
    51	        parts.append((f"{v} the last spoken sentence is covered", bool(cs) and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last, f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}"))
    52	        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
    53	        parts.append(daylib.qc_part(ctx, v, "D3"))
    54	    q = daylib.qc_for(ctx, "v1")
    55	    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    56	    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    57	    return ctx.all_of(parts)
     1	"""D4: the first seconds and the ending, read from the render with this check's own tools.
     2	ffmpeg pulls the frames, tesseract reads them (fuzzy word match: the type is a display serif over a busy terminal), ffmpeg silencedetect finds the first sound.
     3	Then the pack's qc.json D4 entries (which include the Jev first-frame judge) must pass and describe the bytes on disk."""
     4	import difflib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	BEG = re.compile(r"\b(follow|subscribe|like (and|&)|smash|share (this|if)|comment below|link in bio|hit the)\b", re.I)
    11	HOOK_CROP = "crop=1080:1000:0:480,format=gray,negate"
    12	
    13	
    14	def words(s):
    15	    return re.findall(r"[a-z0-9']+", s.lower())
    16	
    17	
    18	def matched(want, got_text):
    19	    got = words(got_text)
    20	    hit = 0
    21	    for w in want:
    22	        if any(difflib.SequenceMatcher(None, w, g).ratio() >= 0.8 for g in got):
    23	            hit += 1
    24	    return hit
    25	
    26	
    27	def ocr(ctx, tmp, f, at, vf, psm, tag, end=False):
    28	    png = tmp / f"{tag}.png"
    29	    seek = ["-sseof", f"-{at}"] if end else ["-ss", f"{at}"]
    30	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
    31	    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
    32	    return c.out if c.ok else ""
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    tmp = checklib.tempdir("d4-")
    38	    try:
    39	        v1 = "v1"
    40	        f = daylib.rel(v1, "final-9x16.mp4")
    41	        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
    42	        hw = words(hook)
    43	        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
    44	        seen = {}
    45	        for t in (0.5, 1.0, 1.5):
    46	            seen[t] = matched(hw, ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"h{t}"))
    47	        need = max(3, (len(hw) * 2 + 2) // 3)
    48	        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
    49	        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
    50	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
    51	        m = re.search(r"silence_start: 0\b.*?\n.*?silence_end:\s*([\d.]+)", c.out, re.S)
    52	        onset = float(m.group(1)) if m else 0.0
    53	        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
    54	                      onset <= 0.4 and float(edl.get("first_word_s", 9)) <= 0.4, f"sound from {onset:.3f} s; edl first word {edl.get('first_word_s')}"))
    55	        crop = "crop=170:50:132:300,scale=1020:-1,format=gray"
    56	        day = {t: ocr(ctx, tmp, f, t, crop, 7, f"dc{t}") + " " + ocr(ctx, tmp, f, t, crop + ",negate", 7, f"dn{t}") for t in (2.5, 5.0, 10.0, 15.0)}
    57	        got = [t for t, x in day.items() if re.search(r"\bDAY\b", x, re.I)]
    58	        parts.append(("the day label ('DAY 01') is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3, f"read at {got}"))
    59	        # ending
    60	        lastv = []
    61	        for t in (0.2, 0.4):
    62	            lastv.append(ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"e{t}", end=True))
    63	        q = words("What should we build next")
    64	        hits = max(matched(q, x) for x in lastv)
    65	        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
    66	        last_text = " ".join(l for l in vtt.strip().splitlines()[-3:] if "-->" not in l)
    67	        parts.append(("the closing frames show a question (OCR matches 4 of 5 words of the ending line)", hits >= 4, f"{hits} of {len(q)} words in the last 0.4 s"))
    68	        parts.append(("the last caption cue ends the question with a question mark", "?" in last_text, last_text.strip()[-60:]))
    69	        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
    70	        b = BEG.search(txt)
    71	        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
    72	        # first frame
    73	        png = tmp / "f0.png"
    74	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
    75	        mm = re.search(r"YAVG=([\d.]+)", c.out)
    76	        y = float(mm.group(1)) if mm else 0.0
    77	        parts.append(("the first frame is not black (mean luma 8 or more) and not a blank card", y >= 8, f"mean luma {y}"))
    78	        cs = ctx.text(daylib.rel(v1, "cut-sheet.md"))
    79	        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and hw[0] in cs.lower() and "build next" in cs.lower(), f"{len(cs)} chars"))
    80	        for v in daylib.versions(ctx):
    81	            parts.append(daylib.qc_part(ctx, v, "D4"))
    82	        qc = daylib.qc_for(ctx, v1)
    83	        jev = [x for x in checklib.qc_checks(qc, "D4") if x.get("id") == "hook.first_frame"]
    84	        parts.append(("the Jev first-frame judge ran and passed (hook.first_frame in qc.json)", bool(jev) and all(x.get("pass") for x in jev), str(jev[0].get("value")) if jev else "no entry"))
    85	    finally:
    86	        checklib.rmtree(tmp)
    87	    return ctx.all_of(parts)
     1	"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
     2	from verify import checklib, daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    for v in daylib.versions(ctx):
     8	        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
     9	        if not m:
    10	            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
    11	            continue
    12	        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
    13	        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
    14	        parts.append(daylib.qc_part(ctx, v, "D5"))
    15	    return ctx.all_of(parts)
     1	"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
     2	coverage and Jev scan, this check's own 1 fps OCR over the final with its own secret patterns, and a replay of the planted secret frame
     3	(caught unmasked, clean masked). Human half: a person's approval of the exact final bytes ("I looked for anything private") in the gate ledger."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{6,}|\bAKIA[0-9A-Z]{12,}|\bxox[abprs]-[A-Za-z0-9\-]{6,}|\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"
    10	                    r"|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S{12,}|[\w.+-]+@[\w-]+\.(?:com|net|org|io|co)\b")
    11	
    12	
    13	def ocr_png(ctx, png, vf_png, psm=6):
    14	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
    15	    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
    16	    return c.out if c.ok else ""
    17	
    18	
    19	def run(ctx):
    20	    parts = []
    21	    for v in daylib.versions(ctx):
    22	        qc = daylib.qc_for(ctx, v)
    23	        ents = checklib.qc_checks(qc, "D6")
    24	        bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
    25	        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    26	        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
    27	        r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
    28	        parts.append((f"{v} redactions.json: no unmasked hit, every frame OCR'd, Jev scan ok",
    29	                      r.get("unmasked_hits") == 0 and r.get("jev_ok") is True and r.get("ocr_frames", 0) >= r.get("frames_expected", 1) and not r.get("pending_masks"),
    30	                      f"unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')}, jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
    31	    tmp = checklib.tempdir("d6-")
    32	    try:
    33	        f = daylib.rel("v1", "final-9x16.mp4")
    34	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
    35	        frames = sorted(tmp.glob("f*.png"))
    36	        hits = []
    37	        for i, p in enumerate(frames):
    38	            t = ocr_png(ctx, p, tmp / f"x{i}.png", 11)
    39	            m = SECRET.search(t)
    40	            if m:
    41	                hits.append(f"{i + 1}s:{m.group(0)[:6]}...")
    42	        parts.append(("own OCR of v1 at 1 fps with this check's secret, token and email patterns finds nothing", len(frames) >= 20 and not hits, f"{len(frames)} frames; hits {hits[:4]}"))
    43	        un = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png"), tmp / "su.png")
    44	        ma = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png"), tmp / "sm.png")
    45	        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked", bool(SECRET.search(un)) and not SECRET.search(ma), f"unmasked hit {bool(SECRET.search(un))}, masked hit {bool(SECRET.search(ma))}"))
    46	    finally:
    47	        checklib.rmtree(tmp)
    48	    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
    49	    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
    50	    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
    51	    ho = ctx.json("07-outputs/acceptance-01/day01/human-open.json", {}) or {}
    52	    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
    53	    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
    54	    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
    55	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
     1	"""D8 (CMD plus HUMAN): the review pack. Machine half: every pack file present and re-hashed to its manifest, review.html is offline and complete
     2	(sections, 9 rules, cut replay, IG and TikTok overlays, restore box, local links resolve), v2 and v3 are real new versions with v1 intact,
     3	the v1 approval cannot carry to v2, a killed render replays to one file, and the cut pipeline tests pass.
     4	Human half: the timed 90 s test by a person who did not build the pack."""
     5	import json
     6	import re
     7	
     8	from verify import checklib, daylib
     9	
    10	PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
    11	        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
    12	SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    vs = daylib.versions(ctx)
    18	    for v in vs:
    19	        miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    20	        man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    21	        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
    22	        parts.append((f"{v} pack holds every SPEC 3.4 P4 file and every manifest output re-hashes", not miss and bool(man.get("outputs")) and not drift,
    23	                      f"missing {miss}; changed since manifest {drift}; {len(man.get('outputs', []))} outputs"))
    24	        pc = ctx.text(daylib.rel(v, "post-checklist.md"))
    25	        ai = bool(man.get("ai_generated"))
    26	        parts.append((f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in pc, f"ai_generated {ai}"))
    27	    # review.html
    28	    for v in vs[:1]:
    29	        t = ctx.text(daylib.rel(v, "review.html"))
    30	        ext = [u for u in re.findall(r"""(?:src|href)=["'](https?://[^"']+)""", t)] + re.findall(r"@import\s+url\(\s*['\"]?https?://[^)]+", t) + re.findall(r"""<script[^>]+src=["']https?://""", t)
    31	        loc = sorted({u for u in re.findall(r"""(?:src|href)=["']([^"'#:]+)["']""", t)})
    32	        gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    33	        ids = set(re.findall(r'id="([^"]+)"', t))
    34	        parts.append((f"{v} review.html is offline: no external script, stylesheet, image or media, and every local link resolves", bool(t) and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    35	        parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)", not (set(SECTIONS) - ids), f"missing {sorted(set(SECTIONS) - ids)}"))
    36	        mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S)
    37	        try:
    38	            data = json.loads(mm.group(1)) if mm else {}
    39	        except ValueError:
    40	            data = {}
    41	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    42	        parts.append((f"{v} review.html lists nine rules and every cut of edl.json, each replayable 2 s either side",
    43	                      len(data.get("rules", [])) == 9 and len(data.get("cuts", [])) == len(edl.get("cuts", [])) > 0 and "replay 2 s either side" in t and "replayCut" in t,
    44	                      f"{len(data.get('rules', []))} rules; {len(data.get('cuts', []))} cuts vs edl {len(edl.get('cuts', []))}"))
    45	        parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
    46	                      "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")), f"zones {list((data.get('zones') or {}))}"))
    47	        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
    48	                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
    49	    # change requests
    50	    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    51	    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    52	    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    53	    parts.append(("a change request made v2 in 10 minutes or less and v1 is byte-for-byte intact (manifest hash on record equals the file now)",
    54	                  c2.get("wall_s", 9e9) <= 600 and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True,
    55	                  f"wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"))
    56	    parts.append(("a one-caption change made v3 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact",
    57	                  c3.get("wall_s", 9e9) <= 300 and c3.get("v2_manifest_sha256") == m3 and c3.get("v1_manifest_sha256") == m2 and c3.get("v1_unchanged") is True and bool(c3.get("resolved")),
    58	                  f"wall {c3.get('wall_s')} s; {len(c3.get('resolved', []))} resolved; hashes {c3.get('v1_manifest_sha256') == m2}/{c3.get('v2_manifest_sha256') == m3}"))
    59	    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    60	    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    61	    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
    62	    steps = ad.get("steps", [])
    63	    parts.append(("approval demo on record: v1 approved by a person, then the same approval refused for v2 and for any changed field",
    64	                  len(steps) >= 2 and steps[0].get("allowed") is True and all(s.get("allowed") is False for s in steps[1:3]) and ad.get("digests_differ") is True,
    65	                  f"allowed {[s.get('allowed') for s in steps]}"))
    66	    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    67	    rp, ak = rt.get("replay", {}), rt.get("after_kill", {})
    68	    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
    69	                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
    70	                  and rp.get("decodes") is True and (rt.get("edl_replay") or {}).get("identical_edl") is True and (rt.get("edl_replay") or {}).get("model_calls") == 0,
    71	                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {(rt.get('edl_replay') or {}).get('identical_edl')}"))
    72	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
    73	    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/codegate.py && nl -ba 03-pipelines/verify/cli.py && nl -ba 03-pipelines/gate/carriers.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     1	"""engine verify: score the rubric from bytes.
     2	
     3	    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
     4	                                                score.json and scorecard.md, exit 0 only at 98 with every gate green
     5	    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
     6	                                                one line to #agent-alerts when the score drops
     7	    engine verify B2 HG4                        run named checks; the record is written, the score is not
     8	    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
     9	    engine verify findings [--compile]
    10	    engine verify index [--check]
    11	    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    12	    engine verify status                        print the last score
    13	"""
    14	from __future__ import annotations
    15	
    16	import argparse
    17	import json
    18	import shutil
    19	import sys
    20	from pathlib import Path
    21	
    22	SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
    23	WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
    24	
    25	
    26	def _root() -> Path:
    27	    from _lib.paths import engine_root
    28	    return Path(engine_root())
    29	
    30	
    31	def _print_totals(doc: dict, say=print) -> None:
    32	    t = doc["totals"]
    33	    say("")
    34	    say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
    35	        f"open BLOCK findings {len(t['open_block_findings'])}")
    36	    say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    37	    if t["failed_rows"]:
    38	        say("failed rows: " + ", ".join(t["failed_rows"]))
    39	    if t["waiting_on_person"]:
    40	        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    41	    red = [g for g, v in t["gates"].items() if not v["green"]]
    42	    if red:
    43	        say("red gates: " + ", ".join(red))
    44	
    45	
    46	def _nightly(root: Path, doc: dict) -> None:
    47	    from datetime import datetime, timezone
    48	    from _lib.atomic import atomic_write_json
    49	    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    50	    d = root / "08-audit" / "verify" / day
    51	    d.mkdir(parents=True, exist_ok=True)
    52	    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    53	    last = None
    54	    if prev and (prev[-1] / "score.json").is_file():
    55	        try:
    56	            last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
    57	        except (ValueError, KeyError):
    58	            last = None
    59	    atomic_write_json(d / "score.json", doc)
    60	    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    61	    if src.is_file():
    62	        shutil.copyfile(src, d / "scorecard.md")
    63	    t = doc["totals"]
    64	    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    65	    if drop or (not t["pass"] and last is None):
    66	        from ops import alert
    67	        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    68	        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    69	        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    70	               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    71	               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    72	        alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    73	
    74	
    75	def _run(args, root: Path) -> int:
    76	    from verify import runner
    77	    only = [i.upper() for i in args.ids] or None
    78	    if args.run and args.run != "acceptance-01":
    79	        print(f"engine verify: unknown run {args.run!r}; the only run is acceptance-01", file=sys.stderr)
    80	        return 2
    81	    if not args.all and not only:
    82	        print(__doc__)
    83	        return 2
    84	    if args.all and only:
    85	        only = None
    86	    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
    87	    _print_totals(doc)
    88	    if args.json:
    89	        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    90	    if args.all and not args.run:
    91	        _nightly(root, doc)
    92	    return rc
    93	
    94	
    95	def _decisions(args, root: Path) -> int:
    96	    from verify import decisions
    97	    if args.post_card:
    98	        decisions.refresh(root, offline=True)
    99	        row = decisions.post_card(root)
   100	        print(f"card posted to {row['channel']} ts {row['ts']}")
   101	        return 0
   102	    if args.ingest:
   103	        done = decisions.ingest(root)
   104	        print("recorded: " + (", ".join(done) or "none"))
   105	    if args.record:
   106	        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
   107	        print(f"recorded {row['id']} by {row['person']}")
   108	    st = decisions.refresh(root, offline=args.offline)
   109	    for k, v in st.items():
   110	        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   111	    return 0
   112	
   113	
   114	def _findings(args, root: Path) -> int:
   115	    from verify import findings
   116	    if args.compile:
   117	        rows = findings.compile_findings(root)
   118	        findings.write(root, rows)
   119	    s = findings.summary(findings.read(root))
   120	    print(json.dumps(s, indent=2, sort_keys=True))
   121	    return 0 if not s["open_block"] else 1
   122	
   123	
   124	def _index(args, root: Path, check_only: bool) -> int:
   125	    from verify import index
   126	    res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   127	    print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   128	    return 0 if res["ok"] else 1
   129	
   130	
   131	def _astra(args, root: Path) -> int:
   132	    from verify import astra
   133	    if args.assemble:
   134	        from verify import index, vrubric
   135	        rows = vrubric.load(root)
   136	        return astra.assemble(root, rows, index.digest_of_outputs(root))
   137	    return astra.run(root, only=args.only or None, parallel=args.parallel)
   138	
   139	
   140	def _status(root: Path) -> int:
   141	    p = root / "08-audit" / "acceptance-01" / "score.json"
   142	    if not p.is_file():
   143	        print("no score yet: run `engine verify --run acceptance-01 --all`")
   144	        return 1
   145	    doc = json.loads(p.read_text(encoding="utf-8"))
   146	    print(f"run {doc['run_id']} finished {doc['finished_at']}")
   147	    _print_totals(doc)
   148	    return 0 if doc["totals"]["pass"] else 1
   149	
   150	
   151	def _main(args) -> int:
   152	    root = _root()
   153	    word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
   154	    if word == "decisions":
   155	        return _decisions(args, root)
   156	    if word == "findings":
   157	        return _findings(args, root)
   158	    if word in ("index", "index-check"):
   159	        return _index(args, root, word == "index-check")
   160	    if word == "astra":
   161	        return _astra(args, root)
   162	    if word == "status":
   163	        return _status(root)
   164	    if word == "rubric":
   165	        from verify import vrubric
   166	        for r in vrubric.load(root):
   167	            print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
   168	        return 0
   169	    return _run(args, root)
   170	
   171	
   172	def register(parser) -> None:
   173	    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
   174	    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
   175	    parser.add_argument("--all", action="store_true", help="every row and hard gate")
   176	    parser.add_argument("--json", action="store_true", help="print the totals as JSON")
   177	    parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
   178	    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
   179	    g = parser.add_argument_group("decisions")
   180	    g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
   181	    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
   182	    g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
   183	    g.add_argument("--channel", default="C0CGC45FS2E")
   184	    g.add_argument("--thread-ts")
   185	    g.add_argument("--ts")
   186	    g2 = parser.add_argument_group("findings / index / astra")
   187	    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
   188	    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
   189	    g2.add_argument("--only", nargs="*", help="astra: section names")
   190	    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
   191	    g2.add_argument("--parallel", type=int, default=4)
   192	    parser.set_defaults(func=_main)
     1	"""Carrier access: read Slack thread replies (read only) and re-verify a stored decision against Slack.
     2	
     3	The bot token comes from ZS Vault through `zsvault run`; this module never sees or prints it. Tests inject a
     4	`reader` function, so nothing here needs the network to be tested.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import os
    10	import subprocess
    11	import sys
    12	from pathlib import Path
    13	from typing import Callable
    14	
    15	from _lib import envsafe
    16	from _lib.hashing import sha256_bytes
    17	
    18	from . import identity
    19	
    20	HELPER = Path(__file__).with_name("slack_read.py")
    21	VAULT_ID = "slack_zs_agents_bot"
    22	Reader = Callable[[str, str], "list[dict]"]
    23	
    24	
    25	class CarrierError(RuntimeError):
    26	    pass
    27	
    28	
    29	_CHILD_KEEP = ("HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "LC_CTYPE", "TMPDIR", "TERM", "SHELL", "TZ")
    30	
    31	
    32	def child_env() -> dict:
    33	    """Environment for every subprocess P02 starts. It is an allow-list, not a filter: only the variables
    34	    `zsvault` and the helpers need to run (HOME, locale, TMPDIR), a fixed PATH and the engine's quiet flags.
    35	    No posting token, billed API key, proxy or vendor key from the parent survives. The one credential a child
    36	    needs (the Slack bot token) is injected by `zsvault run` inside the child; it is never in this environment."""
    37	    parent = {k: v for k, v in os.environ.items() if k in _CHILD_KEEP}
    38	    parent["PATH"] = f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
    39	    parent.update(envsafe.QUIET_ENV)
    40	    clean, _report = envsafe.clean_env(parent)       # belt and braces: the sanitiser sees the result too
    41	    return clean
    42	
    43	
    44	def _run_helper(*args: str) -> dict:
    45	    env = child_env()
    46	    cmd = ["zsvault", "run", "--env", f"SLACK_TOKEN={VAULT_ID}", "--", sys.executable, str(HELPER), *args]
    47	    try:
    48	        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
    49	    except (OSError, subprocess.TimeoutExpired) as exc:
    50	        raise CarrierError(f"slack helper did not run: {exc}") from exc
    51	    try:
    52	        body = json.loads(p.stdout.strip().splitlines()[-1])
    53	    except (ValueError, IndexError):
    54	        raise CarrierError(f"slack helper gave no JSON (exit {p.returncode})") from None
    55	    if not body.get("ok"):
    56	        raise CarrierError(f"slack refused: {body.get('error')} {body.get('needed') or ''}".strip())
    57	    return body
    58	
    59	
    60	def slack_replies(channel: str, thread_ts: str) -> list[dict]:
    61	    """The root message and every reply of one thread, as Slack returns them."""
    62	    return _run_helper("replies", channel, thread_ts)["messages"]
    63	
    64	
    65	def slack_whoami() -> dict:
    66	    return _run_helper("whoami")
    67	
    68	
    69	def live_verifier(people: dict, evidence: dict) -> tuple[bool, str]:
    70	    """The verifier the gate uses on the live store. It looks up `slack_replies` at call time."""
    71	    return verify_slack_evidence(people, evidence, reader=slack_replies)
    72	
    73	
    74	def verify_slack_evidence(people: dict, evidence: dict, reader: Reader | None = None) -> tuple[bool, str]:
    75	    """Fetch the decision message again and confirm it is still an unedited human reply with the same text,
    76	    that it still reads `approve <digest short>`, and that no later human `reject` or `revoke` for the same
    77	    digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).
    78	
    79	    `evidence["expect"]` (set by the gate) carries the digest short the approval must name."""
    80	    reader = reader or slack_replies
    81	    try:
    82	        ch, thread, ts = evidence["channel"], evidence["thread_ts"], evidence["ts"]
    83	    except KeyError as exc:
    84	        return False, f"evidence is missing {exc}"
    85	    try:
    86	        msgs = reader(ch, thread)
    87	    except Exception as exc:
    88	        return False, f"could not read the thread from Slack: {exc}"
    89	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    90	    if msg is None:
    91	        return False, "the decision message is no longer in the thread (deleted?)"
    92	    author = identity.classify(people, "slack_thread", msg)
    93	    if not author.ok:
    94	        return False, author.reason
    95	    if msg.get("user") != evidence.get("user"):
    96	        return False, "the message author changed"
    97	    if sha256_bytes(str(msg.get("text", "")).encode("utf-8")) != evidence.get("text_sha256"):
    98	        return False, "the message text changed"
    99	    want = (evidence.get("expect") or {}).get("short")
   100	    if want is not None:
   101	        parsed = identity.parse_decision(msg.get("text"))
   102	        if parsed is None or parsed != ("approve", want):
   103	            return False, f"the message in the thread does not read 'approve {want}' (it is not an approval of this digest)"
   104	        try:
   105	            at = float(ts)
   106	            for m in msgs:
   107	                if float(m.get("ts", 0)) <= at:
   108	                    continue
   109	                later = identity.parse_decision(m.get("text"))
   110	                if later and later[0] in ("reject", "revoke") and later[1] == want and \
   111	                        identity.classify(people, "slack_thread", m).ok:
   112	                    return False, f"a later {later[0]} for {want} is in the thread (ts {m.get('ts')}): run `engine gate ingest`"
   113	        except (TypeError, ValueError):
   114	            return False, "a message in the thread has no usable timestamp"
   115	    return True, "decision message re-verified on Slack"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'qc_part|human_tick_pending|findings\\.|decisions\\.|index\\.|engine\\(|def check|def run' 08-audit/checks/{H2,I3,G1,I4,E2}.py 03-pipelines/product/cli.py 03-pipelines/product/gates.py 03-pipelines/product/*.py && rg -n '"'^'"\\|.*(Real|REAL|CONFIRMED|Partly|PART|False|False|fixed|FIXED)|"'^B[0-9]|''^- (BLOCK|WARN|NIT)|''^tokens used|''^codex|''^model:|''^sandbox:'"' 08-audit/reviews/{P01,P02,P03,P04,P05,P06,P07,P08,P09,P10,P11,P12}-fixes.md 08-audit/checks/reviews/transcripts/P11-sol.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
rg: 03-pipelines/product/gates.py: No such file or directory (os error 2)
03-pipelines/product/checks.py:352:    (proj / "index.html").write_text(PLANTED_HTML)
03-pipelines/product/capture.py:95:def check_destination(url: str) -> str:
03-pipelines/product/capture.py:160:def run(out_dir: Path | None = None, url: str | None = None, hyperframes: bool = True) -> dict:
03-pipelines/product/capture.py:296:    (dest / "index.html").write_text(html)
03-pipelines/product/capture.py:298:    return dest / "index.html"
03-pipelines/product/render.py:49:    (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
03-pipelines/product/qc.py:203:def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
03-pipelines/product/procs.py:64:def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
03-pipelines/product/procs.py:83:def run_bytes(argv, **kw):
03-pipelines/product/revise.py:118:def run(note: str | Path | None = None, *, force: bool = False) -> dict:
08-audit/checks/H2.py:16:def run(ctx):
08-audit/checks/E2.py:15:def run(ctx):
08-audit/checks/E2.py:89:    tv = ctx.engine("product", "tick", "verify")
08-audit/checks/I4.py:12:def run(ctx):
03-pipelines/product/jevcheck.py:122:def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
08-audit/checks/G1.py:49:def run(ctx):
08-audit/checks/G1.py:63:        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"))
08-audit/checks/G1.py:96:        html = ctx.text(ctx.rel(d / "index.html"))
08-audit/checks/G1.py:98:            pbad.append(f"{d.name}: JSON-LD not in index.html")
08-audit/checks/G1.py:101:    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))
08-audit/checks/I3.py:10:def run(ctx):
08-audit/checks/I3.py:12:    recs = {r["id"]: r for r in decisions.RECORDS}
08-audit/checks/I3.py:20:    digest = decisions.digest_for(root, spec)
08-audit/checks/I3.py:27:        d = decisions.digest_for(root, rec)
08-audit/checks/I3.py:29:                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
08-audit/checks/I3.py:38:        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
08-audit/checks/I3.py:39:        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
08-audit/checks/I3.py:40:        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
08-audit/checks/I3.py:41:        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
08-audit/checks/I3.py:42:        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
08-audit/checks/I3.py:43:        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
08-audit/checks/I3.py:44:        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
08-audit/checks/I3.py:45:        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/I3.py && nl -ba 08-audit/checks/G1.py && nl -ba 03-pipelines/product/qc.py | sed -n '195,300p' && rg -n '"'^'"\\|.*(Real|REAL|CONFIRMED|Partly|PART|False|fixed|FIXED)|"'^B[0-9]|''^- (BLOCK|WARN|NIT)|''^tokens used|''^codex|''^model:|''^sandbox:'"' 08-audit/reviews/P{01,02,03,04,05,06,07,08,09,10,11,12}-fixes.md 08-audit/checks/reviews/transcripts/P11-sol.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""I3 (HUMAN): a person's 'would post as is' record for each example type. The machine half checks that the four records exist with the right people and
     2	bytes, that the film, pages and emails the person must judge exist, and runs a forgery test on the record verifier: a genuine-shaped reply is accepted
     3	(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
     4	from verify import checklib, decisions
     5	from _lib.hashing import sha256_bytes
     6	
     7	O = "07-outputs/acceptance-01"
     8	
     9	
    10	def run(ctx):
    11	    parts = []
    12	    recs = {r["id"]: r for r in decisions.RECORDS}
    13	    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-aeo": {"meagan"}, "I3-email": {"devin"}}
    14	    miss = [i for i, w in need.items() if i not in recs or set(recs[i]["who"]) != w]
    15	    parts.append(("the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by Meagan, email by Devin", not miss, f"missing or wrong people {miss}"))
    16	    gone = [f for i in need for f in recs.get(i, {}).get("files", []) if not ctx.exists(f)]
    17	    parts.append(("every file a person must judge exists: the Day 1 film, the product film, the AEO pages note and the email note", not gone, f"missing {sorted(set(gone))}"))
    18	    root = ctx.root
    19	    spec = recs["I3-video-devin"]
    20	    digest = decisions.digest_for(root, spec)
    21	    from gate import identity
    22	    people = identity.load(root)
    23	    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    24	    ts = "1700000001.000100"
    25	
    26	    def row(rec_id, rec, **ev):
    27	        d = decisions.digest_for(root, rec)
    28	        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
    29	                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
    30	                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}
    31	
    32	    def reader(**over):
    33	        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
    34	        msg.update(over)
    35	        return lambda ch, th: [msg]
    36	
    37	    cases = {
    38	        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
    39	        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
    40	        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
    41	        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
    42	        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
    43	        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
    44	        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
    45	        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    46	    }
    47	    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    48	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
    49	    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
     1	"""G1 (CMD plus PANEL plus HUMAN): AEO tracker and pages. Recomputes the 2026-11-19 baseline from the raw browser captures with this check's own
     2	strict hostname rule, reads the pages' markdown, JSON-LD and evidence itself, re-finds every evidence quote in its snapshot, reads the Sol and Jev
     3	claim verdicts, runs lint and the local preview check, reads the blind text panel, and waits for the person's claim ticks."""
     4	import json
     5	import re
     6	from urllib.parse import urlsplit
     7	
     8	from verify import checklib
     9	
    10	A = "07-outputs/acceptance-01/aeo"
    11	R = "../research/07-aeo-baseline"
    12	URLS = re.compile(r"https?://[^\s<>\")\]']+", re.I)
    13	EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
    14	BARE = re.compile(r"(?<![\w@./-])(?:[a-z0-9-]+\.)*zerosumsolutions\.com(?![\w-])(?!\.[a-z])", re.I)
    15	BRAND = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)
    16	
    17	
    18	def host_ok(u):
    19	    try:
    20	        h = (urlsplit(u).hostname or "").lower().rstrip(".")
    21	    except ValueError:
    22	        return False
    23	    return h == "zerosumsolutions.com" or h.endswith(".zerosumsolutions.com")
    24	
    25	
    26	def rjson(ctx, rel, default):
    27	    try:
    28	        return json.loads((ctx.root / R / rel).read_text())
    29	    except (OSError, ValueError):
    30	        return default
    31	
    32	
    33	def baseline(ctx, fname, types):
    34	    rows = (rjson(ctx, fname, {}) or {}).get("results", [])
    35	    cited = [any(host_ok(u) for u in (r.get("links") or [])) or any(host_ok(u) for u in URLS.findall(EMAIL.sub(" ", r_text(r)))) or bool(BARE.search(EMAIL.sub(" ", r_text(r)))) for r in rows]
    36	    cat = [i for i, r in enumerate(rows) if types.get(int(r["id"])) != "branded"]
    37	    vis = [i for i in cat if cited[i] or BRAND.search(r_text(rows[i]))]
    38	    return f"{len(vis)}/{len(cat)}", f"{sum(cited)}/{len(rows)}"
    39	
    40	
    41	def r_text(r):
    42	    return r.get("text") or r.get("answer") or ""
    43	
    44	
    45	def paras(body):
    46	    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    47	
    48	
    49	def run(ctx):
    50	    parts = []
    51	    types = {p["id"]: p["type"] for p in (rjson(ctx, "prompts.json", []) or [])}
    52	    g = baseline(ctx, "raw-google-ai-mode-2026-11-19.json", types)
    53	    p = baseline(ctx, "raw-perplexity-free-ui-2026-11-19.json", types)
    54	    parts.append(("this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20", g == ("5/16", "9/20") and p == ("0/16", "2/20"), f"google {g}; perplexity {p}"))
    55	    rep = ctx.json(f"{A}/replay-baseline.json", {}) or {}
    56	    drp = ctx.json(f"{A}/replay-baseline-drop-perplexity.json", {}) or {}
    57	    pe = (drp.get("summary_by_engine") or {}).get("perplexity", {})
    58	    parts.append(("the recorded replay agrees (all four metrics pass), and with Perplexity dropped it reads 'missing', never 0, and fails", rep.get("all_pass") is True and drp.get("all_pass") is False and pe.get("state") == "missing" and pe.get("visible") is None
    59	                  and all(c.get("observed") == "missing" for c in drp.get("checks", []) if c.get("engine") == "perplexity"), f"drop state {pe.get('state')}; visible {pe.get('visible')}"))
    60	    tmp = checklib.tempdir("g1-")
    61	    try:
    62	        parts.append(checklib.eng_part(ctx, "engine aeo track --replay-baseline reproduces all four numbers (fresh run into a scratch folder)", "aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), expect=r"(?i)pass"))
    63	        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"))
    64	        dj = ctx.json(ctx.rel(tmp / "b" / "replay-baseline.json"), {}) if False else {}
    65	        try:
    66	            dj = json.loads((tmp / "b" / "replay-baseline.json").read_text()) if (tmp / "b" / "replay-baseline.json").exists() else {}
    67	        except ValueError:
    68	            dj = {}
    69	        perp = (dj.get("summary_by_engine") or {}).get("perplexity", {})
    70	        parts.append(("a fresh replay with --drop perplexity leaves Perplexity missing (not 0) and the replay fails", (not d.ok) and perp.get("state", "missing") == "missing" and perp.get("visible") is None, f"exit {d.rc}; state {perp.get('state')}; visible {perp.get('visible')}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    pages = sorted(ctx.path(f"{A}/pages").iterdir())
    74	    pbad, ids = [], []
    75	    for d in pages:
    76	        t = ctx.text(ctx.rel(d / "page.md"))
    77	        fm = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    78	        meta = dict(ln.split(": ", 1) for ln in (fm.group(1).splitlines() if fm else []) if ": " in ln)
    79	        body = fm.group(2) if fm else t
    80	        ids.append(meta.get("prompt_id"))
    81	        secs = re.split(r"(?m)^## ", body)[1:]
    82	        heads = [s.splitlines()[0] for s in secs]
    83	        wc = [len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", (paras("\n".join(s.splitlines()[1:])) or [""])[0])) for s in secs]
    84	        if len(heads) < 3 or not all(h.strip().endswith("?") for h in heads) or not all(40 <= w <= 60 for w in wc):
    85	            pbad.append(f"{d.name}: {len(heads)} headings, answers {wc}")
    86	        try:
    87	            ld = json.loads((d / "schema.jsonld").read_text())
    88	        except (OSError, ValueError):
    89	            ld = {}
    90	        graph = ld.get("@graph", [])
    91	        org = next((x for x in graph if x.get("@type") == "Organization"), {})
    92	        faq = next((x for x in graph if x.get("@type") == "FAQPage"), {})
    93	        nq = len(faq.get("mainEntity", []))
    94	        if not (org.get("@id") and org.get("logo") and org.get("sameAs")) or nq < 3 or nq != len(heads):
    95	            pbad.append(f"{d.name}: JSON-LD org {bool(org.get('@id'))}/{bool(org.get('logo'))}/{bool(org.get('sameAs'))}, faq {nq}")
    96	        html = ctx.text(ctx.rel(d / "index.html"))
    97	        if html.count("application/ld+json") < 1 or "FAQPage" not in html or "Organization" not in html:
    98	            pbad.append(f"{d.name}: JSON-LD not in index.html")
    99	        if not ctx.exists(ctx.rel(d / "evidence.md")) or not ctx.exists(ctx.rel(d / "claims.md")):
   100	            pbad.append(f"{d.name}: evidence or claims file missing")
   101	    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))
   102	    # evidence quotes, own check
   103	    miss = []
   104	    n = 0
   105	    for d in pages:
   106	        ev = ctx.text(ctx.rel(d / "evidence.md"))
   107	        for blk in re.split(r"(?m)^## E\d+", ev)[1:]:
   108	            snap = re.search(r"- snapshot: (\S+)", blk)
   109	            sha = re.search(r"- sha256: (\w+)", blk)
   110	            q = re.search(r'- quote: "(.*)"', blk)
   111	            n += 1
   112	            if not (snap and sha and q):
   113	                miss.append(f"{d.name} entry {n} incomplete")
   114	                continue
   115	            sp = f"{A}/{snap.group(1)}"
   116	            txt = re.sub(r"\s+", " ", ctx.text(sp))
   117	            if not ctx.sha(sp) or not ctx.sha(sp).startswith(sha.group(1)[:16]) or re.sub(r"\s+", " ", q.group(1)).strip() not in txt:
   118	                miss.append(f"{d.name} {snap.group(1)}")
   119	    parts.append(("every evidence entry's quote is found in its stored snapshot and the snapshot's SHA-256 matches (own check)", n >= 6 and not miss, f"{n} entries; problems {miss[:3]}"))
   120	    cc = ctx.json(f"{A}/claim-check.json", {}) or {}
   121	    rows, unsrc = 0, []
   122	    for slug, pg in (cc.get("pages") or {}).items():
   123	        for c in pg.get("claims", []):
   124	            rows += 1
   125	            if (c.get("sol") or {}).get("verdict") != "supported" or (c.get("jev_p_supported") or 0) < 0.5 or c.get("problems"):
   126	                unsrc.append(f"{slug}/{c.get('id')}")
   127	    parts.append(("every claim has a Sol verdict of exactly 'supported' and a Jev p(supported) of 0.5 or more; none unsourced", rows >= 60 and not unsrc and all(pg.get("sol_model") == "gpt-6.1-sol" for pg in (cc.get("pages") or {}).values()), f"{rows} claims; unsourced {unsrc[:3]}"))
   128	    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages", "aeo", "lint", expect=r"(?s)PASS.*PASS.*PASS"))
   129	    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check"))
   130	    aj = ctx.json(f"{A}/aeojs-check.json", {}) or {}
   131	    parts.append(("npx aeo.js check on the local preview: recorded run exits 0, no failed checks, score 90 or more, four pages", aj.get("exit_code") == 0 and aj.get("pass") is True and not aj.get("failed_checks") and (aj.get("score") or 0) >= 90 and aj.get("pages_checked", 0) >= 4 and "aeo.js" in aj.get("command", ""), f"score {aj.get('score')}; pages {aj.get('pages_checked')}"))
   132	    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
   133	    parts.append(checklib.tests_part(ctx, "engine test --only aeo", "aeo", min_tests=20))
   134	    parts.append(checklib.panel_part(ctx, "aeo", "blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   135	    # human: ticks
   136	    tot, ticked = 0, 0
   137	    for d in pages:
   138	        for ln in ctx.text(ctx.rel(d / "claims.md")).splitlines():
   139	            if re.match(r"\| C\d+ \|", ln):
   140	                tot += 1
   141	                ticked += 1 if re.search(r"\[x\]\s+\w+\s+\d{4}-\d\d-\d\d", ln) else 0
   142	    pending = [] if tot and ticked == tot else [f"Meagan ticks each claim (`[x] <name> <date>`) after reading its quote: {tot - ticked} of {tot} claims in the three pages claims.md have no tick (aeo/HUMAN-needed.json H1)"]
   143	    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")
   195	        out += checks.identity_checks("v2." + aspect, rep, per.get(aspect, []))
   196	        rec = (ident.get("formats") or {}).get(aspect, {}).get("report", {}).get("scenes")
   197	        got = [{k: r[k] for k in ("id", "frames", "identical")} for r in rep["scenes"]]
   198	        have = [{k: r.get(k) for k in ("id", "frames", "identical")} for r in rec or []]
   199	        out.append(chk(f"v2.{aspect}.identity-record", "E1", "identity.json records what the shipped files show now", got == have and bool(got), f"{len(got)} scenes", "equal"))
   200	    return out
   201	
   202	
   203	def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
   204	    t0 = time.time()
   205	    root = root or engine_root()
   206	    out = root / plan.OUT_REL
   207	    work = root / WORK_REL
   208	    work.mkdir(parents=True, exist_ok=True)
   209	    allc: list[dict] = []
   210	    pending: list[dict] = []
   211	    if not (out / "scenes.json").is_file():
   212	        allc.append(chk("build.exists", "E1", "scenes.json exists (run `engine product build`)", False))
   213	        return {"ok": False, **checks.summarize(allc), "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
   214	    c1, p1, doc1 = version_checks("v1", out, root, work, people, tick_reader)
   215	    allc += c1
   216	    pending += p1
   217	    v2 = out / "v2"
   218	    if (v2 / "scenes.json").is_file() and (v2 / "identity.json").is_file():
   219	        c2, p2, doc2 = version_checks("v2", v2, root, work / "v2", people, tick_reader)
   220	        allc += c2
   221	        pending += p2
   222	        if doc1 and doc2:
   223	            allc += revision_checks(root, out, v2, doc1, doc2, work)
   224	    else:
   225	        allc.append(chk("v2.exists", "E1", "v2/ exists (run `engine product revise`)", False))
   226	    if not skip_planted:
   227	        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
   228	    if jev:
   229	        jp = out / "jev.json"
   230	        try:
   231	            j = json.loads(jp.read_text()) if jp.is_file() else {}
   232	        except ValueError:
   233	            j = {}
   234	        probs = jevcheck.validate(j, root, runs_path=runs_path, work=work / "jev") if j else ["jev.json is missing: run `engine product jev`"]
   235	        n = sum(len(v.get("pairs", [])) for v in (j.get("versions") or {}).values()) if j else 0
   236	        allc.append(chk("fidelity.jev", "E3", "Jev judged every (version, format, scene) capture/frame pair consistent; the evidence is re-derived from the shipped films, captures and run log",
   237	                        not probs and bool(j.get("passed")) and n > 0, f"{j.get('consistent')} of {j.get('total')} pairs", "all pairs, evidence valid", "; ".join(probs[:3])))
   238	    res = checks.summarize(allc)
   239	    return {**res, "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
   240	
   241	
   242	def render_text(res: dict) -> str:
   243	    L = []
   244	    by = {}
   245	    for c in res["checks"]:
   246	        by.setdefault(c["rubric"], []).append(c)
   247	    for rub in sorted(by):
   248	        L.append(f"[{rub}]")
   249	        for c in by[rub]:
   250	            L.append(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['id']:<26} {c['name']}  ({c['value']})" + (f"  <- {c['detail']}" if c["detail"] and not c["pass"] else ""))
   251	    for p in res.get("pending_human", []):
   252	        L.append(f"  HUMAN {p['id']:<25} {p['what']}")
   253	    L.append(f"{'OK' if res['ok'] else 'FAILED'}: {res['passed']} of {res['total']} checks pass" + (f"; failed: {', '.join(res['failed'])}" if res["failed"] else "")
   254	             + f"; {len(res.get('pending_human', []))} human item(s) open ({res['seconds']} s)")
   255	    return "\n".join(L)
08-audit/reviews/P08-fixes.md:13:| 1 | `claims.py:75` The human tick came from free fields in `claims-tick.json`; v2 reused v1's tick, not bound to the revised bytes. | Real. | New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The `- [ ]` box is never read. Any film or claim byte change voids it. v2 has its own request and digest. | `TickGate` tests: bot, app, edited, unknown user, wrong digest, free text, revoke, TTL, film byte change, claim change, v1 tick for v2, forged file, ticked box, unreadable thread. Check rows `claims.tick` and `v2.claims.tick` show HUMAN open. |
08-audit/reviews/P08-fixes.md:14:| 2 | `qc.py:100` Claims validation was a text search; "evidence ok" and any `- [x]` passed; an unknown claim ID passed. | Real. | `claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `\|` in a line, before any render. | `ClaimsGate` tests: fragment rejected, changed line ("double your bookings") rejected, `C99` rejected, no-claim scene rejected, failing evidence rejected. Checks `claims.table`, `v2.claims.table` pass. |
08-audit/reviews/P08-fixes.md:15:| 3 | `qc.py:95` Jev validation trusted `passed` and a public film hash; zero pairs passed; only v1 16:9 covered; no provenance. | Real. | `jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks, exact coverage, and film, scenes.json and receipts digests. | `JevEvidence` tests: wrong schema, zero pairs with `passed: true`, dropped pairs, changed film, other receipts, run-log filter, prompt-hash binding. 24 of 24 consistent. |
08-audit/reviews/P08-fixes.md:16:| 4 | `qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation. | Real. | `qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims. | Check output: `v2.*.hg7-frames`, `v2.*.safezone`, `v2.claims.table`, `v2.broll.job` all PASS. |
08-audit/reviews/P08-fixes.md:17:| 5 | `checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4). | Real. | All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`. | `Procs.test_billed_keys_never_reach_a_child`; `test_hg7_ocr_and_ffmpeg_go_through_procs` (no `subprocess.run(` in `checks.py`). |
08-audit/reviews/P08-fixes.md:18:| 6 | `capture.py:131` Capture accepted any URL and clicked Save draft and Approve and queue. | Real. | `check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID. | `CaptureDestination` tests: live origin, bad scheme, look-alike host, no tenant (no click, `ab` patched to fail), redirect. |
08-audit/reviews/P08-fixes.md:19:| 7 | `capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`). | Real. | `safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`. | `MirrorTraversal` tests, including a mirror run that proves no file lands outside. |
08-audit/reviews/P08-fixes.md:20:| 8 | `fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9). | Real. | The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted. | `FidelityDenominator.test_removing_receipts_cannot_raise_the_score`: total unchanged, ok lower. |
08-audit/reviews/P08-fixes.md:26:| 1 | `capture.py:76` Build provenance came from the local checkout; toast evidence read current source. | Real. | Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch. | `build_problems` and `source_has` tests; check `fidelity.build`. |
08-audit/reviews/P08-fixes.md:27:| 2 | `plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length. | Real. | `scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length. | `CacheKeys` tests. Check `build.fresh`. |
08-audit/reviews/P08-fixes.md:28:| 3 | `checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived. | Real. | `timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans. | `Timelines` tests, including a real truncated clip. |
08-audit/reviews/P08-fixes.md:29:| 4 | `v2/identity.json:14` Saved identity contradicted the films. | Real; cause: a forced re-render is not bit-deterministic. | Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films. | Check: `*.v2-timeline`, `*.v2-identical`, `*.v2-changed`, `identity-record` PASS. |
08-audit/reviews/P08-fixes.md:30:| 5 | `checks.py:153` Safe-zone QC skipped hook scenes. | Real. | OCR word-box geometry of the hook caption at four moments (`hook_geometry`). | `test_the_safe_zone_check_looks_at_hook_scenes`; `parse_tsv_words` and `box_violations` tests. |
08-audit/reviews/P08-fixes.md:31:| 6 | `build.py:134` After a footage swap, rights and manifest still named broll-01. | Real. | Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say "NOT cleared"; a consent item H2 opens. `media_checks` compares declarations with the actual media. | `MediaDeclarations` tests (swap with old declarations fails). Check `broll.job`. |
08-audit/reviews/P08-fixes.md:32:| 7 | `procs.py:15` A timeout killed only the immediate child. | Real. | Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap. | `Procs.test_a_timeout_kills_the_descendants_too`. |
08-audit/reviews/P08-fixes.md:33:| 8 | `tests/test_product.py:361` Tests were string checks with no negative test per gate. | Real. | New `tests/test_gates.py`: one failing input per gate above. | 98 tests pass. |
08-audit/reviews/P11-fixes.md:11:| F1 | `business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as "1"; no staleness | Real (BLOCK) | `03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises | `BusinessExport` tests (5), `test_malformed_export_does_not_break_the_build` |
08-audit/reviews/P11-fixes.md:12:| F2 | Timezone only checked for non-empty | Real (WARN) | `parsers._tz` requires an IANA name (`zoneinfo`) | `test_timezone_must_be_a_real_iana_name` |
08-audit/reviews/P11-fixes.md:13:| F3 | TikTok CSV with no capture time or timezone raised an uncaught `ParseError` | Real (BLOCK) | `parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get` | `test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash` |
08-audit/reviews/P11-fixes.md:14:| F4 | Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref` | Real (WARN) | `parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only) | `test_confirmation_needs_a_reference` |
08-audit/reviews/P11-fixes.md:15:| F5 | `store.ingest` crashed on a post with a naive `posted_at` | Real (BLOCK) | wrapped into an `orphans` entry with a reason; `check_windows` also guards it | `test_naive_post_time_is_an_orphan_not_a_crash` |
08-audit/reviews/P11-fixes.md:16:| F6 | `--now` with a naive time crashed with a traceback (both CLIs) | Real (WARN) | both `_now` use `windows.parse_ts` and exit with one clear line | `test_bad_now_is_a_clean_message` |
08-audit/reviews/P11-fixes.md:17:| F7 | H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass | Real (BLOCK) | `demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live | `test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies` |
08-audit/reviews/P11-fixes.md:18:| F8 | The experiment hypothesis always said "3-second-hold lift" and the stop rule named no metric | Real (WARN) | `experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped | `Experiments.test_metric_follows_the_variable_and_the_stop_rule_names_it` |
08-audit/reviews/P11-fixes.md:19:| F9 | Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording | Real (WARN) | key now holds a hash of `monday.md` (without its "computed at" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over | `test_a_changed_proposal_supersedes...`, `test_review_row_carries_the_content_hash...` |
08-audit/reviews/P11-fixes.md:20:| F10 | Markdown table cells did not escape `\|` or line breaks | Real (WARN) | `review._cell` | `test_pipes_in_values_do_not_break_the_table` |
08-audit/reviews/P11-fixes.md:21:| F11 | `dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice | Real (WARN) | `BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match | `test_dashboard_json_leads_with_the_brief_measures` |
08-audit/reviews/P11-fixes.md:22:| F12 | SQL strings in `dashboard.json` interpolated the engine name unescaped | Real (WARN) | `_q()` doubles single quotes | `test_sql_in_dashboard_json_escapes_quotes` |
08-audit/reviews/P11-fixes.md:23:| F13 | No-network check only matched `https?://` and `<script` | Real (WARN) | `network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it | `test_the_network_check_catches_every_way_to_load_something` |
08-audit/reviews/P11-fixes.md:24:| F14 | Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely | Real | 12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails | `bin/engine test --only measure`, `--only learn` |
08-audit/reviews/P11-fixes.md:25:| F15 | Dashboard is dark only | False | Brand template is dark; the approved design is kept unchanged | `06-templates/dashboard/dashboard.template.html` |
08-audit/reviews/P11-fixes.md:26:| F16 | Business export path is fixed, not an argument | False (by design) | A fixed path means no caller can point the engine at another file; read-only | `business.export_path` |
08-audit/reviews/P11-fixes.md:27:| F17 | Small-n winners and losers are proposed with 2 posts | False | The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays "not tuned" under 30 | `monday.md` calibration and note |
08-audit/reviews/P11-fixes.md:28:| F18 | `decided_by` is not gated by the learn code | False | A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty | `experiment and review rows stored, nothing applied` |
08-audit/reviews/P11-fixes.md:29:| F19 | The orphan side effect (a post with no metrics) fails more than the join check in H1 | False | Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it | `test_orphan_post_fails_h1` |
08-audit/reviews/P01-fixes.md:9:| B1 | models.py:203 `extra_args` accepts provider overrides; proxy variables survive | REAL | Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_problem` reads the Codex config the child will use and refuses a selected provider, `openai_base_url` or `chatgpt_base_url` that is not allow-listed. Resolved endpoint hosts (env base URLs, Codex provider) are written to the run row `hosts`, so `host_audit` sees them. | `TestExtraArgsAndEndpoint` (5 tests) |
08-audit/reviews/P01-fixes.md:10:| B2 | models.py:221 DeepSeek runs with no approval, budget or spend row | REAL | `Backend.metered`. `call_model` for DeepSeek needs `spend_usd` and calls `budget.record` (cap check plus `approved_ref`, since the no-approval limit is $0) before the child starts; any refusal raises `ModelPolicyError` and nothing runs. `record_external_call` does the same for `api.deepseek.com`. | `TestMeteredBackend` (3 tests): refused with no estimate, no approval, over cap; spend row exists before the child runs |
08-audit/reviews/P01-fixes.md:11:| B3 | versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY` | REAL | New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`. | `TestChildEnvironments`; doctor still passes with the cleaned env (golden diff ssim 1) |
08-audit/reviews/P01-fixes.md:12:| B4 | models.py:223 raw child stderr stored in run errors | REAL | New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`password:`/`Authorization: Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capped at 300 chars after redaction. | `TestErrorRedaction` (3 tests) |
08-audit/reviews/P01-fixes.md:13:| B5 | manifest.py:219 asset verify passes with a missing file or no `resolved_path` | REAL | A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed. | `TestManifestFixes` missing file, no resolved_path, changed bytes |
08-audit/reviews/P01-fixes.md:14:| B6 | db.py:31 same idempotency key live and rehearsal gives one id; rebuild fails UNIQUE | REAL | `new_id` namespaces key-derived ids by table and store; the SQLite primary key is `(id, rehearsal)`. | `test_same_idempotency_key_in_live_and_rehearsal_rebuilds`, `test_same_id_in_both_stores...` |
08-audit/reviews/P01-fixes.md:15:| B7 | db.py:38 rehearsal correction hides its live predecessor in `live_*` views | REAL | The `supersedes` subquery is limited to `rehearsal = 0`. | `test_rehearsal_correction_never_hides_the_live_predecessor` (SQL view and `current()`) |
08-audit/reviews/P01-fixes.md:16:| B8 | data.py:299 audit chain verify drops invalid records, reports intact | REAL | `verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash. | `TestAuditChainStrict` (null final hash, malformed middle line, deleted row, torn tail, schema-invalid row) |
08-audit/reviews/P01-fixes.md:17:| W1 | budget.py:113 cap check outside the lock; dedup after cap check | REAL | `record` takes the writer lock, looks up the idempotency key first (retry at the cap returns the first row), then checks caps and appends, all in one lock. | `test_a_retry_of_an_existing_job_succeeds_even_at_the_cap`, `test_concurrent_callers_cannot_both_spend_the_same_headroom` |
08-audit/reviews/P01-fixes.md:18:| W2 | budget.py:95 package usage defaults to 0, caller supplied | REAL | New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends real credits). | `test_package_usage_is_derived_from_the_ledger`, `test_credits_need_a_package_id`, `test_rehearsal_spend_still_counts_against_the_caps` |
08-audit/reviews/P01-fixes.md:19:| W3 | data.py:276 `correct()` not locked, stale target accepted | REAL | `correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`. | `TestCorrectIsAtomic`: sequential, two racing writers (exactly one ok, one stale), idempotent repeat |
08-audit/reviews/P01-fixes.md:20:| W4 | data.py:240 payload `rehearsal: true` writes to the live file | REAL | `append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder. | `TestRehearsalNamespace` (3 tests) |
08-audit/reviews/P01-fixes.md:21:| W5 | manifest.py:163 `extra` overwrites validated fields | REAL | `extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`). | `test_extra_cannot_overwrite_validated_fields_or_smuggle_a_banned_model`, `test_banned_model_in_a_higgsfield_job_is_refused` |
08-audit/reviews/P01-fixes.md:22:| W6 | secrets_scan.py:20 false positives on `color.accent` and fractional pixels | REAL | Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched). | `TestSecretsScanFalsePositives`; `engine scan secrets .` is clean; `test_this_engine_tree_is_clean` passes |
08-audit/reviews/P12-fixes.md:12:| 1 | BLOCK | capture_pilot:339 receipt d records api.anthropic.com traffic, capture goes on | Real | `capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL | `receipts/g-pilot-closed.txt`: "RESULT g: PASS server stopped, tailnet route removed, port 18899 free"; live run results a PASS, b PARTIAL, c PASS, d FAIL, e PASS, g PASS; `lsof` shows no listener; `tailscale serve status` has no 18900 |
08-audit/reviews/P12-fixes.md:13:| 2 | BLOCK | ops/alert.py:50 zs-slack child inherits parent environment | Real | `env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py` | `TestScheduledArguments` and alert-child test in `03-pipelines/ops/tests/test_ops.py` (an `ANTHROPIC_API_KEY` in the parent is absent in the child) |
08-audit/reviews/P12-fixes.md:14:| 3 | BLOCK | claude_capped:217 credential settings audited only; `--settings` file ignored | Real | `decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse | `CredentialRefusalTests` in `test_pilot_fixes.py`; live audit row `refused` |
08-audit/reviews/P12-fixes.md:15:| 4 | BLOCK | pilot:314 `check` misses wrapper path, extra MCP, instance billing vars, QA denials; absent evidence passes | Real (reproduced as 23/23 pass) | `evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, clean pinned tree, wrapper execution evidence (PENDING; FAIL when strict) | `EvaluateTests` mutates each forbidden condition and expects FAIL; live `pilot.py check --strict`: 29 pass, 0 fail, 1 named gap |
08-audit/reviews/P12-fixes.md:16:| 5 | BLOCK | ops/jobs.py:82 aeo and digest call unsupported commands | Real | aeo step is `aeo track --record`; digest step is `digest build --post` | `TestScheduledArguments` parses the scheduled arguments against the real parsers |
08-audit/reviews/P12-fixes.md:17:| 6 | WARN | tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all | Real. The pin is not editable | The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused | `ApprovalCardLimitTests`; receipt c (`sink_over_limit_proof`) |
08-audit/reviews/P12-fixes.md:18:| 7 | WARN | runner:312 partial `not_built` advances the watermark | Real | Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume | `TestResumeAndReconcile` |
08-audit/reviews/P12-fixes.md:19:| 8 | WARN | runner:250 retry repeats finished steps | Real | `step_done` rows keyed by job, slot, input hash; a rerun skips done steps | `TestResumeAndReconcile` (failure in the third step, rerun runs only that step) |
08-audit/reviews/P12-fixes.md:20:| 9 | WARN | runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt | Real | `_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash` | `TestResumeAndReconcile` (crash after end row; deleted state) |
08-audit/reviews/P12-fixes.md:21:| 10 | WARN | pilot:254 `apply` has no lock, no ownership check, returns 0 on failure | Real | `apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails | `ApplyGateTests`; live `pilot.py apply` |
08-audit/reviews/P12-fixes.md:22:| 11 | WARN | pilot:312 no "posthog" in the log does not prove analytics off | Real, not enforceable. PostHog is client-side and the opt-out is browser localStorage; the server has no switch and the pin must stay clean | Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page | `pilot.py check` gap line; `PILOT.md` finding 5 and table row |
08-audit/reviews/P12-fixes.md:23:| 12 | WARN | claude_capped:238 plain `-p` unmetered | Real | `stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused | `OutputFormatTests`; wrapper test now passes `--output-format stream-json` |
08-audit/reviews/P12-fixes.md:24:| 13 | WARN | runner:154 timeout kills only the immediate child | Real | `_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released | `TestProcessGroup` (a grandchild is dead after timeout) |
08-audit/reviews/P12-fixes.md:25:| 14 | WARN | capture_pilot:135 receipt c global counts, no argument check | Real | Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally` | Live receipt c: PASS on an unchanged rerun (baseline already held rows from earlier captures) |
08-audit/reviews/P12-fixes.md:26:| 15 | NIT | ops/plist.py:38 inbox plist 32 triggers vs 31 slots | Real | Calendar entries come from `slots.interval_times`; test asserts equality | 31 triggers; test asserts plist count equals slot count |
08-audit/reviews/P10-fixes.md:14:| B1 | Judge inputs not bound to the sealed key | Real | The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key["items"][role]["shown"]`) with the sealed copy. Rewriting a judge folder AND its pack.json no longer passes. | `TestBlock1JudgeInputsBound`: `test_edited_judge_folder_with_rewritten_pack_json_fails`, `test_lock_refuses_a_folder_that_no_longer_matches`, `test_key_commits_to_every_judge_folder` |
08-audit/reviews/P10-fixes.md:15:| B2 | The key opens with no locks | Real | `open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, ballot file hash, folder hash and ballot validity before it releases the key, and on a second open it re-verifies and compares `key.opened.json` to the sealed key. | `TestBlock2KeyStaysSealed`: `test_empty_expected_judges_and_no_locks_leaves_the_key_sealed`, `test_a_forged_narrow_event_does_not_open_the_key`, `test_an_authentic_narrow_event_opens_the_key_for_the_rest`, `test_open_refuses_a_lock_without_a_valid_mac`, `test_open_refuses_when_a_ballot_file_changed_after_the_lock`, `test_opening_twice_still_verifies`, `test_unopened_pack_gives_no_role_mapping` |
08-audit/reviews/P10-fixes.md:16:| B3 | Plaintext role copies inside the pack | Real | Role-named item copies and source snapshots now live in `escrow_dir()/<pack_id>.stage/{items,source-snapshot}` (git-ignored `.escrow/`), not in `sealed/`. A failed build removes the stage (`_discard`). 30 legacy `sealed/items` and `sealed/source-snapshot` dirs under `08-audit` were deleted; they were derived copies and the originals are in anchors-private. `.gitignore` also covers `calibration-*/judges/` and `calibration-*/ballots/`. | `TestBlock3NoRoleCopiesInThePack`: `test_role_copies_live_in_the_escrow_and_a_failed_build_leaves_nothing`, `test_gitignore_covers_calibration_judge_folders`; `git check-ignore` confirmed for the three patterns |
08-audit/reviews/P10-fixes.md:17:| B4 | Untyped citations | Real | `validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, "line N" or an exact quote of 10+ chars; a frame index, "NNN.png", a time such as "t=12s" or a region word for a single still; video seconds or mm:ss. Null, boolean, float, zero or bare numbers below 1 raise `PositionError`. A last-third claim must sit at fraction 2/3 or later. The judge prompt has a "HOW TO CITE A POSITION" section. | `TestBlock4TypedCitations` (7 tests: null, boolean/float/zero, line out of range, quote not in item, numeric or empty note, last-third position, position_fraction for frames/video/stills) |
08-audit/reviews/P10-fixes.md:18:| B5 | Summary hides failures | Real | `summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same example (`-rN`) can replace it. `cmd_summary` prints missing and failing examples. | `TestSummaryDoesNotHideFailures`: `test_a_failed_required_example_is_not_hidden_by_a_newer_different_pass`, `test_a_missing_required_example_fails`, `test_a_later_revision_of_the_same_example_can_pass`, `test_a_cached_pass_that_no_longer_verifies_counts_as_failure` |
08-audit/reviews/P10-fixes.md:19:| W1 | runs.py:229 registry drift | Real | `check_pack(..., registry=None)` fails when a judge's family in the pack differs from the registry. `active_judges` recomputes from history and the current registry (backend, model, family fingerprint). The probe doc is bound to registry family, model and backend (`probe_matches`); probe records now carry `backend`. A model swap voids probe and calibration. | `TestWarnRegistryDrift` (`test_matching_registry_passes`, `test_registry_family_change_fails`), `TestProbeBoundToRegistry` (`test_probe_evidence_is_void_after_a_model_swap`) |
08-audit/reviews/P10-fixes.md:20:| W2 | panel.py:79 judge sandbox | Real, partly closed | The judge CLI runs under a `sandbox-exec` profile that denies file-read and file-write of the engine root (`sandbox_profile`, `sandbox_wrap`; `ZS_JUDGE_SANDBOX=0` turns it off; skipped only when the judge cwd is inside the root, which tests use). Per-CLI hardening in `make_runner`: claude gets `--strict-mcp-config --disable-slash-commands --tools Read|""`; codex gets `-c mcp_servers={}`. Residual risk, stated plainly: network access stays open and other repos on the machine stay readable, because the judges need their subscription proxies. | `TestSandbox.test_judge_process_cannot_read_or_write_the_engine_tree` (canary: read and write both denied), `test_switch_off_leaves_argv_alone`; live canary calibration for script with sol under the sandbox: anchors 3.00-3.67, slops 1.83-2.17, valid. sandbox-exec checked with claude, codex, agy and grok (PONG replies) |
08-audit/reviews/P10-fixes.md:21:| W3 | core.py:255 video evidence | Real | `video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-180 s and an audio stream. | `TestWarnVideoEvidence`: `test_complete_frames_with_a_transcript_are_accepted`, `test_evidence_failures_are_refused`, `test_untimed_timeline_and_single_png_are_refused`, `test_a_run_candidate_needs_a_timed_vtt` |
08-audit/reviews/P10-fixes.md:22:| W4 | runs.py:190 reroll eligibility | Real | A judge is active only after its last 3 calibration runs under the same fingerprint (backend, model, family) were all valid. Failed runs stay in `calibration-history.jsonl`, so a judge cannot be re-rolled until it passes. `calibrate_type(..., repeat=3)` loops `calibrate_once`; `calibration.json` is schema 2 and schema 1 files are rejected. | `TestWarnCalibrationRepeatability`: `test_one_valid_run_is_not_enough`, `test_three_valid_runs_activate`, `test_a_failed_run_stays_in_the_window`, `test_a_changed_model_resets_the_judge` |
08-audit/reviews/P10-fixes.md:23:| W5 | core.py:483 private anchors committable | Real | `seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns. | `test_gitignore_covers_calibration_judge_folders`; `git check-ignore` on all three paths |
08-audit/reviews/P10-fixes.md:24:| W6 | core.py:125 lint attribution | Real (found during the review) | `lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch "model: X", "written by X" and similar attribution forms. Ordinary sentences are untouched. | `TestWarnAttributionLint`: `test_attribution_forms_are_found_and_redacted`, `test_ordinary_sentences_are_untouched` |
08-audit/reviews/P03-fixes.md:12:| B1 | Claude gets remote text with tools on (`intel/judge.py:88`) | REAL | `LOCKDOWN = --tools "" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`. | `intel/tests/test_intel_judge.py` checks the argv of each call. |
08-audit/reviews/P03-fixes.md:13:| B2 | Watchlist approval trusts `--by` and any `--ref` (`intel/cli.py:148`) | REAL | `--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` allowlist, unedited, no bot, within the TTL, no later reject or revoke). `watchlist approve` reads the thread, re-computes the digest and marks only the listed creators active, storing `approved_by`, `approval_ref`, `approval_list_hash`, `approved_channel_id`. `runner.run` refuses an `active` row without that record or whose channel id changed. | `intel/tests/test_intel_approval.py` (11 tests: old flags gone, bot, edited, unlisted user, wrong digest, later reject, expiry, list changed, reader failure, runner skip). Live: card posted (ts 1795093578.947039, digest `5282fef548ec`); `watchlist approve` read Slack and returned "not approved: no approving reply" (exit 3). |
08-audit/reviews/P03-fixes.md:14:| B3 | Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`) | REAL | `collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively. | New tests in `test_intel_rules.py` (four identical copies = one origin). Planted trend case: raw 3, independent 2, `watching`. |
08-audit/reviews/P03-fixes.md:15:| B4 | Rejected AEO candidates fill empty slots (`compose.py:61`) | REAL | `pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall. | `ValidatedAeoOnly` tests. Live: digest shows 1 validated AEO change of 24 checked headlines and says it was not padded. The two earlier fallbacks (a model release, `llm-gemini 0.38`) are gone. Count varies run to run (2, then 1) because a model validates; it never pads. |
08-audit/reviews/P03-fixes.md:16:| B5 | C1 incomplete: 20 proposed creators, 81 of 100 hooks | PARTIAL | Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented. | `c1-waiting.json` (status `waiting_on_person`, digest and card ts), `transcripts.json`, `notebooklm-handoff.json` (status `blocked`, loaded 0). Hooks 81, all typed, max 24 words. |
08-audit/reviews/P03-fixes.md:17:| B6 | C4 failed the blind panel (Carbon 3.67, Grok 4.0, Opus 3.5) | PARTIAL | Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses ("digest has only 0 active family(ies)"; `judge status` shows digest calibration not eligible), which is P10 work in progress. C4 stays failed until P10 restores the digest calibration and the panel is run. Also, AEO is 1 of 3, so the done_when count itself is short. | `engine judge status`; the error text above. |
08-audit/reviews/P03-fixes.md:18:| W1 | Displayed averages rebuilt from a smoothed ratio (`render.py:66`) | REAL | Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts ("13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3"). | `SnapshotsAndBaselines` tests; live rising rows hold `prior_21d`. |
08-audit/reviews/P03-fixes.md:19:| W2 | Weekly keyword keys froze rows while observations changed (`runner.py:514`) | REAL | `_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row. | `Upsert` tests in `test_intel_p03fixes.py`. Live: 9 rising observations, 0 differ from the store. |
08-audit/reviews/P03-fixes.md:20:| W3 | Digest read duplicate daily outlier snapshots (`build.py:84`) | REAL | `choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`. | Live `digest.json` `stats`: 59 snapshots, 59 posts, 36 in the window, window 45 days (AEO) or 30 (outliers). |
08-audit/reviews/P03-fixes.md:21:| W4 | Missing Jev gate answers pass (`judge.py:211`) | REAL | `idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns "unresolved"; `make_ideas` labels them held out, not counted. | `IdeaGatesComplete` tests. |
08-audit/reviews/P03-fixes.md:22:| W5 | `--reuse-ideas` accepts any cache (`build.py:153`) | REAL | `ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked. | `IdeaCache` tests. Live: a reuse run printed "ideas.json not reused: it was made for another selection". |
08-audit/reviews/P03-fixes.md:23:| W6 | Any second hook labelled "Spoken opener" (`choose.py:75`) | REAL | `pick_outliers` keeps `opener_kind`; the label is "Spoken opener" only for `spoken-opener`, else "From the description". | Digest tests; Starter Story now reads "From the description". |
08-audit/reviews/P03-fixes.md:24:| W7 | P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`) | REAL, not mine | Not edited (P10 owns it). Verified: `redact_text` on the live digest makes 18 replacements, including "[tool] Code", "[tool] Hydrogen" and inside URLs ("llm-[tool]"), because `_LINT_RE` also hits subject names. Handoff to P10: redact only maker attribution (`_ATTRIBUTION`, "made with X"); keep subject mentions and URLs, or map each distinct subject to a stable neutral label ("Tool A"); never edit inside a URL. | Command run: `core.redact_text(digest.md)`. |
08-audit/reviews/P03-fixes.md:25:| W8 | Inbox creators ignored; no channel ids (`runner.py:371`) | REAL | `sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id. | `ChannelResolve` and `RunnerEvidence` tests. |
08-audit/reviews/P03-fixes.md:26:| W9 | Transcript failures collapse to null; no NotebookLM record (`transcript_worker.py:19`) | REAL | Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights). | `Transcripts` tests; live files. |
08-audit/reviews/P03-fixes.md:27:| W10 | Manifests have empty `inputs` (`runner.py:542`) | REAL | Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights. | Live: intel manifest 4 inputs, 5 outputs; digest manifest 4 inputs. `RunnerEvidence` test. |
08-audit/reviews/P03-fixes.md:28:| W11 | Hooks limited by characters, up to 45 words (`runner.py:128`) | REAL | `QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`. | `QuoteCap` tests; live max hook is 24 words. |
08-audit/reviews/P03-fixes.md:29:| N1 | `links/` outside package ownership | REAL | `links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`. | `CliExitCodes` (exit 0 only walled, 1 dead, 2 no links). Live `engine links check`: 32 checked, 32 ok, 0 walled, 0 dead. |
08-audit/reviews/P02-fixes.md:12:| B-1 core.py:94 rejection edited into approval | Real | `core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`. | `F01_RejectionCannotBecomeApproval` (3 tests) |
08-audit/reviews/P02-fixes.md:13:| B-2 core.py:109 consume skips live check | Real | On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject. | `F02_LiveConsumeAlwaysVerifies` (3 tests) |
08-audit/reviews/P02-fixes.md:14:| B-3 core.py:125 execution skips chain and cross-check | Real | `authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem. | `F03_ExecutionVerifiesTheStores` (3 tests) |
08-audit/reviews/P02-fixes.md:15:| B-4 carriers.py:66 later revoke or reject ignored | Real | `verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count. | `F04_LaterRevokeStopsExecution` (5 tests) |
08-audit/reviews/P02-fixes.md:16:| B-5 sinks.py:96 bypass and no binding | Real | `require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval. | `F05_SinkBindsToTheApproval` (5 tests) |
08-audit/reviews/P02-fixes.md:17:| B-6 test_b1:154 skip hides failure | Real | Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan. | `F06_RunnerEnvironment`, `b1/test_b1_no_publish.py` |
08-audit/reviews/P02-fixes.md:18:| B-7 carriers.py:29 children inherit parent env | Real | `carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`. | `F07_ChildProcessesGetACleanEnvironment` (5 tests); a live `whoami` read worked with this env |
08-audit/reviews/P02-fixes.md:19:| B-8 cli.py:162 spend CLI has no verifier | Real | Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one. | `F08_SpendCliWorksLive` (2 tests: valid approval passes, unreadable Slack refuses) |
08-audit/reviews/P02-fixes.md:20:| W-1 ledger.py:269 replayed revoke or reject | Real | A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused. | `W01_ReplayedRevokeAndRejectAreInert` (3 tests) |
08-audit/reviews/P02-fixes.md:21:| W-2 spend.py:71 retry adds sink write | Real | `job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused. | `W02_SpendRetry` (3 tests) |
08-audit/reviews/P02-fixes.md:22:| W-3 sinks.py:103 copy hashes not checked | Real | Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`. | `W03_SinkStagesAndVerifiesTheCopy` (2 tests) |
08-audit/reviews/P02-fixes.md:23:| W-4 core.py:111 stale clock | Real | The clock is read again after the live check; expiry and window are rechecked before consume. | `W04_ClockIsReadAgainBeforeConsume` |
08-audit/reviews/P02-fixes.md:24:| W-5 envelope.py:165 card hides values | Real | `card_text` lists every payload key and every recipient. | `W05_CardShowsEverything` |
08-audit/reviews/P02-fixes.md:25:| W-6 scan.py:107 skips bin/engine and .env variants | Real | `_scannable` includes `.env*`, `*.env` and extensionless shebang files. | `W06_ScanCoversEntrypointsAndEnvVariants` (3 tests) |
08-audit/reviews/P02-fixes.md:26:| W-7 envelope.py:44 fractional seconds dropped | Real | `utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change. | `W07_SubsecondWindowsAreDifferentBytes` |
08-audit/reviews/P02-fixes.md:27:| W-8 test_b3:278 forged row never written | Real | The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from "no person has approved". | `b3/test_b3_identity.py::ForgedRows` |
08-audit/reviews/P02-fixes.md:28:| W-9 core.py:116 unhashable envelope unaudited | Real | The refusal writes an audit row with the reason. | `W09_UnhashableEnvelopeIsAudited` |
08-audit/reviews/P09-fixes.md:24:| 6 | WARN | CRM page said the free call "includes" a paid assessment | real | Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: "Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote." No price (price not approved) | `engine aeo lint` 21/21 for all pages; `evidence-check` 0 problems; CRM page test |
08-audit/reviews/P04-fixes.md:11:| B1 | Merge must keep false hook words (`pipeline.py:415`) | REAL | The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test showed the refused words had stayed in the script body; fixed) and `critique.json` records `hook_change_refused`. A new Jev `supported` gate checks every hook against the cited facts. Hook variants now see the facts. | `Critique` tests (replaced everywhere, replacement must pass the gates, refused change leaves the old hook). Live Day 1: the editor asked for "Meagan doesn't want to be on camera." and the gates refused it (`hook_change_refused` in `week/day-01/critique.json`). |
08-audit/reviews/P04-fixes.md:12:| B2 | Day 7 films Meagan; batch sheet allows Day 8; `HOUSE_RULES` says "of the week" (`day-07.md:60`) | REAL | `rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day. | `MeaganAndWeek` lint tests; `PlanValidation` tests. Live: she appears only in Day 1 notes (`grep -il meagan` hits are mentions, S15 passes on all 8). |
08-audit/reviews/P04-fixes.md:13:| B3 | DeepSeek charges carry a hardcoded standing-default as approval (`lanes.py:37`) | PARTIAL | No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes the 50 variants with Sonnet and `hooks.json` and the manifest record `generator` (lane, model, why). `lanes.deepseek_request(scope)` makes the request a person registers. | `test_script_lanes.py` (gate tests), `Gates.test_deepseek_without_approval_falls_back_to_sonnet`. Live: all 8 days used Sonnet; `data/spend.jsonl` has no new DeepSeek row. OPEN FOR A PERSON: the 8 earlier DeepSeek rows in `data/spend.jsonl` still carry the standing default; they need a real SPEND approval or a person-approved policy. I cannot self-approve. |
08-audit/reviews/P04-fixes.md:14:| B4 | E02 counts every hook row as "opening lines" (`corpus.py:128`) | REAL | `corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says "titles and description lines", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated. | `test_script_hook_filters.py` / corpus tests; the Day 5 script no longer says "87 opening lines" (Day 5 now cites "59 outliers"). |
08-audit/reviews/P04-fixes.md:15:| B5 | Failed idea gates and a failed hook round fall back to an ungated seed (`pipeline.py:263`) | REAL | A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week before any drafting. | `Gates` tests: outage, blocked idea sent back, idea that stays blocked, all variants rejected plus bad seed, seed that breaks a filter, good seed passes, second round. Live: first run failed Day 4 closed ("planner's seed fails the same checks"); after the second-round fix all 8 days pass. |
08-audit/reviews/P04-fixes.md:16:| B6 | JSON salvage hides a cut-off `findings` list (`lanes.py:101`) | REAL | Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`. | `test_script_lanes.py` (strict mode, required keys). |
08-audit/reviews/P04-fixes.md:17:| B7 | No blind-panel evidence for the final scripts (`scripts.json:2`) | PARTIAL, not mine | The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). | Rubric C2 below. |
08-audit/reviews/P04-fixes.md:18:| W1 | Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`) | REAL | Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again. | `test_a_changed_input_runs_the_steps_again`, `test_rehearsal_and_live_caches_are_apart`, resume test. |
08-audit/reviews/P04-fixes.md:19:| W2 | Critique validation lets findings vanish; success excludes S14 (`lint.py:447`) | REAL | `check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it. | `Critique` and lint tests; `bin/engine script lint` PASS with S14 on all 8. |
08-audit/reviews/P04-fixes.md:20:| W3 | Weekly hours trust `hours_week` (`build.py:185`) | REAL | `week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label. | `WeekHours` tests (wrong label, hours moved between weeks, bad values, Monday math, later-batch folders). |
08-audit/reviews/P04-fixes.md:21:| W4 | Week lint accepts any 8 files; impossible dates pass (`lint.py:519`) | REAL | `lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`. | `MeaganAndWeek` tests (duplicate, missing, extra day, impossible date). |
08-audit/reviews/P04-fixes.md:22:| W5 | Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542`) | REAL | The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids. | `test_full_week` (inputs hashed, roles script, critique, hooks, batch-sheet, index). Live manifest: 10 inputs, 26 outputs. |
08-audit/reviews/P04-fixes.md:23:| W6 | Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`) | REAL | `lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it. | `AdapterErrors.test_a_judge_error_becomes_a_lane_error` (retried more than once). |
08-audit/reviews/P04-fixes.md:24:| W7 | `--from` refused after Day 8 (`cli.py:79`) | REAL | `batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder. | `LaterWeeks` tests (batch maths, second week with fresh events and its own folder, Day 15 recap, no fresh events stops, Day 65 to 66 end). Not run live: no later week was generated (that needs fresh events and the daily schedule). |
08-audit/reviews/P07-fixes.md:9:| B1 | broll.py:250 `create --wait` before the job id is saved; timeout, retry and concurrency submit twice | REAL | `create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks the job up by listing, bound to the prompt hash; `reconcile` finishes it; `--retry-create` is the only path to a second create and only when no job exists. | `BrollRuns`: happy path, `test_create_timeout_keeps_one_reservation_and_never_creates_twice`, `test_unparseable_create_output_is_reconciled_not_repeated`, `test_reconcile_with_no_job_needs_the_explicit_flag_and_books_nothing`, `test_two_matching_jobs_are_not_guessed`, `test_second_run_on_a_locked_folder_is_refused`, `test_parse_job_id_is_strict` |
08-audit/reviews/P07-fixes.md:10:| B2 | broll.py:241 no credit reservation before the job exists | REAL | `reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any job exists. | `test_happy_path_books_credits_before_create_and_binds_the_job_id`, `test_package_cap_refuses_before_create`, `test_failed_job_keeps_the_ledger_row_and_registers_nothing` |
08-audit/reviews/P07-fixes.md:11:| B3 | jevlib.py:33 subprocesses inherit the full process variables (HG4) | REAL | New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pass their own `env`. `record_external_call` takes `env_report` so the run log holds the real report, not a guess. | grep of `subprocess` in `03-pipelines/stills/*.py` shows only `procs.py`; `JevLib` tests; run rows carry `env_report` |
08-audit/reviews/P07-fixes.md:12:| B4 | build.py:64 build does not enforce HG7 | REAL | `build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM. | `BuildGates.test_beat_problems_run_hg7_over_every_string_and_the_vars`, `test_build_refuses_before_writing_anything` |
08-audit/reviews/P07-fixes.md:13:| B5 | render.py:118 cover vars are raw CSS (injection, pseudo-element `$49`) | REAL | `COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file. | `BuildGates.test_cover_vars_cannot_inject_css_or_markup`, `Gates.test_bounds_overflow_and_generated_text` |
08-audit/reviews/P07-fixes.md:14:| B6 | check.py:185 readback trusts stored `passed` and probability | REAL | `check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read. | `test_jev_gate_refuses_missing_or_unverifiable_evidence`, `test_distribution_problems_reject_nan_and_bad_sums` |
08-audit/reviews/P07-fixes.md:15:| B7 | broll.py:279 audio blocks registration only, not the HG6 verdict | REAL | `judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits. | `test_audio_track_fails_hg6`, `test_clip_with_audio_is_not_registered`, `test_wrong_size_clip_is_not_registered` |
08-audit/reviews/P07-fixes.md:16:| W1 | broll.py:224 `--name` path traversal | REAL | `NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal. | `test_names_cannot_leave_the_clip_folder` |
08-audit/reviews/P07-fixes.md:17:| W2 | broll.py:233 resume overwrites the probe, checks headroom first, no prompt binding | REAL | Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt. | `test_changed_prompt_cannot_reuse_a_booked_folder`, `test_legacy_folder_is_adopted_without_spending`, `test_legacy_folder_with_a_job_for_another_prompt_is_refused`, `test_bind_record_refuses_another_prompt_or_model` |
08-audit/reviews/P07-fixes.md:18:| W3 | check.py:195 alt judgments bind only the PNG hash | REAL | Each judgment stores the alt text hash, the DOM text hash, the question and the options; `check_jev` recomputes all of them, so a changed alt text invalidates its judgment. | `Gates.test_alt`, `test_jev_gate_refuses_missing_or_unverifiable_evidence` |
08-audit/reviews/P07-fixes.md:19:| W4 | check.py:139 facts gate optional, substring matching, covers excluded | REAL | The numbers gate is always on and covers slides, covers and alt text. Claims are `{role, nth, text, fact, label}`; `facts.check_bindings` matches whole numbers (digits and number words) in the named run, computes the fact from the review files and requires the label next to it. | `test_numbers_must_be_bound_to_a_fact_and_its_label`, `test_number_words_are_numbers_too`, `test_alt_text_numbers_must_come_from_the_image_or_a_fact` |
08-audit/reviews/P07-fixes.md:20:| W5 | check.py:88 centre-zone checks the block, not the runs | REAL | `check_title_zone` checks the block and every text run of the title, plus clearance from the graphic. | `test_title_run_outside_zone_fails_although_block_is_inside`, `test_title_overlapping_graphic_fails` |
08-audit/reviews/P07-fixes.md:21:| W6 | check.py:105 contrast ignores alpha and background | REAL | The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term. | `test_contrast_uses_alpha_and_visibility`, `test_pixel_contrast_sees_what_css_cannot`, `test_ocr_must_find_headline_and_add_no_number` |
08-audit/reviews/P07-fixes.md:22:| W7 | build.py:112 manifest omits layouts, fonts and tool versions | REAL | `write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl). | `07-outputs/acceptance-01/stills/manifest.json`, `assets/generated/broll-01/manifest.json` |
08-audit/reviews/P07-fixes.md:23:| W8 | test_stills.py:178 no run or failure-sequence tests; NaN accepted | REAL | 36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums. | `test_judge_frames_rejects_nan_none_and_out_of_range`; `python3 -m unittest discover -s stills/tests -t .` in `03-pipelines`: 58 tests OK |
08-audit/reviews/P07-fixes.md:24:| W9 | runlog.py:56 nanosecond call ids trip the Luhn secret scanner | REAL | `runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable. | `test_runlog_call_ids.py` (500 ids, none scanned as a card; the historical id is allowed only in the call slot; a bare 19-digit card still hits); `test_this_engine_tree_is_clean` OK |
08-audit/reviews/P07-fixes.md:25:| W10 | verdicts.json:3 F1 panel waiting and stale | PARTIAL | The stale `blind/still/verdicts.json` no longer exists (folder empty), so nothing stale stands in for a panel. The panel itself is not run: `engine judge asset --type still` needs a matched comparison carousel that a producer supplies (`judge matched` writes only text comparisons), and the script and digest panels have both failed so far. The command part of F1 passes. | `04-agents/judges/still/rubric.json` (4 judges calibrated, 3 slop controls); `judge/matched.py` |
08-audit/reviews/P07-fixes.md:26:| W11 | USE.md:3 E4 clip not yet used in a film | PARTIAL | Honest state, not a code fault. `USE.md` says "not yet placed in a film" and names P06 and P08. It is now written once and never overwritten by a re-run, so the statement cannot be silently replaced. The clip is registered (HG6 passed). E4 passes only when a film uses it. | `assets/generated/broll-01/USE.md`, asset `ast_7501ab0efcc7ac80ed0b` |
08-audit/reviews/P05-fixes.md:13:| B1 | build.py:65 plan text (hook, captions, vars) bypasses the HG7 name and price gates | REAL | New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. `build.py render` then OCRs frames of the finished video with tesseract and fails on a name or price; with no OCR engine it fails closed. `claims.md` gains `price_patterns` (currency, usd/dollars/bucks, "N per/a month/year/seat/user"). `brand.json` gains `name_candidates`. | `test_planted_name_fails_on_every_route` (5 routes), `test_planted_price_fails_on_every_route` (4), `test_name_split_over_caption_cues_is_caught`, `test_name_disguised_with_punctuation_is_caught`, `test_name_candidate_is_withheld_too`, approved-name and approved-price pass tests, `test_ocr_gate_catches_a_name_and_a_price_in_rendered_frames`, `test_ocr_gate_fails_closed_without_an_engine`. Real render: `qc: PASS (21 frames OCR'd with tesseract)`. |
08-audit/reviews/P05-fixes.md:14:| B2 | build.py:105 blocks keep stale approval flags from the last `mb sync` | REAL | `build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`. | `test_revoked_approval_cannot_survive_in_a_rebuild`, `test_withheld_name_is_not_embedded_in_blocks`, `test_brand_js_never_embeds_a_withheld_name`. |
08-audit/reviews/P05-fixes.md:15:| B3 | build.py:57 any `--out` is rmtree'd; block names unrestricted | REAL | `safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names must be in the catalog (the 12 folders). Vars are checked against `params.schema.json` (unknown key, type, maxLength). | `test_out_may_not_be_or_contain_a_source_tree` (6 targets), `test_out_inside_the_repo_outside_assets_is_refused`, `test_unmarked_nonempty_out_is_never_deleted`, `test_symlinked_out_is_refused`, `test_rejected_plan_leaves_the_previous_marked_build_alone`, `test_block_names_are_restricted_to_the_catalog`, `test_unknown_and_oversized_vars_rejected`. |
08-audit/reviews/P05-fixes.md:16:| B4 | safe-zones.json:5 no phone overlay evidence, yet marked adopted | REAL, PERSON | An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies one. D7 stays blocked on this item. Steps: `05-brand/references/PHONE-CAPTURE-NEEDED.md`. | `test_shipped_safe_zone_is_not_claimed_as_phone_confirmed`, `test_phone_overlay_records_a_9x16_capture`. |
08-audit/reviews/P05-fixes.md:17:| W1 | safe-zones.json:14 adopted box is not the true intersection (x 780-888 allowed below y 840); block positions hardcoded | REAL (partly) | `adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`outside_safe_zone`), which `mb check` now turns into a FAIL. Moving block positions from the JSON is not done: positions stay in each block's CSS, by design, and the check is the guard. | `test_zone_intersection_matches_the_shipped_file`, `test_a_single_box_that_ignores_the_narrower_band_is_caught`, `test_caption_band_outside_the_intersection_is_caught`, `test_validate_fails_when_zones_drift`. Manual negative: a lower-third moved to x 700, y 1500 gave `outside_safe_zone` for "On screen" and the line. |
08-audit/reviews/P05-fixes.md:18:| W2 | repeated blocks overwrite the same composition file and ids | REAL | Each repeat gets `{name}-{k}.html`, composition id `mb-{name}-{k}`, slot id `slot-{name}-{k}`, and its own timeline key. | `test_two_lower_thirds_get_their_own_files_and_ids`, `test_duplicate_blocks_pass_hyperframes_check` (real `hyperframes check`). |
08-audit/reviews/P05-fixes.md:19:| W3 | four words per caption chunk do not guarantee two lines | REAL | `group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected. | `test_chunks_never_exceed_two_lines_at_the_caption_width`, `test_a_word_wider_than_the_box_is_rejected`, `test_built_caption_cues_carry_chunk_marks`. |
08-audit/reviews/P05-fixes.md:20:| W4 | caption cue timing not validated | REAL | `validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written. | `test_bad_cues_are_rejected` (12 cases: equal, reversed, out of order, overlap, past the slot, no slot, NaN, inf, empty word, two words, string time, missing key). |
08-audit/reviews/P05-fixes.md:21:| W5 | footage swap overwrites the shared `clip.mp4` | REAL | `swap-footage` stores `footage/clip-<sha12>.mp4` and records the full sha256 in the plan. `build` refuses footage whose bytes no longer match. | `test_swap_is_content_addressed_and_never_overwrites`, `test_build_refuses_footage_that_changed_after_the_plan`. |
08-audit/reviews/P05-fixes.md:22:| W6 | ffprobe result unused; short clips pass | REAL | `swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan. | `test_swap_rejects_footage_shorter_than_the_plan`, `test_swap_rejects_non_video`. |
08-audit/reviews/P05-fixes.md:23:| W7 | duration lint reads only the first literal | REAL | `mb lint_block` resolves every `duration` and `d` (literal or arithmetic) and errors on an unresolvable expression or a computed `ease`, unless the tween is marked `/*long*/` or `constant-motion`. The timeline spine (2.7 s at 5 steps) is marked `/*long*/`. | `test_second_literal_duration_is_checked_not_only_the_first`, `test_computed_duration_or_ease_fails` (4), `test_long_arithmetic_duration_over_the_cap_fails`, `test_long_marker_allows_a_long_computed_duration`; `mb lint-motion: PASS` on all 12 blocks. |
08-audit/reviews/P05-fixes.md:24:| W8 | rebrand test compares against saved PNGs | REAL | `mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects found while doing this and fixed: the temp copy dropped every `*.png`, including `_shared/media/rehearsal-terminal.png`, so screen-frame-zoom rendered without its still (now only `frame-*.png` and the contact sheet are skipped); and an `--only` run overwrote the full report (now it leaves the report alone). | `mb rebrand-test`: 12/12 CHANGED, control max 0.00 on every block, no stale-frame drift note. |
08-audit/reviews/P05-fixes.md:25:| W9 | `--proof` silently does nothing with check, render and snap | REAL | `--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`. | `test_proof_dispatches_the_requested_command` (5 cases), `test_proof_with_swap_footage_is_rejected`. Real run: `build.py --proof` gave `qc: PASS (6 frames OCR'd with tesseract)`. |
08-audit/reviews/P05-fixes.md:26:| W10 | the "real screen capture" is a Pillow reconstruction; "first try" and "real terminal" claims unsupported | REAL | Relabelled everywhere as "drawn from real check output". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The "first try" and "real terminal" claims are removed from the lower-third and screen-frame-zoom defaults (now "Real check output, drawn as a terminal" and "Check output from the real log"), the READMEs and `template.json`. While re-running, `lint-copy` caught the word "results" (a banned claim word) in my first rewording; it was changed. | `mb lint-copy: PASS`; regenerated `_shared/media/rehearsal-terminal.png` and `footage/rehearsal.mp4` (sha256 `b51e3a6c...74dbf5`, keyframe every 30 frames, which also removed a sparse-keyframe warning). |
08-audit/reviews/P06-fixes.md:20:B1 `qc/checks.py:334` quiet-word check never compares source with cut. CONFIRMED.
08-audit/reviews/P06-fixes.md:24:B2 `qc/checks.py:403` any truthy `human_tick` passes. CONFIRMED.
08-audit/reviews/P06-fixes.md:28:B3 `sensitive.py:140` masks cover only +-0.26 s around sampled hits. CONFIRMED.
08-audit/reviews/P06-fixes.md:32:B4 `run.py:207` pack holds an unmasked proxy of the whole original and the whole transcript. CONFIRMED.
08-audit/reviews/P06-fixes.md:36:B5 `qc/runner.py:39` QC trusts an existing `redactions.json`. CONFIRMED.
08-audit/reviews/P06-fixes.md:40:B6 `run.py:140` no lock on version allocation. CONFIRMED.
08-audit/reviews/P06-fixes.md:44:B7 `timing.py:211` CTC subprocess inherits parent credentials. CONFIRMED.
08-audit/reviews/P06-fixes.md:48:B8 `run.py:253` every non-rehearsal source becomes `postable: true`. CONFIRMED.
08-audit/checks/reviews/transcripts/P11-sol.md:5:model: gpt-6.1-sol
08-audit/checks/reviews/transcripts/P11-sol.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/P11-sol.md:15:codex
08-audit/checks/reviews/transcripts/P11-sol.md:61:| Thought | Reality |
08-audit/checks/reviews/transcripts/P11-sol.md:210:| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
08-audit/checks/reviews/transcripts/P11-sol.md:228:| Excuse | Reality |
08-audit/checks/reviews/transcripts/P11-sol.md:1387:| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
08-audit/checks/reviews/transcripts/P11-sol.md:2150:model: none for figures. Every number, rank, winner and loser comes from code (`03-pipelines/measure`, `03-pipelines/learn`). A model (Opus 5.5) may only help word a proposal after the facts file exists, and never changes a figure in it.
08-audit/checks/reviews/transcripts/P11-sol.md:3993:codex
08-audit/checks/reviews/transcripts/P11-sol.md:8027:| F1 | `business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as "1"; no staleness | Real (BLOCK) | `03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises | `BusinessExport` tests (5), `test_malformed_export_does_not_break_the_build` |
08-audit/checks/reviews/transcripts/P11-sol.md:8028:| F2 | Timezone only checked for non-empty | Real (WARN) | `parsers._tz` requires an IANA name (`zoneinfo`) | `test_timezone_must_be_a_real_iana_name` |
08-audit/checks/reviews/transcripts/P11-sol.md:8029:| F3 | TikTok CSV with no capture time or timezone raised an uncaught `ParseError` | Real (BLOCK) | `parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get` | `test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash` |
08-audit/checks/reviews/transcripts/P11-sol.md:8030:| F4 | Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref` | Real (WARN) | `parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only) | `test_confirmation_needs_a_reference` |
08-audit/checks/reviews/transcripts/P11-sol.md:8031:| F5 | `store.ingest` crashed on a post with a naive `posted_at` | Real (BLOCK) | wrapped into an `orphans` entry with a reason; `check_windows` also guards it | `test_naive_post_time_is_an_orphan_not_a_crash` |
08-audit/checks/reviews/transcripts/P11-sol.md:8032:| F6 | `--now` with a naive time crashed with a traceback (both CLIs) | Real (WARN) | both `_now` use `windows.parse_ts` and exit with one clear line | `test_bad_now_is_a_clean_message` |
08-audit/checks/reviews/transcripts/P11-sol.md:8033:| F7 | H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass | Real (BLOCK) | `demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live | `test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies` |
08-audit/checks/reviews/transcripts/P11-sol.md:8034:| F8 | The experiment hypothesis always said "3-second-hold lift" and the stop rule named no metric | Real (WARN) | `experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped | `Experiments.test_metric_follows_the_variable_and_the_stop_rule_names_it` |
08-audit/checks/reviews/transcripts/P11-sol.md:8035:| F9 | Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording | Real (WARN) | key now holds a hash of `monday.md` (without its "computed at" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over | `test_a_changed_proposal_supersedes...`, `test_review_row_carries_the_content_hash...` |
08-audit/checks/reviews/transcripts/P11-sol.md:8036:| F10 | Markdown table cells did not escape `\|` or line breaks | Real (WARN) | `review._cell` | `test_pipes_in_values_do_not_break_the_table` |
08-audit/checks/reviews/transcripts/P11-sol.md:8037:| F11 | `dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice | Real (WARN) | `BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match | `test_dashboard_json_leads_with_the_brief_measures` |
08-audit/checks/reviews/transcripts/P11-sol.md:8038:| F12 | SQL strings in `dashboard.json` interpolated the engine name unescaped | Real (WARN) | `_q()` doubles single quotes | `test_sql_in_dashboard_json_escapes_quotes` |
08-audit/checks/reviews/transcripts/P11-sol.md:8039:| F13 | No-network check only matched `https?://` and `<script` | Real (WARN) | `network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it | `test_the_network_check_catches_every_way_to_load_something` |
08-audit/checks/reviews/transcripts/P11-sol.md:8040:| F14 | Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely | Real | 12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails | `bin/engine test --only measure`, `--only learn` |
08-audit/checks/reviews/transcripts/P11-sol.md:8041:| F15 | Dashboard is dark only | False | Brand template is dark; the approved design is kept unchanged | `06-templates/dashboard/dashboard.template.html` |
08-audit/checks/reviews/transcripts/P11-sol.md:8042:| F16 | Business export path is fixed, not an argument | False (by design) | A fixed path means no caller can point the engine at another file; read-only | `business.export_path` |
08-audit/checks/reviews/transcripts/P11-sol.md:8043:| F17 | Small-n winners and losers are proposed with 2 posts | False | The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays "not tuned" under 30 | `monday.md` calibration and note |
08-audit/checks/reviews/transcripts/P11-sol.md:8044:| F18 | `decided_by` is not gated by the learn code | False | A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty | `experiment and review rows stored, nothing applied` |
08-audit/checks/reviews/transcripts/P11-sol.md:8045:| F19 | The orphan side effect (a post with no metrics) fails more than the join check in H1 | False | Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it | `test_orphan_post_fails_h1` |
08-audit/checks/reviews/transcripts/P11-sol.md:8122:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9156:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9675:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9677:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9680:- BLOCK [measure/cli.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/cli.py:13): The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled commands or update their callers, and test every scheduled command independently.
08-audit/checks/reviews/transcripts/P11-sol.md:9681:- BLOCK [learn/review.py:279](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:279): Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes; changed proposals need a new version and decision.
08-audit/checks/reviews/transcripts/P11-sol.md:9682:- BLOCK [learn/spotcheck.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:176): Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figure across HTML, JSON, Monday text, facts and independently computed SQL results.
08-audit/checks/reviews/transcripts/P11-sol.md:9683:- WARN [learn/dashboard.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:188): Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric before aggregation.
08-audit/checks/reviews/transcripts/P11-sol.md:9684:- WARN [learn/join.py:65](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/join.py:65): Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and dispute handling.
08-audit/checks/reviews/transcripts/P11-sol.md:9685:- WARN [learn/lift.py:51](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/lift.py:51): Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by parsed timestamps.
08-audit/checks/reviews/transcripts/P11-sol.md:9686:- WARN [learn/review.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:140): Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately from historical baseline posts.
08-audit/checks/reviews/transcripts/P11-sol.md:9687:- WARN [learn/calibrate.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/calibrate.py:43): Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’s correlation and eligible-post count independently.
08-audit/checks/reviews/transcripts/P11-sol.md:9688:- WARN [learn/review.py:149](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:149): Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against its registered rules before proposing the next experiment.
08-audit/checks/reviews/transcripts/P11-sol.md:9689:- WARN [learn/spotcheck.py:132](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:132): The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply the validated export contract throughout checking and add end-to-end malformed-export tests.
08-audit/checks/reviews/transcripts/P11-sol.md:9690:- WARN [learn/dashboard.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:221): Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reasons beside affected measures.
08-audit/checks/reviews/transcripts/P11-sol.md:9691:- WARN [learn/dashboard.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:152): With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separately.
08-audit/checks/reviews/transcripts/P11-sol.md:9692:- WARN [measure/store.py:193](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/store.py:193): A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and report invalid posts consistently.
08-audit/checks/reviews/transcripts/P11-sol.md:9693:- WARN [measure/parsers.py:247](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/parsers.py:247): Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.
08-audit/checks/reviews/transcripts/P11-sol.md:9694:- WARN [learn/verify.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/verify.py:85): H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate rehearsal demonstration requirements from live invariants and evaluate calibration according to eligible counts.
08-audit/checks/reviews/transcripts/P11-sol.md:9695:- WARN [learn/spotcheck.py:59](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:59): SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.
08-audit/checks/reviews/transcripts/P11-sol.md:9696:- WARN [learn/cli.py:142](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/cli.py:142): Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including business and citation sources, and generate cohort-accurate provenance.
08-audit/checks/reviews/transcripts/P11-sol.md:9697:- WARN [manifest.json:8](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/manifest.json:8): The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and verify its hashes before retaining PASS claims.
08-audit/checks/reviews/transcripts/P11-sol.md:9698:- WARN [learn/review.py:174](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:174): Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text rendering tests.
08-audit/checks/reviews/transcripts/P11-sol.md:9701:tokens used
08-audit/checks/reviews/transcripts/P11-sol.md:9705:- BLOCK [measure/cli.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/cli.py:13): The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled commands or update their callers, and test every scheduled command independently.
08-audit/checks/reviews/transcripts/P11-sol.md:9706:- BLOCK [learn/review.py:279](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:279): Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes; changed proposals need a new version and decision.
08-audit/checks/reviews/transcripts/P11-sol.md:9707:- BLOCK [learn/spotcheck.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:176): Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figure across HTML, JSON, Monday text, facts and independently computed SQL results.
08-audit/checks/reviews/transcripts/P11-sol.md:9708:- WARN [learn/dashboard.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:188): Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric before aggregation.
08-audit/checks/reviews/transcripts/P11-sol.md:9709:- WARN [learn/join.py:65](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/join.py:65): Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and dispute handling.
08-audit/checks/reviews/transcripts/P11-sol.md:9710:- WARN [learn/lift.py:51](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/lift.py:51): Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by parsed timestamps.
08-audit/checks/reviews/transcripts/P11-sol.md:9711:- WARN [learn/review.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:140): Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately from historical baseline posts.
08-audit/checks/reviews/transcripts/P11-sol.md:9712:- WARN [learn/calibrate.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/calibrate.py:43): Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’s correlation and eligible-post count independently.
08-audit/checks/reviews/transcripts/P11-sol.md:9713:- WARN [learn/review.py:149](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:149): Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against its registered rules before proposing the next experiment.
08-audit/checks/reviews/transcripts/P11-sol.md:9714:- WARN [learn/spotcheck.py:132](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:132): The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply the validated export contract throughout checking and add end-to-end malformed-export tests.
08-audit/checks/reviews/transcripts/P11-sol.md:9715:- WARN [learn/dashboard.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:221): Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reasons beside affected measures.
08-audit/checks/reviews/transcripts/P11-sol.md:9716:- WARN [learn/dashboard.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:152): With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separately.
08-audit/checks/reviews/transcripts/P11-sol.md:9717:- WARN [measure/store.py:193](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/store.py:193): A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and report invalid posts consistently.
08-audit/checks/reviews/transcripts/P11-sol.md:9718:- WARN [measure/parsers.py:247](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/parsers.py:247): Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.
08-audit/checks/reviews/transcripts/P11-sol.md:9719:- WARN [learn/verify.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/verify.py:85): H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate rehearsal demonstration requirements from live invariants and evaluate calibration according to eligible counts.
08-audit/checks/reviews/transcripts/P11-sol.md:9720:- WARN [learn/spotcheck.py:59](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:59): SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.
08-audit/checks/reviews/transcripts/P11-sol.md:9721:- WARN [learn/cli.py:142](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/cli.py:142): Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including business and citation sources, and generate cohort-accurate provenance.
08-audit/checks/reviews/transcripts/P11-sol.md:9722:- WARN [manifest.json:8](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/manifest.json:8): The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and verify its hashes before retaining PASS claims.
08-audit/checks/reviews/transcripts/P11-sol.md:9723:- WARN [learn/review.py:174](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:174): Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text rendering tests.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '1,85p' 08-audit/reviews/P03-fixes.md && sed -n '1,65p' 08-audit/reviews/P04-fixes.md && rg -n '\"kind\": \"review\"|\"status\": \"(fixed|tracked|open|partial)\"' 08-audit/findings.jsonl | head -n 12 && cat 07-outputs/acceptance-01/aeo/HUMAN-needed.json && cat 07-outputs/acceptance-01/email/HUMAN-needed.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# P03 fixes after the Sol review

Review: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P03-sol.md` (6 BLOCK, 10 WARN, 1 NIT).
Fixed on 2026-11-19. Nothing committed. Root: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`.
Tests after the fixes: `bin/engine test --only links` 10 OK, `--only intel` 72 OK, `--only digest` 31 OK.
Full `bin/engine test`: 444 run, 4 fail, none in P03 files: the known email lint failure (`_lib...test_lint_passes_for_the_pipelines_here`, lint says `intel` is clean), `test_email_lint.GoodDrafts` (email) and two `test_aeo_pages.Claims` (AEO pages).

Verdict key: REAL = confirmed in code and fixed. PARTIAL = the code part is fixed, a person or another package holds the rest. All 17 were checked against the code; none was false.

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| B1 | Claude gets remote text with tools on (`intel/judge.py:88`) | REAL | `LOCKDOWN = --tools "" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`. | `intel/tests/test_intel_judge.py` checks the argv of each call. |
| B2 | Watchlist approval trusts `--by` and any `--ref` (`intel/cli.py:148`) | REAL | `--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` allowlist, unedited, no bot, within the TTL, no later reject or revoke). `watchlist approve` reads the thread, re-computes the digest and marks only the listed creators active, storing `approved_by`, `approval_ref`, `approval_list_hash`, `approved_channel_id`. `runner.run` refuses an `active` row without that record or whose channel id changed. | `intel/tests/test_intel_approval.py` (11 tests: old flags gone, bot, edited, unlisted user, wrong digest, later reject, expiry, list changed, reader failure, runner skip). Live: card posted (ts 1795093578.947039, digest `5282fef548ec`); `watchlist approve` read Slack and returned "not approved: no approving reply" (exit 3). |
| B3 | Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`) | REAL | `collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively. | New tests in `test_intel_rules.py` (four identical copies = one origin). Planted trend case: raw 3, independent 2, `watching`. |
| B4 | Rejected AEO candidates fill empty slots (`compose.py:61`) | REAL | `pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall. | `ValidatedAeoOnly` tests. Live: digest shows 1 validated AEO change of 24 checked headlines and says it was not padded. The two earlier fallbacks (a model release, `llm-gemini 0.38`) are gone. Count varies run to run (2, then 1) because a model validates; it never pads. |
| B5 | C1 incomplete: 20 proposed creators, 81 of 100 hooks | PARTIAL | Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented. | `c1-waiting.json` (status `waiting_on_person`, digest and card ts), `transcripts.json`, `notebooklm-handoff.json` (status `blocked`, loaded 0). Hooks 81, all typed, max 24 words. |
| B6 | C4 failed the blind panel (Carbon 3.67, Grok 4.0, Opus 3.5) | PARTIAL | Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses ("digest has only 0 active family(ies)"; `judge status` shows digest calibration not eligible), which is P10 work in progress. C4 stays failed until P10 restores the digest calibration and the panel is run. Also, AEO is 1 of 3, so the done_when count itself is short. | `engine judge status`; the error text above. |
| W1 | Displayed averages rebuilt from a smoothed ratio (`render.py:66`) | REAL | Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts ("13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3"). | `SnapshotsAndBaselines` tests; live rising rows hold `prior_21d`. |
| W2 | Weekly keyword keys froze rows while observations changed (`runner.py:514`) | REAL | `_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row. | `Upsert` tests in `test_intel_p03fixes.py`. Live: 9 rising observations, 0 differ from the store. |
| W3 | Digest read duplicate daily outlier snapshots (`build.py:84`) | REAL | `choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`. | Live `digest.json` `stats`: 59 snapshots, 59 posts, 36 in the window, window 45 days (AEO) or 30 (outliers). |
| W4 | Missing Jev gate answers pass (`judge.py:211`) | REAL | `idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns "unresolved"; `make_ideas` labels them held out, not counted. | `IdeaGatesComplete` tests. |
| W5 | `--reuse-ideas` accepts any cache (`build.py:153`) | REAL | `ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked. | `IdeaCache` tests. Live: a reuse run printed "ideas.json not reused: it was made for another selection". |
| W6 | Any second hook labelled "Spoken opener" (`choose.py:75`) | REAL | `pick_outliers` keeps `opener_kind`; the label is "Spoken opener" only for `spoken-opener`, else "From the description". | Digest tests; Starter Story now reads "From the description". |
| W7 | P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`) | REAL, not mine | Not edited (P10 owns it). Verified: `redact_text` on the live digest makes 18 replacements, including "[tool] Code", "[tool] Hydrogen" and inside URLs ("llm-[tool]"), because `_LINT_RE` also hits subject names. Handoff to P10: redact only maker attribution (`_ATTRIBUTION`, "made with X"); keep subject mentions and URLs, or map each distinct subject to a stable neutral label ("Tool A"); never edit inside a URL. | Command run: `core.redact_text(digest.md)`. |
| W8 | Inbox creators ignored; no channel ids (`runner.py:371`) | REAL | `sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id. | `ChannelResolve` and `RunnerEvidence` tests. |
| W9 | Transcript failures collapse to null; no NotebookLM record (`transcript_worker.py:19`) | REAL | Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights). | `Transcripts` tests; live files. |
| W10 | Manifests have empty `inputs` (`runner.py:542`) | REAL | Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights. | Live: intel manifest 4 inputs, 5 outputs; digest manifest 4 inputs. `RunnerEvidence` test. |
| W11 | Hooks limited by characters, up to 45 words (`runner.py:128`) | REAL | `QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`. | `QuoteCap` tests; live max hook is 24 words. |
| N1 | `links/` outside package ownership | REAL | `links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`. | `CliExitCodes` (exit 0 only walled, 1 dead, 2 no links). Live `engine links check`: 32 checked, 32 ok, 0 walled, 0 dead. |

## Also changed
Docs aligned with the code: `03-pipelines/intel/PIPELINE.md`, `04-agents/niche.md`, `04-agents/roles/intel-scout.md`, `04-agents/roles/inbox-router.md` (now v1.1.0), `intel/watchlist.json` note, `inputs/watchlist.json` note, `watchlist-proposal.md` (new approval steps), digest card text. A correction was posted to #agent-inbox (ts 1795093959.589809) because the earlier digest card (ts 1795092060.906559) said 3 AEO changes.
A new digest card was not posted: the build refuses to post when counts are short.

## Interfaces for later packages
- `07-outputs/acceptance-01/intel/ideas.json`: `{binding, ideas, rejects}`.
- `digest.json`: `aeo[].validated`, `aeo_candidates` (count), `stats` {outlier_snapshots, outlier_posts, outlier_posts_in_window, reporting_window_days}; outlier items carry `opener_kind`.
- `transcripts.json`, `notebooklm-handoff.json`, `inputs/*.json` in the intel folder.
- `data/watchlist-approval-request.json`: digest, channel, ts, handles, channel ids.
- `intel.runner._upsert` pattern for versioned rows; `sources.fetch_transcripts` returns dicts; `choose.latest_snapshots`; keyword `data` has `prior_21d`, `prior_weekly_avg`, `smoothing`.

## Still open
- C1: a person replies `approve 5282fef548ec` in the Slack card thread (ts 1795093578.947039). Then `bin/engine intel watchlist approve`.
- Hooks 81 of 100 until YouTube lifts the transcript block. The block hit `youtube-transcript-api` this run.
- C4: P10 must restore the digest calibration; then re-run the panel. AEO is 1 validated change, so the "3 AEO changes" count is short.
- P10: W7 redaction handoff above.
- Orchestrator: add `03-pipelines/links/` to P03 `files_owned` in `01-plan/WORKLIST.json`.
# P04 fixes after the Sol review

Review: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P04-sol.md` (7 BLOCK, 7 WARN).
Fixed on 2026-11-19. Nothing committed. Root: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`.
Tests after the fixes: `bin/engine test --only script` 80 OK, `--only plan` 34 OK. The week was regenerated live (`bin/engine script week --fresh`, Sonnet 5.5, Opus 5.5, Sol, Carbon, Grok, Jev; no DeepSeek spend), then `calendar build`.

Verdict key: REAL = confirmed in code and fixed. PARTIAL = the code part is fixed, a person or another package holds the rest. All 14 were checked against the code; none was false.

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| B1 | Merge must keep false hook words (`pipeline.py:415`) | REAL | The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test showed the refused words had stayed in the script body; fixed) and `critique.json` records `hook_change_refused`. A new Jev `supported` gate checks every hook against the cited facts. Hook variants now see the facts. | `Critique` tests (replaced everywhere, replacement must pass the gates, refused change leaves the old hook). Live Day 1: the editor asked for "Meagan doesn't want to be on camera." and the gates refused it (`hook_change_refused` in `week/day-01/critique.json`). |
| B2 | Day 7 films Meagan; batch sheet allows Day 8; `HOUSE_RULES` says "of the week" (`day-07.md:60`) | REAL | `rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day. | `MeaganAndWeek` lint tests; `PlanValidation` tests. Live: she appears only in Day 1 notes (`grep -il meagan` hits are mentions, S15 passes on all 8). |
| B3 | DeepSeek charges carry a hardcoded standing-default as approval (`lanes.py:37`) | PARTIAL | No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes the 50 variants with Sonnet and `hooks.json` and the manifest record `generator` (lane, model, why). `lanes.deepseek_request(scope)` makes the request a person registers. | `test_script_lanes.py` (gate tests), `Gates.test_deepseek_without_approval_falls_back_to_sonnet`. Live: all 8 days used Sonnet; `data/spend.jsonl` has no new DeepSeek row. OPEN FOR A PERSON: the 8 earlier DeepSeek rows in `data/spend.jsonl` still carry the standing default; they need a real SPEND approval or a person-approved policy. I cannot self-approve. |
| B4 | E02 counts every hook row as "opening lines" (`corpus.py:128`) | REAL | `corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says "titles and description lines", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated. | `test_script_hook_filters.py` / corpus tests; the Day 5 script no longer says "87 opening lines" (Day 5 now cites "59 outliers"). |
| B5 | Failed idea gates and a failed hook round fall back to an ungated seed (`pipeline.py:263`) | REAL | A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week before any drafting. | `Gates` tests: outage, blocked idea sent back, idea that stays blocked, all variants rejected plus bad seed, seed that breaks a filter, good seed passes, second round. Live: first run failed Day 4 closed ("planner's seed fails the same checks"); after the second-round fix all 8 days pass. |
| B6 | JSON salvage hides a cut-off `findings` list (`lanes.py:101`) | REAL | Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`. | `test_script_lanes.py` (strict mode, required keys). |
| B7 | No blind-panel evidence for the final scripts (`scripts.json:2`) | PARTIAL, not mine | The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). | Rubric C2 below. |
| W1 | Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`) | REAL | Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again. | `test_a_changed_input_runs_the_steps_again`, `test_rehearsal_and_live_caches_are_apart`, resume test. |
| W2 | Critique validation lets findings vanish; success excludes S14 (`lint.py:447`) | REAL | `check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it. | `Critique` and lint tests; `bin/engine script lint` PASS with S14 on all 8. |
| W3 | Weekly hours trust `hours_week` (`build.py:185`) | REAL | `week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label. | `WeekHours` tests (wrong label, hours moved between weeks, bad values, Monday math, later-batch folders). |
| W4 | Week lint accepts any 8 files; impossible dates pass (`lint.py:519`) | REAL | `lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`. | `MeaganAndWeek` tests (duplicate, missing, extra day, impossible date). |
| W5 | Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542`) | REAL | The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids. | `test_full_week` (inputs hashed, roles script, critique, hooks, batch-sheet, index). Live manifest: 10 inputs, 26 outputs. |
| W6 | Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`) | REAL | `lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it. | `AdapterErrors.test_a_judge_error_becomes_a_lane_error` (retried more than once). |
| W7 | `--from` refused after Day 8 (`cli.py:79`) | REAL | `batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder. | `LaterWeeks` tests (batch maths, second week with fresh events and its own folder, Day 15 recap, no fresh events stops, Day 65 to 66 end). Not run live: no later week was generated (that needs fresh events and the daily schedule). |

## Also changed
`04-agents/roles/{story-miner,planner,idea-judge,scriptwriter,mentor}.md` are v1.1.0 with the new placeholders; `03-pipelines/script/PIPELINE.md` documents batches, the fingerprint cache, the DeepSeek approval and the new gates; `plan/brief.py` finds a later batch's script file.

## Interfaces for later packages
- `week/scripts.json` (`days[]` with `day`, `file`, `event_id`, hashes), `week/manifest.json`, `week/day-NN/critique.json` (`reviewers.sol|carbon`, `merged.accepted|rejected|reason`), `week/day-NN/hooks.json` (`generator`, `first_round`, `seed_check`, `final`).
- Later batches: `bin/engine script week --from YYYY-MM-DD` writes `07-outputs/acceptance-01/week-dNN/`; `plan.build.week_scripts` merges all folders.
- `lanes.deepseek_request(scope)` and `lanes.deepseek_approval(scope)` for the SPEND approval; `lint.lint_week(week_dir, first_day=, last_day=)`.
{
  "note": "Written by `engine aeo package`. This file lists what only a person can do. It carries no tick.",
  "status": "OPEN",
  "ticked_by": null,
  "ticked_on": null,
  "to_do": [
    {
      "id": "H1",
      "supplies": "a tick per claim",
      "what": "Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in its evidence snapshot. 85 claims across 3 pages have no tick. `engine aeo lint --require-tick` fails until they do.",
      "who": "Meagan (ZAB-69)"
    },
    {
      "id": "H2",
      "supplies": "the publish, by a person",
      "what": "Approve publishing the three pages on the live site and apply `site-fixes/APPLY.txt` (llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD). The engine never publishes; it writes local files and a preview.",
      "who": "the ZAB-69 approver"
    },
    {
      "id": "H3",
      "supplies": "a raw browser capture per engine",
      "what": "Google AI Mode and Perplexity were not observed in the live run (they need a signed-in browser). Capture them with a browser run and pass `engine aeo track --ui google_ai_mode=<file>`. Until then they stay MISSING, never zero.",
      "who": "a person with the browser sign-in (ZAB-70)"
    }
  ]
}
{
  "drafts": [
    "cold-a-2.eml",
    "cold-a-3.eml",
    "cold-b-1.eml",
    "cold-b-2.eml",
    "cold-b-3.eml",
    "cold.eml",
    "warm-founding.eml",
    "warm-tester.eml",
    "warm.eml"
  ],
  "note": "Written by `engine email package`. This file lists what only a person can do. It carries no tick. A tick is the person's own edit, with their name and the date.",
  "status": "OPEN",
  "ticked_by": null,
  "ticked_on": null,
  "to_do": [
    {
      "id": "H1",
      "supplies": "rel:<ref> and one sentence per person",
      "what": "Confirm the real relationship behind each warm draft. The relationship text in the drafts is a rehearsal fixture, not a fact. Supply the real connection from the contact record in zs-business (ZAB-32)."
    },
    {
      "id": "H2",
      "supplies": "one reply per draft",
      "what": "Read the exact text of every draft and approve it. Approval is a Slack reply `approve <12 hex>` on the review card for that draft, from an allowlisted person (03-pipelines/gate)."
    },
    {
      "id": "H3",
      "supplies": "cleared_by and evidence per ticket",
      "what": "Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in 06-templates/email/blockers.json, with the evidence for each."
    },
    {
      "id": "H4",
      "supplies": "mailbox, postal address",
      "what": "Cold mail only: supply the real sender mailbox on the chosen domain and the real postal address (06-templates/email/footers.json, approved=true)."
    },
    {
      "id": "H5",
      "supplies": "DNS records at the chosen domain (ZAB-71, ZAB-40)",
      "what": "Cold mail only: the sender domain must pass `engine email preflight` (SPF, DKIM, DMARC, unsubscribe headers)."
    },
    {
      "id": "H6",
      "supplies": "directory file, vault entry",
      "what": "Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY)."
    }
  ],
  "who": {
    "approver": "the ZAB-55 approver (open: Devin, Alex or Meagan)",
    "note": "BRIEF hard rule: a person approves every send to a real person."
  }
}

exec
/bin/zsh -lc "rg --files -g '.mise.toml' -g 'mise.toml' -g '.tool-versions' -g 'pyproject.toml' -g 'pytest.ini' -g 'conftest.py' -g '__init__.py' . ../.mise.toml ../mise.toml && command -v python3 && command -v mise && sed -n '1,90p' 03-pipelines/_lib/tests/helpers.py && sed -n '1,180p' 03-pipelines/gate/identity.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
rg: ../.mise.toml: No such file or directory (os error 2)
rg: ../mise.toml: No such file or directory (os error 2)
./03-pipelines/aeo/__init__.py
./03-pipelines/intel/__init__.py
./03-pipelines/qc/__init__.py
./02-stack/openmausbot/tests/__init__.py
./03-pipelines/script/__init__.py
./03-pipelines/qc/tests/__init__.py
./08-audit/gate-tests/conftest.py
./03-pipelines/learn/__init__.py
./03-pipelines/verify/__init__.py
./03-pipelines/learn/tests/__init__.py
./03-pipelines/product/__init__.py
./03-pipelines/measure/__init__.py
./03-pipelines/verify/tests/__init__.py
./03-pipelines/ops/__init__.py
./03-pipelines/stills/__init__.py
./03-pipelines/measure/tests/__init__.py
./06-templates/motion/_tests/conftest.py
./03-pipelines/product/tests/__init__.py
./03-pipelines/_lib/__init__.py
./03-pipelines/ops/tests/__init__.py
./03-pipelines/stills/tests/__init__.py
./03-pipelines/gate/__init__.py
./03-pipelines/digest/__init__.py
./03-pipelines/_lib/tests/__init__.py
./03-pipelines/judge/__init__.py
./03-pipelines/plan/__init__.py
./06-templates/video/daily-v1/_tests/pytest.ini
./06-templates/video/daily-v1/_tests/conftest.py
./03-pipelines/cut/__init__.py
./03-pipelines/cut/tests/__init__.py
./03-pipelines/links/__init__.py

codex
The code accepts any Slack approval ledger entry as the D6 privacy tick. I also confirmed that AEO and email decisions bind instruction notes rather than the assets being approved. I’ll use temp fixtures and injected readers to probe these paths without contacting Slack.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "command -v python3; command -v mise; sed -n '1,80p' 03-pipelines/_lib/tests/helpers.py; sed -n '1,175p' 03-pipelines/gate/identity.py; sed -n '1,100p' 03-pipelines/_lib/atomic.py; sed -n '1,90p' bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./.local/share/mise/shims/python3
/opt/homebrew/bin/mise
"""Shared test helpers: a throwaway engine root with the stack files copied in."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import paths
from _lib.data import Store

REAL_ROOT = paths.DEFAULT_ROOT


def creator(handle: str = "h", **kw) -> dict:
    row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
           "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
           "rights_note": "test row; no third-party material"}
    row.update(kw)
    return row


class RootCase(unittest.TestCase):
    """Each test gets its own empty engine root (data/, 02-stack/)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        for name in ("budget.json", "versions.lock.json"):
            shutil.copy(REAL_ROOT / "02-stack" / name, self.root / "02-stack" / name)
        self.store = Store(self.root)
        self.store.ensure_files()
"""Human identity for approvals (SPEC 4.2 rule 2).

An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from _lib import paths

CARRIERS = ("slack_thread", "plane_comment")
GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
VERBS = ("approve", "reject", "revoke")
_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
SLACK_OK_SUBTYPES = (None, "thread_broadcast")


class PeopleError(ValueError):
    pass


@dataclass(frozen=True)
class Author:
    ok: bool
    person: str | None
    reason: str


def people_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "05-brand" / "people.json"


def load(root: Path | None = None) -> dict:
    p = people_path(root)
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PeopleError(f"cannot read {p}: {exc}") from exc
    for key in ("carriers", "people", "gate_approvers", "bots"):
        if key not in doc:
            raise PeopleError(f"people.json is missing {key!r}")
    seen: set[str] = set()
    for person in doc["people"]:
        pid = person.get("id")
        if not pid or pid in seen:
            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
        seen.add(pid)
    bots = doc["bots"]
    for person in doc["people"]:
        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
           person.get("plane_user_id") in bots.get("plane_user_ids", []):
            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    return doc


def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    if carrier not in CARRIERS:
        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
    c = people["carriers"].get(carrier) or {}
    if not c.get("enabled"):
        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    return True, "open"


def person_by_slack(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)


def person_by_plane(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)


def classify_slack(people: dict, msg: dict) -> Author:
    """Who wrote this Slack message, and may it count as a person's decision?"""
    if not isinstance(msg, dict):
        return Author(False, None, "message is not an object")
    bots = people["bots"]
    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    if msg.get("edited"):
        return Author(False, None, "message was edited: an edited reply never counts")
    uid = msg.get("user")
    if not isinstance(uid, str) or not uid:
        return Author(False, None, "message has no user ID")
    if uid in bots.get("slack_user_ids", []):
        return Author(False, None, f"{uid} is a bot user")
    person = person_by_slack(people, uid)
    if person is None:
        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify_plane(people: dict, comment: dict) -> Author:
    if not isinstance(comment, dict):
        return Author(False, None, "comment is not an object")
    bots = people["bots"]
    if comment.get("external_source") or comment.get("external_id"):
        return Author(False, None, "comment came from an integration (external_source set)")
    actor = comment.get("actor") or comment.get("created_by")
    if not isinstance(actor, str) or not actor:
        return Author(False, None, "comment has no actor")
    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
        return Author(False, None, "comment actor and created_by differ")
    if actor in bots.get("plane_user_ids", []):
        return Author(False, None, f"{actor} is a bot user")
    person = person_by_plane(people, actor)
    if person is None:
        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify(people: dict, carrier: str, msg: dict) -> Author:
    ok, why = carrier_status(people, carrier)
    if not ok:
        return Author(False, None, why)
    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)


def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
    ga = people["gate_approvers"].get(gate)
    if not isinstance(ga, dict):
        return []
    if surface and surface in (ga.get("surfaces") or {}):
        return list(ga["surfaces"][surface])
    return list(ga.get("default", []))


def parse_decision(text: Any) -> tuple[str, str] | None:
    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
    if not isinstance(text, str):
        return None
    m = _DECISION.match(text)
    return (m.group(1).lower(), m.group(2).lower()) if m else None


def ttl_hours(people: dict) -> float:
    pol = people.get("policy", {})
    ttl = float(pol.get("approval_ttl_hours", 72))
    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))


def max_ttl_hours(people: dict) -> float:
    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))
"""Staged writes: write to a temp file in the same folder, fsync, then rename (SPEC 4.4)."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

from .hashing import sha256_file


class VerifyError(Exception):
    """A staged file failed its decode or checksum check; the destination is untouched."""


def fsync_dir(directory: Path) -> None:
    try:
        fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{dest.name}.", suffix=".tmp", dir=dest.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise
    fsync_dir(dest.parent)
    return dest


def atomic_write_text(path: str | Path, text: str) -> Path:
    return atomic_write_bytes(path, text.encode("utf-8"))


def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:
    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    return atomic_write_text(path, text)


def publish(staged: str | Path, dest: str | Path, *, expect_sha256: str | None = None,
            decode: Callable[[Path], None] | None = None) -> Path:
    """Move a staged file into place only after checksum and decode checks pass.

    `decode` raises on a bad file (for example an ffprobe call). On failure the staged file is
    left where it is for inspection and the destination keeps its prior artifact.
    """
    staged_p, dest_p = Path(staged), Path(dest)
    if not staged_p.is_file() or staged_p.stat().st_size == 0:
        raise VerifyError(f"staged file missing or empty: {staged_p}")
    if expect_sha256 is not None and sha256_file(staged_p) != expect_sha256:
        raise VerifyError(f"checksum mismatch for {staged_p}")
    if decode is not None:
        try:
            decode(staged_p)
        except Exception as exc:  # noqa: BLE001 - any decode failure blocks publish
            raise VerifyError(f"decode failed for {staged_p}: {exc}") from exc
    dest_p.parent.mkdir(parents=True, exist_ok=True)
    os.replace(staged_p, dest_p)
    fsync_dir(dest_p.parent)
    return dest_p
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
codex
The sandbox blocks temporary files, so 38 of the 47 existing tests stopped during setup; the other 9 passed. I’ll use in-memory fixtures for the remaining probes. I also found a posting command in the verifier and a path where a failed final index check does not change the exit code.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/03-pipelines" mise exec -- python3 -c '"'
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from verify import daylib,checklib,decisions,findings,index,runner,vrubric,ctx as ctxmod
real=Path.cwd()
rows=vrubric.load(real)
print('\\''RUBRIC'\\'',len(rows),'\\''rows'\\'',sum(r.weight for r in rows),'\\''points'\\'',len([r for r in rows if r.kind=='\\''gate'\\'']),'\\''gates'\\'')
fresh=findings.compile_findings(real)
print('\\''ACTUAL_FINDINGS'\\'',json.dumps(findings.summary(fresh),sort_keys=True))
print('\\''STATUS_PARSER'\\'',[(v,findings._status(v)) for v in ['\\''REAL, not fixed'\\'','\\''confirmed but unresolved'\\'','\\''not false; still open'\\'','\\''OPEN'\\'','\\''PARTIAL'\\'']])
fake=Path('\\''/tmp/review-virtual'\\'')
vfiles={}
def put(rel,s): vfiles[str(fake/rel)]=s
orig_read=Path.read_text
orig_is=Path.is_file
def vread(p,*a,**kw):
    if str(p) in vfiles: return vfiles[str(p)]
    if str(p).startswith(str(fake)): raise FileNotFoundError(str(p))
    return orig_read(p,*a,**kw)
def vis(p): return str(p) in vfiles if str(p).startswith(str(fake)) else orig_is(p)
def vsha(p): return hashlib.sha256(vfiles[str(p)].encode()).hexdigest()
head='\\''OpenAI Codex v0\\nmodel: gpt-6.1-sol\\nsandbox: read-only\\nuser\\n'\\''
put('\\''08-audit/reviews/P01-sol.md'\\'',head+'\\''codex\\n- BLOCK [bad.py:1]: unresolved bug\\ntokens used\\n12\\n'\\'')
put('\\''08-audit/reviews/P01-sol.exit'\\'','\\''0\\n'\\'')
with patch.object(Path,'\\''read_text'\\'',vread),patch.object(Path,'\\''is_file'\\'',vis),patch.object(findings,'\\''sha256_file'\\'',vsha),patch.object(findings,'\\''PACKAGES'\\'',['\\''P01'\\'']),patch.object(findings,'\\''RERUNS'\\'',{}):
    parsed=findings.compile_findings(fake)
    print('\\''UNRESOLVED_REVIEW_NO_FIXES'\\'',{'\\''review_complete'\\'':parsed[0]['\\''complete'\\''],'\\''open_block'\\'':findings.summary(parsed)['\\''open_block'\\'']})
    put('\\''08-audit/reviews/P01-sol.md'\\'',head+'\\''Please report:\\n- BLOCK path: defect\\n'\\'')
    print('\\''NO_MODEL_ANSWER'\\'',findings.review_row(fake,'\\''P01'\\'')['\\''complete'\\''])
rpath=findings.RERUNS['\\''P11'\\'']
put(rpath,head+'\\''codex\\ntokens used\\n1\\n- BLOCK [bad.py:1]: bug\\n'\\'')
put('\\''08-audit/findings.jsonl'\\'',json.dumps({'\\''id'\\'':'\\''P11R-B1'\\'','\\''package'\\'':'\\''P11'\\'','\\''severity'\\'':'\\''BLOCK'\\'','\\''status'\\'':'\\''fixed'\\''})+'\\''\\n'\\'')
with patch.object(Path,'\\''read_text'\\'',vread),patch.object(Path,'\\''is_file'\\'',vis),patch.object(findings,'\\''sha256_file'\\'',vsha),patch.object(findings,'\\''PACKAGES'\\'',['\\''P11'\\'']):
    print('\\''RERUN_CLOSED_FINDING_RECOMPILED'\\'',[(r['\\''id'\\''],r.get('\\''status'\\'')) for r in findings.compile_findings(fake) if r.get('\\''kind'\\'')"'!='"'\\''review'\\''])
qcctx=SimpleNamespace(json=lambda *a:{'\\''sha256'\\'':'\\''f'\\''*64,'\\''checks'\\'':[{'\\''rubric'\\'':'\\''D3'\\'','\\''id'\\'':'\\''arbitrary'\\'','\\''pass'\\'':True}]},sha=lambda *a:'\\''f'\\''*64)
print('\\''SINGLE_SELF_REPORTED_QC'\\'',daylib.qc_part(qcctx,'\\''v2'\\'','\\''D3'\\''))
rawctx=SimpleNamespace(jsonl=lambda *a:[{'\\''decision'\\'':'\\''approve'\\'','\\''carrier'\\'':'\\''slack_thread'\\''}])
print('\\''UNAUTHENTICATED_PRIVACY_TICK'\\'',daylib.human_tick_pending(rawctx,'\\''real human required'\\''))
people=json.loads((real/'\\''05-brand/people.json'\\'').read_text())
uid=next(p for p in people['\\''people'\\''] if p['\\''id'\\'']=='\\''devin'\\'')['\\''slack_user_id'\\'']
spec=next(s for s in decisions.RECORDS if s['\\''id'\\'']=='\\''I3-email'\\'')
put(spec['\\''files'\\''][0],'\\''unchanged instructions'\\'')
put('\\''07-outputs/acceptance-01/email/warm.eml'\\'','\\''approved email'\\'')
with patch.object(Path,'\\''read_text'\\'',vread),patch.object(Path,'\\''is_file'\\'',vis),patch.object(decisions,'\\''sha256_file'\\'',vsha):
    dg=decisions.digest_for(fake,spec)
    txt='\\''approve '\\''+dg
    msg={'\\''ts'\\'':'\\''100.2'\\'','\\''user'\\'':uid,'\\''text'\\'':txt}
    row={'\\''id'\\'':spec['\\''id'\\''],'\\''digest'\\'':dg,'\\''person'\\'':'\\''devin'\\'','\\''evidence'\\'':{'\\''channel'\\'':decisions.CHANNEL,'\\''thread_ts'\\'':'\\''100.1'\\'','\\''ts'\\'':'\\''100.2'\\'','\\''user'\\'':uid,'\\''text_sha256'\\'':hashlib.sha256(txt.encode()).hexdigest()}}
    before=decisions.verify_row(fake,row,lambda ch,th:[msg],people)
    put('\\''07-outputs/acceptance-01/email/warm.eml'\\'','\\''unreviewed replacement email'\\'')
    after=decisions.verify_row(fake,row,lambda ch,th:[msg],people)
    print('\\''EMAIL_EDIT_STILL_APPROVED'\\'',before,after,'\\''digest_same'\\'',decisions.digest_for(fake,spec)==dg)
shared=ctxmod.Shared(fake,'\\''probe'\\'')
try:
    with patch.object(runner.codegate,'\\''check_record'\\'',return_value=SimpleNamespace(ok=True,reason='\\''reviewed'\\'')),patch.object(runner,'\\''sha256_file'\\'',return_value='\\''0'\\''*64),patch.object(Path,'\\''is_file'\\'',return_value=True),patch.object(runner,'\\''atomic_write_json'\\''):
        for judge,result in [('\\''CMD'\\'',{'\\''passed'\\'':'\\''false'\\''}),('\\''HUMAN'\\'',{'\\''passed'\\'':True,'\\''observed'\\'':'\\''machine half fine'\\''}),('\\''HUMAN'\\'',{'\\''passed'\\'':True,'\\''waiting_on_person'\\'':True})]:
            row=vrubric.Row('\\''I3'\\'',1,'\\''row'\\'','\\''I'\\'',judge,'\\''proof'\\'','\\''requirement'\\'')
            with patch.object(runner,'\\''load_check'\\'',return_value=lambda cx:result):
                rec=runner.run_check(shared,row,core_ok=True,core_reason='\\''reviewed'\\'',started='\\''0'\\'')
                print('\\''ROW_RESULT'\\'',judge,result,'\\''=>'\\'',rec['\\''status'\\''],rec['\\''points'\\''])
finally: shared.close()
small=[vrubric.Row('\\''A1'\\'',100,'\\''row'\\'','\\''A'\\'','\\''CMD'\\'','\\''p'\\'','\\''t'\\''),vrubric.Row('\\''HG1'\\'',0,'\\''gate'\\'','\\''HG'\\'','\\''CMD'\\'','\\''p'\\'','\\''t'\\'')]
def rowrec(shared,row,**kw):return {'\\''passed'\\'':True,'\\''points'\\'':row.weight,'\\''status'\\'':'\\''pass'\\'','\\''blocker'\\'':None}
with patch.object(runner.vrubric,'\\''load'\\'',return_value=small),patch.object(runner.codegate,'\\''check_core'\\'',return_value=SimpleNamespace(ok=True,reason='\\''ok'\\'')),patch.object(runner,'\\''clear_outputs'\\'',return_value=[]),patch.object(Path,'\\''mkdir'\\''),patch.object(runner.decisions,'\\''refresh'\\'',return_value={}),patch.object(runner,'\\''SLOW'\\'',()),patch.object(runner,'\\''run_check'\\'',side_effect=rowrec),patch.object(runner.findings,'\\''read'\\'',return_value=[]),patch.object(runner,'\\''sha256_file'\\'',return_value='\\''0'\\''*64),patch.object(runner,'\\''atomic_write_json'\\''),patch.object(runner,'\\''atomic_write_bytes'\\''),patch.object(runner,'\\''scorecard_md'\\'',return_value='\\'''\\''),patch.object(index,'\\''build'\\'',side_effect=[{'\\''ok'\\'':True},{'\\''ok'\\'':False,'\\''bad'\\'':['\\''broken link'\\'']} ]):
    doc,rc=runner.run_all(fake,rebuild_db=False,say=lambda x:None)
    print('\\''FINAL_INDEX_FAILURE'\\'',{'\\''pass'\\'':doc['\\''totals'\\'']['\\''pass'\\''],'\\''index'\\'':doc['\\''index'\\''],'\\''exit'\\'':rc})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
RUBRIC 46 rows 100 points 9 gates
ACTUAL_FINDINGS {"by_severity": {"BLOCK": {"closed-after-escalation": 0, "false": 0, "fixed": 68, "open": 3, "partial": 0, "tracked": 4}, "NIT": {"closed-after-escalation": 0, "false": 0, "fixed": 2, "open": 0, "partial": 0, "tracked": 0}, "WARN": {"closed-after-escalation": 0, "false": 5, "fixed": 114, "open": 16, "partial": 2, "tracked": 0}}, "findings": 214, "open_block": ["P11R-B1", "P11R-B2", "P11R-B3"], "reviews": 12, "reviews_incomplete": [], "tracked_block": ["P03-B5", "P03-B6", "P04-B3", "P04-B7"]}
STATUS_PARSER [('REAL, not fixed', 'fixed'), ('confirmed but unresolved', 'fixed'), ('not false; still open', 'false'), ('OPEN', 'open'), ('PARTIAL', 'partial')]
UNRESOLVED_REVIEW_NO_FIXES {'review_complete': True, 'open_block': []}
NO_MODEL_ANSWER True
RERUN_CLOSED_FINDING_RECOMPILED [('P11R-B1', 'open')]
SINGLE_SELF_REPORTED_QC ('v2 qc.json D3 entries pass and describe the final bytes on disk', True, '1 entries; qc sha matches final True; ')
UNAUTHENTICATED_PRIVACY_TICK []
EMAIL_EDIT_STILL_APPROVED (True, 're-verified on Slack') (True, 're-verified on Slack') digest_same True
ROW_RESULT CMD {'passed': 'false'} => pass 1
ROW_RESULT HUMAN {'passed': True, 'observed': 'machine half fine'} => pass 1
ROW_RESULT HUMAN {'passed': True, 'waiting_on_person': True} => pass 1
FINAL_INDEX_FAILURE {'pass': True, 'index': {'ok': False, 'bad': ['broken link']}, 'exit': 0}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/v1/manifest.json | head -n 90 && nl -ba 03-pipelines/verify/runner.py | sed -n '78,115p;186,245p' && nl -ba 03-pipelines/verify/decisions.py | sed -n '47,74p;92,112p;300,318p' && nl -ba 03-pipelines/verify/findings.py | sed -n '115,137p;158,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "ai_generated": true,
  "approval_ref": null,
  "content_digest": "d05516194da7497232eed7cf8b744a598368c09f87a498151410541a3b3a715e",
  "created_at": "2026-11-19T15:12:02Z",
  "final": "final-9x16.mp4",
  "higgsfield": [],
  "inputs": [
    {
      "bytes": 84964612,
      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
      "role": "source-footage",
      "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
    },
    {
      "bytes": 1304,
      "path": "../../../../assets/raw/day-01/script.json",
      "role": "script",
      "sha256": "e3dea4f704480c276d3c40e0984140bf4da6677f56bdf98e28495add2a13de18"
    }
  ],
  "internal_rehearsal": true,
  "judge": {
    "file": "judge.json",
    "status": "partial"
  },
  "models": [
    {
      "model": "claude-opus-5-5",
      "role": "take choice (or the score fallback, recorded in inputs.json)"
    },
    {
      "model": "whisper-cli large-v3-turbo",
      "role": "transcript and QC re-transcription"
    },
    {
      "model": "jev-latest",
      "role": "sensitive-scan image check"
    }
  ],
  "outputs": [
    {
      "bytes": 6999,
      "path": "cut-sheet.md",
      "role": "pack-file",
      "sha256": "2e0a3058b2225c50135aec6de6cb23d2e53fc40c967079e39d0a94570fcae62a"
    },
    {
      "bytes": 22046,
      "path": "edl.json",
      "role": "pack-file",
      "sha256": "4678796fdc9d37d4cfd8a768aa7b8696ca8e5585647c16bff9c9f0ca9db523d4"
    },
    {
      "bytes": 38575,
      "path": "qc.json",
      "role": "pack-file",
      "sha256": "deb536cdb03b6da2ad02c5f8b6f7e47def7afe1193bcd9cce804367b517b2d6e"
    },
    {
      "bytes": 438,
      "path": "judge.json",
      "role": "pack-file",
      "sha256": "a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff"
    },
    {
      "bytes": 1314,
      "path": "redactions.json",
      "role": "pack-file",
      "sha256": "c7386dd53d758b8e18b01d79cdd3c83f5d0e4e96d37fba7aac90cda37bdfbb66"
    },
    {
      "bytes": 575,
      "path": "rights.json",
      "role": "pack-file",
      "sha256": "1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"
    },
    {
      "bytes": 780875,
      "path": "cover.png",
      "role": "pack-file",
      "sha256": "e47336da641fc2321f6be5190a4de80b43f7887b0192cb7c23a9435dd2430225"
    },
    {
      "bytes": 1680538,
      "path": "proxy-480.mp4",
      "role": "pack-file",
      "sha256": "8bd8bd832732cb43148f99553a0f3836c78704df9ccf5a83bbf33d600ff3b50a"
    },
    {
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
   111	        pass
   112	    return out
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/03-pipelines" mise exec -- python3 -c '"'
import json,hashlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from verify import index,daylib,decisions,checklib,findings,vrubric
root=Path('\\''/tmp/review-virtual'\\'')
O=root/'\\''07-outputs/acceptance-01'\\''
for name,suffix in [('\\''a.txt'\\'','\\''<style>body{background:url(https://example.invalid/beacon)}</style>'\\''),('\\''a#b.txt'\\'','\\'''\\'')]:
    h=hashlib.sha256(b'\\''asset'\\'').hexdigest()
    es=[{'\\''path'\\'':name,'\\''sha256'\\'':h,'\\''bytes'\\'':5,'\\''kind'\\'':'\\''text'\\''}]
    manifest={'\\''files'\\'':es,'\\''evidence'\\'':[],'\\''o_digest'\\'':index.o_digest(es)}
    page=f'\\''<a href=\"{name}\" data-sha256=\"{h}\">asset</a>'\\''+suffix
    def read(p,*a,**kw):
        if p.name=='\\''review.html'\\'':return page
        if p.name=='\\''manifest.json'\\'':return json.dumps(manifest)
        return '\\''asset'\\''
    with patch.object(Path,'\\''is_file'\\'',return_value=True),patch.object(Path,'\\''exists'\\'',return_value=True),patch.object(Path,'\\''read_text'\\'',read),patch.object(index,'\\''o_files'\\'',return_value=[O/name]),patch.object(index,'\\''entry'\\'',return_value=es[0]),patch.object(index,'\\''sha256_file'\\'',return_value=h):
        print('\\''INDEX_PROBE'\\'',name,'\\''external_css'\\'',bool(suffix),index.check(root))

# The real final exists and ffprobe metadata is only a dependency fixture.
real=Path.cwd()
shared=__import__('\\''verify.ctx'\\'',fromlist=['\\''Shared'\\'']).Shared(real,'\\''container-probe'\\'')
ctx=__import__('\\''verify.ctx'\\'',fromlist=['\\''Ctx'\\'']).Ctx(shared,'\\''D1'\\'')
probe={'\\''streams'\\'':[{'\\''codec_type'\\'':'\\''video'\\'','\\''width'\\'':1080,'\\''height'\\'':1920,'\\''codec_name'\\'':'\\''h264'\\'','\\''profile'\\'':'\\''High'\\'','\\''pix_fmt'\\'':'\\''yuv420p'\\'','\\''r_frame_rate'\\'':'\\''30/1'\\'','\\''avg_frame_rate'\\'':'\\''30/1'\\''},{'\\''codec_type'\\'':'\\''audio'\\'','\\''codec_name'\\'':'\\''aac'\\'','\\''sample_rate'\\'':'\\''48000'\\''}],'\\''format'\\'':{'\\''duration'\\'':'\\''30'\\'','\\''bit_rate'\\'':'\\''10000000'\\''}}
script=real/'\\''07-outputs/acceptance-01/day01/v1/captions.vtt'\\''
from _lib.hashing import sha256_file
man={'\\''inputs'\\'':[{'\\''path'\\'':str(script),'\\''sha256'\\'':sha256_file(script),'\\''role'\\'':'\\''captions'\\''}]}
try:
    with patch.object(checklib,'\\''probe'\\'',return_value=probe),patch.object(ctx,'\\''json'\\'',return_value=man):
        parts=daylib.container_parts(ctx,'\\''v1'\\'')
        print('\\''NO_ORIGINAL_FOOTAGE_REQUIRED'\\'',parts[-1])
finally:shared.close()

# Intercept the publishing subprocess; do not run it.
with patch.object(decisions,'\\''card_text'\\'',return_value='\\''a request to a real person'\\''),patch.object(decisions.subprocess,'\\''run'\\'',return_value=SimpleNamespace(returncode=0,stdout='\\''ts=100.1'\\'',stderr='\\'''\\'')) as p,patch.object(decisions,'\\''read_log'\\'',return_value=[]),patch.object(decisions,'\\''_write'\\''):
    decisions.post_card(root)
    print('\\''POST_CARD_COMMAND'\\'',p.call_args.args[0])

# Observe exactly what clear_outputs attempts to remove without removing files.
from verify import runner
with patch.object(Path,'\\''is_dir'\\'',return_value=True),patch.object(Path,'\\''glob'\\'',return_value=[root/'\\''08-audit/acceptance-01/checks/A1.json'\\'']),patch.object(Path,'\\''is_file'\\'',return_value=True),patch.object(Path,'\\''unlink'\\'') as unlink:
    runner.clear_outputs(root)
    print('\\''CLEAR_OUTPUTS_UNLINK_COUNT'\\'',unlink.call_count,'\\''video outputs are not traversed'\\'')
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
INDEX_PROBE a.txt external_css True {'page': '07-outputs/acceptance-01/review.html', 'ok': True, 'links': 1, 'resolved': 1, 'hash_ok': 1, 'bad': [], 'unlinked': [], 'external': [], 'scripts': 0}
INDEX_PROBE a#b.txt external_css False {'page': '07-outputs/acceptance-01/review.html', 'ok': True, 'links': 1, 'resolved': 1, 'hash_ok': 1, 'bad': [], 'unlinked': [], 'external': [], 'scripts': 0}
NO_ORIGINAL_FOOTAGE_REQUIRED ('v1 original footage and script re-hash to the manifest', True, '1 inputs; changed []')
POST_CARD_COMMAND ['/Users/zero-suminc./bin/zs-slack', 'inbox', 'a request to a real person']
CLEAR_OUTPUTS_UNLINK_COUNT 5 video outputs are not traversed

codex
The probes confirmed wrong passes for self-reported QC, an unauthenticated privacy tick, changed email bytes retaining approval, an omitted review BLOCK, and a failed final index check. I also confirmed that recompiling findings reopens a closed P11 rerun finding. I’m checking line references and file hashes now.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'index.check|idx.check|index-check|daylib|D1|versions\\(' 08-audit/checks/A3.py 08-audit/checks/A4.py 08-audit/checks/HG{3,5,6,7}.py 08-audit/checks/D7.py && nl -ba 03-pipelines/verify/daylib.py && nl -ba 03-pipelines/verify/findings.py | sed -n '44,59p;200,219p' && git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/HG7.py:6:from verify import checklib, daylib
08-audit/checks/HG7.py:26:    for v in daylib.versions(ctx):
08-audit/checks/HG7.py:28:            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
08-audit/checks/HG7.py:29:        texts[f"{v}/inputs.json"] = ctx.text(daylib.rel(v, "inputs.json"))
08-audit/checks/HG7.py:35:        f = daylib.rel("v1", "final-9x16.mp4")
08-audit/checks/HG7.py:63:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
08-audit/checks/HG7.py:68:    for v in daylib.versions(ctx):
08-audit/checks/HG7.py:70:                     all(e.get("pass") for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")) and
08-audit/checks/HG7.py:71:                     len([e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]) == 2, ""))
08-audit/checks/D7.py:8:from verify import checklib, daylib
08-audit/checks/D7.py:113:    for v in daylib.versions(ctx):
08-audit/checks/D7.py:116:            if ctx.exists(daylib.rel(v, f)):
08-audit/checks/D7.py:117:                rec = ctx.json(daylib.rel(v, f), {})
08-audit/checks/D7.py:120:            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
08-audit/checks/HG6.py:7:from verify import checklib, daylib
08-audit/checks/HG6.py:48:        f = daylib.rel("v1", "final-9x16.mp4")
08-audit/checks/HG6.py:69:    for v in daylib.versions(ctx):
08-audit/checks/HG6.py:70:        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
08-audit/checks/HG6.py:71:        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
08-audit/checks/HG6.py:75:    for v in daylib.versions(ctx):
08-audit/checks/HG6.py:76:        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
08-audit/checks/A3.py:63:    chk = idx.check(ctx.root)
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
/bin/zsh -lc 'nl -ba 08-audit/checks/A3.py && nl -ba 03-pipelines/verify/vrubric.py && shasum -a 256 03-pipelines/verify/daylib.py 03-pipelines/verify/decisions.py 03-pipelines/verify/findings.py 03-pipelines/verify/index.py 03-pipelines/verify/runner.py 03-pipelines/verify/vrubric.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import shutil
     3	
     4	from _lib.hashing import sha256_file
     5	from verify import checklib, index as idx
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)
    62	    # O/manifest.json and review.html: relative path and SHA-256 resolve
    63	    chk = idx.check(ctx.root)
    64	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
    65	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    66	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    67	    return ctx.all_of(parts)
     1	"""The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.
     2	
     3	RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
     4	scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	from dataclasses import dataclass
    10	from pathlib import Path
    11	
    12	PASS_MARK = 98
    13	GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
    14	_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Row:
    19	    id: str
    20	    weight: int            # 0 for a hard gate
    21	    kind: str              # "row" | "gate"
    22	    section: str           # "A".."K" or "HG"
    23	    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    24	    proof: str
    25	    text: str
    26	
    27	    @property
    28	    def methods(self) -> tuple[str, ...]:
    29	        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    30	
    31	
    32	class RubricError(ValueError):
    33	    pass
    34	
    35	
    36	def load(root: Path) -> list[Row]:
    37	    p = Path(root) / "01-plan" / "RUBRIC.md"
    38	    try:
    39	        lines = p.read_text(encoding="utf-8").splitlines()
    40	    except OSError as exc:
    41	        raise RubricError(f"cannot read {p}: {exc}") from exc
    42	    rows: list[Row] = []
    43	    seen: set[str] = set()
    44	    for ln in lines:
    45	        m = _ROW.match(ln)
    46	        if not m:
    47	            continue
    48	        rid, rest = m.group(1), [c.strip() for c in m.group(2).split("|")]
    49	        if rid in seen:
    50	            raise RubricError(f"duplicate rubric id {rid}")
    51	        seen.add(rid)
    52	        if rid.startswith("HG"):
    53	            if len(rest) < 4:
    54	                raise RubricError(f"gate row {rid} has too few columns")
    55	            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    56	        else:
    57	            if len(rest) < 4 or not rest[0].isdigit():
    58	                raise RubricError(f"row {rid} has no point value")
    59	            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    60	    scored = [r for r in rows if r.kind == "row"]
    61	    total = sum(r.weight for r in scored)
    62	    if total != 100:
    63	        raise RubricError(f"rubric rows add up to {total}, not 100")
    64	    missing = [g for g in GATE_IDS if g not in seen]
    65	    if missing:
    66	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    67	    return scored + [r for r in rows if r.kind == "gate"]
    68	
    69	
    70	def by_id(rows: list[Row]) -> dict[str, Row]:
    71	    return {r.id: r for r in rows}
af6dd8199eb75e5fa5d8c01f8e8e9f03c23fd6b84005232720b3479305f31ee4  03-pipelines/verify/daylib.py
5aa17e474216055e48969031ea183b332d760286e020fe2abe312bc678d9b113  03-pipelines/verify/decisions.py
4defcd3a33c63802f7817240b2a8c6ee2dfcb8b9195ca24129a6bd277b7b3b08  03-pipelines/verify/findings.py
d101f96dba545d2c0f4f10acd30a0d1d58c874af1f366ffded3ce50434de04a4  03-pipelines/verify/index.py
f2d0f5bdb627e6807c472f8dee5ae5710d7a25aa102f19317eb99600042ae8a6  03-pipelines/verify/runner.py
4454d3d280e77326e4d2fee3cd5a2bd45a6e50e50a41b236d5e28b65fa625c49  03-pipelines/verify/vrubric.py
6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459  01-plan/RUBRIC.md

codex
- BLOCK [03-pipelines/verify/daylib.py:28]: QC trusts pipeline-reported results. A matching final hash and one invented passing D3 entry satisfy this helper without measuring caption timing, safe zones, font or contrast. Fix: independently recompute every required measurement and reject missing checks.
- BLOCK [03-pipelines/verify/daylib.py:60]: Any nonempty input list proves “original footage and script” unchanged; a manifest listing only correctly hashed captions passes while omitting both originals. Fix: require and re-hash the actual source-footage and script inputs.
- BLOCK [03-pipelines/verify/daylib.py:65]: An arbitrary `{"decision":"approve","carrier":"slack_thread"}` ledger row clears the privacy tick, with no identity, media binding, expiry or revocation verification. Fix: revalidate the human approval against the exact final bytes and required privacy statement.
- BLOCK [03-pipelines/verify/decisions.py:57]: AEO and email approvals bind `HUMAN-needed.json` instructions rather than the approved content; replacing `warm.eml` leaves its signed decision valid. Fix: bind every reviewed page, claim, evidence file and email draft to its decision digest.
- BLOCK [03-pipelines/verify/decisions.py:310]: `engine verify decisions --post-card` invokes the live `zs-slack inbox` command and posts to a real channel. Fix: move posting outside the verifier and make this path produce a local draft only.
- BLOCK [03-pipelines/verify/findings.py:55]: Verdict text such as “confirmed but unresolved” becomes `fixed`, removing an unresolved BLOCK from the blocking set. Fix: accept explicit validated resolution states and require evidence before closing a finding.
- BLOCK [03-pipelines/verify/findings.py:135]: A transcript containing only the header and a severity bullet echoed in the user prompt is marked complete when its exit file says zero, despite having no model answer. Fix: validate the completed reviewer answer separately from prompts and tool output.
- BLOCK [03-pipelines/verify/findings.py:166]: Findings are taken from builder fix notes instead of reconciled against reviewer findings; omitting a BLOCK from the fixes file produces a complete review with no open BLOCK. Fix: enumerate reviewer findings first and require a verified disposition for each.
- BLOCK [03-pipelines/verify/findings.py:175]: Compilation discards closure records for P11 rerun findings and recreates them as open; a fixed `P11R-B1` becomes open again and blocks HG9. Fix: preserve and validate resolution records for rerun finding IDs.
- BLOCK [03-pipelines/verify/index.py:211]: The offline check ignores CSS resource loads; adding `background:url(https://example.invalid/beacon)` still returns `ok: true`. Fix: inspect CSS imports, URLs and other resource-loading attributes when validating offline operation.
- BLOCK [03-pipelines/verify/index.py:121]: File paths are HTML-escaped but not URL-encoded; `a#b.txt` passes verification while its browser link targets `a` with fragment `b.txt`. Fix: URL-encode generated paths and validate their decoded URL paths.
- BLOCK [03-pipelines/verify/runner.py:104]: HUMAN rows can earn points from a machine pass without a signed decision; even `passed=True` together with `waiting_on_person=True` becomes `pass`. Fix: enforce HUMAN waiting requirements and give waiting precedence over a machine pass.
- BLOCK [03-pipelines/verify/runner.py:240]: A failed final index check is merely attached to the score; a probe returned `index.ok=False`, `totals.pass=True` and exit zero. Fix: propagate index failure into the final result and exit status before writing the completed score.
- WARN [03-pipelines/verify/runner.py:199]: “From empty” cleanup retains existing example outputs and only removes verifier products, so this run does not demonstrate HG8’s rebuild from empty `O/` and `A/`. Fix: perform the reproducibility run in isolated empty output directories and compare independently rebuilt results.

TOKEN 03-pipelines/verify/daylib.py@af6dd8199eb75e5f
TOKEN 03-pipelines/verify/decisions.py@5aa17e474216055e
TOKEN 03-pipelines/verify/findings.py@4defcd3a33c63802
TOKEN 03-pipelines/verify/index.py@d101f96dba545d2c
TOKEN 03-pipelines/verify/runner.py@f2d0f5bdb627e680
TOKEN 03-pipelines/verify/vrubric.py@4454d3d280e77326
TOKEN 01-plan/RUBRIC.md@6e9f46e354df1ae4
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
145,034
- BLOCK [03-pipelines/verify/daylib.py:28]: QC trusts pipeline-reported results. A matching final hash and one invented passing D3 entry satisfy this helper without measuring caption timing, safe zones, font or contrast. Fix: independently recompute every required measurement and reject missing checks.
- BLOCK [03-pipelines/verify/daylib.py:60]: Any nonempty input list proves “original footage and script” unchanged; a manifest listing only correctly hashed captions passes while omitting both originals. Fix: require and re-hash the actual source-footage and script inputs.
- BLOCK [03-pipelines/verify/daylib.py:65]: An arbitrary `{"decision":"approve","carrier":"slack_thread"}` ledger row clears the privacy tick, with no identity, media binding, expiry or revocation verification. Fix: revalidate the human approval against the exact final bytes and required privacy statement.
- BLOCK [03-pipelines/verify/decisions.py:57]: AEO and email approvals bind `HUMAN-needed.json` instructions rather than the approved content; replacing `warm.eml` leaves its signed decision valid. Fix: bind every reviewed page, claim, evidence file and email draft to its decision digest.
- BLOCK [03-pipelines/verify/decisions.py:310]: `engine verify decisions --post-card` invokes the live `zs-slack inbox` command and posts to a real channel. Fix: move posting outside the verifier and make this path produce a local draft only.
- BLOCK [03-pipelines/verify/findings.py:55]: Verdict text such as “confirmed but unresolved” becomes `fixed`, removing an unresolved BLOCK from the blocking set. Fix: accept explicit validated resolution states and require evidence before closing a finding.
- BLOCK [03-pipelines/verify/findings.py:135]: A transcript containing only the header and a severity bullet echoed in the user prompt is marked complete when its exit file says zero, despite having no model answer. Fix: validate the completed reviewer answer separately from prompts and tool output.
- BLOCK [03-pipelines/verify/findings.py:166]: Findings are taken from builder fix notes instead of reconciled against reviewer findings; omitting a BLOCK from the fixes file produces a complete review with no open BLOCK. Fix: enumerate reviewer findings first and require a verified disposition for each.
- BLOCK [03-pipelines/verify/findings.py:175]: Compilation discards closure records for P11 rerun findings and recreates them as open; a fixed `P11R-B1` becomes open again and blocks HG9. Fix: preserve and validate resolution records for rerun finding IDs.
- BLOCK [03-pipelines/verify/index.py:211]: The offline check ignores CSS resource loads; adding `background:url(https://example.invalid/beacon)` still returns `ok: true`. Fix: inspect CSS imports, URLs and other resource-loading attributes when validating offline operation.
- BLOCK [03-pipelines/verify/index.py:121]: File paths are HTML-escaped but not URL-encoded; `a#b.txt` passes verification while its browser link targets `a` with fragment `b.txt`. Fix: URL-encode generated paths and validate their decoded URL paths.
- BLOCK [03-pipelines/verify/runner.py:104]: HUMAN rows can earn points from a machine pass without a signed decision; even `passed=True` together with `waiting_on_person=True` becomes `pass`. Fix: enforce HUMAN waiting requirements and give waiting precedence over a machine pass.
- BLOCK [03-pipelines/verify/runner.py:240]: A failed final index check is merely attached to the score; a probe returned `index.ok=False`, `totals.pass=True` and exit zero. Fix: propagate index failure into the final result and exit status before writing the completed score.
- WARN [03-pipelines/verify/runner.py:199]: “From empty” cleanup retains existing example outputs and only removes verifier products, so this run does not demonstrate HG8’s rebuild from empty `O/` and `A/`. Fix: perform the reproducibility run in isolated empty output directories and compare independently rebuilt results.

TOKEN 03-pipelines/verify/daylib.py@af6dd8199eb75e5f
TOKEN 03-pipelines/verify/decisions.py@5aa17e474216055e
TOKEN 03-pipelines/verify/findings.py@4defcd3a33c63802
TOKEN 03-pipelines/verify/index.py@d101f96dba545d2c
TOKEN 03-pipelines/verify/runner.py@f2d0f5bdb627e680
TOKEN 03-pipelines/verify/vrubric.py@4454d3d280e77326
TOKEN 01-plan/RUBRIC.md@6e9f46e354df1ae4
VERDICT: FINDINGS
