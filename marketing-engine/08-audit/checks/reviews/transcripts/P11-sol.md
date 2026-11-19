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
session id: 01a1f4ca-8b9e-7fd1-bde9-20e7d46dac93
--------
user
Read 08-audit/reviews/P11-brief.md and do the review it asks for. Review the measure and learn pipelines (03-pipelines/measure, 03-pipelines/learn) as they are now. Output findings as a markdown list, each line starting with BLOCK, WARN or NIT, then file:line, problem, and fix. Finish with a final answer even if you cannot run tests.
codex
I’ll read the review brief and current measure and learn pipelines, then check them against the requested criteria. I’m using the review and verification skills for this pass.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; rg -n 'zs-agent-business|marketing-engine|P11' /Users/zero-suminc./.codex/memories/MEMORY.md; for p in /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md; do cat \""'$p"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
---
name: verification-before-completion
description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
---

# Verification Before Completion

## Overview

**Core principle:** Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

If you haven't run the verification command in this message, you cannot claim it passes.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Red Flags - STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
- About to commit/push/PR without verification
- Trusting agent success reports
- Relying on partial verification
- Thinking "just this once"
- Tired and wanting work over
- **ANY wording implying success without having run verification**

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter ≠ compiler |
| "Agent said success" | Verify independently |
| "I'm tired" | Exhaustion ≠ excuse |
| "Partial check is enough" | Partial proves nothing |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## When To Apply

**ALWAYS before:**
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to agents

**Rule applies to:**
- Exact phrases
- Paraphrases and synonyms
- Implications of success
- ANY communication suggesting completion/correctness

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 08-audit/reviews/P11-brief.md; rg --files 03-pipelines/measure 03-pipelines/learn; cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Review brief: marketing-engine package P11 (Measure, learn and dashboard)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md (H1, H2). Worklist entry: 01-plan/WORKLIST.json (id P11, depends on P01, P06). Nothing is committed; read files directly. You are read-only: do not write files; read code and outputs.

## Files owned by P11 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/measure/ (cli.py, definitions.py, normalise.py, parsers.py, replay.py, store.py, windows.py, business.py, verify.py, PIPELINE.md, replay/ fixtures, tests/)
- 03-pipelines/learn/ (cli.py, join.py, lift.py, calibrate.py, experiments.py, review.py, dashboard.py, spotcheck.py, verify.py, PIPELINE.md, tests/)
- 06-templates/dashboard/ (dashboard.template.html, README.md)
- 07-outputs/acceptance-01/learning/ (dashboard.html, dashboard.json, monday.md, review.facts.json, spotcheck.json, manifest.json, rights.json, checks/H1.json, checks/H2.json, checks/orphan-demo.txt, replay-report.txt, human-H2.md)
- 07-outputs/learning/README.md
- 04-agents/roles/analyst.md (analyst-v1.0.0)

## done_when
`engine measure import --replay` loads at least 10 rehearsal posts with three snapshots each, every metric holding numerator, denominator, source, timezone and window; a late first read does not fill a missed window; duplicate imports dedupe and conflicting readings both stay; a missing metric shows "unavailable"; an orphan post fails `engine verify H1`; lift normalisation equals a hand calculation on a seeded set; `engine learn review` writes monday.md with winners and losers, one experiment with a stop rule, three proposed changes and "not tuned"; dashboard.html leads with BRIEF.md section 8 measures and a spot check of 10 figures matches the SQL. Paste outputs.

## Rubric criteria: H1 (3 pts), H2 (3 pts)
- H1 (CMD): Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. Evidence: data/_rehearsal/metrics.jsonl, A/checks/H1.json.
- H2 (CMD plus HUMAN Monday read-through): O/learning/dashboard.html leads with BRIEF.md section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. monday.md has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). Evidence: O/learning/, A/checks/H2.json. The HUMAN half stays open in human-H2.md; only a person may fill it.

## Builder report (claims to check against the files)
- H1 passes by command (`engine measure verify --rehearsal`, 8 checks). H2 passes every machine check (`engine learn verify`, 12 checks); HUMAN read-through open.
- Import first run: readings 79 from 34 files: written 73, deduped 6, disputed 2, stray 1, orphans 0, parse errors 0. By window {24h 23, 48h 25, 7d 24}; 1 missed-window row. Second run: written 0, deduped 79.
- 24 posts, 381 metric values with numerator, denominator, source, timezone, window; 57 unavailable cells, 0 zeros standing in for a missing read; 1 late read kept with no window; 1 conflicting group, all rows disputed; 31 hold values each from a hold field.
- Lift equals the hand calculation: median 0.4750, lifts 1.2000, 1.6000, 0.5895; two comparables give "unavailable".
- Orphan demo: `FAIL posts join to their spec and script ... orphan post`, `H1 FAIL`, exit 1 (late-read check also fails as a side effect).
- learn review: winners instagram day 05 and 06, losers day 09 and 10; one experiment `ending_type` with stop rule; 3 changes; calibration "not tuned: 0 of 30 needed posts ...".
- spotcheck: 109 figures vs SQL on a rebuilt engine.sqlite, 0 mismatches (51 lift figures recomputed from SQLite rows; 4 monday.md view cells).
- Business tiles (paid pilots, accepted work, cash, booked calls) read "unavailable" because zs-business has not published data/business_export.json. Citations come from live aeo_checks: 2 of 20 cited, 20 of 20 observed.
- 40 package tests pass; `engine doctor` and `engine scan secrets` clean. `engine test`: 737 tests, 2 failures outside P11 (`engine pipelines lint` says `product` has no PIPELINE.md; ops scheduler test refuses `engine cut run --new-only`, P06 CLI).
- Rehearsal rows in data/_rehearsal/ and rehearsal experiments/reviews rows were written by running the engine; data/engine.sqlite rebuilt; `engine db verify` counts equal. Not committed.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: snapshot window logic (24h/48h/7d, tolerance, late first read must not fill a missed window, missed-window row), definitions discipline (numerator/denominator/source/timezone/window on every metric, rate definitions), "unavailable not zero" everywhere (parsers, store, joins, lift, dashboard), dedupe key and idempotency, conflicting readings kept and marked disputed (and excluded from lift/winners or flagged), hold never inferred from average watch, timezone/date handling, lift maths (median of comparables, minimum comparable count, group definition, division by zero or zero median), winner/loser selection and tie handling, experiment stop-rule text vs the computation, calibration gate (30 posts both judge score and lift), spotcheck independence (does it truly re-derive from SQL or just re-read the same JSON; are the 109 figures a meaningful sample), dashboard/figure consistency with dashboard.json and monday.md.
2. Gate safety: no publish path (no social post, no email send, no write API, no network call at all in measure/learn: dashboard has no script tag or network URL), approvals bound to bytes (experiments inserted as `proposed` with decided_by empty; can an agent set decided_by or approve; does anything auto-apply tuning changes to judge thresholds or weights; manifest/rights hashes bound to files and stale after rebuild), no billed API (api.anthropic.com, api.openai.com, ANTHROPIC_API_KEY, OPENAI_API_KEY), no secrets (analytics tokens, logs, argv, output files), business_export.json read-only and validated at the boundary (malformed, wrong types, negative or NaN values, stale file, path traversal), CSV/JSON import safety (formula injection into HTML, HTML escaping in dashboard.html and monday.md of post titles or any imported text, subprocess shell=True), rehearsal data kept separate from production (can rehearsal rows leak into production tiles or vice versa; `internal_rehearsal` label).
3. Test quality: do the 40 tests prove the done_when claims or pass vacuously? Is the orphan failure tested on the real verify code with a positive control? Is lift tested against an independent hand calculation on a seeded set, not the implementation's own output? Do tests cover late read, missed window, duplicate, conflict, unavailable, hold-not-inferred, empty store, malformed export? Are tests hermetic (temp store, no dependence on the checked-in rehearsal data or the live data/engine.sqlite)? Are the 2 outside failures truly unrelated to P11 (note the `product` PIPELINE.md lint failure and the `engine cut run --new-only` test)?
4. Output quality versus the rubric: H1 and H2 line by line. Does dashboard.html lead with the business measures (paid pilots, accepted work, cash, calls, citations) before asset counts; is "unavailable" shown honestly rather than 0; is the rehearsal view a separate labelled box; is the page phone-readable (viewport meta, 16px gutter, no horizontal scroll, dark mode tokens); does monday.md hold winners and losers with shared spec fields, exactly one experiment with a stop rule, three proposed changes, and "not tuned"; do dashboard.html, dashboard.json, monday.md, review.facts.json, spotcheck.json, manifest.json agree; do PIPELINE.md tables carry the exact columns (step, tool, inputs, output, owner, approval) and match the code; analyst.md accurate and consistent with the engine's rules; whether the evidence copy checks/H1.json duplicates P13's canonical A/checks/H1.json and could conflict; any claim in the builder report the files do not back; whether the PASS is honest or the checks are loose enough to pass a wrong implementation.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.
03-pipelines/learn/join.py
03-pipelines/learn/__init__.py
03-pipelines/learn/experiments.py
03-pipelines/learn/calibrate.py
03-pipelines/learn/dashboard.py
03-pipelines/learn/cli.py
03-pipelines/learn/review.py
03-pipelines/learn/verify.py
03-pipelines/measure/normalise.py
03-pipelines/learn/PIPELINE.md
03-pipelines/measure/parsers.py
03-pipelines/learn/spotcheck.py
03-pipelines/measure/__init__.py
03-pipelines/measure/cli.py
03-pipelines/measure/business.py
03-pipelines/measure/replay.py
03-pipelines/measure/verify.py
03-pipelines/learn/lift.py
03-pipelines/measure/store.py
03-pipelines/measure/PIPELINE.md
03-pipelines/measure/definitions.py
03-pipelines/measure/windows.py
03-pipelines/learn/tests/test_learn.py
03-pipelines/learn/tests/__init__.py
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/tests/test_measure.py
03-pipelines/measure/replay/ig_insights_dup.json
03-pipelines/measure/tests/__init__.py
03-pipelines/measure/replay/youtube_analytics.json
03-pipelines/measure/replay/replay.json
03-pipelines/measure/replay/generate.py
03-pipelines/measure/replay/ig_insights.json
03-pipelines/measure/replay/ig_insights_recheck.json
03-pipelines/measure/replay/posts.json
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-48h.csv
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
/bin/zsh -lc "git config --get remote.origin.url; git status --short; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g package.json -g '*lock*' -g '*P11*' -g '*test*' -g '*spec*' -g '.mise.toml' -g 'mise.toml' . .. ../.." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
./01-plan/spec-fable.md
./01-plan/spec-astra.md
./data/_rehearsal/specs.jsonl
./data/.writer.lock
./data/specs.jsonl
../../zab68-marketing-engine/marketing-engine/01-plan/spec-fable.md
../../zab68-marketing-engine/marketing-engine/01-plan/spec-astra.md
../../zab68-marketing-engine/marketing-engine/data/_rehearsal/specs.jsonl
../../zab68-marketing-engine/marketing-engine/data/.writer.lock
../../zab68-marketing-engine/marketing-engine/data/specs.jsonl
../marketing-engine/01-plan/spec-fable.md
../marketing-engine/01-plan/spec-astra.md
../marketing-engine/data/_rehearsal/specs.jsonl
../marketing-engine/data/.writer.lock
../marketing-engine/data/specs.jsonl
./04-agents/roles/qc-inspector.md
../../zab68-marketing-engine/marketing-engine/04-agents/roles/qc-inspector.md
../marketing-engine/04-agents/roles/qc-inspector.md
../../zab68-marketing-engine/marketing-engine/08-audit/reviews/P11-brief.md
../../zab68-marketing-engine/marketing-engine/08-audit/reviews/P11-fixes.md
../../zab68-marketing-engine/marketing-engine/08-audit/reviews/P11-sol.md
../../zab68-marketing-engine/marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html
../marketing-engine/02-stack/openmausbot/tests/test_pilot.py
../marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py
../../zab68-marketing-engine/marketing-engine/06-templates/email/blockers.json
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_tracker.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tests/test_aeo_pages.py
../../zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py
../../zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b1/test_b1_sinks.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py
./02-stack/openmausbot/tests/test_pilot.py
./02-stack/openmausbot/tests/test_pilot_fixes.py
../marketing-engine/02-stack/versions.lock.json
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b4/test_b4_concurrency.py
../../zab68-marketing-engine/marketing-engine/02-stack/versions.lock.json
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b4/test_b4_lifecycle.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_tracker.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_review_fixes.py
../marketing-engine/03-pipelines/aeo/tests/test_aeo_pages.py
./02-stack/versions.lock.json
../../zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_checks.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_tick.py
./03-pipelines/aeo/tests/test_aeo_tracker.py
./03-pipelines/aeo/tests/test_aeo_review_fixes.py
./03-pipelines/aeo/tests/test_aeo_pages.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b3/test_b3_carrier_result.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b3/test_b3_identity.py
../marketing-engine/03-pipelines/qc/tests/test_checks.py
../marketing-engine/03-pipelines/qc/tests/test_tick.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_gates.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_product.py
./03-pipelines/qc/tests/test_checks.py
./03-pipelines/qc/tests/test_tick.py
../canvas/connectors/package.json
../canvas/connectors/connectors.test.mjs
../canvas/connectors/client.test.mjs
../../zab68-marketing-engine/canvas/connectors/package.json
../../zab68-marketing-engine/canvas/connectors/connectors.test.mjs
../../zab68-marketing-engine/canvas/connectors/client.test.mjs
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b2/test_b2_digest_binding.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_send.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/email/tests/test_email_lint.py
../marketing-engine/03-pipelines/email/tests/test_email_send.py
../marketing-engine/03-pipelines/email/tests/test_email_review_fixes.py
../marketing-engine/03-pipelines/email/tests/test_email_lint.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/split-compare/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b5/test_b5_audit_chain.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b5/test_b5_spend.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/conftest.py
./03-pipelines/email/tests/test_email_send.py
./03-pipelines/email/tests/test_email_review_fixes.py
./03-pipelines/email/tests/test_email_lint.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_data.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_models.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_manifest.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_db.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_runlog_call_ids.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/test_misc.py
../../zab68-marketing-engine/marketing-engine/08-audit/gate-tests/fixes/test_p02_review_fixes.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/timeline/block.html
../../zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py
../tools/aeo/tests/test_review_fixes.py
../tools/aeo/tests/test_track.py
./03-pipelines/ops/tests/test_ops.py
../marketing-engine/03-pipelines/ops/tests/test_ops.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/hook-title/block.html
../../zab68-marketing-engine/tools/aeo/tests/test_review_fixes.py
../../zab68-marketing-engine/tools/aeo/tests/test_track.py
../marketing-engine/07-outputs/acceptance-01/intel/planted-test.json
../tools/aeo/tests/test_htmlparse.py
../tools/aeo/tests/test_audit.py
../tools/aeo/tests/test_citation.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/name-reveal/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/screen-frame-zoom/block.html
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_pack_gates.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/judge/tests/test_p10_review.py
../../zab68-marketing-engine/tools/aeo/tests/test_htmlparse.py
../../zab68-marketing-engine/tools/aeo/tests/test_audit.py
../../zab68-marketing-engine/tools/aeo/tests/test_citation.py
./03-pipelines/judge/tests/test_pack_gates.py
./03-pipelines/judge/tests/test_review_fixes.py
./03-pipelines/judge/tests/test_p10_review.py
../marketing-engine/03-pipelines/judge/tests/test_pack_gates.py
../marketing-engine/03-pipelines/judge/tests/test_review_fixes.py
../marketing-engine/03-pipelines/judge/tests/test_p10_review.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/checklist-reveal/block.html
../../zab68-marketing-engine/marketing-engine/03-pipelines/digest/tests/test_digest_build.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/digest/tests/test_digest_choose.py
../marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/counter/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_lint.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_copy_validate.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/conftest.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_tests/test_gates_render.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/end-question/block.html
../marketing-engine/08-audit/reviews/P11-brief.md
../marketing-engine/08-audit/reviews/P11-fixes.md
../marketing-engine/08-audit/reviews/P11-sol.md
../../zab68-marketing-engine/marketing-engine/06-templates/motion/quote-card/block.html
./03-pipelines/measure/tests/test_measure.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/plan/tests/test_plan_calendar.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/plan/tests/test_plan_brief.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/measure/tests/test_measure.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_sinks.py
../marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py
../marketing-engine/03-pipelines/measure/tests/test_measure.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_concurrency.py
../marketing-engine/08-audit/gate-tests/b4/test_b4_lifecycle.py
../marketing-engine/08-audit/gate-tests/b3/test_b3_carrier_result.py
../marketing-engine/08-audit/gate-tests/b3/test_b3_identity.py
../marketing-engine/08-audit/gate-tests/b2/test_b2_digest_binding.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_audit_chain.py
../marketing-engine/08-audit/gate-tests/b5/test_b5_spend.py
../marketing-engine/08-audit/gate-tests/conftest.py
../marketing-engine/08-audit/gate-tests/fixes/test_p02_review_fixes.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/lower-third/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/word-caption/block.html
../marketing-engine/07-outputs/acceptance-01/email/src/warm-tester.json
../../zab68-marketing-engine/marketing-engine/06-templates/motion/day-label/block.html
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/src/warm-tester.json
./03-pipelines/cut/tests/test_review_fixes.py
./03-pipelines/cut/tests/test_core.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/cut/tests/test_review_fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/cut/tests/test_core.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/learn/tests/test_learn.py
../../zab68-marketing-engine/marketing-engine/06-templates/motion/_reports/rebrand-test.json
../marketing-engine/03-pipelines/cut/tests/test_review_fixes.py
../marketing-engine/03-pipelines/cut/tests/test_core.py
../marketing-engine/07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
../../zab68-marketing-engine/marketing-engine/03-pipelines/links/tests/test_links_check.py
./03-pipelines/links/tests/test_links_check.py
../marketing-engine/07-outputs/acceptance-01/email/warm-tester.eml
../marketing-engine/03-pipelines/links/tests/test_links_check.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/stills/tests/test_stills.py
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/warm-tester.eml
../../zab68-marketing-engine/marketing-engine/08-audit/checks/reviews/transcripts/P11-sol.md
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_judge.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_approval.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_p03fixes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_rules.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/intel/tests/test_intel_planted.py
./03-pipelines/script/tests/test_script_hook_filters.py
./03-pipelines/script/tests/test_script_pipeline.py
./03-pipelines/script/tests/test_script_lint.py
./03-pipelines/script/tests/test_script_lanes.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_hook_filters.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_pipeline.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_lint.py
../../zab68-marketing-engine/marketing-engine/03-pipelines/script/tests/test_script_lanes.py
./03-pipelines/product/tests/test_gates.py
./03-pipelines/product/tests/test_product.py
../marketing-engine/03-pipelines/script/tests/test_script_hook_filters.py
../marketing-engine/03-pipelines/script/tests/test_script_pipeline.py
../marketing-engine/03-pipelines/script/tests/test_script_lint.py
../marketing-engine/03-pipelines/script/tests/test_script_lanes.py
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/seeded-tests.json
./03-pipelines/_lib/tests/test_review_fixes.py
../marketing-engine/03-pipelines/product/tests/test_gates.py
../marketing-engine/03-pipelines/product/tests/test_product.py
./03-pipelines/_lib/tests/test_data.py
./03-pipelines/_lib/tests/test_models.py
./03-pipelines/_lib/tests/test_manifest.py
./03-pipelines/_lib/tests/test_db.py
./03-pipelines/_lib/tests/test_runlog_call_ids.py
./03-pipelines/_lib/tests/test_misc.py
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/test_build.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../marketing-engine/03-pipelines/_lib/tests/test_review_fixes.py
../marketing-engine/03-pipelines/_lib/tests/test_data.py
../marketing-engine/03-pipelines/_lib/tests/test_models.py
../marketing-engine/03-pipelines/_lib/tests/test_manifest.py
../marketing-engine/03-pipelines/_lib/tests/test_db.py
../marketing-engine/03-pipelines/_lib/tests/test_runlog_call_ids.py
../marketing-engine/03-pipelines/_lib/tests/test_misc.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
./03-pipelines/digest/tests/test_digest_build.py
./03-pipelines/digest/tests/test_digest_choose.py
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/pytest.ini
../../zab68-marketing-engine/marketing-engine/06-templates/video/daily-v1/_tests/conftest.py
./03-pipelines/plan/tests/test_plan_calendar.py
../marketing-engine/03-pipelines/digest/tests/test_digest_build.py
./03-pipelines/plan/tests/test_plan_brief.py
../marketing-engine/08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
../marketing-engine/03-pipelines/digest/tests/test_digest_choose.py
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/recovery-test.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/.lock
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/openai/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/openai/package.json
./03-pipelines/learn/tests/test_learn.py
./03-pipelines/stills/tests/test_stills.py
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
../marketing-engine/03-pipelines/plan/tests/test_plan_calendar.py
../marketing-engine/03-pipelines/plan/tests/test_plan_brief.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/refero/package.json
./03-pipelines/intel/tests/test_intel_judge.py
./03-pipelines/intel/tests/test_intel_runner.py
./03-pipelines/intel/tests/test_intel_approval.py
./03-pipelines/intel/tests/test_intel_p03fixes.py
./03-pipelines/intel/tests/test_intel_rules.py
./03-pipelines/intel/tests/test_intel_planted.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/refero/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/docs/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/docs/package.json
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/motion/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/motion/package.json
./06-templates/email/blockers.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/langchain/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/langchain/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/memory/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/memory/package.json
../marketing-engine/03-pipelines/learn/tests/test_learn.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/design/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/design/package.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/planted-test.json
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
../marketing-engine/03-pipelines/stills/tests/test_stills.py
./06-templates/motion/split-compare/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_oauth_refresh.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_readonly_relay.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_relay.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_fixes.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_workflow.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_workflow.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_scoped_read_guard.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_oauth_refresh.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_readonly_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_relay.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_fixes.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_expanded_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_publicdocs_workflow.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_scoped_read_guard.py
./06-templates/motion/timeline/block.html
../research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_benchmarks.py
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/execution/test_benchmarks.py
../marketing-engine/03-pipelines/intel/tests/test_intel_judge.py
../marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../marketing-engine/03-pipelines/intel/tests/test_intel_approval.py
../marketing-engine/03-pipelines/intel/tests/test_intel_p03fixes.py
../marketing-engine/03-pipelines/intel/tests/test_intel_rules.py
../marketing-engine/03-pipelines/intel/tests/test_intel_planted.py
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
./06-templates/motion/hook-title/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
./06-templates/motion/screen-frame-zoom/block.html
./06-templates/motion/counter/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
../marketing-engine/06-templates/email/blockers.json
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
./06-templates/motion/end-question/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/test_research_pack.py
../research/01-mcp-discovery/design-mcp-research/tests/test_research_pack.py
./06-templates/motion/lower-third/block.html
../marketing-engine/06-templates/motion/split-compare/block.html
./06-templates/motion/day-label/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
../marketing-engine/06-templates/motion/timeline/block.html
../marketing-engine/07-outputs/acceptance-01/day01/seeded-tests.json
../marketing-engine/06-templates/motion/hook-title/block.html
./06-templates/motion/name-reveal/block.html
../marketing-engine/06-templates/motion/screen-frame-zoom/block.html
./06-templates/motion/checklist-reveal/block.html
../marketing-engine/06-templates/motion/counter/block.html
../marketing-engine/06-templates/motion/end-question/block.html
../marketing-engine/07-outputs/acceptance-01/day01/recovery-test.json
../marketing-engine/07-outputs/acceptance-01/day01/.lock
./06-templates/motion/_tests/test_lint.py
./06-templates/motion/_tests/test_copy_validate.py
./06-templates/motion/_tests/conftest.py
./06-templates/motion/_tests/test_gates_render.py
./06-templates/motion/quote-card/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
../marketing-engine/06-templates/motion/lower-third/block.html
../marketing-engine/06-templates/motion/quote-card/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_html_checks.py
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_ui_parse.py
../../zab68-marketing-engine/research/07-aeo-baseline/tests/test_citation.py
../research/07-aeo-baseline/tests/test_html_checks.py
../research/07-aeo-baseline/tests/test_ui_parse.py
../research/07-aeo-baseline/tests/test_citation.py
../marketing-engine/06-templates/motion/day-label/block.html
./06-templates/motion/word-caption/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
./06-templates/motion/_reports/rebrand-test.json
../marketing-engine/06-templates/motion/word-caption/block.html
../marketing-engine/06-templates/motion/name-reveal/block.html
../marketing-engine/06-templates/motion/_reports/rebrand-test.json
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
../marketing-engine/06-templates/motion/checklist-reveal/block.html
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
../marketing-engine/06-templates/motion/_tests/test_lint.py
../marketing-engine/06-templates/motion/_tests/test_copy_validate.py
../marketing-engine/06-templates/motion/_tests/conftest.py
../marketing-engine/06-templates/motion/_tests/test_gates_render.py
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
../marketing-engine/06-templates/video/daily-v1/_tests/test_build.py
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
./06-templates/video/daily-v1/_tests/test_build.py
./00-research/video-tests/hyperframes-captioned-test.index.html
../marketing-engine/06-templates/video/daily-v1/_tests/pytest.ini
../marketing-engine/06-templates/video/daily-v1/_tests/conftest.py
./06-templates/video/daily-v1/_tests/pytest.ini
./06-templates/video/daily-v1/_tests/conftest.py
./08-audit/reviews/P11-brief.md
./08-audit/reviews/P11-fixes.md
./08-audit/reviews/P11-sol.md
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
./08-audit/checks/reviews/transcripts/P11-sol.md
./08-audit/gate-tests/b1/test_b1_sinks.py
./08-audit/gate-tests/b1/test_b1_no_publish.py
./08-audit/gate-tests/b4/test_b4_concurrency.py
./08-audit/gate-tests/b4/test_b4_lifecycle.py
./08-audit/gate-tests/b5/test_b5_audit_chain.py
./08-audit/gate-tests/b5/test_b5_spend.py
./08-audit/gate-tests/conftest.py
./08-audit/gate-tests/b2/test_b2_digest_binding.py
./08-audit/gate-tests/b3/test_b3_carrier_result.py
./08-audit/gate-tests/b3/test_b3_identity.py
./08-audit/gate-tests/fixes/test_p02_review_fixes.py
./08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
./07-outputs/acceptance-01/email/src/warm-tester.json
./07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
./08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
./07-outputs/acceptance-01/email/warm-tester.eml
./08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
../marketing-engine/08-audit/checks/reviews/transcripts/P11-sol.md
./08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
./07-outputs/acceptance-01/day01/seeded-tests.json
./08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
./08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
./07-outputs/acceptance-01/day01/.lock
./07-outputs/acceptance-01/day01/recovery-test.json
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
./07-outputs/acceptance-01/intel/planted-test.json
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat ../AGENTS.md; cat ../BRIEF.md; cat 08-audit/reviews/P11-brief.md; cat 03-pipelines/measure/PIPELINE.md; cat 03-pipelines/learn/PIPELINE.md; rg --files 03-pipelines/measure 03-pipelines/learn -g AGENTS.md -g CLAUDE.md; ls -la bin; cat README.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
# Review brief: marketing-engine package P11 (Measure, learn and dashboard)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md (H1, H2). Worklist entry: 01-plan/WORKLIST.json (id P11, depends on P01, P06). Nothing is committed; read files directly. You are read-only: do not write files; read code and outputs.

## Files owned by P11 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/measure/ (cli.py, definitions.py, normalise.py, parsers.py, replay.py, store.py, windows.py, business.py, verify.py, PIPELINE.md, replay/ fixtures, tests/)
- 03-pipelines/learn/ (cli.py, join.py, lift.py, calibrate.py, experiments.py, review.py, dashboard.py, spotcheck.py, verify.py, PIPELINE.md, tests/)
- 06-templates/dashboard/ (dashboard.template.html, README.md)
- 07-outputs/acceptance-01/learning/ (dashboard.html, dashboard.json, monday.md, review.facts.json, spotcheck.json, manifest.json, rights.json, checks/H1.json, checks/H2.json, checks/orphan-demo.txt, replay-report.txt, human-H2.md)
- 07-outputs/learning/README.md
- 04-agents/roles/analyst.md (analyst-v1.0.0)

## done_when
`engine measure import --replay` loads at least 10 rehearsal posts with three snapshots each, every metric holding numerator, denominator, source, timezone and window; a late first read does not fill a missed window; duplicate imports dedupe and conflicting readings both stay; a missing metric shows "unavailable"; an orphan post fails `engine verify H1`; lift normalisation equals a hand calculation on a seeded set; `engine learn review` writes monday.md with winners and losers, one experiment with a stop rule, three proposed changes and "not tuned"; dashboard.html leads with BRIEF.md section 8 measures and a spot check of 10 figures matches the SQL. Paste outputs.

## Rubric criteria: H1 (3 pts), H2 (3 pts)
- H1 (CMD): Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. Evidence: data/_rehearsal/metrics.jsonl, A/checks/H1.json.
- H2 (CMD plus HUMAN Monday read-through): O/learning/dashboard.html leads with BRIEF.md section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. monday.md has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). Evidence: O/learning/, A/checks/H2.json. The HUMAN half stays open in human-H2.md; only a person may fill it.

## Builder report (claims to check against the files)
- H1 passes by command (`engine measure verify --rehearsal`, 8 checks). H2 passes every machine check (`engine learn verify`, 12 checks); HUMAN read-through open.
- Import first run: readings 79 from 34 files: written 73, deduped 6, disputed 2, stray 1, orphans 0, parse errors 0. By window {24h 23, 48h 25, 7d 24}; 1 missed-window row. Second run: written 0, deduped 79.
- 24 posts, 381 metric values with numerator, denominator, source, timezone, window; 57 unavailable cells, 0 zeros standing in for a missing read; 1 late read kept with no window; 1 conflicting group, all rows disputed; 31 hold values each from a hold field.
- Lift equals the hand calculation: median 0.4750, lifts 1.2000, 1.6000, 0.5895; two comparables give "unavailable".
- Orphan demo: `FAIL posts join to their spec and script ... orphan post`, `H1 FAIL`, exit 1 (late-read check also fails as a side effect).
- learn review: winners instagram day 05 and 06, losers day 09 and 10; one experiment `ending_type` with stop rule; 3 changes; calibration "not tuned: 0 of 30 needed posts ...".
- spotcheck: 109 figures vs SQL on a rebuilt engine.sqlite, 0 mismatches (51 lift figures recomputed from SQLite rows; 4 monday.md view cells).
- Business tiles (paid pilots, accepted work, cash, booked calls) read "unavailable" because zs-business has not published data/business_export.json. Citations come from live aeo_checks: 2 of 20 cited, 20 of 20 observed.
- 40 package tests pass; `engine doctor` and `engine scan secrets` clean. `engine test`: 737 tests, 2 failures outside P11 (`engine pipelines lint` says `product` has no PIPELINE.md; ops scheduler test refuses `engine cut run --new-only`, P06 CLI).
- Rehearsal rows in data/_rehearsal/ and rehearsal experiments/reviews rows were written by running the engine; data/engine.sqlite rebuilt; `engine db verify` counts equal. Not committed.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: snapshot window logic (24h/48h/7d, tolerance, late first read must not fill a missed window, missed-window row), definitions discipline (numerator/denominator/source/timezone/window on every metric, rate definitions), "unavailable not zero" everywhere (parsers, store, joins, lift, dashboard), dedupe key and idempotency, conflicting readings kept and marked disputed (and excluded from lift/winners or flagged), hold never inferred from average watch, timezone/date handling, lift maths (median of comparables, minimum comparable count, group definition, division by zero or zero median), winner/loser selection and tie handling, experiment stop-rule text vs the computation, calibration gate (30 posts both judge score and lift), spotcheck independence (does it truly re-derive from SQL or just re-read the same JSON; are the 109 figures a meaningful sample), dashboard/figure consistency with dashboard.json and monday.md.
2. Gate safety: no publish path (no social post, no email send, no write API, no network call at all in measure/learn: dashboard has no script tag or network URL), approvals bound to bytes (experiments inserted as `proposed` with decided_by empty; can an agent set decided_by or approve; does anything auto-apply tuning changes to judge thresholds or weights; manifest/rights hashes bound to files and stale after rebuild), no billed API (api.anthropic.com, api.openai.com, ANTHROPIC_API_KEY, OPENAI_API_KEY), no secrets (analytics tokens, logs, argv, output files), business_export.json read-only and validated at the boundary (malformed, wrong types, negative or NaN values, stale file, path traversal), CSV/JSON import safety (formula injection into HTML, HTML escaping in dashboard.html and monday.md of post titles or any imported text, subprocess shell=True), rehearsal data kept separate from production (can rehearsal rows leak into production tiles or vice versa; `internal_rehearsal` label).
3. Test quality: do the 40 tests prove the done_when claims or pass vacuously? Is the orphan failure tested on the real verify code with a positive control? Is lift tested against an independent hand calculation on a seeded set, not the implementation's own output? Do tests cover late read, missed window, duplicate, conflict, unavailable, hold-not-inferred, empty store, malformed export? Are tests hermetic (temp store, no dependence on the checked-in rehearsal data or the live data/engine.sqlite)? Are the 2 outside failures truly unrelated to P11 (note the `product` PIPELINE.md lint failure and the `engine cut run --new-only` test)?
4. Output quality versus the rubric: H1 and H2 line by line. Does dashboard.html lead with the business measures (paid pilots, accepted work, cash, calls, citations) before asset counts; is "unavailable" shown honestly rather than 0; is the rehearsal view a separate labelled box; is the page phone-readable (viewport meta, 16px gutter, no horizontal scroll, dark mode tokens); does monday.md hold winners and losers with shared spec fields, exactly one experiment with a stop rule, three proposed changes, and "not tuned"; do dashboard.html, dashboard.json, monday.md, review.facts.json, spotcheck.json, manifest.json agree; do PIPELINE.md tables carry the exact columns (step, tool, inputs, output, owner, approval) and match the code; analyst.md accurate and consistent with the engine's rules; whether the evidence copy checks/H1.json duplicates P13's canonical A/checks/H1.json and could conflict; any claim in the builder report the files do not back; whether the PASS is honest or the checks are loose enough to pass a wrong implementation.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.
# measure

`engine measure import --replay` loads rehearsal posts with three snapshots each. Every metric keeps its
numerator, denominator, source, timezone and window. A metric the source did not report is "unavailable",
never zero. The analysis side (lift, review, dashboard) is the `learn` pipeline.

## Commands

    bin/engine measure import --replay                      # 24 rehearsal posts, 34 files, rehearsal tables only
    bin/engine measure import --file F --kind ig_graph_insights|youtube_analytics|tiktok_studio_csv|manual_screenshot [--captured-at T --timezone Z] [--rehearsal]
    bin/engine measure close-windows [--rehearsal] [--now T]
    bin/engine measure status [--rehearsal]
    bin/engine measure verify --rehearsal [--json]           # the H1 checks; exit 1 on any failure

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 parse | `measure/parsers.py` | platform export (IG insights JSON, YouTube Analytics JSON, TikTok CSV, manual record) | `Reading` rows; a bad record is an error, never a zero | engine | none |
| 2 join | `measure/store.py post_index` | reading native id and platform, `posts.data.native_id` | the post row; no post means an orphan, not stored | engine | none |
| 3 window | `measure/windows.py` | actual publication time, capture time | 24h, 48h or 7d, or "stray" (early or late) | engine | none |
| 4 write | `measure/store.py ingest` | step 3 | `metrics` rows, idempotency key per post, window, source and values | engine | none |
| 5 close | `measure/store.py close_windows` | clock, posts | a "missed" row for every closed window with no in-window read | engine | none |
| 6 verify | `measure/verify.py run_h1` | the stored data | H1 checks | engine | none |

## Rules

- Windows run from the actual publication time: 24h, 48h and 168h, with 6h, 6h and 12h of tolerance after the mark. An early read never counts.
- A late first read is stored as a stray (window empty). It never fills a missed window. The missed window gets its own "missed" row.
- A duplicate import writes nothing. Two in-window readings that differ both stay, both marked `disputed`, and neither feeds lift or totals.
- Hold (3-second hold) comes only from a hold or skip-rate field. It is never inferred from average watch time. TikTok CSV and YouTube have no hold field, so hold is "unavailable" there.
- Each metric keeps `numerators`, `denominators` and `data.metric_meta[metric]` with source, timezone, window, native window and field. Counts use a denominator of 1.
- `business.py` reads `data/business_export.json` (read-only aggregates from zs-business). Without it, paid pilots, accepted work, cash and booked calls are "unavailable".
- The export is validated: counts must be whole non-negative numbers, cash a finite non-negative number; NaN, Infinity, booleans, strings, lists and a file without a dated `as_of` read "unavailable" with a reason, and an export older than 8 days is flagged stale. Nothing here raises.
- Every timezone must be an IANA name. A post whose publication time has no timezone is reported as an orphan, never a crash. A `jev` or `human` screenshot confirmation needs a `ref`.
- H1 demands the planted anomalies (a stray, a missed window, a conflict, an unavailable cell, 10 posts with three snapshots) only on the rehearsal store. A live store is checked on every rule that applies to the rows it holds.
- Rehearsal rows are labelled `internal_rehearsal`, use fixture sources and never reach a live table.

## Done check

`bin/engine measure verify --rehearsal` prints `H1 PASS`; with an extra post that has no spec it prints `FAIL` and exits 1.
# learn

Turns stored numbers into a decision for Monday. Everything here is deterministic code: no model writes a figure,
a rank, a winner or a loser. A model may later help word a proposal; the analyst never changes a judge, a prompt or a
threshold. It proposes, a person decides. Role: `04-agents/roles/analyst.md` (`analyst-v1.0.0`).

## Commands

    bin/engine learn review --rehearsal [--out DIR] [--now T]   # monday.md + review.facts.json; writes experiments and reviews rows
    bin/engine learn dashboard [--out DIR]                       # dashboard.html + dashboard.json
    bin/engine learn spotcheck [--out DIR]                       # rebuild engine.sqlite, compare every figure with its SQL
    bin/engine learn verify [--out DIR] [--json]                 # the H2 checks (CMD half); exit 1 on any failure
    bin/engine learn build --rehearsal                           # all of the above, plus checks/H1.json, checks/H2.json, rights.json, manifest.json

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 join | `learn/join.py` | posts, specs, scripts, metrics | each post with its spec and snapshots; an orphan is reported, never guessed | engine | none |
| 2 lift | `learn/lift.py` | step 1 | lift = value / median of the trailing 10 comparable earlier posts (same platform, format, length band, window); needs 3; else "unavailable" | engine | none |
| 3 classify | `learn/lift.py classify` | step 2 | winner at 1.5 or more on hold or watch, loser at 0.6 or less, mixed if both | engine | none |
| 4 review | `learn/review.py` | steps 1 to 3, `learn/experiments.py` | `monday.md`: winners and losers with their shared spec fields, one experiment with a stop rule, exactly three proposed changes | engine | a person says yes or no to each |
| 5 calibrate | `learn/calibrate.py` | judge scores, lift | Spearman rank correlation; below 30 posts the line reads "not tuned" and nothing changes | engine | a person approves any threshold change |
| 6 dashboard | `learn/dashboard.py` | the data files, `06-templates/dashboard` | `dashboard.html` (business measures first, rehearsal view labelled, production counts last) and `dashboard.json` (each figure with its SQL) | engine | none |
| 7 spot check | `learn/spotcheck.py` | `data/engine.sqlite` rebuilt from JSONL | every figure compared with its SQL; lift recomputed a second time from SQLite rows | engine | none |
| 8 verify | `learn/verify.py run_h2` | step 4 to 7 outputs | H2 checks | engine | none |

## Rules

- Business measures (paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts) lead the page. Asset counts come last.
- A figure the engine does not know reads "unavailable", never 0. The business tiles read `data/business_export.json`; without it they say so.
- Rehearsal data sits in its own boxed view labelled `internal_rehearsal`. It is never added to a live figure.
- Lift is never computed from a disputed window, a missed window, a stray read or a post with fewer than 3 comparables.
- The review proposes. It applies nothing: the experiment row has status `proposed` and the reviews row waits for `decided_by`.
- The experiment names the metric it is judged on (`METRIC_FOR`: hook, first frame and template on 3-second-hold lift; ending and caption on average-watch lift). A changed proposal in the same week supersedes the undecided one; a week a person has decided is left alone. The review row is keyed by a hash of monday.md without its "computed at" time.
- The "loads nothing from the network" check refuses any URL, script, `src`/`href`/`action` that is not `#` or `data:`, `@import`, `url()` that is not `data:`, link, form, iframe and meta refresh.
- Organic social does not prove cause. The review says so, and attribution counts stay apart from the business counts.

## Done check

`bin/engine learn verify` prints `H2 CMD PASS`; `bin/engine learn spotcheck` shows 10 sampled figures matching their SQL.
total 24
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 .
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 03:28 ..
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 04:30 __pycache__
-rwxr-xr-x@  1 zero-suminc.  staff   327 Nov 19 02:32 engine
-rw-r--r--@  1 zero-suminc.  staff  4459 Nov 19 02:40 engine.py
# ZS Agent Business: marketing engine

The marketing and video-production system for ZAB (anchor ticket ZAB-68). It takes ideas and footage
and turns them into approved posts, videos, AEO pages and emails. A person approves every public
post, every send to a real person and every new spend (BRIEF.md §6).

Started 2026-11-19. Spec: `01-plan/SPEC.md`. Done check: `01-plan/RUBRIC.md` (pass mark 98/100).

| Folder | What |
|---|---|
| `00-research/` | Video briefs (`video-briefs/`) and tool research: Mousebot, video stack, distribution, intel, local inventory |
| `01-plan/` | Planner briefs and specs (Fable 5.2, GPT-6.2 Astra), merged `SPEC.md`, `RUBRIC.md`, `WORKLIST.json` |
| `02-stack/` | Tool decisions, model routing per step, install and config notes |
| `03-pipelines/` | Runnable pipelines (scripts and CLIs): research, script, cut, render, package, approve, publish, learn |
| `04-agents/` | Agent roles, prompts, skills and schedules |
| `05-brand/` | Voice, visual system, motion tokens, caption styles |
| `06-templates/` | HyperFrames compositions, cover and carousel templates, email and AEO page templates |
| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
| `08-audit/` | Multi-model audits, rubric scores, fixes |
| `assets/` | Large media (git-ignored): `raw/`, `generated/`, `renders/`, `stills/`, `audio/`. Index: `assets/INDEX.json` |

Large media stays out of git (ZAB-97 decision: raw footage lives on Devin's drive). Every asset in
`07-outputs/` and `assets/` has an entry in an index with its source, licence and job IDs.

## Index of assets

`assets/INDEX.json` lists every asset by ID and SHA-256, with source, licence and rights note. The
tracked copy is `data/assets.jsonl` (the index file lives in git-ignored shared storage and is
rebuilt from it). `bin/engine assets register|rebuild|verify|find`. Anything in `07-outputs/` is
also listed in its run's `manifest.json`.

## Command line

    bin/engine --help            every built-in and every folder under 03-pipelines
    bin/engine doctor            versions vs 02-stack/versions.lock.json, tone-map, golden diff, data health
    bin/engine test              unit tests of _lib and every pipeline
    bin/engine pipelines lint    each pipeline has cli.py (SUMMARY, register) and PIPELINE.md

Built-ins (from `03-pipelines/_lib/builtin_cli.py`): `db` (rebuild, verify, schema, scan, repair),
`data` (init, append, read, counts), `manifest verify`, `models` (list, audit, call), `assets`,
`budget` (show, check), `scan secrets`, `pipelines`, `test`.

### Pipeline contract

A pipeline is a folder `03-pipelines/<name>/` with:

- `cli.py`: a module-level `SUMMARY = "one line"` and `register(parser)`. `register` adds
  arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int` is the exit code.
  `bin/engine` imports it only when that subcommand runs.
- `PIPELINE.md`: one table with columns step, tool, inputs, output, owner, approval.
- `tests/` (optional): `unittest` modules, picked up by `bin/engine test`.

Shared code is `03-pipelines/_lib/`: `data` (Store), `db`, `manifest`, `models`, `runlog`, `budget`,
`assets`, `atomic`, `hashing`, `secrets_scan`, `versions`, `schema`, `paths`. A pipeline imports
it with `from _lib import ...`.

## Data rules

- JSONL files in `data/` are the record, one file per table (24 tables, `data/schema.json`).
  `data/engine.sqlite` is a disposable index: delete it and run `bin/engine db rebuild`.
- One writer at a time (`data/.writer.lock`). Each row is one append plus fsync. A torn last
  record moves to `data/_quarantine/`. A repeated idempotency key writes once.
- Rehearsal rows go in `data/_rehearsal/` and never count in live totals.
- A correction is a new row with `supersedes`. Nothing is edited in place.
- Every run writes `manifest.json` (inputs and outputs with SHA-256, models, prompt versions, tool
  versions, Higgsfield jobs, `ai_generated`, rights block). `bin/engine manifest verify <path>`
  re-hashes everything and fails on one changed byte.
- Models are called only through `_lib/models.py`: subscription CLIs or loopback proxies. The
  billed hosts `api.anthropic.com` and `api.openai.com` are refused. `bin/engine models audit`
  checks every logged call.
- Secrets come from ZS Vault and never appear in files, argv, logs or manifests.
  `bin/engine scan secrets <path>` checks for them.
- Spend: `02-stack/budget.json` holds the caps. A person edits it. `bin/engine budget check`
  says whether a spend is allowed; a new vendor or a passed cap is refused.

Stack and fallbacks: `02-stack/STACK.md`. Platform status: `02-stack/platform-apps.md`.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for p in 03-pipelines/measure/{windows,definitions,normalise,parsers,store,business,replay,verify,cli}.py; do echo "$p"; nl -ba "$p"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'for p in 03-pipelines/learn/{join,lift,calibrate,experiments,review}.py; do echo "$p"; nl -ba "$p"; done; rg -n '"'measure|learn|H1|H2|calibrat|comparab|lift|experiment' 01-plan/SPEC.md 01-plan/RUBRIC.md; cat 04-agents/roles/analyst.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/learn/join.py
     1	"""Join each post to its generation spec and script (SPEC 5 step 1) and read its snapshots.
     2	
     3	An orphan post (no spec, or a spec with no script) is returned in `orphans` and fails `engine verify H1`.
     4	A metric read here is one of: a value, "disputed" (two readings disagree; excluded from lift), "missed"
     5	(the window closed with no read), "open" (the window is still running) or "unavailable" (the read held no such field).
     6	"""
     7	from __future__ import annotations
     8	
     9	from dataclasses import dataclass, field
    10	from datetime import datetime
    11	
    12	from _lib.data import Store
    13	from measure import store as mstore
    14	from measure.definitions import WINDOWS, duration_band
    15	from measure.windows import parse_ts
    16	
    17	
    18	@dataclass
    19	class JPost:
    20	    post: dict
    21	    spec: dict | None
    22	    script: dict | None
    23	    snaps: dict = field(default_factory=dict)
    24	
    25	    @property
    26	    def id(self) -> str:
    27	        return self.post["id"]
    28	
    29	    @property
    30	    def platform(self) -> str:
    31	        return self.post["platform"]
    32	
    33	    @property
    34	    def posted_at(self) -> str:
    35	        return self.post["posted_at"]
    36	
    37	    @property
    38	    def sd(self) -> dict:
    39	        return (self.spec or {}).get("data") or {}
    40	
    41	    @property
    42	    def format(self) -> str | None:
    43	        return self.sd.get("format") or ((self.script or {}).get("data") or {}).get("format")
    44	
    45	    @property
    46	    def length_s(self) -> float | None:
    47	        return (self.spec or {}).get("length_s")
    48	
    49	    @property
    50	    def band(self) -> str | None:
    51	        return duration_band(self.length_s)
    52	
    53	    @property
    54	    def dt(self) -> datetime:
    55	        return parse_ts(self.posted_at)
    56	
    57	    def metric(self, window: str, name: str) -> tuple[float | None, str, str | None]:
    58	        """(value, status, reason). status: ok | disputed | missed | open | unavailable."""
    59	        s = self.snaps.get(window) or {"state": "open", "rows": []}
    60	        if s["state"] in ("missed", "open"):
    61	            why = (s["rows"][0].get("data") or {}).get("reason") if s["rows"] else None
    62	            return None, s["state"], why or ("window still open" if s["state"] == "open" else "no read in the window")
    63	        if s["state"] == "disputed":
    64	            return None, "disputed", "two readings of this window disagree; both are kept"
    65	        row = s["rows"][0]
    66	        v = row.get(name)
    67	        if v is None:
    68	            meta = ((row.get("data") or {}).get("metric_meta") or {}).get(name) or {}
    69	            return None, "unavailable", meta.get("reason") or "the source did not report it"
    70	        return v, "ok", None
    71	
    72	    def display_value(self, window: str, name: str) -> tuple[float | None, str]:
    73	        """The first read's value even when disputed (shown flagged); used only for display, never for lift."""
    74	        s = self.snaps.get(window)
    75	        if s and s["rows"] and s["state"] in ("ok", "disputed"):
    76	            return s["rows"][0].get(name), s["state"]
    77	        return None, (s or {}).get("state", "open")
    78	
    79	    def tokens(self) -> dict[str, str | list[str]]:
    80	        """Spec fields the review compares: field -> value (blocks is a list)."""
    81	        sp = self.spec or {}
    82	        return {"pillar": self.sd.get("pillar") or (self.script or {}).get("pillar"),
    83	                "ending_type": self.sd.get("ending_type") or (self.script or {}).get("ending_type"),
    84	                "hook_type": self.sd.get("hook_type"), "format": self.format, "template": sp.get("template"),
    85	                "caption_style": sp.get("caption_style"), "first_frame_type": sp.get("first_frame_type"),
    86	                "length_band": self.band, "blocks": sp.get("blocks") or []}
    87	
    88	
    89	def join_posts(store: Store, *, rehearsal: bool, now: datetime) -> tuple[list[JPost], list[str]]:
    90	    scripts = {s["id"]: s for s in store.current("scripts", rehearsal=rehearsal)}
    91	    if not rehearsal:
    92	        scripts.update({s["id"]: s for s in store.current("scripts", rehearsal=False)})
    93	    spec_by_post = {s.get("post_id"): s for s in store.current("specs", rehearsal=rehearsal) if s.get("post_id")}
    94	    snaps = mstore.snapshots(store, rehearsal=rehearsal, now=now)
    95	    out, orphans = [], []
    96	    for p in sorted(store.current("posts", rehearsal=rehearsal), key=lambda r: (r.get("posted_at") or "", r["id"])):
    97	        spec = spec_by_post.get(p["id"])
    98	        script = scripts.get((spec or {}).get("script_id") or p.get("script_id"))
    99	        if spec is None or script is None or not p.get("posted_at"):
   100	            orphans.append(f"post {p['id']}: " + ("no spec" if spec is None else "spec names no known script" if script is None
   101	                                                  else "no publication time"))
   102	            continue
   103	        out.append(JPost(p, spec, script, snaps.get(p["id"], {})))
   104	    return out, orphans
03-pipelines/learn/lift.py
     1	"""Lift normalisation (SPEC 5 step 2).
     2	
     3	    lift = the post's metric at age T / median of the same metric at age T over the trailing 10 comparable posts
     4	
     5	Comparable: same platform, same format, same duration band, published earlier, with a clean read (not missed,
     6	not disputed, not unavailable) in the same window. Fewer than MIN_BASELINE comparable posts: the lift is
     7	"unavailable", never a number made from one or two posts.
     8	
     9	Winner: lift >= 1.5 on 3-second hold or average watch time. Loser: lift <= 0.6. A post that is a winner on
    10	one metric and a loser on the other is "mixed" and is listed on its own.
    11	"""
    12	from __future__ import annotations
    13	
    14	import statistics
    15	
    16	from measure.definitions import LIFT_METRICS
    17	
    18	TRAILING = 10
    19	MIN_BASELINE = 3
    20	WIN_AT = 1.5
    21	LOSE_AT = 0.6
    22	
    23	
    24	def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    25	    return {"name": name, "ok": bool(ok), "detail": detail, **extra}
    26	
    27	
    28	def baseline(values: list[float]) -> tuple[float | None, int]:
    29	    """Median of the trailing TRAILING values (oldest first in, newest last)."""
    30	    tail = values[-TRAILING:]
    31	    return (statistics.median(tail), len(tail)) if tail else (None, 0)
    32	
    33	
    34	def lift_value(value: float, prior_values: list[float]) -> dict:
    35	    base, n = baseline(prior_values)
    36	    if n < MIN_BASELINE:
    37	        return {"status": "unavailable", "reason": f"only {n} comparable earlier posts with a clean read; needs {MIN_BASELINE}",
    38	                "value": value, "baseline": base, "n": n, "lift": None}
    39	    if not base or base <= 0:
    40	        return {"status": "unavailable", "reason": "the baseline median is zero", "value": value, "baseline": base, "n": n, "lift": None}
    41	    return {"status": "ok", "reason": None, "value": value, "baseline": base, "n": n, "lift": value / base}
    42	
    43	
    44	def lift_for(post, others: list, window: str, metric: str) -> dict:
    45	    """Lift of one JPost at a window. `others` are all joined posts; this picks the comparable earlier ones."""
    46	    v, st, why = post.metric(window, metric)
    47	    if st != "ok":
    48	        return {"status": "unavailable" if st == "unavailable" else st, "reason": why, "value": None, "baseline": None, "n": 0, "lift": None}
    49	    prior = sorted((o for o in others if o.id != post.id and o.dt < post.dt and o.platform == post.platform
    50	                    and o.format == post.format and o.band == post.band and post.format and post.band),
    51	                   key=lambda o: (o.posted_at, o.id))
    52	    vals, ids = [], []
    53	    for o in prior:
    54	        ov, ost, _ = o.metric(window, metric)
    55	        if ost == "ok":
    56	            vals.append(ov)
    57	            ids.append(o.id)
    58	    r = lift_value(v, vals)
    59	    r["baseline_posts"] = ids[-TRAILING:]
    60	    return r
    61	
    62	
    63	def classify(lifts: dict[str, dict]) -> str:
    64	    """winner | loser | mixed | none | unavailable from the per-metric lift results."""
    65	    got = [d["lift"] for d in lifts.values() if d.get("lift") is not None]
    66	    if not got:
    67	        return "unavailable"
    68	    win = any(x >= WIN_AT for x in got)
    69	    lose = any(x <= LOSE_AT for x in got)
    70	    return "mixed" if win and lose else "winner" if win else "loser" if lose else "none"
    71	
    72	
    73	def lifts_for_all(posts: list, window: str) -> dict[str, dict]:
    74	    out = {}
    75	    for p in posts:
    76	        per = {m: lift_for(p, posts, window, m) for m in LIFT_METRICS}
    77	        out[p.id] = {"metrics": per, "class": classify(per)}
    78	    return out
    79	
    80	
    81	def seeded_check() -> dict:
    82	    """Lift on a seeded set equals a hand calculation (H1).
    83	
    84	    Hand calculation. Twelve earlier comparable posts, oldest to newest, hold:
    85	        0.90 0.10 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25
    86	    Only the newest ten count: 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25.
    87	    Sorted: 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70. Ten values: the median is (0.45 + 0.50) / 2 = 0.475.
    88	    A new post with hold 0.57 has lift 0.57 / 0.475 = 1.2. A post with hold 0.76 has lift 1.6 (a winner);
    89	    a post with hold 0.28 has lift 0.28 / 0.475 = 0.5895... (a loser). Two earlier posts give no lift at all.
    90	    """
    91	    prior = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
    92	    hand = {"median": 0.475, "lift_0.57": 1.2, "lift_0.76": 1.6, "lift_0.28": 0.28 / 0.475}
    93	    got = {"median": lift_value(0.57, prior)["baseline"], "lift_0.57": lift_value(0.57, prior)["lift"],
    94	           "lift_0.76": lift_value(0.76, prior)["lift"], "lift_0.28": lift_value(0.28, prior)["lift"]}
    95	    ok = all(abs(got[k] - hand[k]) < 1e-9 for k in hand)
    96	    few = lift_value(0.5, [0.4, 0.5])
    97	    ok = ok and few["lift"] is None and few["status"] == "unavailable"
    98	    return _c("lift normalisation equals a hand calculation on a seeded set", ok,
    99	              f"median {got['median']:.4f} (hand 0.4750); lifts {got['lift_0.57']:.4f}, {got['lift_0.76']:.4f}, {got['lift_0.28']:.4f} "
   100	              f"(hand 1.2000, 1.6000, {hand['lift_0.28']:.4f}); two comparable posts give: {few['status']}",
   101	              got=got, hand=hand)
03-pipelines/learn/calibrate.py
     1	"""Judge calibration (SPEC 5 step 4): Spearman rank correlation of the judge panel's mean score against lift.
     2	
     3	Below MIN_POSTS posts that hold both a judge score and a lift the panel is "not tuned": nothing about the judges,
     4	their thresholds or their weights changes. At or above it the correlation is reported and a change is only
     5	proposed; a person decides.
     6	"""
     7	from __future__ import annotations
     8	
     9	import math
    10	
    11	MIN_POSTS = 30
    12	
    13	
    14	def ranks(xs: list[float]) -> list[float]:
    15	    """Average ranks (1-based); ties share the mean of the ranks they span."""
    16	    order = sorted(range(len(xs)), key=lambda i: xs[i])
    17	    out = [0.0] * len(xs)
    18	    i = 0
    19	    while i < len(order):
    20	        j = i
    21	        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
    22	            j += 1
    23	        for k in range(i, j + 1):
    24	            out[order[k]] = (i + j) / 2 + 1
    25	        i = j + 1
    26	    return out
    27	
    28	
    29	def spearman(xs: list[float], ys: list[float]) -> float | None:
    30	    if len(xs) != len(ys) or len(xs) < 3:
    31	        return None
    32	    rx, ry = ranks(xs), ranks(ys)
    33	    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    34	    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    35	    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    36	    if vx == 0 or vy == 0:
    37	        return None
    38	    return cov / math.sqrt(vx * vy)
    39	
    40	
    41	def judge_scores(store, posts: list, *, rehearsal: bool) -> dict[str, float]:
    42	    """post id -> mean of the panel's mean scores for that post (or its spec, script or render)."""
    43	    by_subject: dict[str, list[float]] = {}
    44	    for j in store.current("judgements", rehearsal=rehearsal):
    45	        if j.get("mean") is not None and j.get("subject_id"):
    46	            by_subject.setdefault(j["subject_id"], []).append(float(j["mean"]))
    47	    out = {}
    48	    for p in posts:
    49	        keys = [p.id, (p.spec or {}).get("id"), p.post.get("script_id"), p.post.get("render_id")]
    50	        vals = [v for k in keys if k for v in by_subject.get(k, [])]
    51	        if vals:
    52	            out[p.id] = sum(vals) / len(vals)
    53	    return out
    54	
    55	
    56	def status(store, posts: list, lifts: dict, *, rehearsal: bool, metric: str = "three_sec_hold") -> dict:
    57	    scores = judge_scores(store, posts, rehearsal=rehearsal)
    58	    pairs = []
    59	    for p in posts:
    60	        lf = (lifts.get(p.id, {}).get("metrics", {}).get(metric) or {}).get("lift")
    61	        if p.id in scores and lf is not None:
    62	            pairs.append((scores[p.id], lf))
    63	    n = len(pairs)
    64	    rho = spearman([a for a, _ in pairs], [b for _, b in pairs]) if n >= MIN_POSTS else None
    65	    if n < MIN_POSTS:
    66	        line = (f"not tuned: {n} of {MIN_POSTS} needed posts have both a judge score and a lift ({len(posts)} posts exist). "
    67	                f"No judge threshold or weight was changed.")
    68	    else:
    69	        line = (f"calibration over {n} posts: Spearman rho {rho:.2f} between judge mean and {metric} lift. "
    70	                f"A change to the judges is proposed, not applied.") if rho is not None else \
    71	               f"{n} posts, but the correlation is undefined (no spread in one series). Not tuned."
    72	    return {"n_pairs": n, "needed": MIN_POSTS, "tuned": n >= MIN_POSTS and rho is not None, "rho": rho, "line": line,
    73	            "posts": len(posts)}
03-pipelines/learn/experiments.py
     1	"""One experiment per Monday review, with a stop rule (SPEC 5). Organic posts: the comparison is a pointer, not a proof."""
     2	from __future__ import annotations
     3	
     4	from datetime import timedelta
     5	
     6	from _lib.data import Store
     7	
     8	# Spec fields a person can change on purpose, in the order the experiment prefers them.
     9	VARIABLES = ("ending_type", "first_frame_type", "hook_type", "caption_style", "template")
    10	# The metric each variable is judged on: the one the variable acts on first. A first frame or hook decides the 3-second
    11	# hold; an ending or caption shows in how long people keep watching. Nothing else (no sales figure) can be read from organic posts.
    12	METRIC_FOR = {"first_frame_type": "three_sec_hold", "hook_type": "three_sec_hold", "template": "three_sec_hold",
    13	              "ending_type": "avg_watch_s", "caption_style": "avg_watch_s"}
    14	METRIC_LABEL = {"three_sec_hold": "3-second-hold lift", "avg_watch_s": "average-watch lift"}
    15	ARM_POSTS = 6
    16	RUN_DAYS = 42
    17	EARLY_STOP_POSTS = 3
    18	MIN_GAP = 0.3
    19	LOSE_AT = 0.6
    20	
    21	
    22	def design(contrasts: list[dict], now, *, week: str, fallback_note: str | None = None) -> dict:
    23	    """contrasts: [{"field", "winner", "loser", "n_winner", "n_loser"}]. Returns the experiment as a plain dict."""
    24	    pick = None
    25	    for f in VARIABLES:
    26	        pick = next((c for c in contrasts if c["field"] == f), None)
    27	        if pick:
    28	            break
    29	    if pick:
    30	        var, a, b = pick["field"], pick["winner"], pick["loser"]
    31	        basis = (f"every winner this week shows {var}={a} ({pick['n_winner']} posts) and every loser shows {var}={b} "
    32	                 f"({pick['n_loser']} posts)")
    33	    else:                                           # no clean contrast yet: test the one field that is a script-level enum
    34	        var, a, b = "ending_type", "stakes", "question"
    35	        basis = fallback_note or "no field separates winners from losers yet, so the test starts on the script ending, which the week plan already varies"
    36	    metric = METRIC_FOR[var]
    37	    label = METRIC_LABEL[metric]
    38	    end = (now + timedelta(days=RUN_DAYS)).date().isoformat()
    39	    stop = (f"Post {ARM_POSTS} per arm ({2 * ARM_POSTS} posts), one arm per slot, alternating, every other spec field held the same. "
    40	            f"Stop at the first of: {2 * ARM_POSTS} posts read at 7d; {end}; "
    41	            f"an arm whose first {EARLY_STOP_POSTS} posts all have lift at or below {LOSE_AT} (drop that arm). "
    42	            f"Judge on {label} only (posts on a platform that gives no {metric.replace('_', ' ')} read are left out of the count and not replaced by another metric). "
    43	            f"Call a winner only if its median 7d {label} is at least {MIN_GAP} higher AND it beats its paired post in at least {ARM_POSTS - 1} of {ARM_POSTS} pairs; "
    44	            f"otherwise record 'no difference' and end it.")
    45	    hyp = (f"Posts with {var}={a} get a higher {label} than posts with {var}={b}, "
    46	           f"all else equal. Basis: {basis}. Organic posts, small numbers: a pointer, not proof of cause.")
    47	    return {"variable": var, "arm_a": a, "arm_b": b, "hypothesis": hyp, "stop_rule": stop, "status": "proposed",
    48	            "week": week, "ends_by": end, "basis": basis, "metric": metric}
    49	
    50	
    51	def record(store: Store, exp: dict, *, rehearsal: bool, source_url: str, rights_note: str) -> dict:
    52	    """Write the proposal. The key holds a hash of the wording, so a changed proposal in the same week is a new row that
    53	    supersedes the earlier undecided one (an append-only store keeps the old row). A week whose experiment a person has
    54	    already decided is left alone: nothing is proposed over a decision."""
    55	    from _lib import hashing
    56	    week_rows = [r for r in store.current("experiments", rehearsal=rehearsal) if r.get("week") == exp["week"]]
    57	    decided = [r for r in week_rows if r.get("status") != "proposed"]
    58	    if decided:
    59	        return decided[-1]
    60	    row = {"variable": exp["variable"], "hypothesis": exp["hypothesis"], "stop_rule": exp["stop_rule"], "status": "proposed",
    61	           "week": exp["week"], "source_url": source_url, "rights_note": rights_note,
    62	           "data": {"arm_a": exp["arm_a"], "arm_b": exp["arm_b"], "ends_by": exp["ends_by"], "basis": exp["basis"], "metric": exp["metric"],
    63	                    "proposed_by": "analyst-v1.0.0", "decision": "a person starts or drops it"}}
    64	    sha = hashing.sha256_json({"h": exp["hypothesis"], "s": exp["stop_rule"]})[:12]
    65	    key = f"exp:{exp['week']}:{exp['variable']}:{exp['arm_a']}:{exp['arm_b']}:{sha}"
    66	    if week_rows and store.find_idem("experiments", key, rehearsal=rehearsal) is None:
    67	        row["supersedes"] = week_rows[-1]["id"]
    68	    return store.append("experiments", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/learn/review.py
     1	"""The Monday review (SPEC 5 step 3): winners and losers with their shared spec fields, one experiment with a
     2	stop rule, three proposed changes, and the calibration line. Every number is computed by code from stored rows;
     3	no model writes a figure. Nothing here changes a prompt, a template or a judge: changes are proposed, a person decides.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	from collections import Counter
     9	from datetime import datetime
    10	
    11	from _lib.data import Store
    12	from measure.definitions import LIFT_METRICS, UNAVAILABLE
    13	from measure.normalise import display
    14	
    15	from . import VERSION, calibrate, experiments, lift
    16	from .join import JPost, join_posts
    17	
    18	FIELDS = ("pillar", "ending_type", "hook_type", "format", "template", "caption_style", "first_frame_type", "length_band")
    19	NOTE_ORGANIC = ("These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. "
    20	                "Nothing here is tuned from it until 30 posts hold both a judge score and a lift.")
    21	
    22	
    23	def iso_week(now: datetime) -> str:
    24	    y, w, _ = now.isocalendar()
    25	    return f"{y}-W{w:02d}"
    26	
    27	
    28	def shared(group: list[JPost]) -> dict:
    29	    out = {"n": len(group), "all": {}, "most": {}, "blocks_all": []}
    30	    toks = [p.tokens() for p in group]
    31	    for f in FIELDS:
    32	        vals = [t[f] for t in toks if t[f]]
    33	        if not vals:
    34	            continue
    35	        v, k = Counter(vals).most_common(1)[0]
    36	        if k == len(group):
    37	            out["all"][f] = v
    38	        elif k * 4 >= len(group) * 3 and len(group) >= 4:
    39	            out["most"][f] = [v, k]
    40	    if group:
    41	        sets = [set(t["blocks"]) for t in toks]
    42	        out["blocks_all"] = sorted(set.intersection(*sets)) if all(sets) else []
    43	    return out
    44	
    45	
    46	def contrasts(win: dict, los: dict) -> list[dict]:
    47	    out = []
    48	    if win["n"] < 2 or los["n"] < 2:
    49	        return out
    50	    for f in FIELDS:
    51	        a, b = win["all"].get(f), los["all"].get(f)
    52	        if a and b and a != b:
    53	            out.append({"field": f, "winner": a, "loser": b, "n_winner": win["n"], "n_loser": los["n"]})
    54	    return out
    55	
    56	
    57	def _label(p: JPost) -> str:
    58	    d = (p.script or {}).get("day")
    59	    return f"{p.platform} day {int(d):02d}" if d is not None else p.platform
    60	
    61	
    62	def entry(p: JPost, lf: dict, window: str) -> dict:
    63	    views, st = p.display_value(window, "views")
    64	    per = {m: lf["metrics"][m] for m in LIFT_METRICS}
    65	    return {"post_id": p.id, "label": _label(p), "platform": p.platform, "script_id": p.post.get("script_id"),
    66	            "posted_at": p.posted_at, "views": views if st == "ok" else None, "views_state": st,
    67	            "class": lf["class"], "tokens": p.tokens(),
    68	            "lift": {m: (per[m]["lift"] if per[m]["lift"] is not None else None) for m in LIFT_METRICS},
    69	            "lift_why": {m: per[m]["reason"] for m in LIFT_METRICS if per[m]["lift"] is None},
    70	            "baseline_n": {m: per[m]["n"] for m in LIFT_METRICS}, "baseline_posts": {m: per[m].get("baseline_posts", []) for m in LIFT_METRICS}}
    71	
    72	
    73	def data_quality(posts: list[JPost]) -> dict:
    74	    missed = disputed = unavailable = 0
    75	    examples = {"missed": [], "disputed": [], "unavailable": []}
    76	    for p in posts:
    77	        for w, s in p.snaps.items():
    78	            if s["state"] == "missed":
    79	                missed += 1
    80	                examples["missed"].append(f"{_label(p)} {w}")
    81	            elif s["state"] == "disputed":
    82	                disputed += 1
    83	                examples["disputed"].append(f"{_label(p)} {w}")
    84	            elif s["state"] == "ok":
    85	                for m in ("three_sec_hold", "avg_watch_s"):
    86	                    if s["rows"][0].get(m) is None:
    87	                        unavailable += 1
    88	    return {"missed": missed, "disputed": disputed, "unavailable_cells": unavailable, "examples": examples}
    89	
    90	
    91	def propose(win: dict, los: dict, cons: list[dict], ents: list[dict], dq: dict, exp: dict) -> list[dict]:
    92	    """Exactly three proposed changes. Evidence first; data-quality changes pad when the evidence is thin."""
    93	    out: list[dict] = []
    94	    wins = [e for e in ents if e["class"] == "winner"]
    95	    loses = [e for e in ents if e["class"] == "loser"]
    96	    evid = [e["post_id"] for e in wins + loses]
    97	    rank = {f: i for i, f in enumerate(experiments.VARIABLES)}
    98	    # the experiment tests one field; the other separating fields become changes, creative fields first
    99	    for c in sorted((c for c in cons if c["field"] != exp["variable"] and c["field"] in rank), key=lambda c: rank[c["field"]])[:2]:
   100	        out.append({"change": f"Make {c['field']} = {c['winner']} the default for the next 5 scripts and pause {c['field']} = {c['loser']} until the 30-post check.",
   101	                    "because": f"All {c['n_winner']} winners share {c['field']} = {c['winner']}; all {c['n_loser']} losers share {c['field']} = {c['loser']}.",
   102	                    "evidence": evid, "reversible": "yes: one line in the week plan"})
   103	    if not cons and wins and win["all"]:
   104	        k = next(iter(win["all"]))
   105	        out.append({"change": f"Keep {k} = {win['all'][k]} in the next two scripts and watch whether the lift holds.",
   106	                    "because": f"All {win['n']} winners share it; there is no loser to contrast it with yet.",
   107	                    "evidence": [e["post_id"] for e in wins], "reversible": "yes"})
   108	    if not cons and loses and los["all"]:
   109	        k = next(iter(los["all"]))
   110	        out.append({"change": f"Pause {k} = {los['all'][k]} for the next two scripts.",
   111	                    "because": f"All {los['n']} losers share it.", "evidence": [e["post_id"] for e in loses], "reversible": "yes"})
   112	    if dq["disputed"] and len(out) < 3:
   113	        ex = ", ".join(dq["examples"]["disputed"][:2])
   114	        out.append({"change": f"Re-read the {dq['disputed']} disputed window(s) ({ex}) in the platform app and enter the value that shows there; until then they stay out of every lift.",
   115	                    "because": "Two readings of the same window disagree. Both are kept, neither is used.", "evidence": [], "reversible": "yes"})
   116	    if dq["missed"] and len(out) < 3:
   117	        ex = ", ".join(dq["examples"]["missed"][:2])
   118	        out.append({"change": f"Put a 24h and 48h export on the calendar for every post: {dq['missed']} window(s) closed with no in-window read ({ex}). A late read cannot be used.",
   119	                    "because": "The 24h window closes 30 hours after posting; a read after that is stored but never fills it.", "evidence": [], "reversible": "yes"})
   120	    if dq["unavailable_cells"] and len(out) < 3:
   121	        out.append({"change": "Ask for a hold figure on TikTok and YouTube (screenshot read confirmed by Jev) so hold lift exists on all three platforms.",
   122	                    "because": f"{dq['unavailable_cells']} hold or watch cells are unavailable: TikTok CSV and YouTube Analytics have no 3-second-hold field.",
   123	                    "evidence": [], "reversible": "yes"})
   124	    pad = [("Start the experiment below on the next free slot, then change nothing else in the week plan.", "One variable at a time keeps the result readable.")]
   125	    for ch, why in pad:
   126	        if len(out) < 3:
   127	            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
   128	    fill = [("Hold the week plan as it is and collect reads until 30 posts have a judge score and a lift.", "Below 30 posts the judges stay untuned."),
   129	            ("Add the 7d read date of every post to the calendar so no window closes unread.", "Missed windows cannot be recovered.")]
   130	    for ch, why in fill:
   131	        if len(out) < 3:
   132	            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
   133	    out = out[:3]
   134	    for i, c in enumerate(out, 1):
   135	        c.update(n=i, status="proposed", decided_by=None)
   136	    return out
   137	
   138	
   139	def build_facts(store: Store, *, rehearsal: bool, now: datetime, window: str = "7d") -> dict:
   140	    posts, orphans = join_posts(store, rehearsal=rehearsal, now=now)
   141	    lifts = lift.lifts_for_all(posts, window)
   142	    ents = [entry(p, lifts[p.id], window) for p in posts]
   143	    by = {c: [e for e in ents if e["class"] == c] for c in ("winner", "loser", "mixed", "none", "unavailable")}
   144	    pmap = {p.id: p for p in posts}
   145	    win = shared([pmap[e["post_id"]] for e in by["winner"]])
   146	    los = shared([pmap[e["post_id"]] for e in by["loser"]])
   147	    cons = contrasts(win, los)
   148	    week = iso_week(now)
   149	    exp = experiments.design(cons, now, week=week)
   150	    dq = data_quality(posts)
   151	    cal = calibrate.status(store, posts, lifts, rehearsal=rehearsal)
   152	    changes = propose(win, los, cons, ents, dq, exp)
   153	    facts = {"analyst": VERSION, "week": week, "window": window, "store": "rehearsal" if rehearsal else "live",
   154	             "label": "internal_rehearsal" if rehearsal else "live", "generated_for": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
   155	             "posts": len(posts), "orphans": orphans, "thresholds": {"win_at": lift.WIN_AT, "lose_at": lift.LOSE_AT,
   156	                                                                      "trailing": lift.TRAILING, "min_baseline": lift.MIN_BASELINE},
   157	             "entries": ents, "winners": by["winner"], "losers": by["loser"], "mixed": by["mixed"], "no_call": by["none"],
   158	             "no_lift": by["unavailable"], "shared_winners": win, "shared_losers": los, "contrasts": cons,
   159	             "experiment": exp, "changes": changes, "calibration": cal, "data_quality": dq, "note": NOTE_ORGANIC}
   160	    return facts
   161	
   162	
   163	# ---- markdown -----------------------------------------------------------------------------------
   164	def _lift(v) -> str:
   165	    return f"{v:.2f}" if v is not None else UNAVAILABLE
   166	
   167	
   168	def _views(e: dict) -> str:
   169	    return display("views", e["views"]) if e["views"] is not None else UNAVAILABLE
   170	
   171	
   172	def _cell(v) -> str:
   173	    """A table cell: a pipe or a line break in a value must not break the table."""
   174	    return str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ")
   175	
   176	
   177	def _table(rows: list[dict]) -> list[str]:
   178	    out = ["| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |",
   179	           "|---|---|---|---|---|---|---|---|---|---|"]
   180	    for e in rows:
   181	        t = e["tokens"]
   182	        cells = [e["post_id"], e["platform"], e["label"], _views(e), _lift(e["lift"]["three_sec_hold"]), _lift(e["lift"]["avg_watch_s"]),
   183	                 t["ending_type"] or "-", t["first_frame_type"] or "-", t["hook_type"] or "-", t["length_band"] or "-"]
   184	        out.append("| " + " | ".join(_cell(c) for c in cells) + " |")
   185	    return out
   186	
   187	
   188	def _shared_line(g: dict, who: str) -> str:
   189	    if not g["n"]:
   190	        return f"No {who} this week."
   191	    allv = "; ".join(f"{k} = {v}" for k, v in g["all"].items()) or "no field is the same across all of them"
   192	    most = "; ".join(f"{k} = {v[0]} ({v[1]} of {g['n']})" for k, v in g["most"].items())
   193	    blocks = ", ".join(g["blocks_all"]) or "none in common"
   194	    s = f"Shared by every {who[:-1]} ({g['n']}): {allv}. Blocks in common: {blocks}."
   195	    return s + (f" Common but not universal: {most}." if most else "")
   196	
   197	
   198	def render_md(f: dict) -> str:
   199	    rh = f["store"] == "rehearsal"
   200	    L: list[str] = []
   201	    L.append(f"# Monday review, week {f['week']}" + ("  [INTERNAL REHEARSAL]" if rh else ""))
   202	    L.append("")
   203	    if rh:
   204	        L.append("> Internal rehearsal. These readings are synthetic replays of 24 rehearsal posts, planted to exercise the machine. "
   205	                 "They say nothing about how real posts perform. Do not act on them outside the machine.")
   206	        L.append("")
   207	    L.append(f"Computed by `{f['analyst']}` from the {f['store']} tables at {f['generated_for']}, window {f['window']}. "
   208	             f"Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of "
   209	             f"the trailing {f['thresholds']['trailing']} earlier comparable posts (same platform, format and length band, same window), "
   210	             f"and needs at least {f['thresholds']['min_baseline']} of them. Winner: lift {f['thresholds']['win_at']} or more on 3-second hold or average watch. "
   211	             f"Loser: {f['thresholds']['lose_at']} or less.")
   212	    L.append("")
   213	    L.append("## Decide this Monday")
   214	    L.append("")
   215	    L.append("Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.")
   216	    L.append("")
   217	    L.append("## Judge calibration")
   218	    L.append("")
   219	    L.append(f"**{f['calibration']['line']}**")
   220	    L.append("")
   221	    L.append(f"## Winners ({len(f['winners'])})")
   222	    L.append("")
   223	    L += _table(f["winners"]) if f["winners"] else ["No winners this week."]
   224	    L.append("")
   225	    L.append(_shared_line(f["shared_winners"], "winners"))
   226	    L.append("")
   227	    L.append(f"## Losers ({len(f['losers'])})")
   228	    L.append("")
   229	    L += _table(f["losers"]) if f["losers"] else ["No losers this week."]
   230	    L.append("")
   231	    L.append(_shared_line(f["shared_losers"], "losers"))
   232	    L.append("")
   233	    if f["contrasts"]:
   234	        L.append("Fields that separate them: " + "; ".join(f"{c['field']}: winners {c['winner']}, losers {c['loser']}" for c in f["contrasts"]) + ".")
   235	        L.append("")
   236	    if f["mixed"]:
   237	        L.append(f"Mixed (a winner on one metric, a loser on the other): " + ", ".join(e["post_id"] for e in f["mixed"]) + ".")
   238	        L.append("")
   239	    nl = f["no_lift"]
   240	    L.append(f"{len(f['no_call'])} posts sit between the thresholds. {len(nl)} posts have no lift yet (fewer than "
   241	             f"{f['thresholds']['min_baseline']} comparable earlier posts, or the metric is unavailable); they are not called.")
   242	    L.append("")
   243	    x = f["experiment"]
   244	    L.append("## One experiment")
   245	    L.append("")
   246	    L.append(f"- **Variable:** {x['variable']}: {x['arm_a']} against {x['arm_b']}.")
   247	    L.append(f"- **Hypothesis:** {x['hypothesis']}")
   248	    L.append(f"- **Stop rule:** {x['stop_rule']}")
   249	    L.append(f"- **Status:** proposed. A person starts it or drops it.")
   250	    L.append("")
   251	    L.append("## Three proposed changes")
   252	    L.append("")
   253	    for c in f["changes"]:
   254	        ev = ("Evidence: " + ", ".join(c["evidence"][:6]) + ". ") if c["evidence"] else ""
   255	        L.append(f"{c['n']}. {c['change']} {c['because']} {ev}Reversible: {c['reversible']}.")
   256	    L.append("")
   257	    dq = f["data_quality"]
   258	    L.append("## Data quality")
   259	    L.append("")
   260	    L.append(f"- {dq['missed']} window(s) closed with no in-window read (a late read is stored but never fills it): " + (", ".join(dq["examples"]["missed"]) or "none") + ".")
   261	    L.append(f"- {dq['disputed']} disputed window(s): two readings disagree, both kept, neither used: " + (", ".join(dq["examples"]["disputed"]) or "none") + ".")
   262	    L.append(f"- {dq['unavailable_cells']} hold or watch cells are unavailable, shown as unavailable and never as zero.")
   263	    L.append(f"- {len(f['orphans'])} orphan posts (no spec). " + ("; ".join(f["orphans"]) if f["orphans"] else "Every post joins to its spec and script."))
   264	    L.append("")
   265	    L.append("## What this review cannot say")
   266	    L.append("")
   267	    L.append(f["note"])
   268	    L.append("")
   269	    return "\n".join(L)
   270	
   271	
   272	def write(store: Store, out_dir, *, rehearsal: bool, now: datetime, source_url: str, rights_note: str, record: bool = True) -> dict:
   273	    from pathlib import Path
   274	    from _lib.atomic import atomic_write_json, atomic_write_text
   275	    out = Path(out_dir)
   276	    out.mkdir(parents=True, exist_ok=True)
   277	    facts = build_facts(store, rehearsal=rehearsal, now=now)
   278	    md = render_md(facts)
   279	    p_md = atomic_write_text(out / "monday.md", md)
   280	    atomic_write_json(out / "review.facts.json", facts)
   281	    rows = {}
   282	    if record:
   283	        from _lib import hashing
   284	        # the hash ignores the "computed at" time, so a rerun on unchanged rows is the same review, not a new one
   285	        md_sha = hashing.sha256_bytes(md.replace(facts["generated_for"], "").encode("utf-8"))
   286	        rows["experiment"] = experiments.record(store, facts["experiment"], rehearsal=rehearsal, source_url=source_url, rights_note=rights_note)["id"]
   287	        key = f"review:monday:{facts['week']}:{'reh' if rehearsal else 'live'}:{md_sha[:16]}"
   288	        week_rows = [r for r in store.current("reviews", rehearsal=rehearsal) if r.get("kind") == "monday" and r.get("week") == facts["week"]]
   289	        decided = [r for r in week_rows if r.get("decided_by")]
   290	        row = {"kind": "monday", "week": facts["week"], "path": "monday.md", "source_url": source_url, "rights_note": rights_note,
   291	               "data": {"analyst": VERSION, "label": facts["label"], "changes_proposed": len(facts["changes"]),
   292	                        "experiment": rows["experiment"], "calibration": facts["calibration"]["line"], "monday_md_content_sha256": md_sha,
   293	                        "awaiting": "a person's yes or no on each change"}}
   294	        if decided:                               # a person already ruled on this week: do not write a competing proposal
   295	            rows["review"] = decided[-1]["id"]
   296	        else:
   297	            if week_rows and store.find_idem("reviews", key, rehearsal=rehearsal) is None:
   298	                row["supersedes"] = week_rows[-1]["id"]      # same week, new wording: the old undecided row is replaced, not duplicated
   299	            rows["review"] = store.append("reviews", row, rehearsal=rehearsal, idempotency_key=key).row["id"]
   300	    return {"facts": facts, "path": str(p_md), "rows": rows}
01-plan/RUBRIC.md:102:## H. Measure and learn (6)
01-plan/RUBRIC.md:106:| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
01-plan/RUBRIC.md:113:| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
01-plan/RUBRIC.md:143:| H Measure and learn | 6 | H1 3, H2 3 |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
01-plan/RUBRIC.md:164:| H1-H2 | measure and learn criteria | R13 |
01-plan/RUBRIC.md:166:| J1, K1 | ops criteria | optional experiment |
01-plan/SPEC.md:54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
01-plan/SPEC.md:61:| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
01-plan/SPEC.md:68:Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:
01-plan/SPEC.md:89:Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.
01-plan/SPEC.md:101:9. A dashboard and a weekly learning review.
01-plan/SPEC.md:129:| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
01-plan/SPEC.md:132:| Cody Schneider (Graft) | Prompt JSON joined to ad performance; a vision QC loop he did not finish | The join runs on organic posts in SQLite. The QC loop is built, calibrated against slop controls and later tested against real lift. Ads and avatar UGC stay out. |
01-plan/SPEC.md:143:            +------------- hooks, what-worked rows, experiment results, judge weights <----+
01-plan/SPEC.md:172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
01-plan/SPEC.md:217:**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
01-plan/SPEC.md:256:**P11 `learn` (Monday 07:00).** Section 5.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:271:| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
01-plan/SPEC.md:320:2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
01-plan/SPEC.md:321:3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
01-plan/SPEC.md:322:4. **Calibrate the judges.** After 30 posts, compute Spearman between each judge's score and real lift. Reweight; drop a judge below 0.1. Before 30 posts the report says "not tuned" and nothing changes.
01-plan/SPEC.md:324:Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:395:| L4 | Judge calibration against real lift is computed (or says "not tuned") | After 30 posts |
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
01-plan/SPEC.md:462:| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
01-plan/SPEC.md:463:| 9 | Too few posts for the learning loop | Notes only, no rule changes. Live attestations wait. |
01-plan/SPEC.md:485:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
01-plan/SPEC.md:489:$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
# Role: analyst

version: analyst-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: none for figures. Every number, rank, winner and loser comes from code (`03-pipelines/measure`, `03-pipelines/learn`). A model (Opus 5.5) may only help word a proposal after the facts file exists, and never changes a figure in it.

## Job

Turn what platforms report into one weekly decision. Import the numbers (`engine measure import`), join each post to the spec that made it, normalise to lift, and write the Monday review (`engine learn review`) and the dashboard (`engine learn dashboard`). Output: `monday.md` (winners and losers with the spec fields they share, one experiment with a stop rule, three proposed changes, the judge-calibration line), `review.facts.json`, `dashboard.html`, `dashboard.json`, `spotcheck.json`. Cannot do: change a judge, a prompt, a threshold, a template or the brief; start the experiment; apply a change; post; touch zs-business or any money system.

## Read first

1. `BRIEF.md` section 8 (the business measures) and rule 6 (a person approves every public post).
2. `03-pipelines/measure/PIPELINE.md` (windows, hold, dedupe, conflicts) and `03-pipelines/learn/PIPELINE.md` (lift, thresholds, the review).
3. `07-outputs/learning/` for last week's `monday.md`, so a change is not proposed twice.

## Hard rules

- Windows are 24h, 48h and 7d after actual publication. An early read never counts. A late first read is stored as a stray and never fills a missed window; the missed window gets its own row.
- Every metric keeps numerator, denominator, source, timezone and window. A metric the source did not report is "unavailable" and is never written or shown as 0.
- Hold (3-second hold) comes only from a hold or skip-rate field. Never infer it from average watch time. TikTok and YouTube give no hold; say "unavailable".
- Duplicate imports dedupe. Two readings of one window that disagree both stay, both marked disputed, and neither feeds lift or a total.
- Lift is a post's value divided by the median of the trailing 10 comparable earlier posts (same platform, format, length band, window), and needs 3 of them. Winner at 1.5 or more, loser at 0.6 or less.
- Below 30 posts that hold both a judge score and a lift, the calibration line says "not tuned" and nothing about the judges changes. At 30 or more it reports the rank correlation and still only proposes.
- Business measures lead the dashboard: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. Asset counts come last. A business figure comes only from `data/business_export.json`; without it the tile says unavailable.
- Rehearsal rows are labelled `internal_rehearsal`, sit in their own view and never join a live figure.
- Organic social does not prove cause. Say so in the review; keep attribution counts apart from the business counts.
- Propose, never apply. The experiment row is `proposed`; the reviews row waits for `decided_by`.

## Method

1. `engine measure import --file F --kind K` for each export (or `--replay` for rehearsal), then `engine measure close-windows` for the windows that closed with no read, then `engine measure verify`.
2. `engine learn build` (review, dashboard, spot check, checks, manifest). Read `monday.md` before anyone else does: it must say what it cannot say.
3. Give the person the three changes and the experiment. Record their yes or no in the reviews row; do not act before it.

## Failure and residual risk

The spot check proves the page matches the stored rows and their SQL; it cannot prove a platform's number is right, so every metric keeps its source. With few posts a lift is noise: the review says "no lift yet" and does not call a post. A winner shows what correlated with a good week, not what caused it. The Monday read-through (does this read sensibly) belongs to a person.

## Done check

`bin/engine learn verify` prints `H2 CMD PASS`, `bin/engine learn spotcheck` shows 10 sampled figures that equal their SQL, and `bin/engine measure verify --rehearsal` prints `H1 PASS`. Paste the output.

 succeeded in 0ms:
03-pipelines/measure/windows.py
     1	"""Window arithmetic. Age is counted from the actual publication time, in UTC."""
     2	from __future__ import annotations
     3	
     4	from datetime import datetime, timedelta, timezone
     5	
     6	from .definitions import TOLERANCE_H, WINDOWS
     7	
     8	
     9	def parse_ts(s: str) -> datetime:
    10	    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    11	    if d.tzinfo is None:
    12	        raise ValueError(f"timestamp {s!r} has no timezone: write it with Z or an offset")
    13	    return d.astimezone(timezone.utc)
    14	
    15	
    16	def iso(d: datetime) -> str:
    17	    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    18	
    19	
    20	def age_hours(posted_at: str, captured_at: str) -> float:
    21	    return (parse_ts(captured_at) - parse_ts(posted_at)).total_seconds() / 3600.0
    22	
    23	
    24	def classify(age_h: float) -> str | None:
    25	    """The window an age fills: age in [start, start + tolerance]. None for an early or late read."""
    26	    for name, start in WINDOWS.items():
    27	        if start <= age_h <= start + TOLERANCE_H[name]:
    28	            return name
    29	    return None
    30	
    31	
    32	def why_not(age_h: float) -> str:
    33	    """Plain words for a read that fills no window."""
    34	    if age_h < WINDOWS["24h"]:
    35	        return f"read at {age_h:.1f}h, before the 24h window opens"
    36	    for name, start in WINDOWS.items():
    37	        end = start + TOLERANCE_H[name]
    38	        if age_h < end:
    39	            continue
    40	        nxt = [(n, s) for n, s in WINDOWS.items() if s > start]
    41	        if not nxt or age_h < nxt[0][1]:
    42	            return (f"read at {age_h:.1f}h, after the {name} window closed at {end:.0f}h "
    43	                    f"and before the next one opens")
    44	    return f"read at {age_h:.1f}h, after every window closed"
    45	
    46	
    47	def window_close(posted_at: str, window: str) -> datetime:
    48	    return parse_ts(posted_at) + timedelta(hours=WINDOWS[window] + TOLERANCE_H[window])
    49	
    50	
    51	def closed_windows(posted_at: str, now: datetime) -> list[str]:
    52	    """Windows whose read time is over at `now`."""
    53	    return [w for w in WINDOWS if now > window_close(posted_at, w)]
03-pipelines/measure/definitions.py
     1	"""What a metric is, which windows exist and how far a read may sit past a window start.
     2	
     3	Every figure the engine shows is one of these metrics. The table columns are fixed (SPEC 3.5), so each
     4	metric row holds the value in its column and, for the same metric, a numerator, a denominator, a source, a
     5	timezone and a native window in `numerators`, `denominators` and `data.metric_meta`.
     6	
     7	Rules kept here (SPEC P10):
     8	  * a metric that was not read is None ("unavailable"), never zero;
     9	  * 3-second hold comes only from a field that measures it. It is never inferred from average watch time;
    10	  * saves come only from a saves field, never from likes; completion never from duration.
    11	"""
    12	from __future__ import annotations
    13	
    14	from dataclasses import dataclass
    15	
    16	#: snapshot windows, hours after the actual publication time
    17	WINDOWS: dict[str, int] = {"24h": 24, "48h": 48, "7d": 168}
    18	
    19	#: how many hours past the window start a read still counts for that window. A read before the start
    20	#: never counts (the numbers are still growing). A read after start + tolerance is "late": it is kept,
    21	#: but it does not fill the window.
    22	TOLERANCE_H: dict[str, float] = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
    23	
    24	
    25	@dataclass(frozen=True)
    26	class Metric:
    27	    name: str            # table column
    28	    kind: str            # count | ratio | mean
    29	    unit: str
    30	    label: str
    31	    numerator: str       # what the numerator counts
    32	    denominator: str     # what the denominator counts
    33	    #: source fields that may fill it. A field outside this list can never fill it.
    34	    fields: tuple[str, ...]
    35	
    36	
    37	METRICS: dict[str, Metric] = {m.name: m for m in (
    38	    Metric("views", "count", "plays", "Views", "plays", "1 (a count)",
    39	           ("views", "plays", "video_views")),
    40	    Metric("three_sec_hold", "ratio", "share of plays", "3-second hold",
    41	           "plays that kept watching past second 3", "plays",
    42	           ("reels_skip_rate", "three_sec_hold", "viewed_past_3s_rate")),
    43	    Metric("avg_watch_s", "mean", "seconds", "Average watch time",
    44	           "total seconds watched", "plays",
    45	           ("ig_reels_avg_watch_time", "avg_watch_s", "average_view_duration_s", "avg_watch_time_s")),
    46	    Metric("sends", "count", "shares", "Sends", "shares or sends", "1 (a count)",
    47	           ("shares", "sends")),
    48	    Metric("saves", "count", "saves", "Saves", "saves", "1 (a count)", ("saved", "saves")),
    49	    Metric("follows", "count", "follows", "Follows", "new followers from the post", "1 (a count)",
    50	           ("follows", "new_followers", "subscribers_gained")),
    51	)}
    52	METRIC_NAMES: tuple[str, ...] = tuple(METRICS)
    53	
    54	#: the two metrics the learning loop ranks on (SPEC 5)
    55	LIFT_METRICS: tuple[str, ...] = ("three_sec_hold", "avg_watch_s")
    56	
    57	SOURCES = ("ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot")
    58	SOURCE_PLATFORM = {"ig_graph_insights": "instagram", "youtube_analytics": "youtube",
    59	                   "tiktok_studio_csv": "tiktok"}
    60	
    61	UNAVAILABLE = "unavailable"
    62	
    63	#: duration bands for "comparable posts" (same platform, format, band, window)
    64	DURATION_BANDS: tuple[tuple[float, float | None, str], ...] = (
    65	    (0, 15, "under-15s"), (15, 45, "15-45s"), (45, 75, "45-75s"), (75, None, "75s-plus"),
    66	)
    67	
    68	
    69	def duration_band(length_s: float | None) -> str | None:
    70	    if length_s is None:
    71	        return None
    72	    for lo, hi, name in DURATION_BANDS:
    73	        if length_s >= lo and (hi is None or length_s < hi):
    74	            return name
    75	    return None
03-pipelines/measure/normalise.py
     1	"""Turn one source reading into metric cells: value, numerator, denominator, source field, derived flag.
     2	
     3	A cell is a dict. A metric that the source did not give is `None` in `values` and gets a reason in
     4	`unavailable`. Nothing here ever returns zero for "not read".
     5	"""
     6	from __future__ import annotations
     7	
     8	import math
     9	from dataclasses import dataclass, field
    10	
    11	from .definitions import METRIC_NAMES, METRICS, UNAVAILABLE
    12	
    13	
    14	class ParseError(ValueError):
    15	    pass
    16	
    17	
    18	@dataclass
    19	class Reading:
    20	    native_id: str
    21	    platform: str
    22	    captured_at: str            # ISO 8601 UTC with Z
    23	    source: str
    24	    timezone: str
    25	    native_window: str          # what span the source's numbers cover, in its own words
    26	    values: dict = field(default_factory=dict)        # metric -> cell
    27	    unavailable: dict = field(default_factory=dict)   # metric -> reason
    28	    extra: dict = field(default_factory=dict)
    29	    origin: str = ""            # file and record, for error messages and the audit trail
    30	    confirmation: dict | None = None
    31	
    32	    def complete(self) -> "Reading":
    33	        """Every metric ends up either in `values` or in `unavailable` with a reason."""
    34	        for m in METRIC_NAMES:
    35	            if self.values.get(m) is None and m not in self.unavailable:
    36	                self.unavailable[m] = "the source did not report it"
    37	        for m in list(self.values):
    38	            if self.values[m] is None:
    39	                self.values.pop(m)
    40	        return self
    41	
    42	    def comparable_payload(self) -> dict:
    43	        """What dedupe and conflict checks compare: values and numerators, not the capture time."""
    44	        return {m: {"v": c["value"], "n": c["numerator"], "d": c["denominator"]}
    45	                for m, c in sorted(self.values.items())}
    46	
    47	
    48	def num(v, what: str, *, lo: float | None = 0.0, hi: float | None = None) -> float:
    49	    if isinstance(v, bool) or v is None:
    50	        raise ParseError(f"{what}: {v!r} is not a number")
    51	    try:
    52	        x = float(v)
    53	    except (TypeError, ValueError):
    54	        raise ParseError(f"{what}: {v!r} is not a number") from None
    55	    if not math.isfinite(x):
    56	        raise ParseError(f"{what}: {v!r} is not finite")
    57	    if lo is not None and x < lo:
    58	        raise ParseError(f"{what}: {x} is below {lo}")
    59	    if hi is not None and x > hi:
    60	        raise ParseError(f"{what}: {x} is above {hi} (write rates as fractions from 0 to 1)")
    61	    return x
    62	
    63	
    64	def count_cell(v, field_name: str, what: str) -> dict:
    65	    x = num(v, what)
    66	    if x != int(x):
    67	        raise ParseError(f"{what}: {v!r} is not a whole count")
    68	    return {"value": int(x), "numerator": int(x), "denominator": 1, "field": field_name, "derived": False}
    69	
    70	
    71	def hold_cell(skip_rate, views: int | None, field_name: str = "reels_skip_rate", *, is_hold: bool = False) -> dict | None:
    72	    """3-second hold from a field that measures it: either the hold itself or the 3-second skip rate (hold = 1 - skip).
    73	    Needs the play count for the denominator; without it the hold has no denominator and stays unavailable."""
    74	    if views is None or views <= 0:
    75	        return None
    76	    r = num(skip_rate, field_name, hi=1.0)
    77	    hold = r if is_hold else 1.0 - r
    78	    kept = int(round(views * hold))
    79	    return {"value": round(hold, 6), "numerator": kept, "denominator": int(views), "field": field_name,
    80	            "derived": True,   # the count is views x rate; the source gave the rate only
    81	            "note": "hold = 1 - skip rate; the count is rounded from the rate" if not is_hold
    82	            else "the count is rounded from the rate"}
    83	
    84	
    85	def mean_watch_cell(avg_s, total_s, views: int | None, field_name: str) -> dict | None:
    86	    if views is None or views <= 0 or avg_s is None:
    87	        return None
    88	    avg = num(avg_s, field_name)
    89	    if total_s is None:
    90	        return {"value": round(avg, 4), "numerator": round(avg * views, 3), "denominator": int(views),
    91	                "field": field_name, "derived": True, "note": "total seconds = average x plays"}
    92	    tot = num(total_s, "total watch time")
    93	    return {"value": round(avg, 4), "numerator": round(tot, 3), "denominator": int(views),
    94	            "field": field_name, "derived": False}
    95	
    96	
    97	def finish(r: Reading) -> Reading:
    98	    """Reasons for the common gaps, then fill the rest with the generic one."""
    99	    if "views" not in r.values:
   100	        r.unavailable.setdefault("views", "the source did not report it")
   101	    for m in ("three_sec_hold", "avg_watch_s"):
   102	        if m not in r.values and m not in r.unavailable and "views" not in r.values:
   103	            r.unavailable[m] = "needs the play count as its denominator, and the source gave none"
   104	    return r.complete()
   105	
   106	
   107	def display(metric: str, value) -> str:
   108	    """How a figure reads on a page. None is always the word 'unavailable'."""
   109	    if value is None:
   110	        return UNAVAILABLE
   111	    m = METRICS[metric]
   112	    if m.kind == "ratio":
   113	        return f"{value * 100:.1f}%"
   114	    if m.kind == "mean":
   115	        return f"{value:.1f}s"
   116	    return f"{int(value):,}"
03-pipelines/measure/parsers.py
     1	"""Parsers for the four read paths (SPEC P10). Each returns (readings, errors); a bad record is an error,
     2	never a silent zero. No parser calls a network: a live fetch is a separate, read-only step that writes a
     3	file these parsers read.
     4	
     5	  ig_graph_insights   Instagram Graph insights JSON: {"media_id", "captured_at", "timezone", "data": [{"name", "values": [{"value"}]}]}
     6	  youtube_analytics   YouTube Analytics rows: {"video_id", "captured_at", "timezone", "rows": {"views", "averageViewDuration", ...}}
     7	  tiktok_studio_csv   TikTok Studio export (CSV). The export has no capture time or timezone: the caller supplies both.
     8	  manual_screenshot   A screenshot read, confirmed by Jev or a person. An unconfirmed record is refused.
     9	"""
    10	from __future__ import annotations
    11	
    12	import csv
    13	import io
    14	import json
    15	import re
    16	from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
    17	
    18	from .normalise import (ParseError, Reading, count_cell, finish, hold_cell, mean_watch_cell, num)
    19	from .windows import iso, parse_ts
    20	
    21	CONFIRM_MODES = ("jev", "human")        # "fixture" is allowed only for the rehearsal replay
    22	
    23	
    24	def _ts(v, what: str) -> str:
    25	    if not isinstance(v, str):
    26	        raise ParseError(f"{what} is missing")
    27	    try:
    28	        return iso(parse_ts(v))
    29	    except ValueError as e:
    30	        raise ParseError(f"{what}: {e}") from None
    31	
    32	
    33	def _tz(v, what: str = "timezone") -> str:
    34	    if not isinstance(v, str) or not v.strip():
    35	        raise ParseError(f"{what} is required: every reading keeps the timezone of its source")
    36	    name = v.strip()
    37	    try:
    38	        ZoneInfo(name)
    39	    except (ZoneInfoNotFoundError, ValueError, OSError):
    40	        raise ParseError(f"{what} {name!r} is not an IANA timezone name (for example America/Los_Angeles or UTC)") from None
    41	    return name
    42	
    43	
    44	# ---- Instagram Graph insights --------------------------------------------------------------------
    45	def parse_ig(doc, origin: str = "ig") -> tuple[list[Reading], list[str]]:
    46	    caps = doc.get("captures", doc) if isinstance(doc, dict) else doc
    47	    if isinstance(caps, dict):
    48	        caps = [caps]
    49	    out, errs = [], []
    50	    for i, c in enumerate(caps):
    51	        where = f"{origin}[{i}]"
    52	        try:
    53	            fields = {}
    54	            for d in c.get("data", []):
    55	                vals = d.get("values") or []
    56	                if len(vals) != 1:
    57	                    raise ParseError(f"insight {d.get('name')!r} must carry exactly one value")
    58	                fields[d["name"]] = vals[0].get("value")
    59	            r = Reading(str(c["media_id"]), "instagram", _ts(c.get("captured_at"), "captured_at"), "ig_graph_insights",
    60	                        _tz(c.get("timezone")), "lifetime to capture", origin=where)
    61	            views = count_cell(fields["views"], "views", "views")["value"] if fields.get("views") is not None else None
    62	            if views is not None:
    63	                r.values["views"] = count_cell(views, "views", "views")
    64	            for col, fld in (("sends", "shares"), ("saves", "saved"), ("follows", "follows")):
    65	                if fields.get(fld) is not None:
    66	                    r.values[col] = count_cell(fields[fld], fld, fld)
    67	            if fields.get("reels_skip_rate") is not None:
    68	                cell = hold_cell(fields["reels_skip_rate"], views)
    69	                if cell:
    70	                    r.values["three_sec_hold"] = cell
    71	            if fields.get("ig_reels_avg_watch_time") is not None:
    72	                avg_s = num(fields["ig_reels_avg_watch_time"], "ig_reels_avg_watch_time") / 1000.0
    73	                tot = fields.get("ig_reels_video_view_total_time")
    74	                cell = mean_watch_cell(avg_s, num(tot, "ig_reels_video_view_total_time") / 1000.0 if tot is not None else None,
    75	                                       views, "ig_reels_avg_watch_time")
    76	                if cell:
    77	                    r.values["avg_watch_s"] = cell
    78	            if fields.get("reach") is not None:
    79	                r.extra["reach"] = int(num(fields["reach"], "reach"))
    80	            out.append(finish(r))
    81	        except (ParseError, KeyError, TypeError, AttributeError) as e:
    82	            errs.append(f"{where}: {e}")
    83	    return out, errs
    84	
    85	
    86	# ---- YouTube Analytics ---------------------------------------------------------------------------
    87	def parse_youtube(doc, origin: str = "yt") -> tuple[list[Reading], list[str]]:
    88	    caps = doc.get("captures", doc) if isinstance(doc, dict) else doc
    89	    if isinstance(caps, dict):
    90	        caps = [caps]
    91	    out, errs = [], []
    92	    for i, c in enumerate(caps):
    93	        where = f"{origin}[{i}]"
    94	        try:
    95	            rows = c["rows"]
    96	            span = f'{c.get("start_date", "publish")} to {c.get("end_date", "capture")}'
    97	            r = Reading(str(c["video_id"]), "youtube", _ts(c.get("captured_at"), "captured_at"), "youtube_analytics",
    98	                        _tz(c.get("timezone")), f"cumulative, {span}", origin=where)
    99	            views = None
   100	            if rows.get("views") is not None:
   101	                r.values["views"] = count_cell(rows["views"], "views", "views")
   102	                views = r.values["views"]["value"]
   103	            for col, fld in (("sends", "shares"), ("follows", "subscribersGained")):
   104	                if rows.get(fld) is not None:
   105	                    r.values[col] = count_cell(rows[fld], fld, fld)
   106	            if rows.get("averageViewDuration") is not None:
   107	                tot = rows.get("estimatedMinutesWatched")
   108	                cell = mean_watch_cell(rows["averageViewDuration"], num(tot, "estimatedMinutesWatched") * 60.0 if tot is not None else None,
   109	                                       views, "average_view_duration_s")
   110	                if cell:
   111	                    r.values["avg_watch_s"] = cell
   112	            r.unavailable["saves"] = "YouTube Analytics has no saves field"
   113	            r.unavailable["three_sec_hold"] = "YouTube Analytics has no 3-second field; average view duration is not a hold"
   114	            out.append(finish(r))
   115	        except (ParseError, KeyError, TypeError, AttributeError) as e:
   116	            errs.append(f"{where}: {e}")
   117	    return out, errs
   118	
   119	
   120	# ---- TikTok Studio CSV ---------------------------------------------------------------------------
   121	_TT_COLS = {
   122	    "id": ("video id", "post id", "id"),
   123	    "link": ("video link", "link", "url"),
   124	    "views": ("video views", "views", "total views"),
   125	    "shares": ("shares", "total shares"),
   126	    "saves": ("saves", "favorites", "total saves", "total favorites"),
   127	    "follows": ("new followers", "followers gained", "total new followers"),
   128	    "avg": ("average watch time (s)", "average watch time", "avg watch time (s)", "average time watched (s)"),
   129	    "total": ("total play time (s)", "total watch time (s)", "total time watched (s)"),
   130	    "full": ("watched full video (%)", "watched full video", "completion rate"),
   131	}
   132	
   133	
   134	def _col(header: list[str], key: str) -> int | None:
   135	    low = [h.strip().lower() for h in header]
   136	    for name in _TT_COLS[key]:
   137	        if name in low:
   138	            return low.index(name)
   139	    return None
   140	
   141	
   142	def _tt_id(row: list[str], idc: int | None, linkc: int | None) -> str:
   143	    if idc is not None and row[idc].strip():
   144	        return row[idc].strip()
   145	    if linkc is not None and row[linkc].strip():
   146	        m = re.search(r"/video/(\d+)", row[linkc])
   147	        if m:
   148	            return m.group(1)
   149	    raise ParseError("row has no video id and no video link with /video/<id>")
   150	
   151	
   152	def parse_tiktok_csv(text: str, *, captured_at: str, timezone: str, origin: str = "tiktok") -> tuple[list[Reading], list[str]]:
   153	    """TikTok Studio does not give a 3-second hold: that metric stays unavailable. A hold is never worked out from watch time."""
   154	    try:
   155	        cap, tz = _ts(captured_at, "captured_at"), _tz(timezone)
   156	    except ParseError as e:
   157	        return [], [f"{origin}: {e}"]
   158	    rd = csv.reader(io.StringIO(text))
   159	    try:
   160	        header = next(rd)
   161	    except StopIteration:
   162	        return [], [f"{origin}: empty file"]
   163	    cols = {k: _col(header, k) for k in _TT_COLS}
   164	    if cols["id"] is None and cols["link"] is None:
   165	        return [], [f"{origin}: no 'Video ID' or 'Video link' column"]
   166	    out, errs = [], []
   167	    for n, row in enumerate(rd, 2):
   168	        if not any(c.strip() for c in row):
   169	            continue
   170	        where = f"{origin}:line {n}"
   171	        try:
   172	            if len(row) < len(header):
   173	                raise ParseError("row is shorter than the header")
   174	            r = Reading(_tt_id(row, cols["id"], cols["link"]), "tiktok", cap, "tiktok_studio_csv", tz,
   175	                        "lifetime to export", origin=where)
   176	
   177	            def cell(k):
   178	                i = cols[k]
   179	                v = row[i].strip().replace(",", "") if i is not None else ""
   180	                return None if v in ("", "-", "--") else v
   181	            views = None
   182	            if cell("views") is not None:
   183	                r.values["views"] = count_cell(cell("views"), "video_views", "views")
   184	                views = r.values["views"]["value"]
   185	            for col, k in (("sends", "shares"), ("saves", "saves"), ("follows", "follows")):
   186	                if cell(k) is not None:
   187	                    r.values[col] = count_cell(cell(k), k, k)
   188	            if cell("avg") is not None:
   189	                c2 = mean_watch_cell(cell("avg"), cell("total"), views, "avg_watch_time_s")
   190	                if c2:
   191	                    r.values["avg_watch_s"] = c2
   192	            if cell("full") is not None:
   193	                full = num(cell("full").rstrip("%"), "watched full video")
   194	                r.extra["completion_rate"] = round(full / 100.0 if full > 1 else full, 6)
   195	            r.unavailable["three_sec_hold"] = "TikTok Studio has no 3-second field; average watch time is not a hold"
   196	            out.append(finish(r))
   197	        except (ParseError, KeyError, TypeError) as e:
   198	            errs.append(f"{where}: {e}")
   199	    return out, errs
   200	
   201	
   202	# ---- manual screenshot read ----------------------------------------------------------------------
   203	def parse_manual(doc, *, allow_fixture: bool = False, origin: str = "manual") -> tuple[list[Reading], list[str]]:
   204	    """A screenshot read. It counts only when Jev or a person confirmed it against the image."""
   205	    recs = doc.get("records", doc) if isinstance(doc, dict) else doc
   206	    if isinstance(recs, dict):
   207	        recs = [recs]
   208	    modes = CONFIRM_MODES + (("fixture",) if allow_fixture else ())
   209	    out, errs = [], []
   210	    for i, c in enumerate(recs):
   211	        where = f"{origin}[{i}]"
   212	        try:
   213	            conf = c.get("confirmation") or {}
   214	            if conf.get("confirmed") is not True or conf.get("mode") not in modes:
   215	                raise ParseError(f"not confirmed: needs confirmation.mode in {list(modes)} and confirmed=true")
   216	            if conf["mode"] in CONFIRM_MODES and not (isinstance(conf.get("ref"), str) and conf["ref"].strip()):
   217	                raise ParseError("not confirmed: a jev or human confirmation needs confirmation.ref (the Jev run id or the person's note)")
   218	            f = c["fields"]
   219	            r = Reading(str(c["native_id"]), c["platform"], _ts(c.get("captured_at"), "captured_at"), "manual_screenshot",
   220	                        _tz(c.get("timezone")), c.get("native_window", "as shown in the screenshot"), origin=where,
   221	                        confirmation={"mode": conf["mode"], "ref": conf.get("ref"), "screenshot": c.get("screenshot_ref")})
   222	            views = None
   223	            if f.get("views") is not None:
   224	                r.values["views"] = count_cell(f["views"], "views", "views")
   225	                views = r.values["views"]["value"]
   226	            for col in ("sends", "saves", "follows"):
   227	                if f.get(col) is not None:
   228	                    r.values[col] = count_cell(f[col], col, col)
   229	            if f.get("three_sec_hold") is not None:
   230	                cell = hold_cell(f["three_sec_hold"], views, "three_sec_hold", is_hold=True)
   231	                if cell:
   232	                    r.values["three_sec_hold"] = cell
   233	            if f.get("avg_watch_s") is not None:
   234	                cell = mean_watch_cell(f["avg_watch_s"], f.get("total_watch_s"), views, "avg_watch_s")
   235	                if cell:
   236	                    r.values["avg_watch_s"] = cell
   237	            out.append(finish(r))
   238	        except (ParseError, KeyError, TypeError, AttributeError) as e:
   239	            errs.append(f"{where}: {e}")
   240	    return out, errs
   241	
   242	
   243	def parse_file(kind: str, text: str, **kw) -> tuple[list[Reading], list[str]]:
   244	    if kind == "tiktok_studio_csv":
   245	        return parse_tiktok_csv(text, captured_at=kw.get("captured_at"), timezone=kw.get("timezone"), origin=kw.get("origin", "tiktok"))
   246	    try:
   247	        doc = json.loads(text)
   248	    except json.JSONDecodeError as e:
   249	        return [], [f"{kw.get('origin', kind)}: not valid JSON ({e})"]
   250	    if kind == "ig_graph_insights":
   251	        return parse_ig(doc, kw.get("origin", "ig"))
   252	    if kind == "youtube_analytics":
   253	        return parse_youtube(doc, kw.get("origin", "yt"))
   254	    if kind == "manual_screenshot":
   255	        return parse_manual(doc, allow_fixture=kw.get("allow_fixture", False), origin=kw.get("origin", "manual"))
   256	    raise ValueError(f"unknown source kind {kind!r}")
03-pipelines/measure/store.py
     1	"""Write readings into the `metrics` table and read the window state back.
     2	
     3	One metrics row = one source's reading of one post inside one window. Rules:
     4	  * the window comes from the age at capture (actual publication to capture), never from the import date;
     5	  * a read outside every window is kept as a "stray" row with no window. It never fills a window;
     6	  * a window whose time is over with no read gets a "missed" row: all metrics null, a reason, source `missed_window`;
     7	  * a duplicate reading (same post, window, source and values) writes nothing: the idempotency key is a hash of the values;
     8	  * two readings of one post and window with different values are both kept and both marked `disputed`.
     9	"""
    10	from __future__ import annotations
    11	
    12	from datetime import datetime, timezone
    13	
    14	from _lib import hashing
    15	from _lib.data import Store
    16	
    17	from .definitions import METRIC_NAMES, UNAVAILABLE, WINDOWS
    18	from .normalise import Reading
    19	from .windows import age_hours, classify, closed_windows, iso, why_not
    20	
    21	MISSED_SOURCE = "missed_window"
    22	REH_SOURCE_URL = "internal:rehearsal-fixture"
    23	REH_RIGHTS = "synthetic rehearsal reading of a rehearsal post; not a real post's performance and never counted as live"
    24	
    25	
    26	def post_index(store: Store, rehearsal: bool) -> dict[tuple[str, str], dict]:
    27	    """(platform, native id) -> current posts row. The native id sits in posts.data.native_id."""
    28	    idx = {}
    29	    for p in store.current("posts", rehearsal=rehearsal):
    30	        nid = (p.get("data") or {}).get("native_id")
    31	        if nid:
    32	            idx[(p["platform"], str(nid))] = p
    33	    return idx
    34	
    35	
    36	def _meta(r: Reading, window: str | None) -> dict:
    37	    meta = {}
    38	    for m in METRIC_NAMES:
    39	        c = r.values.get(m)
    40	        if c is None:
    41	            meta[m] = {"status": UNAVAILABLE, "reason": r.unavailable.get(m, "the source did not report it")}
    42	        else:
    43	            meta[m] = {"status": "ok", "source": r.source, "timezone": r.timezone, "window": window,
    44	                       "native_window": r.native_window, "field": c["field"], "derived": c["derived"],
    45	                       **({"note": c["note"]} if c.get("note") else {})}
    46	    return meta
    47	
    48	
    49	def _row(r: Reading, post: dict, window: str | None, age_h: float, rehearsal: bool, run_id: str | None) -> dict:
    50	    row = {"post_id": post["id"], "captured_at": r.captured_at, "source": r.source, "timezone": r.timezone}
    51	    if window:
    52	        row["window"] = window
    53	    for m in METRIC_NAMES:
    54	        c = r.values.get(m)
    55	        row[m] = None if c is None else c["value"]
    56	    row["numerators"] = {m: c["numerator"] for m, c in r.values.items()}
    57	    row["denominators"] = {m: c["denominator"] for m, c in r.values.items()}
    58	    data = {"status": "ok" if window else "stray", "age_h": round(age_h, 3), "metric_meta": _meta(r, window),
    59	            "origin": r.origin, "native_window": r.native_window}
    60	    if window:
    61	        data["target_h"] = WINDOWS[window]
    62	    else:
    63	        data["reason"] = why_not(age_h)
    64	    if r.extra:
    65	        data["extra"] = r.extra
    66	    if r.confirmation:
    67	        data["confirmation"] = r.confirmation
    68	    if run_id:
    69	        data["import_run"] = run_id
    70	    row["data"] = data
    71	    if rehearsal:
    72	        row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
    73	    else:
    74	        row["source_url"] = post.get("url") or f"{r.platform}:{r.native_id}"
    75	        row["rights_note"] = "Platform analytics of our own post, read-only; no third-party material."
    76	    return row
    77	
    78	
    79	def _differs(a: dict, b: dict) -> bool:
    80	    """Do two rows disagree on any metric both of them hold?"""
    81	    return any(a.get(m) is not None and b.get(m) is not None and a[m] != b[m] for m in METRIC_NAMES)
    82	
    83	
    84	def is_missed(row: dict) -> bool:
    85	    return (row.get("data") or {}).get("status") == "missed"
    86	
    87	
    88	def ingest(store: Store, readings: list[Reading], *, rehearsal: bool, run_id: str | None = None) -> dict:
    89	    rep = {"readings": len(readings), "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [],
    90	           "by_window": {w: 0 for w in WINDOWS}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    91	    idx = post_index(store, rehearsal)
    92	    for r in readings:
    93	        post = idx.get((r.platform, r.native_id))
    94	        if post is None:
    95	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
    96	                                   "reason": "no post row with this native id: the reading is not stored"})
    97	            continue
    98	        if not post.get("posted_at"):
    99	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
   100	                                   "reason": "the post has no actual publication time, so the window cannot be known"})
   101	            continue
   102	        try:
   103	            age = age_hours(post["posted_at"], r.captured_at)
   104	        except (ValueError, TypeError, AttributeError):
   105	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
   106	                                   "reason": f"the post's publication time {post['posted_at']!r} is not a timezone-aware ISO time: the window cannot be known"})
   107	            continue
   108	        window = classify(age)
   109	        row = _row(r, post, window, age, rehearsal, run_id)
   110	        payload = hashing.sha256_json({"c": r.comparable_payload(), "t": r.captured_at if window is None else None})[:20]
   111	        key = f"met:{post['id']}:{window or 'stray'}:{r.source}:{payload}"
   112	        older = []
   113	        if window:
   114	            older = [x for x in store.current("metrics", rehearsal=rehearsal)
   115	                     if x["post_id"] == post["id"] and x.get("window") == window and not is_missed(x)
   116	                     and (x.get("data") or {}).get("status") == "ok" and _differs(x, row)]
   117	            if older and store.find_idem("metrics", key, rehearsal=rehearsal) is None:
   118	                row["data"]["disputed"] = True
   119	                row["data"]["conflicts_with"] = sorted(o["id"] for o in older)
   120	        res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=key)
   121	        if not res.written:
   122	            rep["deduped"] += 1
   123	            if len(rep["dedupe_examples"]) < 3:
   124	                rep["dedupe_examples"].append({"post": post["id"], "window": window, "key": key, "origin": r.origin})
   125	            continue
   126	        rep["written"] += 1
   127	        if window is None:
   128	            rep["stray"] += 1
   129	            rep["stray_examples"].append({"post": post["id"], "age_h": round(age, 1), "reason": row["data"]["reason"],
   130	                                          "row": res.row["id"]})
   131	            continue
   132	        rep["by_window"][window] += 1
   133	        if older:                               # mark the earlier readings too; the old row stays, a flagged copy supersedes it
   134	            rep["disputed"] += 1 + len([o for o in older if not (o.get("data") or {}).get("disputed")])
   135	            for o in older:
   136	                if (o.get("data") or {}).get("disputed"):
   137	                    continue
   138	                d = dict(o.get("data") or {})
   139	                d.update(disputed=True, conflicts_with=[res.row["id"]])
   140	                store.correct("metrics", o["id"], {"data": d}, rehearsal=rehearsal,
   141	                              idempotency_key=f"{o['id']}:disputed-by:{res.row['id']}")
   142	            if len(rep["dispute_examples"]) < 3:
   143	                rep["dispute_examples"].append({"post": post["id"], "window": window,
   144	                                                "kept": sorted([res.row["id"]] + [o["id"] for o in older])})
   145	    return rep
   146	
   147	
   148	def close_windows(store: Store, *, rehearsal: bool, now: datetime, run_id: str | None = None) -> dict:
   149	    """Write a 'missed' row for every closed window that holds no in-window read. A later read never fills it."""
   150	    rows = store.current("metrics", rehearsal=rehearsal)
   151	    have: dict[tuple[str, str], bool] = {}
   152	    strays: dict[str, list[dict]] = {}
   153	    for x in rows:
   154	        st = (x.get("data") or {}).get("status")
   155	        if x.get("window") and st == "ok":
   156	            have[(x["post_id"], x["window"])] = True
   157	        if st == "stray":
   158	            strays.setdefault(x["post_id"], []).append(x)
   159	    made = []
   160	    for p in store.current("posts", rehearsal=rehearsal):
   161	        if not p.get("posted_at"):
   162	            continue
   163	        for w in closed_windows(p["posted_at"], now):
   164	            if have.get((p["id"], w)):
   165	                continue
   166	            note = [{"row": s["id"], "age_h": s["data"]["age_h"]} for s in strays.get(p["id"], [])]
   167	            reason = (f"no read inside the {w} window; the first read came late and does not fill it: "
   168	                      + "; ".join(f'{n["age_h"]:.1f}h' for n in note)) if note else f"no read inside the {w} window"
   169	            row = {"post_id": p["id"], "captured_at": iso(now), "window": w, "source": MISSED_SOURCE,
   170	                   "data": {"status": "missed", "reason": reason, "stray_reads": note,
   171	                            "metric_meta": {m: {"status": UNAVAILABLE, "reason": reason} for m in METRIC_NAMES},
   172	                            **({"import_run": run_id} if run_id else {})}}
   173	            if rehearsal:
   174	                row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
   175	            else:
   176	                row["source_url"], row["rights_note"] = "internal:engine", "internal record of a missed read window"
   177	            res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=f"met:{p['id']}:{w}:missed")
   178	            if res.written:
   179	                made.append({"post": p["id"], "window": w, "reason": reason})
   180	    return {"placeholders": len(made), "examples": made[:4]}
   181	
   182	
   183	def snapshots(store: Store, *, rehearsal: bool, now: datetime | None = None) -> dict[str, dict[str, dict]]:
   184	    """post id -> window -> {"state", "rows"}. state: ok | disputed | missed | open (window not over yet)."""
   185	    now = now or datetime.now(timezone.utc)
   186	    by: dict[tuple[str, str], list[dict]] = {}
   187	    for x in store.current("metrics", rehearsal=rehearsal):
   188	        if x.get("window"):
   189	            by.setdefault((x["post_id"], x["window"]), []).append(x)
   190	    out: dict[str, dict[str, dict]] = {}
   191	    for p in store.current("posts", rehearsal=rehearsal):
   192	        wins = {}
   193	        closed = closed_windows(p["posted_at"], now) if p.get("posted_at") else []
   194	        for w in WINDOWS:
   195	            rows = by.get((p["id"], w), [])
   196	            real = sorted((r for r in rows if not is_missed(r)), key=lambda r: r["captured_at"])
   197	            if real:
   198	                dis = any((r.get("data") or {}).get("disputed") for r in real)
   199	                wins[w] = {"state": "disputed" if dis else "ok", "rows": real}
   200	            elif rows or w in closed:
   201	                wins[w] = {"state": "missed", "rows": rows}
   202	            else:
   203	                wins[w] = {"state": "open", "rows": []}
   204	        out[p["id"]] = wins
   205	    return out
03-pipelines/measure/business.py
     1	"""Business measures from BRIEF section 8: paid pilots, accepted work, cash collected, booked calls.
     2	
     3	The engine never writes to zs-business and reads no money system itself. It reads one export file that the
     4	owner (or a read-only job in zs-business) puts at `data/business_export.json`:
     5	
     6	    {"as_of": "<iso>", "source": "<where it came from>", "paid_pilots": 0, "accepted_work": 0,
     7	     "cash_collected_usd": 0, "booked_calls": 0,
     8	     "attribution": {"direct": 0, "self_reported": 0, "unattributed": 0}}
     9	
    10	A field that is absent or invalid is "unavailable". A file that is absent, not an object or without a dated
    11	`as_of` makes every field "unavailable". A zero is only ever shown when the export says zero. Attribution is held apart from the counts and never merged:
    12	organic social does not prove causation.
    13	"""
    14	from __future__ import annotations
    15	
    16	import json
    17	import math
    18	from datetime import datetime, timedelta, timezone
    19	from pathlib import Path
    20	
    21	from .definitions import UNAVAILABLE
    22	from .windows import iso, parse_ts
    23	
    24	FIELDS = (("paid_pilots", "Paid pilots", "count"), ("accepted_work", "Accepted work", "count"),
    25	          ("cash_collected_usd", "Cash collected", "usd"), ("booked_calls", "Booked calls", "count"))
    26	ATTRIBUTION = ("direct", "self_reported", "unattributed")
    27	
    28	
    29	def export_path(root: Path) -> Path:
    30	    return Path(root) / "data" / "business_export.json"
    31	
    32	
    33	MAX_BYTES = 1_000_000
    34	STALE_DAYS = 8
    35	
    36	
    37	def _count(v) -> bool:
    38	    """A whole, finite, non-negative number that is not a bool."""
    39	    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 and float(v) == int(v))
    40	
    41	
    42	def _amount(v) -> bool:
    43	    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0)
    44	
    45	
    46	def load(root: Path, now: datetime | None = None) -> dict:
    47	    """Read and validate the export. Anything that is not a clean value reads "unavailable"; nothing here raises.
    48	
    49	    The path is fixed (`data/business_export.json` under the engine root); no caller supplies one. A counts field must be
    50	    a whole non-negative number, cash a non-negative finite number; NaN, Infinity, booleans, strings and negatives are
    51	    refused with a reason. A file without a parseable timezone-aware `as_of` cannot be dated, so every value is unavailable.
    52	    A file older than STALE_DAYS is shown with a `stale` flag and a problem line.
    53	    """
    54	    now = now or datetime.now(timezone.utc)
    55	    p = export_path(root)
    56	    base = {"present": False, "as_of": None, "source": None, "stale": False, "path": str(p), "values": {k: None for k, _, _ in FIELDS},
    57	            "attribution": {k: None for k in ATTRIBUTION}, "problems": []}
    58	    if not p.exists():
    59	        base["problems"].append("no export file: zs-business has not published a read-only aggregate yet")
    60	        return base
    61	    try:
    62	        if p.stat().st_size > MAX_BYTES:
    63	            base["problems"].append(f"export file is larger than {MAX_BYTES} bytes: not read")
    64	            return base
    65	        doc = json.loads(p.read_text(encoding="utf-8"))
    66	    except (OSError, ValueError) as e:
    67	        base["problems"].append(f"export file unreadable: {e}")
    68	        return base
    69	    if not isinstance(doc, dict):
    70	        base["problems"].append("export file is not a JSON object: every figure is unavailable")
    71	        return base
    72	    base["present"] = True
    73	    src = doc.get("source")
    74	    base["source"] = src if isinstance(src, str) and src.strip() else None
    75	    try:
    76	        as_of = parse_ts(doc["as_of"])
    77	    except (KeyError, TypeError, ValueError, AttributeError):
    78	        base["problems"].append("as_of is missing or not a timezone-aware ISO time: the file cannot be dated, every figure is unavailable")
    79	        return base
    80	    base["as_of"] = iso(as_of)
    81	    if now - as_of > timedelta(days=STALE_DAYS):
    82	        base["stale"] = True
    83	        base["problems"].append(f"export is stale: as of {base['as_of']}, more than {STALE_DAYS} days before this page")
    84	    for k, _, kind in FIELDS:
    85	        v = doc.get(k)
    86	        if v is None:
    87	            continue
    88	        if not (_amount(v) if kind == "usd" else _count(v)):
    89	            base["problems"].append(f"{k}: {v!r} is not a {'non-negative number' if kind == 'usd' else 'whole non-negative count'}, shown as unavailable")
    90	            continue
    91	        base["values"][k] = v
    92	    att = doc.get("attribution")
    93	    if att is not None and not isinstance(att, dict):
    94	        base["problems"].append("attribution is not an object: shown as unavailable")
    95	        att = {}
    96	    for k in ATTRIBUTION:
    97	        v = (att or {}).get(k)
    98	        if v is None:
    99	            continue
   100	        if _count(v):
   101	            base["attribution"][k] = int(v)
   102	        else:
   103	            base["problems"].append(f"attribution.{k}: {v!r} is not a whole non-negative count, shown as unavailable")
   104	    return base
   105	
   106	
   107	def show(kind: str, v) -> str:
   108	    if v is None:
   109	        return UNAVAILABLE
   110	    return f"${v:,.0f}" if kind == "usd" else f"{int(v):,}"
03-pipelines/measure/replay.py
     1	"""`engine measure import --replay`: load the rehearsal posts and their reads from `replay/` into the rehearsal store.
     2	
     3	Never touches the live store: every row carries `rehearsal: true` and the label `internal_rehearsal`. Safe to run twice:
     4	every row has an idempotency key, so the second run writes nothing and reports the same counts as "deduped".
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	from datetime import datetime
    10	from pathlib import Path
    11	
    12	from _lib.data import Store
    13	
    14	from . import store as mstore
    15	from .parsers import parse_file
    16	from .windows import parse_ts
    17	
    18	REPLAY_DIR = Path(__file__).resolve().parent / "replay"
    19	LABEL = "internal_rehearsal"
    20	PROMPTS = {"scriptwriter": "scriptwriter-v1.1.0", "mentor": "mentor-v1.1.0", "editor": "editor-v1.1.0"}
    21	MODELS = {"script": "claude-opus-5-5", "critique": ["gpt-6.1-sol", "gemini-4-carbon-high"], "merge": "claude-opus-5-5"}
    22	
    23	
    24	def _seed_posts(store: Store, doc: dict) -> dict:
    25	    live_by_day = {s.get("day"): s["id"] for s in store.read("scripts", rehearsal=False)}
    26	    counts = {"scripts": 0, "posts": 0, "specs": 0}
    27	    sid, pid = {}, {}
    28	    for s in doc["scripts"]:
    29	        row = {"version": 1, "status": "draft", "day": s["day"], "pillar": s["pillar"], "ending_type": s["ending_type"],
    30	               "text": f"[{LABEL}] structure of week-plan day {s['day']} ({s['pillar']}, {s['format']}, {s['length_s']} s); no script text is used.",
    31	               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    32	               "data": {"label": LABEL, "format": s["format"], "hook_type": s["hook_type"], "rehearsal_key": s["key"],
    33	                        "mirrors": live_by_day.get(s["day"])}}
    34	        r = store.append("scripts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:script:{s['key']}")
    35	        counts["scripts"] += r.written
    36	        sid[s["key"]] = r.row["id"]
    37	    by_key = {s["key"]: s for s in doc["scripts"]}
    38	    for p in doc["posts"]:
    39	        row = {"script_id": sid[p["script"]], "platform": p["platform"], "url": p["url"], "posted_at": p["posted_at"],
    40	               "approved_by": LABEL, "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture", "ai_label": False,
    41	               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    42	               "data": {"native_id": p["native_id"], "timezone": p["timezone"], "label": LABEL, "note": p["platform_note"]}}
    43	        r = store.append("posts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:post:{p['key']}")
    44	        counts["posts"] += r.written
    45	        pid[p["key"]] = r.row["id"]
    46	        s = by_key[p["script"]]
    47	        spec = {"script_id": sid[p["script"]], "template": "daily-v1", "blocks": s["blocks"], "caption_style": s["caption_style"],
    48	                "length_s": float(s["length_s"]), "first_frame_type": s["first_frame_type"], "prompt_versions": PROMPTS,
    49	                "models": MODELS, "post_id": r.row["id"],
    50	                "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    51	                "data": {"label": LABEL, "format": s["format"], "pillar": s["pillar"], "ending_type": s["ending_type"],
    52	                         "hook_type": s["hook_type"], "platform": p["platform"]}}
    53	        r2 = store.append("specs", spec, rehearsal=True, idempotency_key=f"rehearsal:p11:spec:{p['key']}")
    54	        counts["specs"] += r2.written
    55	    return counts
    56	
    57	
    58	def run(store: Store, *, base: Path = REPLAY_DIR, log=print, run_id: str | None = None) -> dict:
    59	    manifest = json.loads((base / "replay.json").read_text(encoding="utf-8"))
    60	    doc = json.loads((base / "posts.json").read_text(encoding="utf-8"))
    61	    now = parse_ts(manifest["now"])
    62	    seeded = _seed_posts(store, doc)
    63	    log(f"seeded rehearsal rows: {seeded['scripts']} scripts, {seeded['posts']} posts, {seeded['specs']} specs")
    64	    total = {"files": 0, "readings": 0, "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [], "errors": [],
    65	             "by_window": {"24h": 0, "48h": 0, "7d": 0}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    66	    for f in manifest["files"]:
    67	        text = (base / f["file"]).read_text(encoding="utf-8")
    68	        readings, errs = parse_file(f["kind"], text, captured_at=f.get("captured_at"), timezone=f.get("timezone"),
    69	                                    origin=f["file"], allow_fixture=True)
    70	        rep = mstore.ingest(store, readings, rehearsal=True, run_id=run_id)
    71	        total["files"] += 1
    72	        total["errors"] += errs
    73	        for k in ("readings", "written", "deduped", "disputed", "stray"):
    74	            total[k] += rep[k]
    75	        for w, n in rep["by_window"].items():
    76	            total["by_window"][w] += n
    77	        for k in ("orphans", "dedupe_examples", "dispute_examples", "stray_examples"):
    78	            total[k] += rep[k]
    79	    closed = mstore.close_windows(store, rehearsal=True, now=now, run_id=run_id)
    80	    total.update(seeded=seeded, placeholders=closed["placeholders"], placeholder_examples=closed["examples"],
    81	                 now=manifest["now"], label=LABEL)
    82	    log(f"readings {total['readings']} from {total['files']} files: written {total['written']}, deduped {total['deduped']}, "
    83	        f"disputed {total['disputed']}, stray {total['stray']}, orphans {len(total['orphans'])}, parse errors {len(total['errors'])}")
    84	    log(f"by window: {total['by_window']}; missed-window rows written: {total['placeholders']}")
    85	    return total
03-pipelines/measure/verify.py
     1	"""H1 checks: the measure pipeline's own proof. `engine verify H1` (P13) imports `run_h1`.
     2	
     3	Every check recomputes from the stored rows. Nothing here trusts a flag the importer wrote, except where a
     4	flag is the thing being checked (the `disputed` mark must be on both rows of a conflict).
     5	"""
     6	from __future__ import annotations
     7	
     8	from datetime import datetime, timezone
     9	
    10	from _lib.data import Store
    11	
    12	from .definitions import METRIC_NAMES, METRICS, WINDOWS
    13	from .store import is_missed
    14	from .windows import age_hours, classify, closed_windows, parse_ts
    15	
    16	MIN_POSTS = 10
    17	
    18	
    19	def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    20	    return {"name": name, "ok": bool(ok), "detail": detail, **extra}
    21	
    22	
    23	def check_joins(store: Store, rehearsal: bool) -> dict:
    24	    """Every post joins to a spec and its script; every metric row joins to a post. An orphan fails."""
    25	    posts = store.current("posts", rehearsal=rehearsal)
    26	    specs = store.current("specs", rehearsal=rehearsal)
    27	    scripts = {s["id"] for s in store.current("scripts", rehearsal=rehearsal)}
    28	    if rehearsal is False:
    29	        scripts |= {s["id"] for s in store.current("scripts", rehearsal=False)}
    30	    spec_by_post = {s.get("post_id"): s for s in specs if s.get("post_id")}
    31	    pids = {p["id"] for p in posts}
    32	    bad = []
    33	    for p in posts:
    34	        sp = spec_by_post.get(p["id"])
    35	        if sp is None:
    36	            bad.append(f"post {p['id']} has no spec (orphan post)")
    37	        elif not sp.get("script_id") or sp["script_id"] not in scripts:
    38	            bad.append(f"post {p['id']}: its spec {sp['id']} names no known script")
    39	        elif p.get("script_id") and p["script_id"] != sp["script_id"]:
    40	            bad.append(f"post {p['id']}: post.script_id and spec.script_id disagree")
    41	    for m in store.current("metrics", rehearsal=rehearsal):
    42	        if m["post_id"] not in pids:
    43	            bad.append(f"metrics row {m['id']} names post {m['post_id']}, which does not exist (orphan metric)")
    44	    return _c("posts join to their spec and script; no orphan post or metric", not bad,
    45	              f"{len(posts)} posts, {len(specs)} specs; " + ("every post joins" if not bad else "; ".join(bad[:5])),
    46	              problems=bad)
    47	
    48	
    49	def check_coverage(store: Store, rehearsal: bool, min_posts: int = MIN_POSTS, *, demo: bool | None = None) -> dict:
    50	    """The replay must hold `min_posts` posts with three snapshots. A live store reports its count and is not held to the replay size."""
    51	    demo = rehearsal if demo is None else demo
    52	    full = set()
    53	    by: dict[str, set] = {}
    54	    for m in store.current("metrics", rehearsal=rehearsal):
    55	        if m.get("window") and not is_missed(m):
    56	            by.setdefault(m["post_id"], set()).add(m["window"])
    57	    # a "snapshot" is a row for the window: a real read or an explicit missed row; 'three snapshots' needs all three
    58	    rows: dict[str, set] = {}
    59	    for m in store.current("metrics", rehearsal=rehearsal):
    60	        if m.get("window"):
    61	            rows.setdefault(m["post_id"], set()).add(m["window"])
    62	    full = {p for p, w in rows.items() if w >= set(WINDOWS)}
    63	    real3 = {p for p, w in by.items() if w >= set(WINDOWS)}
    64	    return _c(f"at least {min_posts} posts with three snapshots (24h, 48h, 7d)", (not demo or (len(full) >= min_posts and len(real3) >= min_posts)),
    65	              f"{len(full)} posts hold three snapshot rows; {len(real3)} of them have three real reads",
    66	              posts_with_three_rows=len(full), posts_with_three_real_reads=len(real3))
    67	
    68	
    69	def check_metric_fields(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    70	    """Every metric that holds a value also holds numerator, denominator, source, timezone and window. The replay must hold some."""
    71	    demo = rehearsal if demo is None else demo
    72	    bad, cells = [], 0
    73	    for m in store.current("metrics", rehearsal=rehearsal):
    74	        d = m.get("data") or {}
    75	        if is_missed(m):
    76	            if any(m.get(k) is not None for k in METRIC_NAMES):
    77	                bad.append(f"{m['id']}: a missed-window row holds a value")
    78	            if not d.get("reason"):
    79	                bad.append(f"{m['id']}: a missed-window row has no reason")
    80	            continue
    81	        meta, nums, dens = d.get("metric_meta") or {}, m.get("numerators") or {}, m.get("denominators") or {}
    82	        for k in METRIC_NAMES:
    83	            v = m.get(k)
    84	            if v is None:
    85	                if (meta.get(k) or {}).get("status") != "unavailable" or not (meta.get(k) or {}).get("reason"):
    86	                    bad.append(f"{m['id']}.{k}: null but not marked unavailable with a reason")
    87	                if k in nums or k in dens:
    88	                    bad.append(f"{m['id']}.{k}: unavailable but holds a numerator or denominator")
    89	                continue
    90	            cells += 1
    91	            mt = meta.get(k) or {}
    92	            for need, got in (("numerator", nums.get(k)), ("denominator", dens.get(k)), ("source", mt.get("source")),
    93	                              ("timezone", mt.get("timezone")), ("native_window", mt.get("native_window"))):
    94	                if got is None or got == "":
    95	                    bad.append(f"{m['id']}.{k}: no {need}")
    96	            if m.get("window") and mt.get("window") != m.get("window"):
    97	                bad.append(f"{m['id']}.{k}: metric window {mt.get('window')!r} != row window {m.get('window')!r}")
    98	            if mt.get("status") != "ok":
    99	                bad.append(f"{m['id']}.{k}: holds a value but is not marked ok")
   100	            n, de = nums.get(k), dens.get(k)
   101	            if isinstance(n, (int, float)) and isinstance(de, (int, float)) and de:
   102	                kind = METRICS[k].kind
   103	                if kind == "count" and n != v:
   104	                    bad.append(f"{m['id']}.{k}: count {v} != numerator {n}")
   105	                if kind == "ratio" and abs(n / de - v) > 1.0 / de + 1e-6:
   106	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   107	                if kind == "mean" and abs(n / de - v) > 0.01:
   108	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   109	            elif de == 0:
   110	                bad.append(f"{m['id']}.{k}: denominator is zero")
   111	    return _c("every metric holds numerator, denominator, source, timezone and window", (cells > 0 or not demo) and not bad,
   112	              f"{cells} metric values checked" + ("" if not bad else "; " + "; ".join(bad[:5])), problems=bad, cells=cells)
   113	
   114	
   115	def check_unavailable(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   116	    """A missing metric is null and says so; never zero. Counts how many show 'unavailable'.
   117	    `demo` (default: the rehearsal store) also requires that the replay shows at least one unavailable cell; live data
   118	    need not contain one."""
   119	    demo = rehearsal if demo is None else demo
   120	    n_un, zeros = 0, []
   121	    for m in store.current("metrics", rehearsal=rehearsal):
   122	        meta = (m.get("data") or {}).get("metric_meta") or {}
   123	        for k in METRIC_NAMES:
   124	            if is_missed(m):
   125	                continue
   126	            if m.get(k) is None:
   127	                n_un += 1
   128	            elif m[k] == 0 and (meta.get(k) or {}).get("status") != "ok":
   129	                zeros.append(f"{m['id']}.{k}")
   130	    return _c("a missing metric is 'unavailable', never zero", (n_un > 0 or not demo) and not zeros,
   131	              f"{n_un} unavailable cells in read rows; zeros standing in for a missing read: {len(zeros)}", unavailable=n_un, zeros=zeros)
   132	
   133	
   134	def check_windows(store: Store, rehearsal: bool, now: datetime | None = None, *, demo: bool | None = None) -> dict:
   135	    """The window of every row follows from its age; a late read never sits in a window; a closed window with no read has a missed row."""
   136	    demo = rehearsal if demo is None else demo
   137	    now = now or datetime.now(timezone.utc)
   138	    posts = {p["id"]: p for p in store.current("posts", rehearsal=rehearsal) if p.get("posted_at")}
   139	    rows = store.current("metrics", rehearsal=rehearsal)
   140	    bad, strays, filled = [], 0, {}
   141	    for m in rows:
   142	        p = posts.get(m["post_id"])
   143	        if p is None or is_missed(m):
   144	            continue
   145	        try:
   146	            age = age_hours(p["posted_at"], m["captured_at"])
   147	        except (ValueError, TypeError, AttributeError):
   148	            bad.append(f"{m['id']}: the post time or the read time is not a timezone-aware ISO time")
   149	            continue
   150	        w = classify(age)
   151	        if (m.get("window") or None) != w:
   152	            bad.append(f"{m['id']}: read at {age:.1f}h is in window {w!r} but the row says {m.get('window')!r}")
   153	        if m.get("window") is None:
   154	            strays += 1
   155	        else:
   156	            filled[(m["post_id"], m["window"])] = True
   157	    for pid, p in posts.items():
   158	        try:
   159	            closed = closed_windows(p["posted_at"], now)
   160	        except (ValueError, TypeError, AttributeError):
   161	            bad.append(f"post {pid}: the publication time {p['posted_at']!r} is not a timezone-aware ISO time")
   162	            continue
   163	        for w in closed:
   164	            if not filled.get((pid, w)) and not any(r["post_id"] == pid and r.get("window") == w and is_missed(r) for r in rows):
   165	                bad.append(f"post {pid}: window {w} is over, holds no read and has no missed row")
   166	    missed = sum(1 for r in rows if is_missed(r))
   167	    return _c("a late first read does not fill a missed window", not bad and (not demo or (strays >= 1 and missed >= 1)),
   168	              f"{strays} late reads kept with no window, {missed} missed-window rows; " + ("windows follow the age of every read" if not bad else "; ".join(bad[:4])),
   169	              problems=bad, strays=strays, missed=missed)
   170	
   171	
   172	def check_dedupe_and_conflicts(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   173	    demo = rehearsal if demo is None else demo
   174	    rows = [m for m in store.current("metrics", rehearsal=rehearsal) if m.get("window") and not is_missed(m)]
   175	    seen: dict[tuple, str] = {}
   176	    dups = []
   177	    groups: dict[tuple, list[dict]] = {}
   178	    for m in rows:
   179	        sig = (m["post_id"], m["window"], m["source"], tuple(m.get(k) for k in METRIC_NAMES))
   180	        if sig in seen:
   181	            dups.append(f"{m['id']} repeats {seen[sig]}")
   182	        seen[sig] = m["id"]
   183	        groups.setdefault((m["post_id"], m["window"]), []).append(m)
   184	    conflicts, unflagged = 0, []
   185	    for g, rs in groups.items():
   186	        if len(rs) < 2:
   187	            continue
   188	        differ = any(a.get(k) is not None and b.get(k) is not None and a[k] != b[k]
   189	                     for i, a in enumerate(rs) for b in rs[i + 1:] for k in METRIC_NAMES)
   190	        if differ:
   191	            conflicts += 1
   192	            unflagged += [r["id"] for r in rs if not (r.get("data") or {}).get("disputed")]
   193	    return _c("duplicate imports dedupe; conflicting readings both stay, both marked disputed",
   194	              not dups and not unflagged and (conflicts >= 1 or not demo),
   195	              f"exact repeats left in the store: {len(dups)}; conflicting groups: {conflicts}, all rows marked disputed: {not unflagged}",
   196	              repeats=dups, conflict_groups=conflicts, unflagged=unflagged)
   197	
   198	
   199	def check_hold_provenance(store: Store, rehearsal: bool) -> dict:
   200	    """3-second hold comes from a hold field only; never from average watch time."""
   201	    ok_fields = set(METRICS["three_sec_hold"].fields)
   202	    bad, n = [], 0
   203	    for m in store.current("metrics", rehearsal=rehearsal):
   204	        if is_missed(m) or m.get("three_sec_hold") is None:
   205	            continue
   206	        n += 1
   207	        f = (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("field")
   208	        if f not in ok_fields:
   209	            bad.append(f"{m['id']}: hold filled from {f!r}")
   210	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics"):
   211	            bad.append(f"{m['id']}: {m['source']} has no hold field yet holds a hold")
   212	    return _c("hold is never inferred from average watch", not bad, f"{n} hold values, each from a hold field" if not bad else "; ".join(bad[:4]),
   213	              problems=bad)
   214	
   215	
   216	def run_h1(store: Store | None = None, *, rehearsal: bool = True, now: datetime | None = None) -> dict:
   217	    """The H1 report. `rehearsal=True` checks the replay data (the only data before launch)."""
   218	    store = store or Store()
   219	    if now is None:                       # the replay's own clock: every window of every post is over
   220	        now = parse_ts("2026-11-19T12:00:00Z") if rehearsal else datetime.now(timezone.utc)
   221	    checks = [check_joins(store, rehearsal), check_coverage(store, rehearsal), check_metric_fields(store, rehearsal),
   222	              check_unavailable(store, rehearsal), check_windows(store, rehearsal, now),
   223	              check_dedupe_and_conflicts(store, rehearsal), check_hold_provenance(store, rehearsal)]
   224	    try:
   225	        from learn import lift
   226	        checks.append(lift.seeded_check())
   227	    except ImportError as e:             # learn is a sibling package; its absence is a failure, not a skip
   228	        checks.append(_c("lift normalisation equals a hand calculation", False, f"learn.lift not importable: {e}"))
   229	    return {"id": "H1", "ok": all(c["ok"] for c in checks), "store": "rehearsal" if rehearsal else "live",
   230	            "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}
03-pipelines/measure/cli.py
     1	"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "import post metrics at 24h, 48h and 7d, keep every reading's source, window and timezone; replay rehearsal data"
    10	
    11	
    12	def register(parser) -> None:
    13	    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")
    14	
    15	    p = sub.add_parser("import", help="import a platform export, or replay the rehearsal set")
    16	    g = p.add_mutually_exclusive_group(required=True)
    17	    g.add_argument("--replay", action="store_true", help="load the rehearsal replay (24 posts, three snapshots each) into the rehearsal tables")
    18	    g.add_argument("--file", help="a platform export file (needs --kind)")
    19	    p.add_argument("--kind", choices=["ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"], help="export format of --file")
    20	    p.add_argument("--captured-at", help="ISO time the export was taken (CSV exports carry none)")
    21	    p.add_argument("--timezone", help="timezone of the numbers (IANA name or UTC)")
    22	    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows (always on with --replay)")
    23	    p.set_defaults(func=cmd_import)
    24	
    25	    p = sub.add_parser("close-windows", help="write a missed-window row for every closed window with no in-window read")
    26	    p.add_argument("--rehearsal", action="store_true")
    27	    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    28	    p.set_defaults(func=cmd_close)
    29	
    30	    p = sub.add_parser("status", help="per post and window: ok, missed, disputed or open")
    31	    p.add_argument("--rehearsal", action="store_true")
    32	    p.add_argument("--now")
    33	    p.set_defaults(func=cmd_status)
    34	
    35	    p = sub.add_parser("verify", help="the H1 checks on the stored data (exit 1 on any failure)")
    36	    p.add_argument("--rehearsal", action="store_true", help="check the rehearsal tables (the only data before launch)")
    37	    p.add_argument("--now")
    38	    p.add_argument("--json", action="store_true")
    39	    p.set_defaults(func=cmd_verify)
    40	
    41	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    42	
    43	
    44	def _now(args) -> datetime:
    45	    if getattr(args, "now", None):
    46	        from measure.windows import parse_ts
    47	        try:
    48	            return parse_ts(args.now)
    49	        except ValueError as e:
    50	            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    51	    return datetime.now(timezone.utc)
    52	
    53	
    54	def cmd_import(args) -> int:
    55	    from _lib import runlog
    56	    from _lib.data import default_store
    57	    store = default_store()
    58	    if args.replay:
    59	        from measure import replay
    60	        with runlog.run("measure", "import-replay", store=store, rehearsal=True) as h:
    61	            t = replay.run(store, run_id=h.run_id, log=lambda m: print(m, flush=True))
    62	        print(json.dumps({"label": t["label"], "files": t["files"], "readings": t["readings"], "written": t["written"],
    63	                          "deduped": t["deduped"], "disputed": t["disputed"], "stray": t["stray"], "missed_rows": t["placeholders"],
    64	                          "by_window": t["by_window"], "orphans": t["orphans"], "parse_errors": t["errors"]}, indent=1))
    65	        for k in ("dedupe_examples", "dispute_examples", "stray_examples", "placeholder_examples"):
    66	            for e in t.get(k, [])[:2]:
    67	                print(f"  {k[:-9]}: {json.dumps(e)}")
    68	        return 0 if not t["orphans"] and not t["errors"] else 1
    69	    if not args.kind:
    70	        print("--file needs --kind", file=sys.stderr)
    71	        return 2
    72	    from measure import store as mstore
    73	    from measure.parsers import parse_file
    74	    text = Path(args.file).read_text(encoding="utf-8")
    75	    readings, errs = parse_file(args.kind, text, captured_at=args.captured_at, timezone=args.timezone, origin=Path(args.file).name,
    76	                                allow_fixture=args.rehearsal)
    77	    with runlog.run("measure", "import", store=store, rehearsal=args.rehearsal) as h:
    78	        rep = mstore.ingest(store, readings, rehearsal=args.rehearsal, run_id=h.run_id)
    79	    print(json.dumps({k: rep[k] for k in ("readings", "written", "deduped", "disputed", "stray", "by_window", "orphans")}
    80	                     | {"parse_errors": errs}, indent=1))
    81	    return 0 if not errs and not rep["orphans"] else 1
    82	
    83	
    84	def cmd_close(args) -> int:
    85	    from _lib.data import default_store
    86	    from measure import store as mstore
    87	    r = mstore.close_windows(default_store(), rehearsal=args.rehearsal, now=_now(args))
    88	    print(json.dumps({"missed_rows_written": r["placeholders"], "examples": r["examples"][:3]}, indent=1))
    89	    return 0
    90	
    91	
    92	def cmd_status(args) -> int:
    93	    from _lib.data import default_store
    94	    from measure import store as mstore
    95	    s = mstore.snapshots(default_store(), rehearsal=args.rehearsal, now=_now(args))
    96	    counts: dict[str, int] = {}
    97	    for post, wins in s.items():
    98	        print(post + "  " + "  ".join(f"{w}:{wins[w]['state']}" for w in ("24h", "48h", "7d") if w in wins))
    99	        for w in wins.values():
   100	            counts[w["state"]] = counts.get(w["state"], 0) + 1
   101	    print("totals:", json.dumps(counts, sort_keys=True))
   102	    return 0
   103	
   104	
   105	def cmd_verify(args) -> int:
   106	    from _lib.data import default_store
   107	    from measure.verify import run_h1
   108	    r = run_h1(default_store(), rehearsal=args.rehearsal, now=_now(args) if args.now else None)
   109	    if args.json:
   110	        print(json.dumps(r, indent=1))
   111	    else:
   112	        for c in r["checks"]:
   113	            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
   114	        print("H1", "PASS" if r["ok"] else "FAIL")
   115	    return 0 if r["ok"] else 1

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 03-pipelines/measure/*.py 03-pipelines/learn/*.py 03-pipelines/{measure,learn}/tests/*.py; nl -ba 03-pipelines/measure/store.py; nl -ba 03-pipelines/measure/business.py; nl -ba 03-pipelines/measure/replay.py; nl -ba 03-pipelines/measure/cli.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       2 03-pipelines/measure/__init__.py
     110 03-pipelines/measure/business.py
     115 03-pipelines/measure/cli.py
      75 03-pipelines/measure/definitions.py
     116 03-pipelines/measure/normalise.py
     256 03-pipelines/measure/parsers.py
      85 03-pipelines/measure/replay.py
     205 03-pipelines/measure/store.py
     230 03-pipelines/measure/verify.py
      53 03-pipelines/measure/windows.py
       2 03-pipelines/learn/__init__.py
      73 03-pipelines/learn/calibrate.py
     154 03-pipelines/learn/cli.py
     352 03-pipelines/learn/dashboard.py
      68 03-pipelines/learn/experiments.py
     104 03-pipelines/learn/join.py
     101 03-pipelines/learn/lift.py
     300 03-pipelines/learn/review.py
     200 03-pipelines/learn/spotcheck.py
     114 03-pipelines/learn/verify.py
       0 03-pipelines/measure/tests/__init__.py
     339 03-pipelines/measure/tests/test_measure.py
       0 03-pipelines/learn/tests/__init__.py
     303 03-pipelines/learn/tests/test_learn.py
    3357 total
     1	"""Write readings into the `metrics` table and read the window state back.
     2	
     3	One metrics row = one source's reading of one post inside one window. Rules:
     4	  * the window comes from the age at capture (actual publication to capture), never from the import date;
     5	  * a read outside every window is kept as a "stray" row with no window. It never fills a window;
     6	  * a window whose time is over with no read gets a "missed" row: all metrics null, a reason, source `missed_window`;
     7	  * a duplicate reading (same post, window, source and values) writes nothing: the idempotency key is a hash of the values;
     8	  * two readings of one post and window with different values are both kept and both marked `disputed`.
     9	"""
    10	from __future__ import annotations
    11	
    12	from datetime import datetime, timezone
    13	
    14	from _lib import hashing
    15	from _lib.data import Store
    16	
    17	from .definitions import METRIC_NAMES, UNAVAILABLE, WINDOWS
    18	from .normalise import Reading
    19	from .windows import age_hours, classify, closed_windows, iso, why_not
    20	
    21	MISSED_SOURCE = "missed_window"
    22	REH_SOURCE_URL = "internal:rehearsal-fixture"
    23	REH_RIGHTS = "synthetic rehearsal reading of a rehearsal post; not a real post's performance and never counted as live"
    24	
    25	
    26	def post_index(store: Store, rehearsal: bool) -> dict[tuple[str, str], dict]:
    27	    """(platform, native id) -> current posts row. The native id sits in posts.data.native_id."""
    28	    idx = {}
    29	    for p in store.current("posts", rehearsal=rehearsal):
    30	        nid = (p.get("data") or {}).get("native_id")
    31	        if nid:
    32	            idx[(p["platform"], str(nid))] = p
    33	    return idx
    34	
    35	
    36	def _meta(r: Reading, window: str | None) -> dict:
    37	    meta = {}
    38	    for m in METRIC_NAMES:
    39	        c = r.values.get(m)
    40	        if c is None:
    41	            meta[m] = {"status": UNAVAILABLE, "reason": r.unavailable.get(m, "the source did not report it")}
    42	        else:
    43	            meta[m] = {"status": "ok", "source": r.source, "timezone": r.timezone, "window": window,
    44	                       "native_window": r.native_window, "field": c["field"], "derived": c["derived"],
    45	                       **({"note": c["note"]} if c.get("note") else {})}
    46	    return meta
    47	
    48	
    49	def _row(r: Reading, post: dict, window: str | None, age_h: float, rehearsal: bool, run_id: str | None) -> dict:
    50	    row = {"post_id": post["id"], "captured_at": r.captured_at, "source": r.source, "timezone": r.timezone}
    51	    if window:
    52	        row["window"] = window
    53	    for m in METRIC_NAMES:
    54	        c = r.values.get(m)
    55	        row[m] = None if c is None else c["value"]
    56	    row["numerators"] = {m: c["numerator"] for m, c in r.values.items()}
    57	    row["denominators"] = {m: c["denominator"] for m, c in r.values.items()}
    58	    data = {"status": "ok" if window else "stray", "age_h": round(age_h, 3), "metric_meta": _meta(r, window),
    59	            "origin": r.origin, "native_window": r.native_window}
    60	    if window:
    61	        data["target_h"] = WINDOWS[window]
    62	    else:
    63	        data["reason"] = why_not(age_h)
    64	    if r.extra:
    65	        data["extra"] = r.extra
    66	    if r.confirmation:
    67	        data["confirmation"] = r.confirmation
    68	    if run_id:
    69	        data["import_run"] = run_id
    70	    row["data"] = data
    71	    if rehearsal:
    72	        row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
    73	    else:
    74	        row["source_url"] = post.get("url") or f"{r.platform}:{r.native_id}"
    75	        row["rights_note"] = "Platform analytics of our own post, read-only; no third-party material."
    76	    return row
    77	
    78	
    79	def _differs(a: dict, b: dict) -> bool:
    80	    """Do two rows disagree on any metric both of them hold?"""
    81	    return any(a.get(m) is not None and b.get(m) is not None and a[m] != b[m] for m in METRIC_NAMES)
    82	
    83	
    84	def is_missed(row: dict) -> bool:
    85	    return (row.get("data") or {}).get("status") == "missed"
    86	
    87	
    88	def ingest(store: Store, readings: list[Reading], *, rehearsal: bool, run_id: str | None = None) -> dict:
    89	    rep = {"readings": len(readings), "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [],
    90	           "by_window": {w: 0 for w in WINDOWS}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    91	    idx = post_index(store, rehearsal)
    92	    for r in readings:
    93	        post = idx.get((r.platform, r.native_id))
    94	        if post is None:
    95	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
    96	                                   "reason": "no post row with this native id: the reading is not stored"})
    97	            continue
    98	        if not post.get("posted_at"):
    99	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
   100	                                   "reason": "the post has no actual publication time, so the window cannot be known"})
   101	            continue
   102	        try:
   103	            age = age_hours(post["posted_at"], r.captured_at)
   104	        except (ValueError, TypeError, AttributeError):
   105	            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
   106	                                   "reason": f"the post's publication time {post['posted_at']!r} is not a timezone-aware ISO time: the window cannot be known"})
   107	            continue
   108	        window = classify(age)
   109	        row = _row(r, post, window, age, rehearsal, run_id)
   110	        payload = hashing.sha256_json({"c": r.comparable_payload(), "t": r.captured_at if window is None else None})[:20]
   111	        key = f"met:{post['id']}:{window or 'stray'}:{r.source}:{payload}"
   112	        older = []
   113	        if window:
   114	            older = [x for x in store.current("metrics", rehearsal=rehearsal)
   115	                     if x["post_id"] == post["id"] and x.get("window") == window and not is_missed(x)
   116	                     and (x.get("data") or {}).get("status") == "ok" and _differs(x, row)]
   117	            if older and store.find_idem("metrics", key, rehearsal=rehearsal) is None:
   118	                row["data"]["disputed"] = True
   119	                row["data"]["conflicts_with"] = sorted(o["id"] for o in older)
   120	        res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=key)
   121	        if not res.written:
   122	            rep["deduped"] += 1
   123	            if len(rep["dedupe_examples"]) < 3:
   124	                rep["dedupe_examples"].append({"post": post["id"], "window": window, "key": key, "origin": r.origin})
   125	            continue
   126	        rep["written"] += 1
   127	        if window is None:
   128	            rep["stray"] += 1
   129	            rep["stray_examples"].append({"post": post["id"], "age_h": round(age, 1), "reason": row["data"]["reason"],
   130	                                          "row": res.row["id"]})
   131	            continue
   132	        rep["by_window"][window] += 1
   133	        if older:                               # mark the earlier readings too; the old row stays, a flagged copy supersedes it
   134	            rep["disputed"] += 1 + len([o for o in older if not (o.get("data") or {}).get("disputed")])
   135	            for o in older:
   136	                if (o.get("data") or {}).get("disputed"):
   137	                    continue
   138	                d = dict(o.get("data") or {})
   139	                d.update(disputed=True, conflicts_with=[res.row["id"]])
   140	                store.correct("metrics", o["id"], {"data": d}, rehearsal=rehearsal,
   141	                              idempotency_key=f"{o['id']}:disputed-by:{res.row['id']}")
   142	            if len(rep["dispute_examples"]) < 3:
   143	                rep["dispute_examples"].append({"post": post["id"], "window": window,
   144	                                                "kept": sorted([res.row["id"]] + [o["id"] for o in older])})
   145	    return rep
   146	
   147	
   148	def close_windows(store: Store, *, rehearsal: bool, now: datetime, run_id: str | None = None) -> dict:
   149	    """Write a 'missed' row for every closed window that holds no in-window read. A later read never fills it."""
   150	    rows = store.current("metrics", rehearsal=rehearsal)
   151	    have: dict[tuple[str, str], bool] = {}
   152	    strays: dict[str, list[dict]] = {}
   153	    for x in rows:
   154	        st = (x.get("data") or {}).get("status")
   155	        if x.get("window") and st == "ok":
   156	            have[(x["post_id"], x["window"])] = True
   157	        if st == "stray":
   158	            strays.setdefault(x["post_id"], []).append(x)
   159	    made = []
   160	    for p in store.current("posts", rehearsal=rehearsal):
   161	        if not p.get("posted_at"):
   162	            continue
   163	        for w in closed_windows(p["posted_at"], now):
   164	            if have.get((p["id"], w)):
   165	                continue
   166	            note = [{"row": s["id"], "age_h": s["data"]["age_h"]} for s in strays.get(p["id"], [])]
   167	            reason = (f"no read inside the {w} window; the first read came late and does not fill it: "
   168	                      + "; ".join(f'{n["age_h"]:.1f}h' for n in note)) if note else f"no read inside the {w} window"
   169	            row = {"post_id": p["id"], "captured_at": iso(now), "window": w, "source": MISSED_SOURCE,
   170	                   "data": {"status": "missed", "reason": reason, "stray_reads": note,
   171	                            "metric_meta": {m: {"status": UNAVAILABLE, "reason": reason} for m in METRIC_NAMES},
   172	                            **({"import_run": run_id} if run_id else {})}}
   173	            if rehearsal:
   174	                row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
   175	            else:
   176	                row["source_url"], row["rights_note"] = "internal:engine", "internal record of a missed read window"
   177	            res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=f"met:{p['id']}:{w}:missed")
   178	            if res.written:
   179	                made.append({"post": p["id"], "window": w, "reason": reason})
   180	    return {"placeholders": len(made), "examples": made[:4]}
   181	
   182	
   183	def snapshots(store: Store, *, rehearsal: bool, now: datetime | None = None) -> dict[str, dict[str, dict]]:
   184	    """post id -> window -> {"state", "rows"}. state: ok | disputed | missed | open (window not over yet)."""
   185	    now = now or datetime.now(timezone.utc)
   186	    by: dict[tuple[str, str], list[dict]] = {}
   187	    for x in store.current("metrics", rehearsal=rehearsal):
   188	        if x.get("window"):
   189	            by.setdefault((x["post_id"], x["window"]), []).append(x)
   190	    out: dict[str, dict[str, dict]] = {}
   191	    for p in store.current("posts", rehearsal=rehearsal):
   192	        wins = {}
   193	        closed = closed_windows(p["posted_at"], now) if p.get("posted_at") else []
   194	        for w in WINDOWS:
   195	            rows = by.get((p["id"], w), [])
   196	            real = sorted((r for r in rows if not is_missed(r)), key=lambda r: r["captured_at"])
   197	            if real:
   198	                dis = any((r.get("data") or {}).get("disputed") for r in real)
   199	                wins[w] = {"state": "disputed" if dis else "ok", "rows": real}
   200	            elif rows or w in closed:
   201	                wins[w] = {"state": "missed", "rows": rows}
   202	            else:
   203	                wins[w] = {"state": "open", "rows": []}
   204	        out[p["id"]] = wins
   205	    return out
     1	"""Business measures from BRIEF section 8: paid pilots, accepted work, cash collected, booked calls.
     2	
     3	The engine never writes to zs-business and reads no money system itself. It reads one export file that the
     4	owner (or a read-only job in zs-business) puts at `data/business_export.json`:
     5	
     6	    {"as_of": "<iso>", "source": "<where it came from>", "paid_pilots": 0, "accepted_work": 0,
     7	     "cash_collected_usd": 0, "booked_calls": 0,
     8	     "attribution": {"direct": 0, "self_reported": 0, "unattributed": 0}}
     9	
    10	A field that is absent or invalid is "unavailable". A file that is absent, not an object or without a dated
    11	`as_of` makes every field "unavailable". A zero is only ever shown when the export says zero. Attribution is held apart from the counts and never merged:
    12	organic social does not prove causation.
    13	"""
    14	from __future__ import annotations
    15	
    16	import json
    17	import math
    18	from datetime import datetime, timedelta, timezone
    19	from pathlib import Path
    20	
    21	from .definitions import UNAVAILABLE
    22	from .windows import iso, parse_ts
    23	
    24	FIELDS = (("paid_pilots", "Paid pilots", "count"), ("accepted_work", "Accepted work", "count"),
    25	          ("cash_collected_usd", "Cash collected", "usd"), ("booked_calls", "Booked calls", "count"))
    26	ATTRIBUTION = ("direct", "self_reported", "unattributed")
    27	
    28	
    29	def export_path(root: Path) -> Path:
    30	    return Path(root) / "data" / "business_export.json"
    31	
    32	
    33	MAX_BYTES = 1_000_000
    34	STALE_DAYS = 8
    35	
    36	
    37	def _count(v) -> bool:
    38	    """A whole, finite, non-negative number that is not a bool."""
    39	    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 and float(v) == int(v))
    40	
    41	
    42	def _amount(v) -> bool:
    43	    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0)
    44	
    45	
    46	def load(root: Path, now: datetime | None = None) -> dict:
    47	    """Read and validate the export. Anything that is not a clean value reads "unavailable"; nothing here raises.
    48	
    49	    The path is fixed (`data/business_export.json` under the engine root); no caller supplies one. A counts field must be
    50	    a whole non-negative number, cash a non-negative finite number; NaN, Infinity, booleans, strings and negatives are
    51	    refused with a reason. A file without a parseable timezone-aware `as_of` cannot be dated, so every value is unavailable.
    52	    A file older than STALE_DAYS is shown with a `stale` flag and a problem line.
    53	    """
    54	    now = now or datetime.now(timezone.utc)
    55	    p = export_path(root)
    56	    base = {"present": False, "as_of": None, "source": None, "stale": False, "path": str(p), "values": {k: None for k, _, _ in FIELDS},
    57	            "attribution": {k: None for k in ATTRIBUTION}, "problems": []}
    58	    if not p.exists():
    59	        base["problems"].append("no export file: zs-business has not published a read-only aggregate yet")
    60	        return base
    61	    try:
    62	        if p.stat().st_size > MAX_BYTES:
    63	            base["problems"].append(f"export file is larger than {MAX_BYTES} bytes: not read")
    64	            return base
    65	        doc = json.loads(p.read_text(encoding="utf-8"))
    66	    except (OSError, ValueError) as e:
    67	        base["problems"].append(f"export file unreadable: {e}")
    68	        return base
    69	    if not isinstance(doc, dict):
    70	        base["problems"].append("export file is not a JSON object: every figure is unavailable")
    71	        return base
    72	    base["present"] = True
    73	    src = doc.get("source")
    74	    base["source"] = src if isinstance(src, str) and src.strip() else None
    75	    try:
    76	        as_of = parse_ts(doc["as_of"])
    77	    except (KeyError, TypeError, ValueError, AttributeError):
    78	        base["problems"].append("as_of is missing or not a timezone-aware ISO time: the file cannot be dated, every figure is unavailable")
    79	        return base
    80	    base["as_of"] = iso(as_of)
    81	    if now - as_of > timedelta(days=STALE_DAYS):
    82	        base["stale"] = True
    83	        base["problems"].append(f"export is stale: as of {base['as_of']}, more than {STALE_DAYS} days before this page")
    84	    for k, _, kind in FIELDS:
    85	        v = doc.get(k)
    86	        if v is None:
    87	            continue
    88	        if not (_amount(v) if kind == "usd" else _count(v)):
    89	            base["problems"].append(f"{k}: {v!r} is not a {'non-negative number' if kind == 'usd' else 'whole non-negative count'}, shown as unavailable")
    90	            continue
    91	        base["values"][k] = v
    92	    att = doc.get("attribution")
    93	    if att is not None and not isinstance(att, dict):
    94	        base["problems"].append("attribution is not an object: shown as unavailable")
    95	        att = {}
    96	    for k in ATTRIBUTION:
    97	        v = (att or {}).get(k)
    98	        if v is None:
    99	            continue
   100	        if _count(v):
   101	            base["attribution"][k] = int(v)
   102	        else:
   103	            base["problems"].append(f"attribution.{k}: {v!r} is not a whole non-negative count, shown as unavailable")
   104	    return base
   105	
   106	
   107	def show(kind: str, v) -> str:
   108	    if v is None:
   109	        return UNAVAILABLE
   110	    return f"${v:,.0f}" if kind == "usd" else f"{int(v):,}"
     1	"""`engine measure import --replay`: load the rehearsal posts and their reads from `replay/` into the rehearsal store.
     2	
     3	Never touches the live store: every row carries `rehearsal: true` and the label `internal_rehearsal`. Safe to run twice:
     4	every row has an idempotency key, so the second run writes nothing and reports the same counts as "deduped".
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	from datetime import datetime
    10	from pathlib import Path
    11	
    12	from _lib.data import Store
    13	
    14	from . import store as mstore
    15	from .parsers import parse_file
    16	from .windows import parse_ts
    17	
    18	REPLAY_DIR = Path(__file__).resolve().parent / "replay"
    19	LABEL = "internal_rehearsal"
    20	PROMPTS = {"scriptwriter": "scriptwriter-v1.1.0", "mentor": "mentor-v1.1.0", "editor": "editor-v1.1.0"}
    21	MODELS = {"script": "claude-opus-5-5", "critique": ["gpt-6.1-sol", "gemini-4-carbon-high"], "merge": "claude-opus-5-5"}
    22	
    23	
    24	def _seed_posts(store: Store, doc: dict) -> dict:
    25	    live_by_day = {s.get("day"): s["id"] for s in store.read("scripts", rehearsal=False)}
    26	    counts = {"scripts": 0, "posts": 0, "specs": 0}
    27	    sid, pid = {}, {}
    28	    for s in doc["scripts"]:
    29	        row = {"version": 1, "status": "draft", "day": s["day"], "pillar": s["pillar"], "ending_type": s["ending_type"],
    30	               "text": f"[{LABEL}] structure of week-plan day {s['day']} ({s['pillar']}, {s['format']}, {s['length_s']} s); no script text is used.",
    31	               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    32	               "data": {"label": LABEL, "format": s["format"], "hook_type": s["hook_type"], "rehearsal_key": s["key"],
    33	                        "mirrors": live_by_day.get(s["day"])}}
    34	        r = store.append("scripts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:script:{s['key']}")
    35	        counts["scripts"] += r.written
    36	        sid[s["key"]] = r.row["id"]
    37	    by_key = {s["key"]: s for s in doc["scripts"]}
    38	    for p in doc["posts"]:
    39	        row = {"script_id": sid[p["script"]], "platform": p["platform"], "url": p["url"], "posted_at": p["posted_at"],
    40	               "approved_by": LABEL, "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture", "ai_label": False,
    41	               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    42	               "data": {"native_id": p["native_id"], "timezone": p["timezone"], "label": LABEL, "note": p["platform_note"]}}
    43	        r = store.append("posts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:post:{p['key']}")
    44	        counts["posts"] += r.written
    45	        pid[p["key"]] = r.row["id"]
    46	        s = by_key[p["script"]]
    47	        spec = {"script_id": sid[p["script"]], "template": "daily-v1", "blocks": s["blocks"], "caption_style": s["caption_style"],
    48	                "length_s": float(s["length_s"]), "first_frame_type": s["first_frame_type"], "prompt_versions": PROMPTS,
    49	                "models": MODELS, "post_id": r.row["id"],
    50	                "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
    51	                "data": {"label": LABEL, "format": s["format"], "pillar": s["pillar"], "ending_type": s["ending_type"],
    52	                         "hook_type": s["hook_type"], "platform": p["platform"]}}
    53	        r2 = store.append("specs", spec, rehearsal=True, idempotency_key=f"rehearsal:p11:spec:{p['key']}")
    54	        counts["specs"] += r2.written
    55	    return counts
    56	
    57	
    58	def run(store: Store, *, base: Path = REPLAY_DIR, log=print, run_id: str | None = None) -> dict:
    59	    manifest = json.loads((base / "replay.json").read_text(encoding="utf-8"))
    60	    doc = json.loads((base / "posts.json").read_text(encoding="utf-8"))
    61	    now = parse_ts(manifest["now"])
    62	    seeded = _seed_posts(store, doc)
    63	    log(f"seeded rehearsal rows: {seeded['scripts']} scripts, {seeded['posts']} posts, {seeded['specs']} specs")
    64	    total = {"files": 0, "readings": 0, "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [], "errors": [],
    65	             "by_window": {"24h": 0, "48h": 0, "7d": 0}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    66	    for f in manifest["files"]:
    67	        text = (base / f["file"]).read_text(encoding="utf-8")
    68	        readings, errs = parse_file(f["kind"], text, captured_at=f.get("captured_at"), timezone=f.get("timezone"),
    69	                                    origin=f["file"], allow_fixture=True)
    70	        rep = mstore.ingest(store, readings, rehearsal=True, run_id=run_id)
    71	        total["files"] += 1
    72	        total["errors"] += errs
    73	        for k in ("readings", "written", "deduped", "disputed", "stray"):
    74	            total[k] += rep[k]
    75	        for w, n in rep["by_window"].items():
    76	            total["by_window"][w] += n
    77	        for k in ("orphans", "dedupe_examples", "dispute_examples", "stray_examples"):
    78	            total[k] += rep[k]
    79	    closed = mstore.close_windows(store, rehearsal=True, now=now, run_id=run_id)
    80	    total.update(seeded=seeded, placeholders=closed["placeholders"], placeholder_examples=closed["examples"],
    81	                 now=manifest["now"], label=LABEL)
    82	    log(f"readings {total['readings']} from {total['files']} files: written {total['written']}, deduped {total['deduped']}, "
    83	        f"disputed {total['disputed']}, stray {total['stray']}, orphans {len(total['orphans'])}, parse errors {len(total['errors'])}")
    84	    log(f"by window: {total['by_window']}; missed-window rows written: {total['placeholders']}")
    85	    return total
     1	"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "import post metrics at 24h, 48h and 7d, keep every reading's source, window and timezone; replay rehearsal data"
    10	
    11	
    12	def register(parser) -> None:
    13	    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")
    14	
    15	    p = sub.add_parser("import", help="import a platform export, or replay the rehearsal set")
    16	    g = p.add_mutually_exclusive_group(required=True)
    17	    g.add_argument("--replay", action="store_true", help="load the rehearsal replay (24 posts, three snapshots each) into the rehearsal tables")
    18	    g.add_argument("--file", help="a platform export file (needs --kind)")
    19	    p.add_argument("--kind", choices=["ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"], help="export format of --file")
    20	    p.add_argument("--captured-at", help="ISO time the export was taken (CSV exports carry none)")
    21	    p.add_argument("--timezone", help="timezone of the numbers (IANA name or UTC)")
    22	    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows (always on with --replay)")
    23	    p.set_defaults(func=cmd_import)
    24	
    25	    p = sub.add_parser("close-windows", help="write a missed-window row for every closed window with no in-window read")
    26	    p.add_argument("--rehearsal", action="store_true")
    27	    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    28	    p.set_defaults(func=cmd_close)
    29	
    30	    p = sub.add_parser("status", help="per post and window: ok, missed, disputed or open")
    31	    p.add_argument("--rehearsal", action="store_true")
    32	    p.add_argument("--now")
    33	    p.set_defaults(func=cmd_status)
    34	
    35	    p = sub.add_parser("verify", help="the H1 checks on the stored data (exit 1 on any failure)")
    36	    p.add_argument("--rehearsal", action="store_true", help="check the rehearsal tables (the only data before launch)")
    37	    p.add_argument("--now")
    38	    p.add_argument("--json", action="store_true")
    39	    p.set_defaults(func=cmd_verify)
    40	
    41	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    42	
    43	
    44	def _now(args) -> datetime:
    45	    if getattr(args, "now", None):
    46	        from measure.windows import parse_ts
    47	        try:
    48	            return parse_ts(args.now)
    49	        except ValueError as e:
    50	            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    51	    return datetime.now(timezone.utc)
    52	
    53	
    54	def cmd_import(args) -> int:
    55	    from _lib import runlog
    56	    from _lib.data import default_store
    57	    store = default_store()
    58	    if args.replay:
    59	        from measure import replay
    60	        with runlog.run("measure", "import-replay", store=store, rehearsal=True) as h:
    61	            t = replay.run(store, run_id=h.run_id, log=lambda m: print(m, flush=True))
    62	        print(json.dumps({"label": t["label"], "files": t["files"], "readings": t["readings"], "written": t["written"],
    63	                          "deduped": t["deduped"], "disputed": t["disputed"], "stray": t["stray"], "missed_rows": t["placeholders"],
    64	                          "by_window": t["by_window"], "orphans": t["orphans"], "parse_errors": t["errors"]}, indent=1))
    65	        for k in ("dedupe_examples", "dispute_examples", "stray_examples", "placeholder_examples"):
    66	            for e in t.get(k, [])[:2]:
    67	                print(f"  {k[:-9]}: {json.dumps(e)}")
    68	        return 0 if not t["orphans"] and not t["errors"] else 1
    69	    if not args.kind:
    70	        print("--file needs --kind", file=sys.stderr)
    71	        return 2
    72	    from measure import store as mstore
    73	    from measure.parsers import parse_file
    74	    text = Path(args.file).read_text(encoding="utf-8")
    75	    readings, errs = parse_file(args.kind, text, captured_at=args.captured_at, timezone=args.timezone, origin=Path(args.file).name,
    76	                                allow_fixture=args.rehearsal)
    77	    with runlog.run("measure", "import", store=store, rehearsal=args.rehearsal) as h:
    78	        rep = mstore.ingest(store, readings, rehearsal=args.rehearsal, run_id=h.run_id)
    79	    print(json.dumps({k: rep[k] for k in ("readings", "written", "deduped", "disputed", "stray", "by_window", "orphans")}
    80	                     | {"parse_errors": errs}, indent=1))
    81	    return 0 if not errs and not rep["orphans"] else 1
    82	
    83	
    84	def cmd_close(args) -> int:
    85	    from _lib.data import default_store
    86	    from measure import store as mstore
    87	    r = mstore.close_windows(default_store(), rehearsal=args.rehearsal, now=_now(args))
    88	    print(json.dumps({"missed_rows_written": r["placeholders"], "examples": r["examples"][:3]}, indent=1))
    89	    return 0
    90	
    91	
    92	def cmd_status(args) -> int:
    93	    from _lib.data import default_store
    94	    from measure import store as mstore
    95	    s = mstore.snapshots(default_store(), rehearsal=args.rehearsal, now=_now(args))
    96	    counts: dict[str, int] = {}
    97	    for post, wins in s.items():
    98	        print(post + "  " + "  ".join(f"{w}:{wins[w]['state']}" for w in ("24h", "48h", "7d") if w in wins))
    99	        for w in wins.values():
   100	            counts[w["state"]] = counts.get(w["state"], 0) + 1
   101	    print("totals:", json.dumps(counts, sort_keys=True))
   102	    return 0
   103	
   104	
   105	def cmd_verify(args) -> int:
   106	    from _lib.data import default_store
   107	    from measure.verify import run_h1
   108	    r = run_h1(default_store(), rehearsal=args.rehearsal, now=_now(args) if args.now else None)
   109	    if args.json:
   110	        print(json.dumps(r, indent=1))
   111	    else:
   112	        for c in r["checks"]:
   113	            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
   114	        print("H1", "PASS" if r["ok"] else "FAIL")
   115	    return 0 if r["ok"] else 1

codex
The code includes fixes made after the brief was written. I’m checking the current implementation directly, with particular attention to whether the H1/H2 checks can pass when data or generated reports are wrong.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/learn/join.py; nl -ba 03-pipelines/learn/lift.py; nl -ba 03-pipelines/learn/calibrate.py; nl -ba 03-pipelines/learn/experiments.py; nl -ba 03-pipelines/learn/review.py | sed -n '1,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Join each post to its generation spec and script (SPEC 5 step 1) and read its snapshots.
     2	
     3	An orphan post (no spec, or a spec with no script) is returned in `orphans` and fails `engine verify H1`.
     4	A metric read here is one of: a value, "disputed" (two readings disagree; excluded from lift), "missed"
     5	(the window closed with no read), "open" (the window is still running) or "unavailable" (the read held no such field).
     6	"""
     7	from __future__ import annotations
     8	
     9	from dataclasses import dataclass, field
    10	from datetime import datetime
    11	
    12	from _lib.data import Store
    13	from measure import store as mstore
    14	from measure.definitions import WINDOWS, duration_band
    15	from measure.windows import parse_ts
    16	
    17	
    18	@dataclass
    19	class JPost:
    20	    post: dict
    21	    spec: dict | None
    22	    script: dict | None
    23	    snaps: dict = field(default_factory=dict)
    24	
    25	    @property
    26	    def id(self) -> str:
    27	        return self.post["id"]
    28	
    29	    @property
    30	    def platform(self) -> str:
    31	        return self.post["platform"]
    32	
    33	    @property
    34	    def posted_at(self) -> str:
    35	        return self.post["posted_at"]
    36	
    37	    @property
    38	    def sd(self) -> dict:
    39	        return (self.spec or {}).get("data") or {}
    40	
    41	    @property
    42	    def format(self) -> str | None:
    43	        return self.sd.get("format") or ((self.script or {}).get("data") or {}).get("format")
    44	
    45	    @property
    46	    def length_s(self) -> float | None:
    47	        return (self.spec or {}).get("length_s")
    48	
    49	    @property
    50	    def band(self) -> str | None:
    51	        return duration_band(self.length_s)
    52	
    53	    @property
    54	    def dt(self) -> datetime:
    55	        return parse_ts(self.posted_at)
    56	
    57	    def metric(self, window: str, name: str) -> tuple[float | None, str, str | None]:
    58	        """(value, status, reason). status: ok | disputed | missed | open | unavailable."""
    59	        s = self.snaps.get(window) or {"state": "open", "rows": []}
    60	        if s["state"] in ("missed", "open"):
    61	            why = (s["rows"][0].get("data") or {}).get("reason") if s["rows"] else None
    62	            return None, s["state"], why or ("window still open" if s["state"] == "open" else "no read in the window")
    63	        if s["state"] == "disputed":
    64	            return None, "disputed", "two readings of this window disagree; both are kept"
    65	        row = s["rows"][0]
    66	        v = row.get(name)
    67	        if v is None:
    68	            meta = ((row.get("data") or {}).get("metric_meta") or {}).get(name) or {}
    69	            return None, "unavailable", meta.get("reason") or "the source did not report it"
    70	        return v, "ok", None
    71	
    72	    def display_value(self, window: str, name: str) -> tuple[float | None, str]:
    73	        """The first read's value even when disputed (shown flagged); used only for display, never for lift."""
    74	        s = self.snaps.get(window)
    75	        if s and s["rows"] and s["state"] in ("ok", "disputed"):
    76	            return s["rows"][0].get(name), s["state"]
    77	        return None, (s or {}).get("state", "open")
    78	
    79	    def tokens(self) -> dict[str, str | list[str]]:
    80	        """Spec fields the review compares: field -> value (blocks is a list)."""
    81	        sp = self.spec or {}
    82	        return {"pillar": self.sd.get("pillar") or (self.script or {}).get("pillar"),
    83	                "ending_type": self.sd.get("ending_type") or (self.script or {}).get("ending_type"),
    84	                "hook_type": self.sd.get("hook_type"), "format": self.format, "template": sp.get("template"),
    85	                "caption_style": sp.get("caption_style"), "first_frame_type": sp.get("first_frame_type"),
    86	                "length_band": self.band, "blocks": sp.get("blocks") or []}
    87	
    88	
    89	def join_posts(store: Store, *, rehearsal: bool, now: datetime) -> tuple[list[JPost], list[str]]:
    90	    scripts = {s["id"]: s for s in store.current("scripts", rehearsal=rehearsal)}
    91	    if not rehearsal:
    92	        scripts.update({s["id"]: s for s in store.current("scripts", rehearsal=False)})
    93	    spec_by_post = {s.get("post_id"): s for s in store.current("specs", rehearsal=rehearsal) if s.get("post_id")}
    94	    snaps = mstore.snapshots(store, rehearsal=rehearsal, now=now)
    95	    out, orphans = [], []
    96	    for p in sorted(store.current("posts", rehearsal=rehearsal), key=lambda r: (r.get("posted_at") or "", r["id"])):
    97	        spec = spec_by_post.get(p["id"])
    98	        script = scripts.get((spec or {}).get("script_id") or p.get("script_id"))
    99	        if spec is None or script is None or not p.get("posted_at"):
   100	            orphans.append(f"post {p['id']}: " + ("no spec" if spec is None else "spec names no known script" if script is None
   101	                                                  else "no publication time"))
   102	            continue
   103	        out.append(JPost(p, spec, script, snaps.get(p["id"], {})))
   104	    return out, orphans
     1	"""Lift normalisation (SPEC 5 step 2).
     2	
     3	    lift = the post's metric at age T / median of the same metric at age T over the trailing 10 comparable posts
     4	
     5	Comparable: same platform, same format, same duration band, published earlier, with a clean read (not missed,
     6	not disputed, not unavailable) in the same window. Fewer than MIN_BASELINE comparable posts: the lift is
     7	"unavailable", never a number made from one or two posts.
     8	
     9	Winner: lift >= 1.5 on 3-second hold or average watch time. Loser: lift <= 0.6. A post that is a winner on
    10	one metric and a loser on the other is "mixed" and is listed on its own.
    11	"""
    12	from __future__ import annotations
    13	
    14	import statistics
    15	
    16	from measure.definitions import LIFT_METRICS
    17	
    18	TRAILING = 10
    19	MIN_BASELINE = 3
    20	WIN_AT = 1.5
    21	LOSE_AT = 0.6
    22	
    23	
    24	def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    25	    return {"name": name, "ok": bool(ok), "detail": detail, **extra}
    26	
    27	
    28	def baseline(values: list[float]) -> tuple[float | None, int]:
    29	    """Median of the trailing TRAILING values (oldest first in, newest last)."""
    30	    tail = values[-TRAILING:]
    31	    return (statistics.median(tail), len(tail)) if tail else (None, 0)
    32	
    33	
    34	def lift_value(value: float, prior_values: list[float]) -> dict:
    35	    base, n = baseline(prior_values)
    36	    if n < MIN_BASELINE:
    37	        return {"status": "unavailable", "reason": f"only {n} comparable earlier posts with a clean read; needs {MIN_BASELINE}",
    38	                "value": value, "baseline": base, "n": n, "lift": None}
    39	    if not base or base <= 0:
    40	        return {"status": "unavailable", "reason": "the baseline median is zero", "value": value, "baseline": base, "n": n, "lift": None}
    41	    return {"status": "ok", "reason": None, "value": value, "baseline": base, "n": n, "lift": value / base}
    42	
    43	
    44	def lift_for(post, others: list, window: str, metric: str) -> dict:
    45	    """Lift of one JPost at a window. `others` are all joined posts; this picks the comparable earlier ones."""
    46	    v, st, why = post.metric(window, metric)
    47	    if st != "ok":
    48	        return {"status": "unavailable" if st == "unavailable" else st, "reason": why, "value": None, "baseline": None, "n": 0, "lift": None}
    49	    prior = sorted((o for o in others if o.id != post.id and o.dt < post.dt and o.platform == post.platform
    50	                    and o.format == post.format and o.band == post.band and post.format and post.band),
    51	                   key=lambda o: (o.posted_at, o.id))
    52	    vals, ids = [], []
    53	    for o in prior:
    54	        ov, ost, _ = o.metric(window, metric)
    55	        if ost == "ok":
    56	            vals.append(ov)
    57	            ids.append(o.id)
    58	    r = lift_value(v, vals)
    59	    r["baseline_posts"] = ids[-TRAILING:]
    60	    return r
    61	
    62	
    63	def classify(lifts: dict[str, dict]) -> str:
    64	    """winner | loser | mixed | none | unavailable from the per-metric lift results."""
    65	    got = [d["lift"] for d in lifts.values() if d.get("lift") is not None]
    66	    if not got:
    67	        return "unavailable"
    68	    win = any(x >= WIN_AT for x in got)
    69	    lose = any(x <= LOSE_AT for x in got)
    70	    return "mixed" if win and lose else "winner" if win else "loser" if lose else "none"
    71	
    72	
    73	def lifts_for_all(posts: list, window: str) -> dict[str, dict]:
    74	    out = {}
    75	    for p in posts:
    76	        per = {m: lift_for(p, posts, window, m) for m in LIFT_METRICS}
    77	        out[p.id] = {"metrics": per, "class": classify(per)}
    78	    return out
    79	
    80	
    81	def seeded_check() -> dict:
    82	    """Lift on a seeded set equals a hand calculation (H1).
    83	
    84	    Hand calculation. Twelve earlier comparable posts, oldest to newest, hold:
    85	        0.90 0.10 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25
    86	    Only the newest ten count: 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25.
    87	    Sorted: 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70. Ten values: the median is (0.45 + 0.50) / 2 = 0.475.
    88	    A new post with hold 0.57 has lift 0.57 / 0.475 = 1.2. A post with hold 0.76 has lift 1.6 (a winner);
    89	    a post with hold 0.28 has lift 0.28 / 0.475 = 0.5895... (a loser). Two earlier posts give no lift at all.
    90	    """
    91	    prior = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
    92	    hand = {"median": 0.475, "lift_0.57": 1.2, "lift_0.76": 1.6, "lift_0.28": 0.28 / 0.475}
    93	    got = {"median": lift_value(0.57, prior)["baseline"], "lift_0.57": lift_value(0.57, prior)["lift"],
    94	           "lift_0.76": lift_value(0.76, prior)["lift"], "lift_0.28": lift_value(0.28, prior)["lift"]}
    95	    ok = all(abs(got[k] - hand[k]) < 1e-9 for k in hand)
    96	    few = lift_value(0.5, [0.4, 0.5])
    97	    ok = ok and few["lift"] is None and few["status"] == "unavailable"
    98	    return _c("lift normalisation equals a hand calculation on a seeded set", ok,
    99	              f"median {got['median']:.4f} (hand 0.4750); lifts {got['lift_0.57']:.4f}, {got['lift_0.76']:.4f}, {got['lift_0.28']:.4f} "
   100	              f"(hand 1.2000, 1.6000, {hand['lift_0.28']:.4f}); two comparable posts give: {few['status']}",
   101	              got=got, hand=hand)
     1	"""Judge calibration (SPEC 5 step 4): Spearman rank correlation of the judge panel's mean score against lift.
     2	
     3	Below MIN_POSTS posts that hold both a judge score and a lift the panel is "not tuned": nothing about the judges,
     4	their thresholds or their weights changes. At or above it the correlation is reported and a change is only
     5	proposed; a person decides.
     6	"""
     7	from __future__ import annotations
     8	
     9	import math
    10	
    11	MIN_POSTS = 30
    12	
    13	
    14	def ranks(xs: list[float]) -> list[float]:
    15	    """Average ranks (1-based); ties share the mean of the ranks they span."""
    16	    order = sorted(range(len(xs)), key=lambda i: xs[i])
    17	    out = [0.0] * len(xs)
    18	    i = 0
    19	    while i < len(order):
    20	        j = i
    21	        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
    22	            j += 1
    23	        for k in range(i, j + 1):
    24	            out[order[k]] = (i + j) / 2 + 1
    25	        i = j + 1
    26	    return out
    27	
    28	
    29	def spearman(xs: list[float], ys: list[float]) -> float | None:
    30	    if len(xs) != len(ys) or len(xs) < 3:
    31	        return None
    32	    rx, ry = ranks(xs), ranks(ys)
    33	    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    34	    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    35	    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    36	    if vx == 0 or vy == 0:
    37	        return None
    38	    return cov / math.sqrt(vx * vy)
    39	
    40	
    41	def judge_scores(store, posts: list, *, rehearsal: bool) -> dict[str, float]:
    42	    """post id -> mean of the panel's mean scores for that post (or its spec, script or render)."""
    43	    by_subject: dict[str, list[float]] = {}
    44	    for j in store.current("judgements", rehearsal=rehearsal):
    45	        if j.get("mean") is not None and j.get("subject_id"):
    46	            by_subject.setdefault(j["subject_id"], []).append(float(j["mean"]))
    47	    out = {}
    48	    for p in posts:
    49	        keys = [p.id, (p.spec or {}).get("id"), p.post.get("script_id"), p.post.get("render_id")]
    50	        vals = [v for k in keys if k for v in by_subject.get(k, [])]
    51	        if vals:
    52	            out[p.id] = sum(vals) / len(vals)
    53	    return out
    54	
    55	
    56	def status(store, posts: list, lifts: dict, *, rehearsal: bool, metric: str = "three_sec_hold") -> dict:
    57	    scores = judge_scores(store, posts, rehearsal=rehearsal)
    58	    pairs = []
    59	    for p in posts:
    60	        lf = (lifts.get(p.id, {}).get("metrics", {}).get(metric) or {}).get("lift")
    61	        if p.id in scores and lf is not None:
    62	            pairs.append((scores[p.id], lf))
    63	    n = len(pairs)
    64	    rho = spearman([a for a, _ in pairs], [b for _, b in pairs]) if n >= MIN_POSTS else None
    65	    if n < MIN_POSTS:
    66	        line = (f"not tuned: {n} of {MIN_POSTS} needed posts have both a judge score and a lift ({len(posts)} posts exist). "
    67	                f"No judge threshold or weight was changed.")
    68	    else:
    69	        line = (f"calibration over {n} posts: Spearman rho {rho:.2f} between judge mean and {metric} lift. "
    70	                f"A change to the judges is proposed, not applied.") if rho is not None else \
    71	               f"{n} posts, but the correlation is undefined (no spread in one series). Not tuned."
    72	    return {"n_pairs": n, "needed": MIN_POSTS, "tuned": n >= MIN_POSTS and rho is not None, "rho": rho, "line": line,
    73	            "posts": len(posts)}
     1	"""One experiment per Monday review, with a stop rule (SPEC 5). Organic posts: the comparison is a pointer, not a proof."""
     2	from __future__ import annotations
     3	
     4	from datetime import timedelta
     5	
     6	from _lib.data import Store
     7	
     8	# Spec fields a person can change on purpose, in the order the experiment prefers them.
     9	VARIABLES = ("ending_type", "first_frame_type", "hook_type", "caption_style", "template")
    10	# The metric each variable is judged on: the one the variable acts on first. A first frame or hook decides the 3-second
    11	# hold; an ending or caption shows in how long people keep watching. Nothing else (no sales figure) can be read from organic posts.
    12	METRIC_FOR = {"first_frame_type": "three_sec_hold", "hook_type": "three_sec_hold", "template": "three_sec_hold",
    13	              "ending_type": "avg_watch_s", "caption_style": "avg_watch_s"}
    14	METRIC_LABEL = {"three_sec_hold": "3-second-hold lift", "avg_watch_s": "average-watch lift"}
    15	ARM_POSTS = 6
    16	RUN_DAYS = 42
    17	EARLY_STOP_POSTS = 3
    18	MIN_GAP = 0.3
    19	LOSE_AT = 0.6
    20	
    21	
    22	def design(contrasts: list[dict], now, *, week: str, fallback_note: str | None = None) -> dict:
    23	    """contrasts: [{"field", "winner", "loser", "n_winner", "n_loser"}]. Returns the experiment as a plain dict."""
    24	    pick = None
    25	    for f in VARIABLES:
    26	        pick = next((c for c in contrasts if c["field"] == f), None)
    27	        if pick:
    28	            break
    29	    if pick:
    30	        var, a, b = pick["field"], pick["winner"], pick["loser"]
    31	        basis = (f"every winner this week shows {var}={a} ({pick['n_winner']} posts) and every loser shows {var}={b} "
    32	                 f"({pick['n_loser']} posts)")
    33	    else:                                           # no clean contrast yet: test the one field that is a script-level enum
    34	        var, a, b = "ending_type", "stakes", "question"
    35	        basis = fallback_note or "no field separates winners from losers yet, so the test starts on the script ending, which the week plan already varies"
    36	    metric = METRIC_FOR[var]
    37	    label = METRIC_LABEL[metric]
    38	    end = (now + timedelta(days=RUN_DAYS)).date().isoformat()
    39	    stop = (f"Post {ARM_POSTS} per arm ({2 * ARM_POSTS} posts), one arm per slot, alternating, every other spec field held the same. "
    40	            f"Stop at the first of: {2 * ARM_POSTS} posts read at 7d; {end}; "
    41	            f"an arm whose first {EARLY_STOP_POSTS} posts all have lift at or below {LOSE_AT} (drop that arm). "
    42	            f"Judge on {label} only (posts on a platform that gives no {metric.replace('_', ' ')} read are left out of the count and not replaced by another metric). "
    43	            f"Call a winner only if its median 7d {label} is at least {MIN_GAP} higher AND it beats its paired post in at least {ARM_POSTS - 1} of {ARM_POSTS} pairs; "
    44	            f"otherwise record 'no difference' and end it.")
    45	    hyp = (f"Posts with {var}={a} get a higher {label} than posts with {var}={b}, "
    46	           f"all else equal. Basis: {basis}. Organic posts, small numbers: a pointer, not proof of cause.")
    47	    return {"variable": var, "arm_a": a, "arm_b": b, "hypothesis": hyp, "stop_rule": stop, "status": "proposed",
    48	            "week": week, "ends_by": end, "basis": basis, "metric": metric}
    49	
    50	
    51	def record(store: Store, exp: dict, *, rehearsal: bool, source_url: str, rights_note: str) -> dict:
    52	    """Write the proposal. The key holds a hash of the wording, so a changed proposal in the same week is a new row that
    53	    supersedes the earlier undecided one (an append-only store keeps the old row). A week whose experiment a person has
    54	    already decided is left alone: nothing is proposed over a decision."""
    55	    from _lib import hashing
    56	    week_rows = [r for r in store.current("experiments", rehearsal=rehearsal) if r.get("week") == exp["week"]]
    57	    decided = [r for r in week_rows if r.get("status") != "proposed"]
    58	    if decided:
    59	        return decided[-1]
    60	    row = {"variable": exp["variable"], "hypothesis": exp["hypothesis"], "stop_rule": exp["stop_rule"], "status": "proposed",
    61	           "week": exp["week"], "source_url": source_url, "rights_note": rights_note,
    62	           "data": {"arm_a": exp["arm_a"], "arm_b": exp["arm_b"], "ends_by": exp["ends_by"], "basis": exp["basis"], "metric": exp["metric"],
    63	                    "proposed_by": "analyst-v1.0.0", "decision": "a person starts or drops it"}}
    64	    sha = hashing.sha256_json({"h": exp["hypothesis"], "s": exp["stop_rule"]})[:12]
    65	    key = f"exp:{exp['week']}:{exp['variable']}:{exp['arm_a']}:{exp['arm_b']}:{sha}"
    66	    if week_rows and store.find_idem("experiments", key, rehearsal=rehearsal) is None:
    67	        row["supersedes"] = week_rows[-1]["id"]
    68	    return store.append("experiments", row, rehearsal=rehearsal, idempotency_key=key).row
     1	"""The Monday review (SPEC 5 step 3): winners and losers with their shared spec fields, one experiment with a
     2	stop rule, three proposed changes, and the calibration line. Every number is computed by code from stored rows;
     3	no model writes a figure. Nothing here changes a prompt, a template or a judge: changes are proposed, a person decides.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	from collections import Counter
     9	from datetime import datetime
    10	
    11	from _lib.data import Store
    12	from measure.definitions import LIFT_METRICS, UNAVAILABLE
    13	from measure.normalise import display
    14	
    15	from . import VERSION, calibrate, experiments, lift
    16	from .join import JPost, join_posts
    17	
    18	FIELDS = ("pillar", "ending_type", "hook_type", "format", "template", "caption_style", "first_frame_type", "length_band")
    19	NOTE_ORGANIC = ("These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. "
    20	                "Nothing here is tuned from it until 30 posts hold both a judge score and a lift.")
    21	
    22	
    23	def iso_week(now: datetime) -> str:
    24	    y, w, _ = now.isocalendar()
    25	    return f"{y}-W{w:02d}"
    26	
    27	
    28	def shared(group: list[JPost]) -> dict:
    29	    out = {"n": len(group), "all": {}, "most": {}, "blocks_all": []}
    30	    toks = [p.tokens() for p in group]
    31	    for f in FIELDS:
    32	        vals = [t[f] for t in toks if t[f]]
    33	        if not vals:
    34	            continue
    35	        v, k = Counter(vals).most_common(1)[0]
    36	        if k == len(group):
    37	            out["all"][f] = v
    38	        elif k * 4 >= len(group) * 3 and len(group) >= 4:
    39	            out["most"][f] = [v, k]
    40	    if group:
    41	        sets = [set(t["blocks"]) for t in toks]
    42	        out["blocks_all"] = sorted(set.intersection(*sets)) if all(sets) else []
    43	    return out
    44	
    45	
    46	def contrasts(win: dict, los: dict) -> list[dict]:
    47	    out = []
    48	    if win["n"] < 2 or los["n"] < 2:
    49	        return out
    50	    for f in FIELDS:
    51	        a, b = win["all"].get(f), los["all"].get(f)
    52	        if a and b and a != b:
    53	            out.append({"field": f, "winner": a, "loser": b, "n_winner": win["n"], "n_loser": los["n"]})
    54	    return out
    55	
    56	
    57	def _label(p: JPost) -> str:
    58	    d = (p.script or {}).get("day")
    59	    return f"{p.platform} day {int(d):02d}" if d is not None else p.platform
    60	
    61	
    62	def entry(p: JPost, lf: dict, window: str) -> dict:
    63	    views, st = p.display_value(window, "views")
    64	    per = {m: lf["metrics"][m] for m in LIFT_METRICS}
    65	    return {"post_id": p.id, "label": _label(p), "platform": p.platform, "script_id": p.post.get("script_id"),
    66	            "posted_at": p.posted_at, "views": views if st == "ok" else None, "views_state": st,
    67	            "class": lf["class"], "tokens": p.tokens(),
    68	            "lift": {m: (per[m]["lift"] if per[m]["lift"] is not None else None) for m in LIFT_METRICS},
    69	            "lift_why": {m: per[m]["reason"] for m in LIFT_METRICS if per[m]["lift"] is None},
    70	            "baseline_n": {m: per[m]["n"] for m in LIFT_METRICS}, "baseline_posts": {m: per[m].get("baseline_posts", []) for m in LIFT_METRICS}}
    71	
    72	
    73	def data_quality(posts: list[JPost]) -> dict:
    74	    missed = disputed = unavailable = 0
    75	    examples = {"missed": [], "disputed": [], "unavailable": []}
    76	    for p in posts:
    77	        for w, s in p.snaps.items():
    78	            if s["state"] == "missed":
    79	                missed += 1
    80	                examples["missed"].append(f"{_label(p)} {w}")
    81	            elif s["state"] == "disputed":
    82	                disputed += 1
    83	                examples["disputed"].append(f"{_label(p)} {w}")
    84	            elif s["state"] == "ok":
    85	                for m in ("three_sec_hold", "avg_watch_s"):
    86	                    if s["rows"][0].get(m) is None:
    87	                        unavailable += 1
    88	    return {"missed": missed, "disputed": disputed, "unavailable_cells": unavailable, "examples": examples}
    89	
    90	
    91	def propose(win: dict, los: dict, cons: list[dict], ents: list[dict], dq: dict, exp: dict) -> list[dict]:
    92	    """Exactly three proposed changes. Evidence first; data-quality changes pad when the evidence is thin."""
    93	    out: list[dict] = []
    94	    wins = [e for e in ents if e["class"] == "winner"]
    95	    loses = [e for e in ents if e["class"] == "loser"]
    96	    evid = [e["post_id"] for e in wins + loses]
    97	    rank = {f: i for i, f in enumerate(experiments.VARIABLES)}
    98	    # the experiment tests one field; the other separating fields become changes, creative fields first
    99	    for c in sorted((c for c in cons if c["field"] != exp["variable"] and c["field"] in rank), key=lambda c: rank[c["field"]])[:2]:
   100	        out.append({"change": f"Make {c['field']} = {c['winner']} the default for the next 5 scripts and pause {c['field']} = {c['loser']} until the 30-post check.",
   101	                    "because": f"All {c['n_winner']} winners share {c['field']} = {c['winner']}; all {c['n_loser']} losers share {c['field']} = {c['loser']}.",
   102	                    "evidence": evid, "reversible": "yes: one line in the week plan"})
   103	    if not cons and wins and win["all"]:
   104	        k = next(iter(win["all"]))
   105	        out.append({"change": f"Keep {k} = {win['all'][k]} in the next two scripts and watch whether the lift holds.",
   106	                    "because": f"All {win['n']} winners share it; there is no loser to contrast it with yet.",
   107	                    "evidence": [e["post_id"] for e in wins], "reversible": "yes"})
   108	    if not cons and loses and los["all"]:
   109	        k = next(iter(los["all"]))
   110	        out.append({"change": f"Pause {k} = {los['all'][k]} for the next two scripts.",
   111	                    "because": f"All {los['n']} losers share it.", "evidence": [e["post_id"] for e in loses], "reversible": "yes"})
   112	    if dq["disputed"] and len(out) < 3:
   113	        ex = ", ".join(dq["examples"]["disputed"][:2])
   114	        out.append({"change": f"Re-read the {dq['disputed']} disputed window(s) ({ex}) in the platform app and enter the value that shows there; until then they stay out of every lift.",
   115	                    "because": "Two readings of the same window disagree. Both are kept, neither is used.", "evidence": [], "reversible": "yes"})
   116	    if dq["missed"] and len(out) < 3:
   117	        ex = ", ".join(dq["examples"]["missed"][:2])
   118	        out.append({"change": f"Put a 24h and 48h export on the calendar for every post: {dq['missed']} window(s) closed with no in-window read ({ex}). A late read cannot be used.",
   119	                    "because": "The 24h window closes 30 hours after posting; a read after that is stored but never fills it.", "evidence": [], "reversible": "yes"})
   120	    if dq["unavailable_cells"] and len(out) < 3:
   121	        out.append({"change": "Ask for a hold figure on TikTok and YouTube (screenshot read confirmed by Jev) so hold lift exists on all three platforms.",
   122	                    "because": f"{dq['unavailable_cells']} hold or watch cells are unavailable: TikTok CSV and YouTube Analytics have no 3-second-hold field.",
   123	                    "evidence": [], "reversible": "yes"})
   124	    pad = [("Start the experiment below on the next free slot, then change nothing else in the week plan.", "One variable at a time keeps the result readable.")]
   125	    for ch, why in pad:
   126	        if len(out) < 3:
   127	            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
   128	    fill = [("Hold the week plan as it is and collect reads until 30 posts have a judge score and a lift.", "Below 30 posts the judges stay untuned."),
   129	            ("Add the 7d read date of every post to the calendar so no window closes unread.", "Missed windows cannot be recovered.")]
   130	    for ch, why in fill:
   131	        if len(out) < 3:
   132	            out.append({"change": ch, "because": why, "evidence": [], "reversible": "yes"})
   133	    out = out[:3]
   134	    for i, c in enumerate(out, 1):
   135	        c.update(n=i, status="proposed", decided_by=None)
   136	    return out
   137	
   138	
   139	def build_facts(store: Store, *, rehearsal: bool, now: datetime, window: str = "7d") -> dict:
   140	    posts, orphans = join_posts(store, rehearsal=rehearsal, now=now)
   141	    lifts = lift.lifts_for_all(posts, window)
   142	    ents = [entry(p, lifts[p.id], window) for p in posts]
   143	    by = {c: [e for e in ents if e["class"] == c] for c in ("winner", "loser", "mixed", "none", "unavailable")}
   144	    pmap = {p.id: p for p in posts}
   145	    win = shared([pmap[e["post_id"]] for e in by["winner"]])
   146	    los = shared([pmap[e["post_id"]] for e in by["loser"]])
   147	    cons = contrasts(win, los)
   148	    week = iso_week(now)
   149	    exp = experiments.design(cons, now, week=week)
   150	    dq = data_quality(posts)
   151	    cal = calibrate.status(store, posts, lifts, rehearsal=rehearsal)
   152	    changes = propose(win, los, cons, ents, dq, exp)
   153	    facts = {"analyst": VERSION, "week": week, "window": window, "store": "rehearsal" if rehearsal else "live",
   154	             "label": "internal_rehearsal" if rehearsal else "live", "generated_for": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
   155	             "posts": len(posts), "orphans": orphans, "thresholds": {"win_at": lift.WIN_AT, "lose_at": lift.LOSE_AT,
   156	                                                                      "trailing": lift.TRAILING, "min_baseline": lift.MIN_BASELINE},
   157	             "entries": ents, "winners": by["winner"], "losers": by["loser"], "mixed": by["mixed"], "no_call": by["none"],
   158	             "no_lift": by["unavailable"], "shared_winners": win, "shared_losers": los, "contrasts": cons,
   159	             "experiment": exp, "changes": changes, "calibration": cal, "data_quality": dq, "note": NOTE_ORGANIC}
   160	    return facts
   161	
   162	
   163	# ---- markdown -----------------------------------------------------------------------------------
   164	def _lift(v) -> str:
   165	    return f"{v:.2f}" if v is not None else UNAVAILABLE
   166	
   167	
   168	def _views(e: dict) -> str:
   169	    return display("views", e["views"]) if e["views"] is not None else UNAVAILABLE
   170	
   171	
   172	def _cell(v) -> str:
   173	    """A table cell: a pipe or a line break in a value must not break the table."""
   174	    return str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ")
   175	
   176	
   177	def _table(rows: list[dict]) -> list[str]:
   178	    out = ["| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |",
   179	           "|---|---|---|---|---|---|---|---|---|---|"]
   180	    for e in rows:
   181	        t = e["tokens"]
   182	        cells = [e["post_id"], e["platform"], e["label"], _views(e), _lift(e["lift"]["three_sec_hold"]), _lift(e["lift"]["avg_watch_s"]),
   183	                 t["ending_type"] or "-", t["first_frame_type"] or "-", t["hook_type"] or "-", t["length_band"] or "-"]
   184	        out.append("| " + " | ".join(_cell(c) for c in cells) + " |")
   185	    return out
   186	
   187	
   188	def _shared_line(g: dict, who: str) -> str:
   189	    if not g["n"]:
   190	        return f"No {who} this week."

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/learn/cli.py; nl -ba 03-pipelines/learn/verify.py; nl -ba 03-pipelines/measure/verify.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine learn: the Monday review, the dashboard, and the checks on both. See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "learn from the numbers: lift, winners and losers, the Monday review, the weekly dashboard, a SQL spot check"
    10	REH_RIGHTS = "internal_rehearsal: computed from synthetic rehearsal rows; no third-party material, nothing is publishable"
    11	
    12	
    13	def register(parser) -> None:
    14	    sub = parser.add_subparsers(dest="learn_cmd", metavar="<command>")
    15	
    16	    def common(p, out=True):
    17	        p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    18	        if out:
    19	            p.add_argument("--out", help="output folder (default: 07-outputs/acceptance-01/learning with --rehearsal, else 07-outputs/learning/<week>)")
    20	
    21	    p = sub.add_parser("review", help="write monday.md: winners, losers, one experiment with a stop rule, three proposed changes")
    22	    p.add_argument("--rehearsal", action="store_true", help="review the rehearsal posts (the only data before launch)")
    23	    p.add_argument("--no-record", action="store_true", help="do not write the experiments and reviews rows")
    24	    common(p)
    25	    p.set_defaults(func=cmd_review)
    26	
    27	    p = sub.add_parser("dashboard", help="write dashboard.html and dashboard.json (business measures first, rehearsal view labelled)")
    28	    common(p)
    29	    p.set_defaults(func=cmd_dashboard)
    30	
    31	    p = sub.add_parser("spotcheck", help="rebuild engine.sqlite and compare every dashboard figure with its SQL")
    32	    p.add_argument("--no-rebuild", action="store_true")
    33	    common(p)
    34	    p.set_defaults(func=cmd_spot)
    35	
    36	    p = sub.add_parser("verify", help="the H2 checks on the written files (exit 1 on any failure)")
    37	    p.add_argument("--no-spot", action="store_true")
    38	    p.add_argument("--json", action="store_true")
    39	    common(p)
    40	    p.set_defaults(func=cmd_verify)
    41	
    42	    p = sub.add_parser("build", help="review, dashboard and verify in one run, with a manifest and rights file")
    43	    p.add_argument("--rehearsal", action="store_true")
    44	    common(p)
    45	    p.set_defaults(func=cmd_build)
    46	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    47	
    48	
    49	def _now(a) -> datetime:
    50	    if getattr(a, "now", None):
    51	        from measure.windows import parse_ts
    52	        try:
    53	            return parse_ts(a.now)
    54	        except ValueError as e:
    55	            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    56	    return datetime.now(timezone.utc)
    57	
    58	
    59	def _out(a, store, now) -> Path:
    60	    if a.out:
    61	        return Path(a.out).resolve()
    62	    if getattr(a, "rehearsal", True):
    63	        return store.root / "07-outputs" / "acceptance-01" / "learning"
    64	    from learn.review import iso_week
    65	    return store.root / "07-outputs" / "learning" / iso_week(now)
    66	
    67	
    68	def _code_root() -> Path:
    69	    from _lib import paths
    70	    return paths.DEFAULT_ROOT
    71	
    72	
    73	def cmd_review(a) -> int:
    74	    from _lib import runlog
    75	    from _lib.data import default_store
    76	    from learn import review
    77	    store, now = default_store(), _now(a)
    78	    with runlog.run("learn", "review", store=store, rehearsal=a.rehearsal) as h:
    79	        r = review.write(store, _out(a, store, now), rehearsal=a.rehearsal, now=now, source_url="engine:learn.review",
    80	                         rights_note=REH_RIGHTS if a.rehearsal else "derived from the engine's own rows; no third-party material", record=not a.no_record)
    81	    f = r["facts"]
    82	    print(json.dumps({"path": r["path"], "week": f["week"], "label": f["label"], "posts": f["posts"], "winners": len(f["winners"]), "losers": len(f["losers"]),
    83	                      "experiment": f["experiment"]["variable"], "stop_rule": f["experiment"]["stop_rule"], "changes": len(f["changes"]),
    84	                      "calibration": f["calibration"]["line"], "rows": r["rows"], "run": h.run_id}, indent=1))
    85	    return 0
    86	
    87	
    88	def cmd_dashboard(a) -> int:
    89	    from _lib.data import default_store
    90	    from learn import dashboard
    91	    store, now = default_store(), _now(a)
    92	    r = dashboard.build(store, _code_root(), _out(a, store, now), now=now)
    93	    print(json.dumps(r, indent=1))
    94	    return 0
    95	
    96	
    97	def cmd_spot(a) -> int:
    98	    from _lib.data import default_store
    99	    from learn import spotcheck
   100	    store, now = default_store(), _now(a)
   101	    out = _out(a, store, now)
   102	    r = spotcheck.run(store, out, rebuild=not a.no_rebuild)
   103	    (out / "spotcheck.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
   104	    print(json.dumps({k: r[k] for k in ("ok", "figures_checked", "by_kind", "sql_figures_checked", "monday_cells_checked")} | {"mismatches": len(r["mismatches"])}, indent=1))
   105	    for s in r["sample_10"]:
   106	        print(f"  {'MATCH' if s['match'] else 'DIFF '} {s['id']}: page {s['page']}  sql {s['sql']}")
   107	    return 0 if r["ok"] else 1
   108	
   109	
   110	def cmd_verify(a) -> int:
   111	    from _lib.data import default_store
   112	    from learn.verify import run_h2
   113	    store, now = default_store(), _now(a)
   114	    r = run_h2(store, _out(a, store, now), spot=not a.no_spot)
   115	    if a.json:
   116	        print(json.dumps(r, indent=1))
   117	    else:
   118	        for c in r["checks"]:
   119	            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
   120	        print("H2 CMD", "PASS" if r["ok"] else "FAIL", "(the Monday read-through is HUMAN)")
   121	    return 0 if r["ok"] else 1
   122	
   123	
   124	def cmd_build(a) -> int:
   125	    from _lib import manifest as mf, runlog
   126	    from _lib.data import default_store
   127	    from learn import VERSION, dashboard, review
   128	    from learn.verify import run_h2
   129	    from measure.verify import run_h1
   130	    from _lib.atomic import atomic_write_json
   131	    store, now = default_store(), _now(a)
   132	    out = _out(a, store, now)
   133	    rights_note = REH_RIGHTS if a.rehearsal else "derived from the engine's own rows; no third-party material"
   134	    with runlog.run("learn", "build", store=store, rehearsal=a.rehearsal) as h:
   135	        review.write(store, out, rehearsal=a.rehearsal, now=now, source_url="engine:learn.build", rights_note=rights_note)
   136	        dashboard.build(store, _code_root(), out, now=now)
   137	        h2 = run_h2(store, out)
   138	        h1 = run_h1(store, rehearsal=a.rehearsal, now=now)
   139	        (out / "checks").mkdir(exist_ok=True)
   140	        atomic_write_json(out / "checks" / "H1.json", h1)
   141	        atomic_write_json(out / "checks" / "H2.json", h2)
   142	        rights = mf.rights_line(inputs=["data/_rehearsal/metrics.jsonl", "data/_rehearsal/posts.jsonl", "data/_rehearsal/specs.jsonl", "data/_rehearsal/scripts.jsonl"],
   143	                                source="the engine's own rehearsal rows", licence="owned by ZeroSum Solutions", scope="internal review only",
   144	                                ai_disclosure="none: every figure is computed by code; no model wrote a number", internal_rehearsal=a.rehearsal)
   145	        mf.write_rights_json(out / "rights.json", rights)
   146	        mb = mf.ManifestBuilder("learn", out, run_id=h.run_id, rights=rights, internal_rehearsal=a.rehearsal)
   147	        for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json", "spotcheck.json", "rights.json", "checks/H1.json", "checks/H2.json"):
   148	            if (out / n).exists():
   149	                mb.add_output(out / n, "learning-file")
   150	        mb.prompt_versions = {"analyst": VERSION}
   151	        mb.extra = {"h1_ok": h1["ok"], "h2_cmd_ok": h2["ok"], "analyst": VERSION}
   152	        mb.write()
   153	    print(json.dumps({"out": str(out), "H1": h1["ok"], "H2_cmd": h2["ok"], "failed": h1["failed"] + h2["failed"]}, indent=1))
   154	    return 0 if h1["ok"] and h2["ok"] else 1
     1	"""H2 checks: the dashboard and the Monday review (rubric H2, CMD half; the Monday read-through is HUMAN).
     2	
     3	`run_h2(store, out_dir)` is importable so `engine verify H2` (P13) can call it. It reads the files as written, so a
     4	page that was hand-edited or is stale fails here.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	from pathlib import Path
    11	
    12	from _lib.data import Store
    13	
    14	from . import spotcheck
    15	from .dashboard import BRIEF8_FIRST, network_refs
    16	
    17	SECTION_ORDER = ("business", "content", "rehearsal", "production", "checks")
    18	
    19	
    20	def _check(name: str, ok: bool, detail: str) -> dict:
    21	    return {"name": name, "ok": bool(ok), "detail": detail}
    22	
    23	
    24	def _sections(page: str) -> dict[str, str]:
    25	    out = {}
    26	    for m in re.finditer(r'<section id="([a-z]+)">(.*?)</section>', page, re.S):
    27	        out[m.group(1)] = m.group(2)
    28	    return out
    29	
    30	
    31	def run_h2(store: Store | None = None, out_dir=None, *, spot: bool = True, rebuild: bool = True) -> dict:
    32	    from _lib.data import default_store
    33	    store = store or default_store()
    34	    out = Path(out_dir) if out_dir else store.root / "07-outputs" / "acceptance-01" / "learning"
    35	    checks: list[dict] = []
    36	    files = {n: out / n for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json")}
    37	    missing = [n for n, p in files.items() if not p.exists()]
    38	    checks.append(_check("files written", not missing, "dashboard.html, dashboard.json, monday.md and review.facts.json exist" if not missing else "missing: " + ", ".join(missing)))
    39	    if missing:
    40	        return {"id": "H2", "ok": False, "out_dir": str(out), "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}
    41	    page = files["dashboard.html"].read_text(encoding="utf-8")
    42	    doc = json.loads(files["dashboard.json"].read_text(encoding="utf-8"))
    43	    md = files["monday.md"].read_text(encoding="utf-8")
    44	    facts = json.loads(files["review.facts.json"].read_text(encoding="utf-8"))
    45	    secs = _sections(page)
    46	
    47	    # 1 order: business measures lead, asset counts come last
    48	    idx = [page.find(f'<section id="{s}">') for s in SECTION_ORDER]
    49	    ok = all(i >= 0 for i in idx) and idx == sorted(idx)
    50	    first = list(doc.get("business_first") or [])
    51	    first_ok = first == list(BRIEF8_FIRST)
    52	    first_page = re.findall(r'data-figure="([^"]+)"', secs.get("business", ""))
    53	    lead = [x for x in first_page if x in BRIEF8_FIRST]
    54	    checks.append(_check("leads with BRIEF section 8 measures", ok and first_ok and lead[:5] == list(BRIEF8_FIRST[:5]) and "prod_assets" not in first_page,
    55	                         f"section order {[s for _, s in sorted(zip(idx, SECTION_ORDER))]}; first figures on the page: {lead[:5]}; production counts sit after the rehearsal view"))
    56	
    57	    # 2 rehearsal view separate and labelled
    58	    reh = secs.get("rehearsal", "")
    59	    reh_ids = {f["id"] for f in doc["figures"] if f["store"] == "rehearsal"}
    60	    outside = [i for i in re.findall(r'data-figure="([^"]+)"', page.replace(reh, "")) if i in reh_ids]
    61	    checks.append(_check("rehearsal data is a separate labelled view", "internal_rehearsal" in reh and "INTERNAL REHEARSAL" in reh and not outside,
    62	                         f"banner and label present in section 3; rehearsal figures outside it: {len(outside)}"))
    63	
    64	    # 3 no network, no script
    65	    bad = network_refs(page)
    66	    checks.append(_check("page loads nothing from the network", not bad,
    67	                         "no URL, no script tag, no external src, href, action, import or url()" if not bad else f"found {bad[:3]}"))
    68	
    69	    # 4 every json figure is on the page once as a data-figure span
    70	    ids = re.findall(r'data-figure="([^"]+)"', page)
    71	    jids = [f["id"] for f in doc["figures"]]
    72	    dup = {i for i in ids if ids.count(i) > 1}
    73	    checks.append(_check("figure list matches the page", set(ids) == set(jids) and not dup,
    74	                         f"{len(jids)} figures in dashboard.json, {len(set(ids))} distinct on the page; duplicates: {sorted(dup)[:3]}"))
    75	
    76	    # 5 an unavailable figure never shows 0
    77	    zero_na = [f["id"] for f in doc["figures"] if f["kind"] in ("unavailable", "state") and f["display"] != "unavailable"]
    78	    checks.append(_check("unknown figures read unavailable, never 0", not zero_na,
    79	                         f"{doc['figure_counts'].get('unavailable', 0)} unavailable figures all read 'unavailable'" if not zero_na else f"shown as a number: {zero_na[:3]}"))
    80	
    81	    # 6 monday.md structure
    82	    win_h, lose_h = re.search(r"^## Winners \((\d+)\)", md, re.M), re.search(r"^## Losers \((\d+)\)", md, re.M)
    83	    n_win, n_lose = (int(win_h.group(1)) if win_h else -1), (int(lose_h.group(1)) if lose_h else -1)
    84	    sw, sl = facts["shared_winners"], facts["shared_losers"]
    85	    shared_ok = (n_win > 0 and bool(sw["all"] or sw["most"]) and "Shared by every winner" in md) and (n_lose > 0 and bool(sl["all"] or sl["most"]) and "Shared by every loser" in md)
    86	    checks.append(_check("monday.md has winners and losers with shared spec fields", shared_ok,
    87	                         f"{n_win} winners share {sw['all'] or sw['most']}; {n_lose} losers share {sl['all'] or sl['most']}"))
    88	    exp_sec = md.split("## One experiment", 1)[1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    89	    stops = re.findall(r"\*\*Stop rule:\*\* (.+)", exp_sec)
    90	    vars_ = re.findall(r"\*\*Variable:\*\*", exp_sec)
    91	    checks.append(_check("one experiment with a stop rule", len(vars_) == 1 and len(stops) == 1 and len(stops[0]) > 30,
    92	                         f"{len(vars_)} experiment; stop rule: {stops[0] if stops else 'none'}"))
    93	    ch_sec = md.split("## Three proposed changes", 1)[1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    94	    nums = re.findall(r"^(\d+)\. ", ch_sec, re.M)
    95	    checks.append(_check("three proposed changes", nums == ["1", "2", "3"] and len(facts["changes"]) == 3, f"{len(nums)} numbered changes in monday.md, {len(facts['changes'])} in the facts"))
    96	    below = facts["calibration"]["tuned"] is False
    97	    checks.append(_check('"not tuned" below 30 posts', "not tuned" in md and below,
    98	                         facts["calibration"]["line"]))
    99	
   100	    # 7 the review is recorded for a person to decide, not applied
   101	    exps = [e for e in store.current("experiments", rehearsal=facts["store"] == "rehearsal") if e.get("week") == facts["week"]]
   102	    revs = [r for r in store.current("reviews", rehearsal=facts["store"] == "rehearsal") if r.get("kind") == "monday" and r.get("week") == facts["week"]]
   103	    checks.append(_check("experiment and review rows stored, nothing applied", len(exps) >= 1 and len(revs) >= 1 and all(e["status"] == "proposed" for e in exps),
   104	                         f"{len(exps)} experiment row(s) status {sorted({e['status'] for e in exps})}; {len(revs)} review row(s), decided_by {[r.get('decided_by') for r in revs]}"))
   105	
   106	    # 8 spot check against SQL
   107	    if spot:
   108	        sc = spotcheck.run(store, out, rebuild=rebuild)
   109	        (out / "spotcheck.json").write_text(json.dumps(sc, indent=1) + "\n", encoding="utf-8")
   110	        checks.append(_check("figures match the SQL (10-figure spot check plus all)", sc["ok"],
   111	                             f"{sc['figures_checked']} page figures checked ({sc['by_kind']}), {sc['monday_cells_checked']} monday.md cells; mismatches: {len(sc['mismatches'])}; sample of 10 all match: {all(s['match'] for s in sc['sample_10'])}"))
   112	    failed = [c["name"] for c in checks if not c["ok"]]
   113	    return {"id": "H2", "ok": not failed, "out_dir": str(out), "checks": checks, "failed": failed,
   114	            "human": "Monday read-through: a person reads monday.md and says whether the winners and losers make sense; see human-H2.md"}
     1	"""H1 checks: the measure pipeline's own proof. `engine verify H1` (P13) imports `run_h1`.
     2	
     3	Every check recomputes from the stored rows. Nothing here trusts a flag the importer wrote, except where a
     4	flag is the thing being checked (the `disputed` mark must be on both rows of a conflict).
     5	"""
     6	from __future__ import annotations
     7	
     8	from datetime import datetime, timezone
     9	
    10	from _lib.data import Store
    11	
    12	from .definitions import METRIC_NAMES, METRICS, WINDOWS
    13	from .store import is_missed
    14	from .windows import age_hours, classify, closed_windows, parse_ts
    15	
    16	MIN_POSTS = 10
    17	
    18	
    19	def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    20	    return {"name": name, "ok": bool(ok), "detail": detail, **extra}
    21	
    22	
    23	def check_joins(store: Store, rehearsal: bool) -> dict:
    24	    """Every post joins to a spec and its script; every metric row joins to a post. An orphan fails."""
    25	    posts = store.current("posts", rehearsal=rehearsal)
    26	    specs = store.current("specs", rehearsal=rehearsal)
    27	    scripts = {s["id"] for s in store.current("scripts", rehearsal=rehearsal)}
    28	    if rehearsal is False:
    29	        scripts |= {s["id"] for s in store.current("scripts", rehearsal=False)}
    30	    spec_by_post = {s.get("post_id"): s for s in specs if s.get("post_id")}
    31	    pids = {p["id"] for p in posts}
    32	    bad = []
    33	    for p in posts:
    34	        sp = spec_by_post.get(p["id"])
    35	        if sp is None:
    36	            bad.append(f"post {p['id']} has no spec (orphan post)")
    37	        elif not sp.get("script_id") or sp["script_id"] not in scripts:
    38	            bad.append(f"post {p['id']}: its spec {sp['id']} names no known script")
    39	        elif p.get("script_id") and p["script_id"] != sp["script_id"]:
    40	            bad.append(f"post {p['id']}: post.script_id and spec.script_id disagree")
    41	    for m in store.current("metrics", rehearsal=rehearsal):
    42	        if m["post_id"] not in pids:
    43	            bad.append(f"metrics row {m['id']} names post {m['post_id']}, which does not exist (orphan metric)")
    44	    return _c("posts join to their spec and script; no orphan post or metric", not bad,
    45	              f"{len(posts)} posts, {len(specs)} specs; " + ("every post joins" if not bad else "; ".join(bad[:5])),
    46	              problems=bad)
    47	
    48	
    49	def check_coverage(store: Store, rehearsal: bool, min_posts: int = MIN_POSTS, *, demo: bool | None = None) -> dict:
    50	    """The replay must hold `min_posts` posts with three snapshots. A live store reports its count and is not held to the replay size."""
    51	    demo = rehearsal if demo is None else demo
    52	    full = set()
    53	    by: dict[str, set] = {}
    54	    for m in store.current("metrics", rehearsal=rehearsal):
    55	        if m.get("window") and not is_missed(m):
    56	            by.setdefault(m["post_id"], set()).add(m["window"])
    57	    # a "snapshot" is a row for the window: a real read or an explicit missed row; 'three snapshots' needs all three
    58	    rows: dict[str, set] = {}
    59	    for m in store.current("metrics", rehearsal=rehearsal):
    60	        if m.get("window"):
    61	            rows.setdefault(m["post_id"], set()).add(m["window"])
    62	    full = {p for p, w in rows.items() if w >= set(WINDOWS)}
    63	    real3 = {p for p, w in by.items() if w >= set(WINDOWS)}
    64	    return _c(f"at least {min_posts} posts with three snapshots (24h, 48h, 7d)", (not demo or (len(full) >= min_posts and len(real3) >= min_posts)),
    65	              f"{len(full)} posts hold three snapshot rows; {len(real3)} of them have three real reads",
    66	              posts_with_three_rows=len(full), posts_with_three_real_reads=len(real3))
    67	
    68	
    69	def check_metric_fields(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    70	    """Every metric that holds a value also holds numerator, denominator, source, timezone and window. The replay must hold some."""
    71	    demo = rehearsal if demo is None else demo
    72	    bad, cells = [], 0
    73	    for m in store.current("metrics", rehearsal=rehearsal):
    74	        d = m.get("data") or {}
    75	        if is_missed(m):
    76	            if any(m.get(k) is not None for k in METRIC_NAMES):
    77	                bad.append(f"{m['id']}: a missed-window row holds a value")
    78	            if not d.get("reason"):
    79	                bad.append(f"{m['id']}: a missed-window row has no reason")
    80	            continue
    81	        meta, nums, dens = d.get("metric_meta") or {}, m.get("numerators") or {}, m.get("denominators") or {}
    82	        for k in METRIC_NAMES:
    83	            v = m.get(k)
    84	            if v is None:
    85	                if (meta.get(k) or {}).get("status") != "unavailable" or not (meta.get(k) or {}).get("reason"):
    86	                    bad.append(f"{m['id']}.{k}: null but not marked unavailable with a reason")
    87	                if k in nums or k in dens:
    88	                    bad.append(f"{m['id']}.{k}: unavailable but holds a numerator or denominator")
    89	                continue
    90	            cells += 1
    91	            mt = meta.get(k) or {}
    92	            for need, got in (("numerator", nums.get(k)), ("denominator", dens.get(k)), ("source", mt.get("source")),
    93	                              ("timezone", mt.get("timezone")), ("native_window", mt.get("native_window"))):
    94	                if got is None or got == "":
    95	                    bad.append(f"{m['id']}.{k}: no {need}")
    96	            if m.get("window") and mt.get("window") != m.get("window"):
    97	                bad.append(f"{m['id']}.{k}: metric window {mt.get('window')!r} != row window {m.get('window')!r}")
    98	            if mt.get("status") != "ok":
    99	                bad.append(f"{m['id']}.{k}: holds a value but is not marked ok")
   100	            n, de = nums.get(k), dens.get(k)
   101	            if isinstance(n, (int, float)) and isinstance(de, (int, float)) and de:
   102	                kind = METRICS[k].kind
   103	                if kind == "count" and n != v:
   104	                    bad.append(f"{m['id']}.{k}: count {v} != numerator {n}")
   105	                if kind == "ratio" and abs(n / de - v) > 1.0 / de + 1e-6:
   106	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   107	                if kind == "mean" and abs(n / de - v) > 0.01:
   108	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   109	            elif de == 0:
   110	                bad.append(f"{m['id']}.{k}: denominator is zero")
   111	    return _c("every metric holds numerator, denominator, source, timezone and window", (cells > 0 or not demo) and not bad,
   112	              f"{cells} metric values checked" + ("" if not bad else "; " + "; ".join(bad[:5])), problems=bad, cells=cells)
   113	
   114	
   115	def check_unavailable(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   116	    """A missing metric is null and says so; never zero. Counts how many show 'unavailable'.
   117	    `demo` (default: the rehearsal store) also requires that the replay shows at least one unavailable cell; live data
   118	    need not contain one."""
   119	    demo = rehearsal if demo is None else demo
   120	    n_un, zeros = 0, []
   121	    for m in store.current("metrics", rehearsal=rehearsal):
   122	        meta = (m.get("data") or {}).get("metric_meta") or {}
   123	        for k in METRIC_NAMES:
   124	            if is_missed(m):
   125	                continue
   126	            if m.get(k) is None:
   127	                n_un += 1
   128	            elif m[k] == 0 and (meta.get(k) or {}).get("status") != "ok":
   129	                zeros.append(f"{m['id']}.{k}")
   130	    return _c("a missing metric is 'unavailable', never zero", (n_un > 0 or not demo) and not zeros,
   131	              f"{n_un} unavailable cells in read rows; zeros standing in for a missing read: {len(zeros)}", unavailable=n_un, zeros=zeros)
   132	
   133	
   134	def check_windows(store: Store, rehearsal: bool, now: datetime | None = None, *, demo: bool | None = None) -> dict:
   135	    """The window of every row follows from its age; a late read never sits in a window; a closed window with no read has a missed row."""
   136	    demo = rehearsal if demo is None else demo
   137	    now = now or datetime.now(timezone.utc)
   138	    posts = {p["id"]: p for p in store.current("posts", rehearsal=rehearsal) if p.get("posted_at")}
   139	    rows = store.current("metrics", rehearsal=rehearsal)
   140	    bad, strays, filled = [], 0, {}
   141	    for m in rows:
   142	        p = posts.get(m["post_id"])
   143	        if p is None or is_missed(m):
   144	            continue
   145	        try:
   146	            age = age_hours(p["posted_at"], m["captured_at"])
   147	        except (ValueError, TypeError, AttributeError):
   148	            bad.append(f"{m['id']}: the post time or the read time is not a timezone-aware ISO time")
   149	            continue
   150	        w = classify(age)
   151	        if (m.get("window") or None) != w:
   152	            bad.append(f"{m['id']}: read at {age:.1f}h is in window {w!r} but the row says {m.get('window')!r}")
   153	        if m.get("window") is None:
   154	            strays += 1
   155	        else:
   156	            filled[(m["post_id"], m["window"])] = True
   157	    for pid, p in posts.items():
   158	        try:
   159	            closed = closed_windows(p["posted_at"], now)
   160	        except (ValueError, TypeError, AttributeError):
   161	            bad.append(f"post {pid}: the publication time {p['posted_at']!r} is not a timezone-aware ISO time")
   162	            continue
   163	        for w in closed:
   164	            if not filled.get((pid, w)) and not any(r["post_id"] == pid and r.get("window") == w and is_missed(r) for r in rows):
   165	                bad.append(f"post {pid}: window {w} is over, holds no read and has no missed row")
   166	    missed = sum(1 for r in rows if is_missed(r))
   167	    return _c("a late first read does not fill a missed window", not bad and (not demo or (strays >= 1 and missed >= 1)),
   168	              f"{strays} late reads kept with no window, {missed} missed-window rows; " + ("windows follow the age of every read" if not bad else "; ".join(bad[:4])),
   169	              problems=bad, strays=strays, missed=missed)
   170	
   171	
   172	def check_dedupe_and_conflicts(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   173	    demo = rehearsal if demo is None else demo
   174	    rows = [m for m in store.current("metrics", rehearsal=rehearsal) if m.get("window") and not is_missed(m)]
   175	    seen: dict[tuple, str] = {}
   176	    dups = []
   177	    groups: dict[tuple, list[dict]] = {}
   178	    for m in rows:
   179	        sig = (m["post_id"], m["window"], m["source"], tuple(m.get(k) for k in METRIC_NAMES))
   180	        if sig in seen:
   181	            dups.append(f"{m['id']} repeats {seen[sig]}")
   182	        seen[sig] = m["id"]
   183	        groups.setdefault((m["post_id"], m["window"]), []).append(m)
   184	    conflicts, unflagged = 0, []
   185	    for g, rs in groups.items():
   186	        if len(rs) < 2:
   187	            continue
   188	        differ = any(a.get(k) is not None and b.get(k) is not None and a[k] != b[k]
   189	                     for i, a in enumerate(rs) for b in rs[i + 1:] for k in METRIC_NAMES)
   190	        if differ:
   191	            conflicts += 1
   192	            unflagged += [r["id"] for r in rs if not (r.get("data") or {}).get("disputed")]
   193	    return _c("duplicate imports dedupe; conflicting readings both stay, both marked disputed",
   194	              not dups and not unflagged and (conflicts >= 1 or not demo),
   195	              f"exact repeats left in the store: {len(dups)}; conflicting groups: {conflicts}, all rows marked disputed: {not unflagged}",
   196	              repeats=dups, conflict_groups=conflicts, unflagged=unflagged)
   197	
   198	
   199	def check_hold_provenance(store: Store, rehearsal: bool) -> dict:
   200	    """3-second hold comes from a hold field only; never from average watch time."""
   201	    ok_fields = set(METRICS["three_sec_hold"].fields)
   202	    bad, n = [], 0
   203	    for m in store.current("metrics", rehearsal=rehearsal):
   204	        if is_missed(m) or m.get("three_sec_hold") is None:
   205	            continue
   206	        n += 1
   207	        f = (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("field")
   208	        if f not in ok_fields:
   209	            bad.append(f"{m['id']}: hold filled from {f!r}")
   210	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics"):
   211	            bad.append(f"{m['id']}: {m['source']} has no hold field yet holds a hold")
   212	    return _c("hold is never inferred from average watch", not bad, f"{n} hold values, each from a hold field" if not bad else "; ".join(bad[:4]),
   213	              problems=bad)
   214	
   215	
   216	def run_h1(store: Store | None = None, *, rehearsal: bool = True, now: datetime | None = None) -> dict:
   217	    """The H1 report. `rehearsal=True` checks the replay data (the only data before launch)."""
   218	    store = store or Store()
   219	    if now is None:                       # the replay's own clock: every window of every post is over
   220	        now = parse_ts("2026-11-19T12:00:00Z") if rehearsal else datetime.now(timezone.utc)
   221	    checks = [check_joins(store, rehearsal), check_coverage(store, rehearsal), check_metric_fields(store, rehearsal),
   222	              check_unavailable(store, rehearsal), check_windows(store, rehearsal, now),
   223	              check_dedupe_and_conflicts(store, rehearsal), check_hold_provenance(store, rehearsal)]
   224	    try:
   225	        from learn import lift
   226	        checks.append(lift.seeded_check())
   227	    except ImportError as e:             # learn is a sibling package; its absence is a failure, not a skip
   228	        checks.append(_c("lift normalisation equals a hand calculation", False, f"learn.lift not importable: {e}"))
   229	    return {"id": "H1", "ok": all(c["ok"] for c in checks), "store": "rehearsal" if rehearsal else "live",
   230	            "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/learn/dashboard.py | sed -n '1,210p'; nl -ba 03-pipelines/learn/spotcheck.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""dashboard.html and dashboard.json (rubric H2).
     2	
     3	Order is fixed by BRIEF section 8: paid pilots, accepted work, cash collected, booked calls and citations on the 20
     4	target prompts come first; content learning from live posts second; the rehearsal view third, in its own labelled
     5	box; production counts (capacity, not success) last. A figure that is not known reads "unavailable", never 0.
     6	
     7	Each figure is computed here in Python from the JSONL rows. `dashboard.json` carries the SQL that gives the same
     8	number on `data/engine.sqlite`, and `spotcheck.py` runs that SQL against the page, so the two paths must agree.
     9	"""
    10	from __future__ import annotations
    11	
    12	import base64
    13	import html
    14	import json
    15	import re
    16	from datetime import datetime
    17	from pathlib import Path
    18	
    19	from _lib.data import Store
    20	from measure import business, store as mstore
    21	from measure.definitions import UNAVAILABLE
    22	
    23	from . import VERSION, review
    24	from .join import JPost, join_posts
    25	
    26	TARGET_PROMPTS = 20
    27	CITE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")
    28	PLATFORMS = ("instagram", "tiktok", "youtube")
    29	# BRIEF section 8, in the order the page must lead with: paid pilots, accepted work, cash, booked calls, citations.
    30	BRIEF8_FIRST = ("biz_paid_pilots", "biz_accepted_work", "biz_cash_collected_usd", "biz_booked_calls", "cite_prompts_cited")
    31	
    32	
    33	def network_refs(page: str) -> list[str]:
    34	    """Everything in the page that could load or send something: a URL, a script tag, a src/href/action that is not an
    35	    in-page anchor or a data: URI, an @import, a url() that is not a data: URI, a meta refresh or a form."""
    36	    p = page.replace("http://www.w3.org/2000/svg", "")
    37	    out = [m for m in re.findall(r"https?://[^\s\"')<>]+", p)]
    38	    out += re.findall(r"<script\b", p, re.I)
    39	    out += re.findall(r"<(?:iframe|object|embed|link|form|base)\b", p, re.I)
    40	    out += [f"{a}={v}" for a, v in re.findall(r"\b(src|href|action|srcset|poster|formaction)\s*=\s*[\"']?([^\s\"'>]*)", p, re.I)
    41	            if not (v.startswith("#") or v.lower().startswith("data:") or v == "")]
    42	    out += re.findall(r"@import\b[^;]*", p, re.I)
    43	    out += [f"url({v})" for v in re.findall(r"url\(\s*[\"']?([^)\"']*)", p, re.I) if not v.strip().lower().startswith("data:")]
    44	    out += re.findall(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh[^>]*>", p, re.I)
    45	    return out
    46	
    47	
    48	def _q(v: str) -> str:
    49	    """A value placed in a single-quoted SQL literal in dashboard.json."""
    50	    return str(v).replace("'", "''")
    51	
    52	# the rehearsal tables, minus rows a later row supersedes (the live_ views do this for live rows only)
    53	CTE = ("WITH reh_m AS (SELECT * FROM metrics WHERE rehearsal=1 AND id NOT IN (SELECT supersedes FROM metrics WHERE rehearsal=1 AND supersedes IS NOT NULL)), "
    54	       "reh_p AS (SELECT * FROM posts WHERE rehearsal=1 AND id NOT IN (SELECT supersedes FROM posts WHERE rehearsal=1 AND supersedes IS NOT NULL)) ")
    55	OKROW = "json_extract(m.data,'$.status')='ok'"
    56	NOTDISP = "COALESCE(json_extract(m.data,'$.disputed'),0)=0"
    57	LATEST_CITE = ("WITH latest AS (SELECT engine, prompt_id, MAX(observed_at) AS m FROM live_aeo_checks WHERE engine<>'site-check' AND status='ok' "
    58	               "AND CAST(prompt_id AS INTEGER) BETWEEN 1 AND 20 GROUP BY engine, prompt_id), "
    59	               "cur AS (SELECT a.* FROM live_aeo_checks a JOIN latest l ON a.engine=l.engine AND a.prompt_id=l.prompt_id AND a.observed_at=l.m WHERE a.status='ok') ")
    60	
    61	
    62	def fmt(v, kind: str) -> str:
    63	    if v is None:
    64	        return UNAVAILABLE
    65	    if kind == "int":
    66	        return f"{int(round(v)):,}"
    67	    if kind == "f3":
    68	        return f"{v:.3f}"
    69	    if kind == "f2":
    70	        return f"{v:.2f}"
    71	    if kind == "usd":
    72	        return f"${v:,.0f}"
    73	    return str(v)
    74	
    75	
    76	class Figs:
    77	    def __init__(self):
    78	        self.items: list[dict] = []
    79	        self.by_id: dict[str, dict] = {}
    80	
    81	    def add(self, id: str, label: str, section: str, value, fmt_kind: str = "int", *, kind: str = "sql", sql: str | None = None,
    82	            store: str = "live", note: str | None = None, check: dict | None = None) -> str:
    83	        f = {"id": id, "label": label, "section": section, "value": value, "fmt": fmt_kind, "kind": kind if value is not None or kind != "sql" else "sql",
    84	             "display": fmt(value, fmt_kind), "sql": sql, "store": store, "note": note, "check": check}
    85	        if id in self.by_id:
    86	            raise ValueError(f"duplicate figure id {id}")
    87	        self.items.append(f)
    88	        self.by_id[id] = f
    89	        return self.span(id)
    90	
    91	    def span(self, id: str, cls: str = "") -> str:
    92	        f = self.by_id[id]
    93	        v = "unavailable" if f["value"] is None else (repr(round(f["value"], 6)) if isinstance(f["value"], float) else str(f["value"]))
    94	        klass = "fig" + (" fig-na" if f["value"] is None else "") + (f" {cls}" if cls else "")
    95	        return (f'<span class="{klass}" data-figure="{html.escape(id, True)}" data-value="{html.escape(v, True)}" '
    96	                f'data-kind="{f["kind"]}">{html.escape(f["display"])}</span>')
    97	
    98	
    99	def _font_css(root: Path) -> str:
   100	    fonts = root / "05-brand" / "fonts"
   101	    out = []
   102	    for fam, f, style, weight in (("Inter", "Inter.woff2", "normal", "100 900"), ("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
   103	                                  ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700")):
   104	        b = base64.b64encode((fonts / f).read_bytes()).decode()
   105	        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};font-display:swap;'
   106	                   f'src:url(data:font/woff2;base64,{b}) format("woff2")}}')
   107	    return "\n".join(out)
   108	
   109	
   110	# ---- figure collection -----------------------------------------------------------------------------
   111	def _citations(store: Store) -> dict:
   112	    """Independent Python path for the citation figures: latest ok observation per (engine, prompt), prompts 1 to 20."""
   113	    rows = store.current("aeo_checks", rehearsal=False)
   114	    latest: dict[tuple, dict] = {}
   115	    for r in rows:
   116	        pid = str(r["prompt_id"])
   117	        if r["engine"] == "site-check" or r["status"] != "ok" or not pid.isdigit() or not 1 <= int(pid) <= TARGET_PROMPTS:
   118	            continue
   119	        k = (r["engine"], pid)
   120	        if k not in latest or r["observed_at"] > latest[k]["observed_at"]:
   121	            latest[k] = r
   122	    engines = sorted({e for e, _ in latest} | set(CITE_ENGINES))
   123	    per = {}
   124	    for e in engines:
   125	        got = [r for (en, _), r in latest.items() if en == e]
   126	        per[e] = {"observed": len(got), "cited": sum(1 for r in got if (r.get("data") or {}).get("citation") is True)}
   127	    cited_prompts = {pid for (e, pid), r in latest.items() if (r.get("data") or {}).get("citation") is True}
   128	    observed_prompts = {pid for (_, pid) in latest}
   129	    return {"per": per, "cited_prompts": len(cited_prompts), "observed_prompts": len(observed_prompts)}
   130	
   131	
   132	def collect(store: Store, root: Path, now: datetime) -> tuple[Figs, dict]:
   133	    F = Figs()
   134	    biz = business.load(store.root)   # data/business_export.json lives next to the data it describes
   135	    cit = _citations(store)
   136	    reh_m = store.current("metrics", rehearsal=True)
   137	    reh_p = store.current("posts", rehearsal=True)
   138	    plat = {p["id"]: p["platform"] for p in reh_p}
   139	    spans: dict[str, str] = {}
   140	
   141	    # 1 business measures -----------------------------------------------------------------------------
   142	    for key, label, kind in business.FIELDS:
   143	        v = biz["values"][key]
   144	        spans[key] = F.add(f"biz_{key}", label, "business", v, "usd" if kind == "usd" else "int",
   145	                           kind="export" if v is not None else "unavailable", store="export",
   146	                           check={"type": "export_field", "field": key},
   147	                           note=None if v is not None else (biz["problems"][0] if biz["problems"] else "the export does not hold this field"))
   148	    for a in business.ATTRIBUTION:
   149	        spans[f"attr_{a}"] = F.add(f"biz_attr_{a}", f"Attribution: {a.replace('_', ' ')}", "business", biz["attribution"][a], "int",
   150	                                   kind="export" if biz["attribution"][a] is not None else "unavailable", store="export",
   151	                                   check={"type": "export_attr", "field": a})
   152	    spans["cite"] = F.add("cite_prompts_cited", f"Target prompts with a citation of our site (of {TARGET_PROMPTS})", "business", cit["cited_prompts"], "int",
   153	                          sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur WHERE json_extract(data,'$.citation')=1")
   154	    spans["cite_obs"] = F.add("cite_prompts_observed", f"Target prompts observed in at least one engine (of {TARGET_PROMPTS})", "business", cit["observed_prompts"], "int",
   155	                              sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur")
   156	    for e, d in cit["per"].items():
   157	        spans[f"cite_obs_{e}"] = F.add(f"cite_{e}_observed", f"{e}: prompts observed", "business", d["observed"], "int",
   158	                                       sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'")
   159	        if d["observed"]:
   160	            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", d["cited"], "int",
   161	                                           sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}' AND json_extract(data,'$.citation')=1")
   162	        else:
   163	            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", None, "int", kind="unavailable",
   164	                                           check={"type": "sql_zero", "sql": LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'"},
   165	                                           note="not observed: this is not a score of 0")
   166	
   167	    # 2 content learning (live) -----------------------------------------------------------------------
   168	    spans["live_posts"] = F.add("live_posts", "Posts published", "content", len(store.current("posts", rehearsal=False)), "int", sql="SELECT COUNT(*) FROM live_posts")
   169	    spans["live_metrics"] = F.add("live_metric_rows", "Metric rows read", "content", len(store.current("metrics", rehearsal=False)), "int", sql="SELECT COUNT(*) FROM live_metrics")
   170	
   171	    # 3 rehearsal view ---------------------------------------------------------------------------------
   172	    def rc(id, label, value, where, note=None):
   173	        spans[id] = F.add(id, label, "rehearsal", value, "int", store="rehearsal", note=note,
   174	                          sql=CTE + f"SELECT COUNT(*) FROM reh_m m WHERE {where}")
   175	    rc("reh_reads", "In-window reads stored", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok"), OKROW)
   176	    rc("reh_stray", "Late or early reads kept outside every window", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "stray"),
   177	       "json_extract(m.data,'$.status')='stray'")
   178	    rc("reh_missed", "Windows closed with no read", sum(1 for r in reh_m if mstore.is_missed(r)), "m.source='missed_window'")
   179	    rc("reh_disputed", "Readings in a disputed window", sum(1 for r in reh_m if (r.get("data") or {}).get("disputed")),
   180	       "COALESCE(json_extract(m.data,'$.disputed'),0)=1")
   181	    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
   182	       f"{OKROW} AND m.three_sec_hold IS NULL")
   183	    rc("reh_watch_na", "Reads with no average watch time (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("avg_watch_s") is None),
   184	       f"{OKROW} AND m.avg_watch_s IS NULL")
   185	    spans["reh_posts"] = F.add("reh_posts", "Rehearsal posts", "rehearsal", len(reh_p), "int", store="rehearsal",
   186	                               sql=CTE + "SELECT COUNT(*) FROM reh_p")
   187	    for pl in PLATFORMS:
   188	        vals = [r["views"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
   189	                and r.get("window") == "7d" and r.get("views") is not None and plat.get(r["post_id"]) == pl]
   190	        spans[f"reh_views_{pl}"] = F.add(f"reh_views7d_{pl}", f"{pl}: views at 7d, all posts", "rehearsal", sum(vals) if vals else None, "int", store="rehearsal",
   191	                                         sql=CTE + f"SELECT SUM(m.views) FROM reh_m m JOIN reh_p p ON p.id=m.post_id WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='{pl}'")
   192	    hv = [r["three_sec_hold"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
   193	          and r.get("window") == "7d" and r.get("three_sec_hold") is not None and plat.get(r["post_id"]) == "instagram"]
   194	    spans["reh_hold_ig"] = F.add("reh_hold7d_instagram_mean", "instagram: mean 3-second hold at 7d", "rehearsal", sum(hv) / len(hv) if hv else None, "f3", store="rehearsal",
   195	                                 sql=CTE + f"SELECT AVG(m.three_sec_hold) FROM reh_m m JOIN reh_p p ON p.id=m.post_id WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='instagram'")
   196	
   197	    # 4 production counts -------------------------------------------------------------------------------
   198	    for t, label in (("scripts", "Scripts written"), ("renders", "Renders"), ("assets", "Assets in the register"), ("judgements", "Judge panel rows")):
   199	        spans[f"prod_{t}"] = F.add(f"prod_{t}", label, "production", len(store.current(t, rehearsal=False)), "int", sql=f"SELECT COUNT(*) FROM live_{t}")
   200	    return F, {"spans": spans, "business": biz, "citations": cit}
   201	
   202	
   203	# ---- html ---------------------------------------------------------------------------------------------
   204	def _e(s) -> str:
   205	    return html.escape(str(s))
   206	
   207	
   208	def tile(label: str, span: str, *, na: bool, why: str, src: str, wide: bool = False, unit: str = "") -> str:
   209	    return (f'<div class="tile{" na" if na else ""}{" wide" if wide else ""}"><div class="k">{_e(label)}</div>'
   210	            f'<div class="big">{span}{f" <small>{_e(unit)}</small>" if unit and not na else ""}</div>'
     1	"""Spot check (rubric H2): every figure on dashboard.html must equal the SQL answer on data/engine.sqlite.
     2	
     3	The page is computed in Python from the JSONL rows. This module takes the page as written, rebuilds the SQLite
     4	index from the JSONL, runs the SQL each figure carries and compares. Lift is derived, so it is recomputed here
     5	a second time from the SQLite rows with its own code (same rule, written again: median of the trailing 10
     6	comparable earlier posts, at least 3). `monday.md` per-post 7d views are checked the same way.
     7	
     8	The report holds all results and a deterministic sample of 10 SQL figures (ordered by a hash of the id and a fixed seed).
     9	"""
    10	from __future__ import annotations
    11	
    12	import hashlib
    13	import html as htmllib
    14	import json
    15	import re
    16	import sqlite3
    17	import statistics
    18	from datetime import datetime
    19	from pathlib import Path
    20	
    21	from _lib import db
    22	from _lib.data import Store
    23	
    24	from .dashboard import CTE, OKROW, NOTDISP, fmt
    25	
    26	SEED = "zab68-h2"
    27	SAMPLE = 10
    28	FIG = re.compile(r'<span class="([^"]*)" data-figure="([^"]+)" data-value="([^"]*)" data-kind="([^"]*)">(.*?)</span>', re.S)
    29	
    30	
    31	def page_figures(page: str) -> dict[str, dict]:
    32	    out = {}
    33	    for cls, fid, val, kind, text in FIG.findall(page):
    34	        out[htmllib.unescape(fid)] = {"value": htmllib.unescape(val), "kind": kind, "text": htmllib.unescape(text), "cls": cls}
    35	    return out
    36	
    37	
    38	def _num(s):
    39	    if s == "unavailable" or s is None:
    40	        return None
    41	    return float(s)
    42	
    43	
    44	def _same(a, b) -> bool:
    45	    if a is None or b is None:
    46	        return a is None and b is None
    47	    return abs(float(a) - float(b)) <= 1e-6 * max(1.0, abs(float(a)))
    48	
    49	
    50	def _band(length_s):
    51	    if length_s is None:
    52	        return None
    53	    return "under-15s" if length_s < 15 else "15-45s" if length_s < 45 else "45-75s" if length_s < 75 else "75s-plus"
    54	
    55	
    56	def sql_lifts(con: sqlite3.Connection, window: str = "7d") -> dict[str, dict]:
    57	    """Lift per post and metric recomputed from SQLite rows only."""
    58	    con.row_factory = sqlite3.Row
    59	    posts = [dict(r) for r in con.execute(CTE + "SELECT id, platform, posted_at, script_id FROM reh_p ORDER BY posted_at, id")]
    60	    specs = {r["post_id"]: dict(r) for r in con.execute(
    61	        "SELECT post_id, script_id, length_s, data FROM specs WHERE rehearsal=1 AND post_id IS NOT NULL AND id NOT IN "
    62	        "(SELECT supersedes FROM specs WHERE rehearsal=1 AND supersedes IS NOT NULL)")}
    63	    scripts = {r["id"]: json.loads(r["data"] or "{}") for r in con.execute("SELECT id, data FROM scripts WHERE rehearsal=1")}
    64	    vals: dict[tuple[str, str], float | None] = {}
    65	    for m in ("three_sec_hold", "avg_watch_s"):
    66	        for r in con.execute(CTE + f"SELECT m.post_id, m.{m} AS v FROM reh_m m WHERE m.window=? AND {OKROW} AND {NOTDISP}", (window,)):
    67	            vals[(r["post_id"], m)] = r["v"]
    68	    info = {}
    69	    for p in posts:
    70	        sp = specs.get(p["id"])
    71	        if not sp:
    72	            continue
    73	        fmt_ = (json.loads(sp["data"] or "{}")).get("format") or (scripts.get(sp["script_id"]) or {}).get("format")
    74	        info[p["id"]] = {"platform": p["platform"], "format": fmt_, "band": _band(sp["length_s"]),
    75	                         "t": datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")), "at": p["posted_at"]}
    76	    out: dict[str, dict] = {}
    77	    for pid, a in info.items():
    78	        per = {}
    79	        for m in ("three_sec_hold", "avg_watch_s"):
    80	            v = vals.get((pid, m))
    81	            if v is None:
    82	                per[m] = None
    83	                continue
    84	            prior = sorted((o for o, b in info.items() if o != pid and b["t"] < a["t"] and b["platform"] == a["platform"]
    85	                            and b["format"] == a["format"] and b["band"] == a["band"] and a["format"] and a["band"]),
    86	                           key=lambda o: (info[o]["at"], o))
    87	            base = [vals[(o, m)] for o in prior if vals.get((o, m)) is not None][-10:]
    88	            per[m] = (v / statistics.median(base)) if len(base) >= 3 and statistics.median(base) > 0 else None
    89	        out[pid] = per
    90	    return out
    91	
    92	
    93	def _class(per: dict, win=1.5, lose=0.6) -> str:
    94	    got = [x for x in per.values() if x is not None]
    95	    if not got:
    96	        return "unavailable"
    97	    w, l = any(x >= win for x in got), any(x <= lose for x in got)
    98	    return "mixed" if w and l else "winner" if w else "loser" if l else "none"
    99	
   100	
   101	def _monday_views(text: str) -> dict[str, str]:
   102	    out = {}
   103	    for line in text.splitlines():
   104	        cells = [c.strip() for c in line.strip().strip("|").split("|")]
   105	        if len(cells) >= 5 and cells[0].startswith("pst_"):
   106	            out[cells[0]] = cells[3]
   107	    return out
   108	
   109	
   110	def run(store: Store, out_dir: Path, *, rebuild: bool = True) -> dict:
   111	    out_dir = Path(out_dir)
   112	    page = (out_dir / "dashboard.html").read_text(encoding="utf-8")
   113	    doc = json.loads((out_dir / "dashboard.json").read_text(encoding="utf-8"))
   114	    rep_db = db.rebuild(store) if rebuild else None
   115	    con = sqlite3.connect(f"file:{db.db_path(store)}?mode=ro", uri=True)
   116	    pf = page_figures(page)
   117	    rows, bad = [], []
   118	
   119	    def record(fid, kind, page_v, sql_v, ok, how, note=None):
   120	        r = {"id": fid, "kind": kind, "page": page_v, "sql": sql_v, "match": bool(ok), "how": how}
   121	        if note:
   122	            r["note"] = note
   123	        rows.append(r)
   124	        if not ok:
   125	            bad.append(r)
   126	
   127	    lifts = sql_lifts(con)
   128	    n_win = sum(1 for per in lifts.values() if _class(per) == "winner")
   129	    n_lose = sum(1 for per in lifts.values() if _class(per) == "loser")
   130	    n_none = sum(1 for per in lifts.values() if _class(per) == "unavailable")
   131	    export = store.root / "data" / "business_export.json"
   132	    ex = json.loads(export.read_text(encoding="utf-8")) if export.exists() else {}
   133	
   134	    for f in doc["figures"]:
   135	        fid = f["id"]
   136	        p = pf.get(fid)
   137	        if p is None:
   138	            record(fid, f["kind"], None, None, False, "figure is not on the page")
   139	            continue
   140	        pv = _num(p["value"])
   141	        if f["kind"] == "sql" and f["sql"]:
   142	            v = con.execute(f["sql"]).fetchone()[0]
   143	            ok = _same(pv, v) and p["text"] == fmt(v, f["fmt"])
   144	            record(fid, "sql", pv, v, ok, "sql")
   145	        elif f["kind"] == "unavailable":
   146	            chk = f.get("check") or {}
   147	            if chk.get("type") == "sql_zero":
   148	                v = con.execute(chk["sql"]).fetchone()[0]
   149	                record(fid, "unavailable", pv, v, pv is None and v == 0 and p["text"] == "unavailable", "sql_zero: nothing was observed, so no count")
   150	            elif chk.get("type") in ("export_field", "export_attr"):
   151	                src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
   152	                v = src.get(chk["field"])
   153	                record(fid, "unavailable", pv, v, pv is None and v is None and p["text"] == "unavailable", "export file holds no value")
   154	            else:
   155	                record(fid, "unavailable", pv, None, False, "no check")
   156	        elif f["kind"] == "export":
   157	            chk = f["check"]
   158	            src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
   159	            v = src.get(chk["field"])
   160	            record(fid, "export", pv, v, _same(pv, v), "export file")
   161	        elif f["kind"] == "state":
   162	            post = fid.split(":", 1)[1]
   163	            n = con.execute(CTE + f"SELECT COUNT(*) FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()[0]
   164	            record(fid, "state", pv, n, pv is None and n == 0, "sql: no clean 7d row")
   165	        elif f["kind"] == "derived":
   166	            if fid.startswith("lift:"):
   167	                _, post, metric, _w = fid.split(":")
   168	                v = (lifts.get(post) or {}).get(metric)
   169	                record(fid, "derived", pv, v, _same(pv, v) and p["text"] == fmt(v, f["fmt"]), "recompute from sqlite rows")
   170	            else:
   171	                v = {"reh_winners": n_win, "reh_losers": n_lose, "reh_nolift": n_none}[fid]
   172	                record(fid, "derived", pv, v, _same(pv, v), "recompute from sqlite rows")
   173	        else:
   174	            record(fid, f["kind"], pv, None, False, "unknown kind")
   175	
   176	    # monday.md per-post views at 7d
   177	    mon = out_dir / "monday.md"
   178	    mrows = []
   179	    if mon.exists():
   180	        for post, cell in _monday_views(mon.read_text(encoding="utf-8")).items():
   181	            v = con.execute(CTE + f"SELECT m.views FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()
   182	            sv = v[0] if v else None
   183	            md = None if cell == "unavailable" or cell.startswith("unavailable") else float(re.sub(r"[^0-9.]", "", cell.split()[0]) or "nan") if re.search(r"\d", cell) else None
   184	            ok = (md is None and sv is None) or (md is not None and sv is not None and abs(md - sv) < 0.5)
   185	            r = {"id": f"monday:views7d:{post}", "kind": "monday", "page": cell, "sql": sv, "match": ok, "how": "sql"}
   186	            mrows.append(r)
   187	            if not ok:
   188	                bad.append(r)
   189	    con.close()
   190	
   191	    sql_rows = [r for r in rows if r["kind"] == "sql"]
   192	    # a count of 0 proves little, so non-zero figures are drawn first; the order inside each group is a hash of the id
   193	    ordered = sorted(sql_rows, key=lambda r: (not r["page"], hashlib.sha256((SEED + r["id"]).encode()).hexdigest()))
   194	    sample = ordered[:SAMPLE]
   195	    return {"ok": not bad and len(sample) >= SAMPLE and bool(sql_rows), "seed": SEED, "sqlite_rebuilt": rep_db is not None,
   196	            "sqlite": (rep_db or {}).get("path"), "figures_on_page": len(pf), "figures_checked": len(rows),
   197	            "by_kind": {k: sum(1 for r in rows if r["kind"] == k) for k in sorted({r["kind"] for r in rows})},
   198	            "sql_figures_checked": len(sql_rows), "monday_cells_checked": len(mrows), "mismatches": bad,
   199	            "sample_10": [{k: r[k] for k in ("id", "page", "sql", "match")} for r in sample],
   200	            "monday_sample": mrows[:5]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/learn/dashboard.py | sed -n '208,360p'; nl -ba 03-pipelines/measure/parsers.py | sed -n '85,270p'; nl -ba 03-pipelines/learn/tests/test_learn.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   208	def tile(label: str, span: str, *, na: bool, why: str, src: str, wide: bool = False, unit: str = "") -> str:
   209	    return (f'<div class="tile{" na" if na else ""}{" wide" if wide else ""}"><div class="k">{_e(label)}</div>'
   210	            f'<div class="big">{span}{f" <small>{_e(unit)}</small>" if unit and not na else ""}</div>'
   211	            f'<div class="why">{_e(why)}</div><div class="src">{_e(src)}</div></div>')
   212	
   213	
   214	def business_section(F: Figs, ctx: dict) -> str:
   215	    sp, biz, cit = ctx["spans"], ctx["business"], ctx["citations"]
   216	    why_biz = ("Not published yet. zs-business has not put a read-only aggregate at data/business_export.json; the engine never writes there."
   217	               if not biz["present"] else "The export holds no value for this field.")
   218	    tiles = []
   219	    for key, label, kind in business.FIELDS:
   220	        na = biz["values"][key] is None
   221	        tiles.append(tile(label, sp[key], na=na, why=why_biz if na else f"As of {biz['as_of']}.", src="source: " + (biz["source"] or "zs-business export (none yet)")))
   222	    obs_note = (f"Latest read per engine and prompt. Observed in: " + (", ".join(e for e, d in cit["per"].items() if d["observed"]) or "no engine") +
   223	                "; not observed: " + (", ".join(e for e, d in cit["per"].items() if not d["observed"]) or "none") + ".")
   224	    rows = "".join(f'<tr><td>{_e(e)}</td><td class="num">{sp[f"cite_obs_{e}"]} / {TARGET_PROMPTS}</td><td class="num">{sp[f"cite_cit_{e}"]}</td></tr>' for e in cit["per"])
   225	    cite = (f'<div class="tile wide"><div class="k">Citations of our site on the {TARGET_PROMPTS} target prompts</div>'
   226	            f'<div class="big">{sp["cite"]} <small>of {TARGET_PROMPTS} prompts cited</small></div>'
   227	            f'<div class="why">{sp["cite_obs"]} of {TARGET_PROMPTS} prompts were observed in at least one engine. {_e(obs_note)}</div>'
   228	            f'<table class="eng"><thead><tr><th>engine</th><th class="num">observed</th><th class="num">cited</th></tr></thead><tbody>{rows}</tbody></table>'
   229	            f'<div class="src">source: data/aeo_checks.jsonl (live rows, latest observation per engine and prompt)</div></div>')
   230	    attr = ("<p class=\"muted\" style=\"margin:14px 0 0\">Attribution of the counts above, never merged into them: direct " + sp["attr_direct"] +
   231	            ", self-reported " + sp["attr_self_reported"] + ", unattributed " + sp["attr_unattributed"] +
   232	            ". Organic social does not prove cause.</p>")
   233	    return ('<section id="business"><h2><span class="n">1</span> Business measures</h2>'
   234	            '<p class="lede">The five measures from BRIEF section 8. They lead because the engine is judged on whether a paid pilot followed, not on how much it made.</p>'
   235	            f'<div class="tiles">{"".join(tiles)}{cite}</div>{attr}</section>')
   236	
   237	
   238	def content_section(F: Figs, ctx: dict) -> str:
   239	    sp = ctx["spans"]
   240	    return ('<section id="content"><h2><span class="n">2</span> Content learning</h2>'
   241	            f'<div class="card"><p style="margin-top:0"><strong>{sp["live_posts"]} posts published</strong>, {sp["live_metrics"]} metric rows read. '
   242	            'Lift, winners, losers and the Monday review start when the first posts reach their 7-day window. '
   243	            'The review stays "not tuned" until 30 posts hold both a judge score and a lift.</p>'
   244	            '<p class="muted" style="margin-bottom:0">Nothing on this page below is a live result. The rehearsal view in the next section replays 24 synthetic posts through the same code, so the machine is proven before the first real post.</p></div></section>')
   245	
   246	
   247	def _bar(lift: float | None, cls: str) -> str:
   248	    if lift is None:
   249	        return '<span class="fig-na">unavailable</span>'
   250	    w = max(0.0, min(lift / 2.5, 1.0)) * 100
   251	    refs = "".join(f'<i class="ref" style="left:{x / 2.5 * 100:.1f}%"></i>' for x in (0.6, 1.0, 1.5))
   252	    return f'<div class="track"><b class="bar {cls}" style="width:{w:.1f}%"></b>{refs}</div>'
   253	
   254	
   255	def rehearsal_section(F: Figs, ctx: dict, facts: dict, posts: list[JPost]) -> str:
   256	    sp = ctx["spans"]
   257	    ents = {e["post_id"]: e for e in facts["entries"]}
   258	    rows = []
   259	    for p in sorted(posts, key=lambda p: (p.platform, p.posted_at)):
   260	        e = ents[p.id]
   261	        states = "".join(f'<td class="num"><span class="cell st-{(p.snaps.get(w) or {"state": "open"})["state"]}">{(p.snaps.get(w) or {"state": "open"})["state"]}</span></td>' for w in ("24h", "48h", "7d"))
   262	        vid = f"views7d:{p.id}"
   263	        v, st = p.metric("7d", "views")[:2]
   264	        sql = CTE + (f"SELECT m.views FROM reh_m m WHERE m.post_id='{p.id}' AND m.window='7d' AND {OKROW} AND {NOTDISP}")
   265	        vs = F.add(vid, f"Views at 7d, {p.id}", "rehearsal", v if st == "ok" else None, "int", store="rehearsal", sql=sql if st == "ok" else None,
   266	                   kind="sql" if st == "ok" else "state", note=None if st == "ok" else st)
   267	        cells = []
   268	        for m, klass in (("three_sec_hold", "hold"), ("avg_watch_s", "watch")):
   269	            lf = e["lift"][m]
   270	            cls = "win" if lf is not None and lf >= facts["thresholds"]["win_at"] else "lose" if lf is not None and lf <= facts["thresholds"]["lose_at"] else ""
   271	            sid = F.add(f"lift:{p.id}:{m}:7d", f"Lift {m}, {p.id}", "rehearsal", lf, "f2", kind="derived", store="rehearsal",
   272	                        note="lift = value / median of the trailing 10 comparable earlier posts; verified by an independent recompute")
   273	            cells.append(f'<td>{_bar(lf, cls)}</td><td class="num">{sid}</td>')
   274	        cls_txt = {"winner": '<span class="pill ok">winner</span>', "loser": '<span class="pill bad">loser</span>', "mixed": '<span class="pill warn">mixed</span>',
   275	                   "none": '<span class="pill info">between</span>', "unavailable": '<span class="pill info">no lift yet</span>'}[e["class"]]
   276	        rows.append(f'<tr><td>{_e(e["label"])}<div class="mono muted" style="font-size:11px">{_e(p.id)}</div></td>{states}'
   277	                    f'<td class="num">{vs if st == "ok" else f"<span class=\"fig-na\">{_e(st)}</span>"}</td>{cells[0]}{cells[1]}<td>{cls_txt}</td></tr>')
   278	    wl = (f'<div class="kpis"><div class="kpi"><div class="k">Winners</div><div class="v">{F.add("reh_winners", "Winners", "rehearsal", len(facts["winners"]), "int", kind="derived", store="rehearsal")}</div></div>'
   279	          f'<div class="kpi"><div class="k">Losers</div><div class="v">{F.add("reh_losers", "Losers", "rehearsal", len(facts["losers"]), "int", kind="derived", store="rehearsal")}</div></div>'
   280	          f'<div class="kpi"><div class="k">No lift yet</div><div class="v">{F.add("reh_nolift", "Posts with no lift yet", "rehearsal", len(facts["no_lift"]), "int", kind="derived", store="rehearsal")}</div></div>'
   281	          f'<div class="kpi"><div class="k">Judge calibration</div><div class="v" style="font-size:24px">{"tuned" if facts["calibration"]["tuned"] else "not tuned"}</div></div></div>')
   282	    sw, sl = facts["shared_winners"], facts["shared_losers"]
   283	    share = (f'<p class="muted">Every winner shares: {_e("; ".join(f"{k} = {v}" for k, v in sw["all"].items()) or "nothing")}. '
   284	             f'Every loser shares: {_e("; ".join(f"{k} = {v}" for k, v in sl["all"].items()) or "nothing")}. '
   285	             f'{_e(facts["calibration"]["line"])}</p>')
   286	    kp = lambda label, id: f'<div class="kpi"><div class="k">{_e(label)}</div><div class="v">{sp[id]}</div></div>'
   287	    kpis = ('<div class="kpis">' + kp("Rehearsal posts", "reh_posts") + kp("In-window reads", "reh_reads") + kp("Windows closed with no read", "reh_missed") +
   288	            kp("Late reads kept out", "reh_stray") + kp("Readings in dispute", "reh_disputed") + kp("Hold unavailable", "reh_hold_na") +
   289	            kp("Watch time unavailable", "reh_watch_na") + kp("IG mean hold at 7d", "reh_hold_ig") + '</div>')
   290	    views = ('<div class="kpis">' + "".join(kp(f"{pl} views at 7d", f"reh_views_{pl}") for pl in PLATFORMS) + '</div>')
   291	    return ('<section id="rehearsal"><h2><span class="n">3</span> Rehearsal view</h2>'
   292	            '<div class="rehearsal"><div class="banner">INTERNAL REHEARSAL. 24 synthetic posts replayed through the real code to prove it. These readings say nothing about how real posts perform. Label: internal_rehearsal.</div>'
   293	            + kpis + views + wl + share +
   294	            '<h3>Every rehearsal post at 7 days</h3><div class="card scroll"><table><thead><tr><th>post</th><th>24h</th><th>48h</th><th>7d</th><th class="num">views 7d</th>'
   295	            '<th>hold lift</th><th class="num"></th><th>watch lift</th><th class="num"></th><th>call</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>'
   296	            '<div class="legend"><span>bars run 0 to 2.5; dashed lines mark 0.6, 1.0 and 1.5</span><span><i style="background:var(--ok)"></i>winner (1.5 or more)</span>'
   297	            '<span><i style="background:var(--bad)"></i>loser (0.6 or less)</span><span>unavailable: fewer than 3 comparable earlier posts, or the platform gave no figure</span></div></div>'
   298	            '</div></section>')
   299	
   300	
   301	def production_section(F: Figs, ctx: dict) -> str:
   302	    sp = ctx["spans"]
   303	    k = lambda label, id: f'<div class="kpi"><div class="k">{_e(label)}</div><div class="v">{sp[id]}</div></div>'
   304	    return ('<section id="production"><h2><span class="n">4</span> Production counts</h2>'
   305	            '<p class="lede">Capacity, not success. A high count here with a flat business measure above means the machine is making things nobody buys because of.</p>'
   306	            f'<div class="kpis">{k("Scripts written", "prod_scripts")}{k("Renders", "prod_renders")}{k("Assets registered", "prod_assets")}{k("Judge panel rows", "prod_judgements")}</div></section>')
   307	
   308	
   309	def checks_section(F: Figs) -> str:
   310	    rows = []
   311	    for f in F.items:
   312	        how = ("<pre>" + _e(f["sql"]) + "</pre>") if f["sql"] else _e({"derived": "derived: independent recompute from sqlite rows (spotcheck)",
   313	                                                                       "export": "read from data/business_export.json",
   314	                                                                       "unavailable": (f["note"] or "unavailable"), "state": "the window is not a clean read: " + str(f["note"])}.get(f["kind"], f["kind"]))
   315	        rows.append(f'<tr><td class="v">{_e(f["id"])}</td><td>{_e(f["label"])}</td><td class="v">{_e(f["store"])}</td><td>{how}</td></tr>')
   316	    return ('<section id="checks"><h2><span class="n">5</span> How figures are checked</h2>'
   317	            '<p class="lede">Each number above is computed from the JSONL rows. The query beside it gives the same number on <span class="mono">data/engine.sqlite</span>; '
   318	            '<span class="mono">bin/engine learn spotcheck</span> runs them and compares them with this page.</p>'
   319	            '<div class="card scroll"><details><summary>Show all ' + str(len(F.items)) + ' figures and their queries</summary><table><thead><tr><th>figure</th><th>what</th><th>store</th><th>check</th></tr></thead><tbody>'
   320	            + "".join(rows) + '</tbody></table></details></div></section>')
   321	
   322	
   323	def build(store: Store, root: Path, out_dir: Path, *, now: datetime) -> dict:
   324	    from _lib.atomic import atomic_write_json, atomic_write_text
   325	    F, ctx = collect(store, root, now)
   326	    facts = review.build_facts(store, rehearsal=True, now=now)
   327	    posts, _ = join_posts(store, rehearsal=True, now=now)
   328	    # figures that need the facts are added while rendering the rehearsal section
   329	    body = (business_section(F, ctx) + content_section(F, ctx) + rehearsal_section(F, ctx, facts, posts) + production_section(F, ctx) +
   330	            '<div class="foot">Computed by ' + _e(VERSION) + ' from the engine data files at ' + _e(now.strftime("%Y-%m-%dT%H:%M:%SZ")) +
   331	            '. No model wrote a figure. Rehearsal rows are labelled internal_rehearsal and never counted as live. Fonts and styles are inlined; this page loads nothing from the network.</div>')
   332	    body = body.replace("<!--__CHECKS__-->", "")
   333	    body += ""  # the checks table is last so it lists every figure
   334	    body_checks = checks_section(F)
   335	    # insert the checks section before the footer so the page order stays 1 to 5
   336	    i = body.index('<div class="foot">')
   337	    body = body[:i] + body_checks + body[i:]
   338	    tpl = (root / "06-templates" / "dashboard" / "dashboard.template.html").read_text(encoding="utf-8")
   339	    page = (tpl.replace("/*__FONTS__*/", _font_css(root)).replace("__TITLE__", "Weekly measures")
   340	            .replace("__EYEBROW__", "Marketing engine, weekly measures, " + now.strftime("%Y-%m-%d"))
   341	            .replace("__LEDE__", "Business measures first. Production counts last, because making assets is capacity, not success. A number the engine does not know reads unavailable, never 0.")
   342	            .replace("__STAMP__", "rehearsal data labelled; live: " + str(len(store.current("posts", rehearsal=False))) + " posts")
   343	            .replace("<!--__BODY__-->", body))
   344	    if network_refs(page) or "/*__" in page or "__BODY__" in page:
   345	        raise ValueError(f"dashboard.html must load nothing from the network, hold no script and have no unfilled placeholder: {network_refs(page)[:3]}")
   346	    out_dir.mkdir(parents=True, exist_ok=True)
   347	    atomic_write_text(out_dir / "dashboard.html", page)
   348	    doc = {"analyst": VERSION, "generated_for": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "order": ["business", "content", "rehearsal", "production", "checks"],
   349	           "business_first": [i for i in BRIEF8_FIRST if any(f["id"] == i for f in F.items)], "figures": F.items,
   350	           "figure_counts": {k: sum(1 for f in F.items if f["kind"] == k) for k in ("sql", "derived", "export", "unavailable", "state")}}
   351	    atomic_write_json(out_dir / "dashboard.json", doc)
   352	    return {"figures": len(F.items), "counts": doc["figure_counts"], "path": str(out_dir / "dashboard.html")}
    85	
    86	# ---- YouTube Analytics ---------------------------------------------------------------------------
    87	def parse_youtube(doc, origin: str = "yt") -> tuple[list[Reading], list[str]]:
    88	    caps = doc.get("captures", doc) if isinstance(doc, dict) else doc
    89	    if isinstance(caps, dict):
    90	        caps = [caps]
    91	    out, errs = [], []
    92	    for i, c in enumerate(caps):
    93	        where = f"{origin}[{i}]"
    94	        try:
    95	            rows = c["rows"]
    96	            span = f'{c.get("start_date", "publish")} to {c.get("end_date", "capture")}'
    97	            r = Reading(str(c["video_id"]), "youtube", _ts(c.get("captured_at"), "captured_at"), "youtube_analytics",
    98	                        _tz(c.get("timezone")), f"cumulative, {span}", origin=where)
    99	            views = None
   100	            if rows.get("views") is not None:
   101	                r.values["views"] = count_cell(rows["views"], "views", "views")
   102	                views = r.values["views"]["value"]
   103	            for col, fld in (("sends", "shares"), ("follows", "subscribersGained")):
   104	                if rows.get(fld) is not None:
   105	                    r.values[col] = count_cell(rows[fld], fld, fld)
   106	            if rows.get("averageViewDuration") is not None:
   107	                tot = rows.get("estimatedMinutesWatched")
   108	                cell = mean_watch_cell(rows["averageViewDuration"], num(tot, "estimatedMinutesWatched") * 60.0 if tot is not None else None,
   109	                                       views, "average_view_duration_s")
   110	                if cell:
   111	                    r.values["avg_watch_s"] = cell
   112	            r.unavailable["saves"] = "YouTube Analytics has no saves field"
   113	            r.unavailable["three_sec_hold"] = "YouTube Analytics has no 3-second field; average view duration is not a hold"
   114	            out.append(finish(r))
   115	        except (ParseError, KeyError, TypeError, AttributeError) as e:
   116	            errs.append(f"{where}: {e}")
   117	    return out, errs
   118	
   119	
   120	# ---- TikTok Studio CSV ---------------------------------------------------------------------------
   121	_TT_COLS = {
   122	    "id": ("video id", "post id", "id"),
   123	    "link": ("video link", "link", "url"),
   124	    "views": ("video views", "views", "total views"),
   125	    "shares": ("shares", "total shares"),
   126	    "saves": ("saves", "favorites", "total saves", "total favorites"),
   127	    "follows": ("new followers", "followers gained", "total new followers"),
   128	    "avg": ("average watch time (s)", "average watch time", "avg watch time (s)", "average time watched (s)"),
   129	    "total": ("total play time (s)", "total watch time (s)", "total time watched (s)"),
   130	    "full": ("watched full video (%)", "watched full video", "completion rate"),
   131	}
   132	
   133	
   134	def _col(header: list[str], key: str) -> int | None:
   135	    low = [h.strip().lower() for h in header]
   136	    for name in _TT_COLS[key]:
   137	        if name in low:
   138	            return low.index(name)
   139	    return None
   140	
   141	
   142	def _tt_id(row: list[str], idc: int | None, linkc: int | None) -> str:
   143	    if idc is not None and row[idc].strip():
   144	        return row[idc].strip()
   145	    if linkc is not None and row[linkc].strip():
   146	        m = re.search(r"/video/(\d+)", row[linkc])
   147	        if m:
   148	            return m.group(1)
   149	    raise ParseError("row has no video id and no video link with /video/<id>")
   150	
   151	
   152	def parse_tiktok_csv(text: str, *, captured_at: str, timezone: str, origin: str = "tiktok") -> tuple[list[Reading], list[str]]:
   153	    """TikTok Studio does not give a 3-second hold: that metric stays unavailable. A hold is never worked out from watch time."""
   154	    try:
   155	        cap, tz = _ts(captured_at, "captured_at"), _tz(timezone)
   156	    except ParseError as e:
   157	        return [], [f"{origin}: {e}"]
   158	    rd = csv.reader(io.StringIO(text))
   159	    try:
   160	        header = next(rd)
   161	    except StopIteration:
   162	        return [], [f"{origin}: empty file"]
   163	    cols = {k: _col(header, k) for k in _TT_COLS}
   164	    if cols["id"] is None and cols["link"] is None:
   165	        return [], [f"{origin}: no 'Video ID' or 'Video link' column"]
   166	    out, errs = [], []
   167	    for n, row in enumerate(rd, 2):
   168	        if not any(c.strip() for c in row):
   169	            continue
   170	        where = f"{origin}:line {n}"
   171	        try:
   172	            if len(row) < len(header):
   173	                raise ParseError("row is shorter than the header")
   174	            r = Reading(_tt_id(row, cols["id"], cols["link"]), "tiktok", cap, "tiktok_studio_csv", tz,
   175	                        "lifetime to export", origin=where)
   176	
   177	            def cell(k):
   178	                i = cols[k]
   179	                v = row[i].strip().replace(",", "") if i is not None else ""
   180	                return None if v in ("", "-", "--") else v
   181	            views = None
   182	            if cell("views") is not None:
   183	                r.values["views"] = count_cell(cell("views"), "video_views", "views")
   184	                views = r.values["views"]["value"]
   185	            for col, k in (("sends", "shares"), ("saves", "saves"), ("follows", "follows")):
   186	                if cell(k) is not None:
   187	                    r.values[col] = count_cell(cell(k), k, k)
   188	            if cell("avg") is not None:
   189	                c2 = mean_watch_cell(cell("avg"), cell("total"), views, "avg_watch_time_s")
   190	                if c2:
   191	                    r.values["avg_watch_s"] = c2
   192	            if cell("full") is not None:
   193	                full = num(cell("full").rstrip("%"), "watched full video")
   194	                r.extra["completion_rate"] = round(full / 100.0 if full > 1 else full, 6)
   195	            r.unavailable["three_sec_hold"] = "TikTok Studio has no 3-second field; average watch time is not a hold"
   196	            out.append(finish(r))
   197	        except (ParseError, KeyError, TypeError) as e:
   198	            errs.append(f"{where}: {e}")
   199	    return out, errs
   200	
   201	
   202	# ---- manual screenshot read ----------------------------------------------------------------------
   203	def parse_manual(doc, *, allow_fixture: bool = False, origin: str = "manual") -> tuple[list[Reading], list[str]]:
   204	    """A screenshot read. It counts only when Jev or a person confirmed it against the image."""
   205	    recs = doc.get("records", doc) if isinstance(doc, dict) else doc
   206	    if isinstance(recs, dict):
   207	        recs = [recs]
   208	    modes = CONFIRM_MODES + (("fixture",) if allow_fixture else ())
   209	    out, errs = [], []
   210	    for i, c in enumerate(recs):
   211	        where = f"{origin}[{i}]"
   212	        try:
   213	            conf = c.get("confirmation") or {}
   214	            if conf.get("confirmed") is not True or conf.get("mode") not in modes:
   215	                raise ParseError(f"not confirmed: needs confirmation.mode in {list(modes)} and confirmed=true")
   216	            if conf["mode"] in CONFIRM_MODES and not (isinstance(conf.get("ref"), str) and conf["ref"].strip()):
   217	                raise ParseError("not confirmed: a jev or human confirmation needs confirmation.ref (the Jev run id or the person's note)")
   218	            f = c["fields"]
   219	            r = Reading(str(c["native_id"]), c["platform"], _ts(c.get("captured_at"), "captured_at"), "manual_screenshot",
   220	                        _tz(c.get("timezone")), c.get("native_window", "as shown in the screenshot"), origin=where,
   221	                        confirmation={"mode": conf["mode"], "ref": conf.get("ref"), "screenshot": c.get("screenshot_ref")})
   222	            views = None
   223	            if f.get("views") is not None:
   224	                r.values["views"] = count_cell(f["views"], "views", "views")
   225	                views = r.values["views"]["value"]
   226	            for col in ("sends", "saves", "follows"):
   227	                if f.get(col) is not None:
   228	                    r.values[col] = count_cell(f[col], col, col)
   229	            if f.get("three_sec_hold") is not None:
   230	                cell = hold_cell(f["three_sec_hold"], views, "three_sec_hold", is_hold=True)
   231	                if cell:
   232	                    r.values["three_sec_hold"] = cell
   233	            if f.get("avg_watch_s") is not None:
   234	                cell = mean_watch_cell(f["avg_watch_s"], f.get("total_watch_s"), views, "avg_watch_s")
   235	                if cell:
   236	                    r.values["avg_watch_s"] = cell
   237	            out.append(finish(r))
   238	        except (ParseError, KeyError, TypeError, AttributeError) as e:
   239	            errs.append(f"{where}: {e}")
   240	    return out, errs
   241	
   242	
   243	def parse_file(kind: str, text: str, **kw) -> tuple[list[Reading], list[str]]:
   244	    if kind == "tiktok_studio_csv":
   245	        return parse_tiktok_csv(text, captured_at=kw.get("captured_at"), timezone=kw.get("timezone"), origin=kw.get("origin", "tiktok"))
   246	    try:
   247	        doc = json.loads(text)
   248	    except json.JSONDecodeError as e:
   249	        return [], [f"{kw.get('origin', kind)}: not valid JSON ({e})"]
   250	    if kind == "ig_graph_insights":
   251	        return parse_ig(doc, kw.get("origin", "ig"))
   252	    if kind == "youtube_analytics":
   253	        return parse_youtube(doc, kw.get("origin", "yt"))
   254	    if kind == "manual_screenshot":
   255	        return parse_manual(doc, allow_fixture=kw.get("allow_fixture", False), origin=kw.get("origin", "manual"))
   256	    raise ValueError(f"unknown source kind {kind!r}")
     1	"""Learn (P11) in a throwaway store: lift against a hand calculation, thresholds, Spearman, review, dashboard, spot check, H2."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import math
     6	import re
     7	import tempfile
     8	import unittest
     9	from datetime import datetime, timezone
    10	from pathlib import Path
    11	
    12	from _lib import paths
    13	from _lib.data import Store
    14	from learn import calibrate, dashboard, experiments, lift, review, spotcheck
    15	from learn.join import join_posts
    16	from learn.verify import run_h2
    17	from measure import replay
    18	
    19	NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    20	CODE_ROOT = paths.DEFAULT_ROOT
    21	
    22	
    23	class Lift(unittest.TestCase):
    24	    """Hand calculation on a seeded set. Prior holds, oldest first: 0.90 0.10 then ten values. Only the newest ten count:
    25	    sorted 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70, so the median is (0.45 + 0.50) / 2 = 0.475."""
    26	    PRIOR = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
    27	
    28	    def test_median_and_lift_equal_the_hand_calculation(self):
    29	        r = lift.lift_value(0.57, self.PRIOR)
    30	        self.assertAlmostEqual(r["baseline"], 0.475, places=12)
    31	        self.assertAlmostEqual(r["lift"], 1.2, places=12)
    32	        self.assertAlmostEqual(lift.lift_value(0.76, self.PRIOR)["lift"], 1.6, places=12)
    33	        self.assertAlmostEqual(lift.lift_value(0.28, self.PRIOR)["lift"], 0.28 / 0.475, places=12)
    34	
    35	    def test_older_than_ten_do_not_count(self):
    36	        self.assertEqual(lift.baseline(self.PRIOR)[1], 10)
    37	
    38	    def test_fewer_than_three_comparables_is_unavailable_not_zero(self):
    39	        r = lift.lift_value(0.5, [0.4, 0.5])
    40	        self.assertIsNone(r["lift"])
    41	        self.assertEqual(r["status"], "unavailable")
    42	
    43	    def test_seeded_check_helper_passes(self):
    44	        self.assertTrue(lift.seeded_check()["ok"])
    45	
    46	    def test_thresholds(self):
    47	        c = lambda **kw: lift.classify({k: {"lift": v} for k, v in kw.items()})
    48	        self.assertEqual(c(a=1.5, b=1.0), "winner")
    49	        self.assertEqual(c(a=1.49, b=1.0), "none")
    50	        self.assertEqual(c(a=0.6, b=1.0), "loser")
    51	        self.assertEqual(c(a=0.61, b=1.0), "none")
    52	        self.assertEqual(c(a=1.8, b=0.5), "mixed")
    53	        self.assertEqual(c(a=None, b=None), "unavailable")
    54	
    55	
    56	class Calibrate(unittest.TestCase):
    57	    def test_spearman_by_hand(self):
    58	        # x ranks 1..5; y = 5 6 7 8 7 has ranks 1 2 3.5 5 3.5; d = 0 0 -0.5 -1 1.5 relative to x ranks 1 2 3 4 5
    59	        # rho = cov / sqrt(vx * vy) = 8 / sqrt(10 * 9.5)
    60	        self.assertAlmostEqual(calibrate.spearman([1, 2, 3, 4, 5], [5, 6, 7, 8, 7]), 8 / math.sqrt(10 * 9.5), places=12)
    61	        self.assertAlmostEqual(calibrate.spearman([1, 2, 3], [3, 2, 1]), -1.0)
    62	        self.assertIsNone(calibrate.spearman([1, 2, 3], [4, 4, 4]))
    63	
    64	    def test_ties_share_the_mean_rank(self):
    65	        self.assertEqual(calibrate.ranks([10, 20, 20, 30]), [1.0, 2.5, 2.5, 4.0])
    66	
    67	
    68	    def test_at_thirty_pairs_the_correlation_is_reported_and_nothing_is_applied(self):
    69	        from types import SimpleNamespace as NS
    70	        class FakeStore:
    71	            def current(self, table, rehearsal):
    72	                return [{"mean": float(i), "subject_id": f"p{i}"} for i in range(30)]
    73	        posts = [NS(id=f"p{i}", spec={}, post={}) for i in range(30)]
    74	        lifts = {f"p{i}": {"metrics": {"three_sec_hold": {"lift": 0.5 + i / 20}}} for i in range(30)}
    75	        r = calibrate.status(FakeStore(), posts, lifts, rehearsal=True)
    76	        self.assertEqual(r["n_pairs"], 30)
    77	        self.assertAlmostEqual(r["rho"], 1.0)
    78	        self.assertTrue(r["tuned"])
    79	        self.assertIn("proposed, not applied", r["line"])
    80	        r29 = calibrate.status(FakeStore(), posts[:29], lifts, rehearsal=True)
    81	        self.assertFalse(r29["tuned"])
    82	        self.assertIn("not tuned", r29["line"])
    83	
    84	
    85	class Experiments(unittest.TestCase):
    86	    def test_metric_follows_the_variable_and_the_stop_rule_names_it(self):
    87	        for var, metric in (("hook_type", "three_sec_hold"), ("ending_type", "avg_watch_s")):
    88	            e = experiments.design([{"field": var, "winner": "a", "loser": "b", "n_winner": 2, "n_loser": 2}], NOW, week="2026-W47")
    89	            self.assertEqual(e["metric"], metric)
    90	            label = experiments.METRIC_LABEL[metric]
    91	            self.assertIn(label, e["hypothesis"])
    92	            self.assertIn(label, e["stop_rule"])
    93	            other = experiments.METRIC_LABEL["avg_watch_s" if metric == "three_sec_hold" else "three_sec_hold"]
    94	            self.assertNotIn(other, e["hypothesis"])
    95	        self.assertIn("Stop at the first of", e["stop_rule"])
    96	
    97	
    98	class Pipeline(unittest.TestCase):
    99	    """One replayed store shared by the class: it is the slow part."""
   100	
   101	    @classmethod
   102	    def setUpClass(cls):
   103	        cls._tmp = tempfile.TemporaryDirectory(prefix="learn-test-")
   104	        cls.root = Path(cls._tmp.name) / "root"
   105	        cls.store = Store(cls.root)
   106	        cls.store.ensure_files()
   107	        replay.run(cls.store, log=lambda m: None)
   108	        cls.out = cls.root / "out"
   109	        cls.r = review.write(cls.store, cls.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
   110	        cls.d = dashboard.build(cls.store, CODE_ROOT, cls.out, now=NOW)
   111	
   112	    @classmethod
   113	    def tearDownClass(cls):
   114	        cls._tmp.cleanup()
   115	
   116	    def test_winners_and_losers_are_the_planted_ones(self):
   117	        f = self.r["facts"]
   118	        self.assertEqual(sorted(e["label"] for e in f["winners"]), ["instagram day 05", "instagram day 06"])
   119	        self.assertEqual(sorted(e["label"] for e in f["losers"]), ["instagram day 09", "instagram day 10"])
   120	
   121	    def test_posts_without_a_baseline_have_no_lift(self):
   122	        e = {x["label"]: x for x in self.r["facts"]["entries"]}["instagram day 01"]
   123	        self.assertIsNone(e["lift"]["three_sec_hold"])
   124	        self.assertEqual(e["class"], "unavailable")
   125	
   126	    def test_disputed_window_is_not_used(self):
   127	        posts, _ = join_posts(self.store, rehearsal=True, now=NOW)
   128	        d = [p for p in posts if p.snaps.get("48h", {}).get("state") == "disputed"]
   129	        self.assertEqual(len(d), 1)
   130	        self.assertEqual(d[0].metric("48h", "views")[1], "disputed")
   131	
   132	    def test_review_has_three_changes_one_experiment_and_not_tuned(self):
   133	        f = self.r["facts"]
   134	        md = (self.out / "monday.md").read_text()
   135	        self.assertEqual(len(f["changes"]), 3)
   136	        self.assertEqual(len(re.findall(r"\*\*Stop rule:\*\*", md)), 1)
   137	        self.assertIn("not tuned", md)
   138	        self.assertFalse(f["calibration"]["tuned"])
   139	        self.assertIn("Shared by every winner", md)
   140	        self.assertIn("Shared by every loser", md)
   141	
   142	    def test_review_is_recorded_but_nothing_is_applied(self):
   143	        exps = self.store.current("experiments", rehearsal=True)
   144	        self.assertEqual([e["status"] for e in exps], ["proposed"])
   145	        revs = self.store.current("reviews", rehearsal=True)
   146	        self.assertEqual(len(revs), 1)
   147	        self.assertIsNone(revs[0].get("decided_by"))
   148	
   149	    def test_review_row_carries_the_content_hash_and_a_changed_review_is_a_new_row(self):
   150	        from _lib import hashing
   151	        md = (self.out / "monday.md").read_text().replace(self.r["facts"]["generated_for"], "")
   152	        rev = self.store.current("reviews", rehearsal=True)[0]
   153	        self.assertEqual(rev["data"]["monday_md_content_sha256"], hashing.sha256_bytes(md.encode("utf-8")))
   154	        later = review.write(self.store, self.out, rehearsal=True, now=NOW.replace(minute=5), source_url="engine:test", rights_note="internal_rehearsal: test")
   155	        self.assertEqual(later["rows"]["review"], rev["id"])           # same rows, later clock: the same review
   156	
   157	    def test_a_changed_proposal_supersedes_the_undecided_one_and_a_decided_week_is_left_alone(self):
   158	        t = tempfile.TemporaryDirectory(prefix="learn-supersede-")
   159	        self.addCleanup(t.cleanup)
   160	        st = Store(Path(t.name) / "root")
   161	        st.ensure_files()
   162	        replay.run(st, log=lambda m: None)
   163	        kw = dict(rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
   164	        review.write(st, Path(t.name) / "o", **kw)
   165	        first = st.current("experiments", rehearsal=True)[0]
   166	        old = dict(first)
   167	        review.write(st, Path(t.name) / "o", **kw)                       # same content: nothing new
   168	        self.assertEqual([r["id"] for r in st.current("experiments", rehearsal=True)], [old["id"]])
   169	        # a changed proposal in the same week replaces the undecided one
   170	        e = dict(review.build_facts(st, rehearsal=True, now=NOW)["experiment"], hypothesis="changed", metric="three_sec_hold")
   171	        new = experiments.record(st, e, rehearsal=True, source_url="engine:test", rights_note="x")
   172	        cur = st.current("experiments", rehearsal=True)
   173	        self.assertEqual([r["id"] for r in cur], [new["id"]])
   174	        self.assertEqual(new["supersedes"], old["id"])
   175	        # once a person has decided the week, nothing is proposed over it
   176	        st.append("experiments", {**{k: v for k, v in new.items() if k not in ("id", "created_at", "idempotency_key", "rehearsal")},
   177	                                  "status": "running", "supersedes": new["id"]}, rehearsal=True, idempotency_key="decide")
   178	        again = experiments.record(st, e | {"hypothesis": "yet another"}, rehearsal=True, source_url="engine:test", rights_note="x")
   179	        self.assertEqual(again["status"], "running")
   180	        self.assertEqual(len(st.current("experiments", rehearsal=True)), 1)
   181	
   182	    def test_pipes_in_values_do_not_break_the_table(self):
   183	        row = {"post_id": "p1", "platform": "instagram", "label": "a | b\nc", "views": None,
   184	               "lift": {"three_sec_hold": None, "avg_watch_s": None},
   185	               "tokens": {"ending_type": "x|y", "first_frame_type": None, "hook_type": None, "length_band": None}}
   186	        line = review._table([row])[2]
   187	        self.assertEqual(len(re.findall(r"(?<!\\)\|", line)), 11)       # 10 cells -> 11 unescaped pipes
   188	        self.assertIn("a \\| b c", line)
   189	
   190	    def test_review_rerun_does_not_duplicate_rows(self):
   191	        review.write(self.store, self.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
   192	        self.assertEqual(len(self.store.current("experiments", rehearsal=True)), 1)
   193	        self.assertEqual(len(self.store.current("reviews", rehearsal=True)), 1)
   194	
   195	    def test_dashboard_order_and_labels(self):
   196	        page = (self.out / "dashboard.html").read_text()
   197	        order = [page.index(f'<section id="{s}">') for s in ("business", "content", "rehearsal", "production", "checks")]
   198	        self.assertEqual(order, sorted(order))
   199	        self.assertIn("INTERNAL REHEARSAL", page)
   200	        self.assertNotIn("<script", page)
   201	        self.assertEqual(re.findall(r"https?://[^\s\"')<]+", page.replace("http://www.w3.org/2000/svg", "")), [])
   202	
   203	    def test_business_tiles_are_unavailable_without_an_export(self):
   204	        doc = json.loads((self.out / "dashboard.json").read_text())
   205	        biz = {f["id"]: f for f in doc["figures"] if f["id"].startswith("biz_") and "attr" not in f["id"]}
   206	        self.assertEqual(len(biz), 4)
   207	        self.assertTrue(all(f["display"] == "unavailable" and f["value"] is None for f in biz.values()))
   208	
   209	    def test_dashboard_json_leads_with_the_brief_measures(self):
   210	        doc = json.loads((self.out / "dashboard.json").read_text())
   211	        self.assertEqual(doc["business_first"], list(dashboard.BRIEF8_FIRST))
   212	
   213	    def test_malformed_export_does_not_break_the_build(self):
   214	        p = self.root / "data" / "business_export.json"
   215	        p.write_text('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":[1],"cash_collected_usd":1.5,"booked_calls":2}')
   216	        try:
   217	            out = self.root / "out-malformed"
   218	            dashboard.build(self.store, CODE_ROOT, out, now=NOW)
   219	            f = {x["id"]: x for x in json.loads((out / "dashboard.json").read_text())["figures"]}
   220	            self.assertEqual(f["biz_paid_pilots"]["display"], "unavailable")
   221	            self.assertEqual(f["biz_accepted_work"]["display"], "unavailable")
   222	            self.assertEqual(f["biz_booked_calls"]["display"], "2")
   223	        finally:
   224	            p.unlink()
   225	
   226	    def test_the_network_check_catches_every_way_to_load_something(self):
   227	        from learn.verify import network_refs
   228	        clean = '<a href="#x">a</a><style>@font-face{src:url(data:font/woff2;base64,AAAA//wB)}</style><svg xmlns="http://www.w3.org/2000/svg"></svg>'
   229	        self.assertEqual(network_refs(clean), [])
   230	        for bad in ('<img src="//cdn.example/a.png">', '<link rel="stylesheet" href="x.css">', '<a href="page.html">x</a>',
   231	                    '<style>@import "x.css";</style>', '<div style="background:url(x.png)"></div>', '<form action="/p"></form>',
   232	                    '<script>1</script>', '<meta http-equiv="refresh" content="0;url=x">', "see https://example.com"):
   233	            self.assertTrue(network_refs(bad), bad)
   234	
   235	    def test_sql_in_dashboard_json_escapes_quotes(self):
   236	        self.assertEqual(dashboard._q("o'brien"), "o''brien")
   237	
   238	    def test_business_export_is_shown_when_present(self):
   239	        (self.root / "data" / "business_export.json").write_text(json.dumps({"as_of": "2026-11-19T00:00:00Z", "source": "test", "paid_pilots": 0,
   240	                                                                              "cash_collected_usd": 1500}))
   241	        try:
   242	            out = self.root / "out2"
   243	            dashboard.build(self.store, CODE_ROOT, out, now=NOW)
   244	            f = {x["id"]: x for x in json.loads((out / "dashboard.json").read_text())["figures"]}
   245	            self.assertEqual(f["biz_paid_pilots"]["display"], "0")                 # the export says zero, so zero is shown
   246	            self.assertEqual(f["biz_cash_collected_usd"]["display"], "$1,500")
   247	            self.assertEqual(f["biz_booked_calls"]["display"], "unavailable")      # absent field
   248	        finally:
   249	            (self.root / "data" / "business_export.json").unlink()
   250	
   251	    def test_spot_check_matches_the_sql(self):
   252	        sc = spotcheck.run(self.store, self.out)
   253	        self.assertTrue(sc["ok"], sc["mismatches"])
   254	        self.assertEqual(len(sc["sample_10"]), 10)
   255	        self.assertTrue(all(s["match"] for s in sc["sample_10"]))
   256	        self.assertGreater(sc["monday_cells_checked"], 0)
   257	
   258	    def test_spot_check_catches_a_wrong_figure(self):
   259	        out = self.root / "out3"
   260	        out.mkdir()
   261	        for n in ("dashboard.json", "monday.md"):
   262	            (out / n).write_text((self.out / n).read_text())
   263	        page = (self.out / "dashboard.html").read_text()
   264	        page = page.replace('data-figure="reh_posts" data-value="24"', 'data-figure="reh_posts" data-value="25"')
   265	        (out / "dashboard.html").write_text(page)
   266	        sc = spotcheck.run(self.store, out, rebuild=False)
   267	        self.assertFalse(sc["ok"])
   268	        self.assertEqual([m["id"] for m in sc["mismatches"]], ["reh_posts"])
   269	
   270	    def test_h2_passes_and_fails_when_production_leads(self):
   271	        rep = run_h2(self.store, self.out)
   272	        self.assertTrue(rep["ok"], rep["failed"])
   273	        out = self.root / "out4"
   274	        out.mkdir()
   275	        for n in ("dashboard.json", "monday.md", "review.facts.json"):
   276	            (out / n).write_text((self.out / n).read_text())
   277	        page = (self.out / "dashboard.html").read_text()
   278	        prod = re.search(r'<section id="production">.*?</section>', page, re.S).group(0)
   279	        page = page.replace(prod, "").replace('<section id="business">', prod + '<section id="business">')
   280	        (out / "dashboard.html").write_text(page)
   281	        bad = run_h2(self.store, out, spot=False)
   282	        self.assertFalse(bad["ok"])
   283	        self.assertIn("leads with BRIEF section 8 measures", bad["failed"])
   284	
   285	    def test_orphan_post_is_reported(self):
   286	        t = tempfile.TemporaryDirectory(prefix="learn-orphan-")
   287	        self.addCleanup(t.cleanup)
   288	        s = Store(Path(t.name) / "root")
   289	        s.ensure_files()
   290	        replay.run(s, log=lambda m: None)
   291	        sc = s.current("scripts", rehearsal=True)[0]
   292	        from measure import store as mstore
   293	        s.append("posts", {"script_id": sc["id"], "platform": "instagram", "url": "https://example.test/orphan", "posted_at": "2026-11-01T18:00:00Z",
   294	                           "approved_by": "internal_rehearsal", "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture",
   295	                           "ai_label": False, "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS, "data": {"native_id": "orphan-1"}},
   296	                 rehearsal=True)
   297	        _, orphans = join_posts(s, rehearsal=True, now=NOW)
   298	        self.assertEqual(len(orphans), 1)
   299	        self.assertIn("no spec", orphans[0])
   300	
   301	
   302	if __name__ == "__main__":
   303	    unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/measure/tests/test_measure.py | sed -n '1,350p'; cat 07-outputs/acceptance-01/learning/monday.md; cat 07-outputs/acceptance-01/learning/checks/H2.json; cat 07-outputs/acceptance-01/learning/manifest.json; cat 07-outputs/acceptance-01/learning/rights.json; cat 07-outputs/acceptance-01/learning/human-H2.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Measure (P11) in a throwaway store: windows, parsers, replay, late read, dedupe, conflict, unavailable, orphan, hold, H1."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import tempfile
     6	import unittest
     7	from datetime import datetime, timezone
     8	from pathlib import Path
     9	
    10	from _lib.data import Store
    11	from measure import business, normalise, parsers, replay, store as mstore, windows
    12	from measure.verify import run_h1
    13	
    14	NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    15	
    16	
    17	class Windows(unittest.TestCase):
    18	    def test_boundaries(self):
    19	        c = windows.classify
    20	        self.assertIsNone(c(23.9))                 # early: never counts
    21	        self.assertEqual(c(24.0), "24h")
    22	        self.assertEqual(c(30.0), "24h")
    23	        self.assertIsNone(c(30.1))                 # past tolerance
    24	        self.assertEqual(c(48.5), "48h")
    25	        self.assertIsNone(c(41.0))                 # the late first read in the replay
    26	        self.assertEqual(c(168), "7d")
    27	        self.assertEqual(c(180), "7d")
    28	        self.assertIsNone(c(180.5))
    29	
    30	    def test_age_counts_from_publication(self):
    31	        self.assertAlmostEqual(windows.age_hours("2026-10-24T18:00:00Z", "2026-10-25T18:30:00-07:00"), 24.5 + 7)
    32	        with self.assertRaises(ValueError):
    33	            windows.parse_ts("2026-10-24T18:00:00")
    34	
    35	
    36	class Parsers(unittest.TestCase):
    37	    def ig(self, **over):
    38	        vals = {"views": 1000, "reels_skip_rate": 0.4, "ig_reels_avg_watch_time": 8000, "ig_reels_video_view_total_time": 8000000,
    39	                "saved": 10, "shares": 5, "follows": 1}
    40	        vals.update(over)
    41	        return {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
    42	                "data": [{"name": k, "values": [{"value": v}]} for k, v in vals.items() if v is not None]}
    43	
    44	    def test_hold_is_one_minus_skip_with_numerator(self):
    45	        (r,), errs = parsers.parse_ig(self.ig())
    46	        self.assertEqual(errs, [])
    47	        c = r.values["three_sec_hold"]
    48	        self.assertAlmostEqual(c["value"], 0.6)
    49	        self.assertEqual((c["numerator"], c["denominator"]), (600, 1000))
    50	        self.assertEqual(c["field"], "reels_skip_rate")
    51	
    52	    def test_hold_never_from_average_watch(self):
    53	        (r,), _ = parsers.parse_ig(self.ig(reels_skip_rate=None))
    54	        self.assertNotIn("three_sec_hold", r.values)
    55	        self.assertIn("avg_watch_s", r.values)          # watch time is there; hold is not guessed from it
    56	        self.assertIn("three_sec_hold", r.unavailable)
    57	
    58	    def test_missing_metric_is_unavailable_not_zero(self):
    59	        (r,), _ = parsers.parse_ig(self.ig(ig_reels_avg_watch_time=None, ig_reels_video_view_total_time=None))
    60	        self.assertNotIn("avg_watch_s", r.values)
    61	        self.assertEqual(normalise.display("avg_watch_s", None), "unavailable")
    62	
    63	    def test_bad_record_is_an_error_not_a_zero(self):
    64	        out, errs = parsers.parse_ig(self.ig(reels_skip_rate=40))      # a percent where a fraction is required
    65	        self.assertEqual(out, [])
    66	        self.assertEqual(len(errs), 1)
    67	        out, errs = parsers.parse_ig(self.ig(views=-3))
    68	        self.assertEqual((out, len(errs)), ([], 1))
    69	
    70	    def test_timezone_is_required(self):
    71	        d = self.ig()
    72	        d["timezone"] = ""
    73	        out, errs = parsers.parse_ig(d)
    74	        self.assertEqual(out, [])
    75	        self.assertIn("timezone", errs[0])
    76	
    77	    def test_manual_record_needs_confirmation(self):
    78	        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
    79	               "confirmation": {"mode": "fixture", "confirmed": True}, "fields": {"views": 10}}
    80	        out, errs = parsers.parse_manual(rec)                      # fixture mode only inside the rehearsal
    81	        self.assertEqual((out, len(errs)), ([], 1))
    82	        out, errs = parsers.parse_manual(rec, allow_fixture=True)
    83	        self.assertEqual((len(out), errs), (1, []))
    84	        rec["confirmation"] = {"mode": "human", "confirmed": False}
    85	        out, errs = parsers.parse_manual(rec)
    86	        self.assertEqual((out, len(errs)), ([], 1))
    87	
    88	    def test_tiktok_has_no_hold(self):
    89	        csv_text = "Video ID,Video title,Video views,Shares,Saves,New followers,Average watch time (s),Total play time (s)\nt1,x,100,5,6,1,7.0,700\n"
    90	        (r,), errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="UTC")
    91	        self.assertEqual(errs, [])
    92	        self.assertNotIn("three_sec_hold", r.values)
    93	
    94	
    95	class Hardening(unittest.TestCase):
    96	    """The review's defects: bad input must read unavailable or refuse with a reason, never crash and never turn into zero."""
    97	
    98	    def test_timezone_must_be_a_real_iana_name(self):
    99	        d = {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "Mars/Olympus",
   100	             "data": [{"name": "views", "values": [{"value": 5}]}]}
   101	        out, errs = parsers.parse_ig(d)
   102	        self.assertEqual(out, [])
   103	        self.assertIn("IANA", errs[0])
   104	        d["timezone"] = "America/Los_Angeles"
   105	        self.assertEqual(len(parsers.parse_ig(d)[0]), 1)
   106	
   107	    def test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash(self):
   108	        csv_text = "Video ID,Video views\nt1,100\n"
   109	        out, errs = parsers.parse_file("tiktok_studio_csv", csv_text)
   110	        self.assertEqual(out, [])
   111	        self.assertEqual(len(errs), 1)
   112	        out, errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="Nowhere/Land")
   113	        self.assertEqual((out, len(errs)), ([], 1))
   114	
   115	    def test_confirmation_needs_a_reference(self):
   116	        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
   117	               "confirmation": {"mode": "human", "confirmed": True}, "fields": {"views": 10}}
   118	        out, errs = parsers.parse_manual(rec)
   119	        self.assertEqual((out, len(errs)), ([], 1))
   120	        self.assertIn("ref", errs[0])
   121	        rec["confirmation"]["ref"] = "checked against screenshot 3 by a person"
   122	        self.assertEqual(len(parsers.parse_manual(rec)[0]), 1)
   123	
   124	    def test_youtube_hold_is_never_inferred_from_average_view_duration(self):
   125	        (r,), errs = parsers.parse_youtube({"video_id": "v1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
   126	                                            "rows": {"views": 100, "averageViewDuration": 20, "estimatedMinutesWatched": 33.3}})
   127	        self.assertEqual(errs, [])
   128	        self.assertNotIn("three_sec_hold", r.values)
   129	        self.assertIn("three_sec_hold", r.unavailable)
   130	        self.assertIn("avg_watch_s", r.values)
   131	
   132	    def test_naive_post_time_is_an_orphan_not_a_crash(self):
   133	        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
   134	        self.addCleanup(t.cleanup)
   135	        st = Store(Path(t.name) / "root")
   136	        st.ensure_files()
   137	        replay.run(st, log=lambda m: None)
   138	        idx = {("instagram", "naive-1"): {"id": "p-naive", "posted_at": "2026-11-01T18:00:00"}}
   139	        (r,), _ = parsers.parse_ig({"media_id": "naive-1", "captured_at": "2026-11-05T18:00:00Z", "timezone": "UTC",
   140	                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
   141	        orig = mstore.post_index
   142	        mstore.post_index = lambda store, rehearsal: idx
   143	        try:
   144	            rep = mstore.ingest(st, [r], rehearsal=True)
   145	        finally:
   146	            mstore.post_index = orig
   147	        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
   148	        self.assertIn("timezone-aware", rep["orphans"][0]["reason"])
   149	
   150	    def test_bad_now_is_a_clean_message(self):
   151	        from measure import cli
   152	        class A:
   153	            now = "2026-11-19T09:00:00"
   154	        with self.assertRaises(SystemExit) as cm:
   155	            cli._now(A())
   156	        self.assertIn("timezone", str(cm.exception))
   157	        A.now = "2026-11-19T09:00:00Z"
   158	        self.assertEqual(cli._now(A()), datetime(2026, 11, 19, 9, tzinfo=timezone.utc))
   159	
   160	
   161	class BusinessExport(unittest.TestCase):
   162	    def load(self, text: str, now=NOW):
   163	        t = tempfile.TemporaryDirectory(prefix="measure-biz-")
   164	        self.addCleanup(t.cleanup)
   165	        root = Path(t.name)
   166	        (root / "data").mkdir()
   167	        if text is not None:
   168	            (root / "data" / "business_export.json").write_text(text)
   169	        return business.load(root, now=now)
   170	
   171	    def test_missing_file_is_all_unavailable(self):
   172	        r = self.load(None)
   173	        self.assertFalse(r["present"])
   174	        self.assertTrue(all(v is None for v in r["values"].values()))
   175	
   176	    def test_nan_infinity_negative_bool_string_and_fraction_are_refused(self):
   177	        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":Infinity,"cash_collected_usd":-5,'
   178	                      '"booked_calls":1.5,"attribution":{"direct":true,"self_reported":"3","unattributed":2}}')
   179	        self.assertTrue(r["present"])
   180	        self.assertTrue(all(v is None for v in r["values"].values()), r["values"])
   181	        self.assertEqual(r["attribution"], {"direct": None, "self_reported": None, "unattributed": 2})
   182	        self.assertGreaterEqual(len(r["problems"]), 6)
   183	
   184	    def test_a_list_or_garbage_does_not_crash(self):
   185	        for text in ("[1,2]", "not json", "123", '{"as_of": 5}', '{"as_of": "2026-11-19T00:00:00", "paid_pilots": 3}', '{"attribution": 4}'):
   186	            r = self.load(text)
   187	            self.assertTrue(all(v is None for v in r["values"].values()), (text, r["values"]))
   188	            self.assertTrue(r["problems"], text)
   189	
   190	    def test_zero_is_shown_only_when_the_export_says_zero(self):
   191	        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":0,"cash_collected_usd":1500.5}')
   192	        self.assertEqual(r["values"]["paid_pilots"], 0)
   193	        self.assertIsNone(r["values"]["booked_calls"])
   194	        self.assertEqual(business.show("usd", 1500.5), "$1,500")  # display rounds whole dollars
   195	        self.assertEqual(business.show("count", None), "unavailable")
   196	
   197	    def test_a_stale_export_is_flagged(self):
   198	        r = self.load('{"as_of":"2026-10-01T00:00:00Z","paid_pilots":1}')
   199	        self.assertTrue(r["stale"])
   200	        self.assertTrue(any("stale" in x for x in r["problems"]))
   201	
   202	
   203	class Replay(unittest.TestCase):
   204	    """One replay shared by the class: it is the slow part."""
   205	
   206	    @classmethod
   207	    def setUpClass(cls):
   208	        cls._tmp = tempfile.TemporaryDirectory(prefix="measure-test-")
   209	        cls.store = Store(Path(cls._tmp.name) / "root")
   210	        cls.store.ensure_files()
   211	        cls.total = replay.run(cls.store, log=lambda m: None)
   212	
   213	    @classmethod
   214	    def tearDownClass(cls):
   215	        cls._tmp.cleanup()
   216	
   217	    def rows(self):
   218	        return self.store.current("metrics", rehearsal=True)
   219	
   220	    def test_totals(self):
   221	        t = self.total
   222	        self.assertEqual((t["seeded"]["posts"], t["errors"], t["orphans"]), (24, [], []))
   223	        self.assertEqual(t["stray"], 1)
   224	        self.assertEqual(t["placeholders"], 1)
   225	        self.assertGreaterEqual(t["deduped"], 1)
   226	
   227	    def test_at_least_ten_posts_with_three_snapshots(self):
   228	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   229	        full = [p for p, w in snaps.items() if all(w[k]["state"] in ("ok", "disputed") for k in ("24h", "48h", "7d"))]
   230	        self.assertGreaterEqual(len(full), 10)
   231	
   232	    def test_late_first_read_does_not_fill_the_window(self):
   233	        stray = [r for r in self.rows() if (r.get("data") or {}).get("status") == "stray"]
   234	        self.assertEqual(len(stray), 1)
   235	        self.assertIsNone(stray[0].get("window"))
   236	        missed = [r for r in self.rows() if mstore.is_missed(r)]
   237	        self.assertEqual(len(missed), 1)
   238	        self.assertEqual((missed[0]["post_id"], missed[0]["window"]), (stray[0]["post_id"], "24h"))
   239	        self.assertIsNone(missed[0].get("views"))
   240	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   241	        self.assertEqual(snaps[stray[0]["post_id"]]["24h"]["state"], "missed")
   242	
   243	    def test_second_import_writes_nothing(self):
   244	        before = len(self.store.read("metrics", rehearsal=True))
   245	        again = replay.run(self.store, log=lambda m: None)
   246	        self.assertEqual(again["written"], 0)
   247	        self.assertEqual(again["deduped"], again["readings"])
   248	        self.assertEqual(len(self.store.read("metrics", rehearsal=True)), before)
   249	
   250	    def test_conflict_keeps_both_and_marks_both(self):
   251	        groups: dict = {}
   252	        for r in self.rows():
   253	            if (r.get("data") or {}).get("disputed"):
   254	                groups.setdefault((r["post_id"], r["window"]), []).append(r)
   255	        self.assertEqual(len(groups), 1)
   256	        (rows,) = groups.values()
   257	        self.assertEqual(len(rows), 2)
   258	        self.assertNotEqual(rows[0]["views"], rows[1]["views"])
   259	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   260	        (post, win), = groups
   261	        self.assertEqual(snaps[post][win]["state"], "disputed")
   262	
   263	    def test_unavailable_cells_exist_and_are_null(self):
   264	        nulls = [r for r in self.rows() if not mstore.is_missed(r) and r.get("avg_watch_s") is None
   265	                 and (r.get("data") or {}).get("status") == "ok"]
   266	        self.assertTrue(nulls)
   267	        self.assertFalse([r for r in nulls if r.get("avg_watch_s") == 0])
   268	
   269	    def test_every_metric_keeps_source_timezone_window(self):
   270	        for r in self.rows():
   271	            if mstore.is_missed(r) or (r.get("data") or {}).get("status") == "stray":
   272	                continue
   273	            meta = (r.get("data") or {}).get("metric_meta") or {}
   274	            for k in ("views", "sends", "saves", "follows"):
   275	                if r.get(k) is None:
   276	                    continue
   277	                self.assertEqual(r["numerators"][k], r[k])
   278	                self.assertEqual(r["denominators"][k], 1)
   279	                for f in ("source", "timezone", "window"):
   280	                    self.assertTrue(meta[k].get(f), (r["id"], k, f))
   281	
   282	    def test_h1_passes(self):
   283	        rep = run_h1(self.store, rehearsal=True, now=NOW)
   284	        self.assertTrue(rep["ok"], rep["failed"])
   285	        self.assertEqual(len(rep["checks"]), 8)
   286	
   287	    def test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies(self):
   288	        t = tempfile.TemporaryDirectory(prefix="measure-live-")
   289	        self.addCleanup(t.cleanup)
   290	        st = Store(Path(t.name) / "root")
   291	        st.ensure_files()
   292	        rep = run_h1(st, rehearsal=False, now=NOW)
   293	        self.assertTrue(rep["ok"], rep["failed"])
   294	        self.assertEqual(rep["store"], "live")
   295	
   296	    def test_orphan_post_fails_h1(self):
   297	        t2 = tempfile.TemporaryDirectory(prefix="measure-orphan-")
   298	        self.addCleanup(t2.cleanup)
   299	        root = Path(t2.name) / "root"
   300	        s = Store(root)
   301	        s.ensure_files()
   302	        replay.run(s, log=lambda m: None)
   303	        sc = s.current("scripts", rehearsal=True)[0]
   304	        s.append("posts", {"script_id": sc["id"], "platform": "instagram", "url": "https://example.test/orphan",
   305	                           "posted_at": "2026-11-01T18:00:00Z", "approved_by": "internal_rehearsal",
   306	                           "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture", "ai_label": False,
   307	                           "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
   308	                           "data": {"native_id": "rehearsal-ig-orphan"}}, rehearsal=True, idempotency_key="test:orphan")
   309	        rep = run_h1(s, rehearsal=True, now=NOW)
   310	        self.assertFalse(rep["ok"])
   311	        self.assertIn("posts join to their spec and script; no orphan post or metric", rep["failed"])
   312	
   313	    def test_a_reading_for_an_unknown_post_is_not_stored(self):
   314	        (r,), _ = parsers.parse_ig({"media_id": "nobody", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
   315	                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
   316	        n = len(self.store.read("metrics", rehearsal=True))
   317	        rep = mstore.ingest(self.store, [r], rehearsal=True)
   318	        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
   319	        self.assertEqual(len(self.store.read("metrics", rehearsal=True)), n)
   320	
   321	    def test_early_read_never_counts(self):
   322	        t2 = tempfile.TemporaryDirectory(prefix="measure-early-")
   323	        self.addCleanup(t2.cleanup)
   324	        st = Store(Path(t2.name) / "root")
   325	        st.ensure_files()
   326	        replay.run(st, log=lambda m: None)
   327	        idx = mstore.post_index(st, True)
   328	        post = next(p for p in idx.values() if p["platform"] == "instagram")
   329	        early = (windows.parse_ts(post["posted_at"]).timestamp() + 10 * 3600)
   330	        cap = datetime.fromtimestamp(early, timezone.utc).isoformat().replace("+00:00", "Z")
   331	        nid = post["data"]["native_id"]
   332	        d = {"media_id": nid, "captured_at": cap, "timezone": "UTC", "data": [{"name": "views", "values": [{"value": 1}]}]}
   333	        (r,), _ = parsers.parse_ig(d)
   334	        rep = mstore.ingest(st, [r], rehearsal=True)
   335	        self.assertEqual((rep["stray"], sum(rep["by_window"].values())), (1, 0))
   336	
   337	
   338	if __name__ == "__main__":
   339	    unittest.main()
# Monday review, week 2026-W47  [INTERNAL REHEARSAL]

> Internal rehearsal. These readings are synthetic replays of 24 rehearsal posts, planted to exercise the machine. They say nothing about how real posts perform. Do not act on them outside the machine.

Computed by `analyst-v1.0.0` from the rehearsal tables at 2026-11-19T16:00:30Z, window 7d. Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of the trailing 10 earlier comparable posts (same platform, format and length band, same window), and needs at least 3 of them. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less.

## Decide this Monday

Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.

## Judge calibration

**not tuned: 0 of 30 needed posts have both a judge score and a lift (24 posts exist). No judge threshold or weight was changed.**

## Winners (2)

| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |
|---|---|---|---|---|---|---|---|---|---|
| pst_4c3219e2022cf5faba8c | instagram | instagram day 05 | 9,075 | 1.73 | 1.42 | stakes | proof-shot | reveal | 15-45s |
| pst_4bc96c056d904336a6aa | instagram | instagram day 06 | 9,985 | 1.78 | 1.41 | stakes | proof-shot | contrarian | 15-45s |

Shared by every winner (2): ending_type = stakes; format = short; template = daily-v1; caption_style = word-pop; first_frame_type = proof-shot; length_band = 15-45s. Blocks in common: end-question, hook-title, word-caption.

## Losers (2)

| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |
|---|---|---|---|---|---|---|---|---|---|
| pst_d2d7a19f440f7c14b4c9 | instagram | instagram day 09 | 5,998 | 0.47 | 0.63 | question | hook-card | question | 15-45s |
| pst_66f2c447016fea2df44d | instagram | instagram day 10 | 5,676 | 0.56 | 0.68 | question | hook-card | past-vs-future | 15-45s |

Shared by every loser (2): ending_type = question; format = short; template = daily-v1; caption_style = line; first_frame_type = hook-card; length_band = 15-45s. Blocks in common: end-question, hook-title, word-caption.

Fields that separate them: ending_type: winners stakes, losers question; caption_style: winners word-pop, losers line; first_frame_type: winners proof-shot, losers hook-card.

7 posts sit between the thresholds. 13 posts have no lift yet (fewer than 3 comparable earlier posts, or the metric is unavailable); they are not called.

## One experiment

- **Variable:** ending_type: stakes against question.
- **Hypothesis:** Posts with ending_type=stakes get a higher average-watch lift than posts with ending_type=question, all else equal. Basis: every winner this week shows ending_type=stakes (2 posts) and every loser shows ending_type=question (2 posts). Organic posts, small numbers: a pointer, not proof of cause.
- **Stop rule:** Post 6 per arm (12 posts), one arm per slot, alternating, every other spec field held the same. Stop at the first of: 12 posts read at 7d; 2026-12-31; an arm whose first 3 posts all have lift at or below 0.6 (drop that arm). Judge on average-watch lift only (posts on a platform that gives no avg watch s read are left out of the count and not replaced by another metric). Call a winner only if its median 7d average-watch lift is at least 0.3 higher AND it beats its paired post in at least 5 of 6 pairs; otherwise record 'no difference' and end it.
- **Status:** proposed. A person starts it or drops it.

## Three proposed changes

1. Make first_frame_type = proof-shot the default for the next 5 scripts and pause first_frame_type = hook-card until the 30-post check. All 2 winners share first_frame_type = proof-shot; all 2 losers share first_frame_type = hook-card. Evidence: pst_4c3219e2022cf5faba8c, pst_4bc96c056d904336a6aa, pst_d2d7a19f440f7c14b4c9, pst_66f2c447016fea2df44d. Reversible: yes: one line in the week plan.
2. Make caption_style = word-pop the default for the next 5 scripts and pause caption_style = line until the 30-post check. All 2 winners share caption_style = word-pop; all 2 losers share caption_style = line. Evidence: pst_4c3219e2022cf5faba8c, pst_4bc96c056d904336a6aa, pst_d2d7a19f440f7c14b4c9, pst_66f2c447016fea2df44d. Reversible: yes: one line in the week plan.
3. Re-read the 1 disputed window(s) (instagram day 02 48h) in the platform app and enter the value that shows there; until then they stay out of every lift. Two readings of the same window disagree. Both are kept, neither is used. Reversible: yes.

## Data quality

- 1 window(s) closed with no in-window read (a late read is stored but never fills it): instagram day 07 24h.
- 1 disputed window(s): two readings disagree, both kept, neither used: instagram day 02 48h.
- 45 hold or watch cells are unavailable, shown as unavailable and never as zero.
- 0 orphan posts (no spec). Every post joins to its spec and script.

## What this review cannot say

These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. Nothing here is tuned from it until 30 posts hold both a judge score and a lift.
{
  "checks": [
    {
      "detail": "dashboard.html, dashboard.json, monday.md and review.facts.json exist",
      "name": "files written",
      "ok": true
    },
    {
      "detail": "section order ['business', 'content', 'rehearsal', 'production', 'checks']; first figures on the page: ['biz_paid_pilots', 'biz_accepted_work', 'biz_cash_collected_usd', 'biz_booked_calls', 'cite_prompts_cited']; production counts sit after the rehearsal view",
      "name": "leads with BRIEF section 8 measures",
      "ok": true
    },
    {
      "detail": "banner and label present in section 3; rehearsal figures outside it: 0",
      "name": "rehearsal data is a separate labelled view",
      "ok": true
    },
    {
      "detail": "no URL, no script tag, no external src, href, action, import or url()",
      "name": "page loads nothing from the network",
      "ok": true
    },
    {
      "detail": "109 figures in dashboard.json, 109 distinct on the page; duplicates: []",
      "name": "figure list matches the page",
      "ok": true
    },
    {
      "detail": "8 unavailable figures all read 'unavailable'",
      "name": "unknown figures read unavailable, never 0",
      "ok": true
    },
    {
      "detail": "2 winners share {'caption_style': 'word-pop', 'ending_type': 'stakes', 'first_frame_type': 'proof-shot', 'format': 'short', 'length_band': '15-45s', 'template': 'daily-v1'}; 2 losers share {'caption_style': 'line', 'ending_type': 'question', 'first_frame_type': 'hook-card', 'format': 'short', 'length_band': '15-45s', 'template': 'daily-v1'}",
      "name": "monday.md has winners and losers with shared spec fields",
      "ok": true
    },
    {
      "detail": "1 experiment; stop rule: Post 6 per arm (12 posts), one arm per slot, alternating, every other spec field held the same. Stop at the first of: 12 posts read at 7d; 2026-12-31; an arm whose first 3 posts all have lift at or below 0.6 (drop that arm). Judge on average-watch lift only (posts on a platform that gives no avg watch s read are left out of the count and not replaced by another metric). Call a winner only if its median 7d average-watch lift is at least 0.3 higher AND it beats its paired post in at least 5 of 6 pairs; otherwise record 'no difference' and end it.",
      "name": "one experiment with a stop rule",
      "ok": true
    },
    {
      "detail": "3 numbered changes in monday.md, 3 in the facts",
      "name": "three proposed changes",
      "ok": true
    },
    {
      "detail": "not tuned: 0 of 30 needed posts have both a judge score and a lift (24 posts exist). No judge threshold or weight was changed.",
      "name": "\"not tuned\" below 30 posts",
      "ok": true
    },
    {
      "detail": "1 experiment row(s) status ['proposed']; 1 review row(s), decided_by [None]",
      "name": "experiment and review rows stored, nothing applied",
      "ok": true
    },
    {
      "detail": "109 page figures checked ({'derived': 51, 'sql': 50, 'unavailable': 8}), 4 monday.md cells; mismatches: 0; sample of 10 all match: True",
      "name": "figures match the SQL (10-figure spot check plus all)",
      "ok": true
    }
  ],
  "failed": [],
  "human": "Monday read-through: a person reads monday.md and says whether the winners and losers make sense; see human-H2.md",
  "id": "H2",
  "ok": true,
  "out_dir": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning"
}
{
  "ai_generated": false,
  "analyst": "analyst-v1.0.0",
  "approval_ref": null,
  "content_digest": "54e9d02f1cda0e9e5e45423193cc7669899d320e6316ff9deb5d11ed8ba910b0",
  "created_at": "2026-11-19T16:00:31Z",
  "h1_ok": true,
  "h2_cmd_ok": true,
  "higgsfield": [],
  "inputs": [],
  "internal_rehearsal": true,
  "judge": null,
  "models": [],
  "outputs": [
    {
      "bytes": 250445,
      "path": "dashboard.html",
      "role": "learning-file",
      "sha256": "f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7"
    },
    {
      "bytes": 61574,
      "path": "dashboard.json",
      "role": "learning-file",
      "sha256": "ca70f45a5b5245c338c3d4c1bdd739fbad227f5b41bec1e11c14a1dad0f290ec"
    },
    {
      "bytes": 5250,
      "path": "monday.md",
      "role": "learning-file",
      "sha256": "9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e"
    },
    {
      "bytes": 66116,
      "path": "review.facts.json",
      "role": "learning-file",
      "sha256": "a46da33b50fba356ce7fd986a770b95f28034bb4ebcb7034124e1e60043d55b1"
    },
    {
      "bytes": 1951,
      "path": "spotcheck.json",
      "role": "learning-file",
      "sha256": "d251e983b9c332878f196bbafdf521e4ba8423d9f5e1880f9955b7973a05d16a"
    },
    {
      "bytes": 406,
      "path": "rights.json",
      "role": "learning-file",
      "sha256": "484f08ee03b2aa943f1fdb5cd69db68be30a0827c5d9ab51c6c4e9bdd9b7b00c"
    },
    {
      "bytes": 2257,
      "path": "checks/H1.json",
      "role": "learning-file",
      "sha256": "22619387300db25f47b20919fd1572877419dffaa51c9fcf1ad4d11c284775aa"
    },
    {
      "bytes": 3465,
      "path": "checks/H2.json",
      "role": "learning-file",
      "sha256": "dcfdae623e5a443184288611f50234184005bc2bc3c9e55d5da14ded2c3d3449"
    }
  ],
  "pipeline": "learn",
  "prompt_versions": {
    "analyst": "analyst-v1.0.0"
  },
  "qc": null,
  "rights": {
    "ai_disclosure": "none: every figure is computed by code; no model wrote a number",
    "inputs": [
      "data/_rehearsal/metrics.jsonl",
      "data/_rehearsal/posts.jsonl",
      "data/_rehearsal/specs.jsonl",
      "data/_rehearsal/scripts.jsonl"
    ],
    "internal_rehearsal": true,
    "licence": "owned by ZeroSum Solutions",
    "scope": "internal review only",
    "source": "the engine's own rehearsal rows"
  },
  "run_id": "learn-20261119T160030Z-336124",
  "schema_version": 1,
  "tools": {}
}
{
  "ai_disclosure": "none: every figure is computed by code; no model wrote a number",
  "inputs": [
    "data/_rehearsal/metrics.jsonl",
    "data/_rehearsal/posts.jsonl",
    "data/_rehearsal/specs.jsonl",
    "data/_rehearsal/scripts.jsonl"
  ],
  "internal_rehearsal": true,
  "licence": "owned by ZeroSum Solutions",
  "scope": "internal review only",
  "source": "the engine's own rehearsal rows"
}
# HUMAN: Monday read-through (rubric H2, human half)

status: WAITING FOR A PERSON. Nothing below is filled in by the engine.

Everything the engine can check is checked: `bin/engine learn verify` prints `H2 CMD PASS`, and every dashboard figure equals its SQL
(`spotcheck.json`). What a program cannot judge is whether the Monday review reads sensibly to the person who will act on it.

## What the person does (about 10 minutes)

1. Open `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/dashboard.html`. Check that the business measures lead, and that the rehearsal view is plainly labelled as rehearsal.
2. Read `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/monday.md` as if it were a real Monday. Answer the four questions below.
3. Record the answers by editing the block below. Then record a yes or no on each of the three changes and the experiment (the `reviews` row's `decided_by` stays empty until a person sets it).

## Questions

1. Could you decide on all three changes and the experiment from `monday.md` alone, without opening any other file? (yes / no, and what was missing)
2. Do the winners and losers, and the spec fields they share, match what you would have guessed from watching the posts? (This is rehearsal data planted to separate, so "yes" proves the machine, not the content.)
3. Is the "not tuned" line clear about why nothing about the judges changed?
4. Does anything on the dashboard read as a success claim that the data does not support?

## Record

reviewer: ______ (name)
date: ______
Q1: ______
Q2: ______
Q3: ______
Q4: ______
changes accepted: ______ of 3
experiment: start / drop / change

H2 is complete only when this block is filled in by a person.

exec
/bin/zsh -lc "cat bin/engine; cat 03-pipelines/_lib/paths.py; sed -n '1,240p' 03-pipelines/_lib/data.py; sed -n '1,220p' 03-pipelines/_lib/db.py; rg -n 'experiments|reviews|judgements|posts' data/schema.json; cat 06-templates/dashboard/dashboard.template.html; cat 06-templates/dashboard/README.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine

FOLDERS = (
    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    "07-outputs", "08-audit", "data", "assets",
)


def engine_root() -> Path:
    override = os.environ.get("ZS_ENGINE_ROOT")
    return Path(override).resolve() if override else DEFAULT_ROOT


def pipelines_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "03-pipelines"


def data_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "data"


def bootstrap() -> Path:
    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    p = str(_THIS.parents[1])
    if p not in sys.path:
        sys.path.insert(0, p)
    return engine_root()


def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    root = root or engine_root()
    p = Path(path)
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return p.as_posix()
"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.

Guarantees
  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
    one unterminated tail.
  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
    complete valid row, only the missing newline is repaired.
  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
  * Rehearsal rows go to data/_rehearsal/ and never count as live.
  * Corrections append a superseding row. Rows are never edited in place.
  * `audit` rows form a hash chain computed under the same lock.
"""
from __future__ import annotations

import base64
import fcntl
import json
import os
import secrets
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from . import paths, schema
from .atomic import atomic_write_bytes, fsync_dir
from .hashing import sha256_bytes, sha256_json

LOCK_TIMEOUT_S = 60.0
GENESIS_HASH = "0" * 64


class LockTimeout(RuntimeError):
    pass


class StaleCorrection(RuntimeError):
    """The row to correct was already superseded (two writers corrected the same predecessor)."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    written to both stores gives two different ids."""
    if idem is not None:
        ns = table + (":rehearsal" if rehearsal else "")
        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"


@dataclass
class AppendResult:
    row: dict
    written: bool            # False when an idempotency key already existed
    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled


@dataclass
class ScanReport:
    table: str
    path: str
    rows: int
    bad_lines: list[tuple[int, str]]      # (line number, reason)
    torn_tail: bool

    @property
    def ok(self) -> bool:
        return not self.bad_lines and not self.torn_tail


class _Index:
    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    __slots__ = ("inode", "offset", "ids", "idem")

    def __init__(self) -> None:
        self.inode = -1
        self.offset = 0
        self.ids: set[str] = set()
        self.idem: dict[str, dict] = {}


class Store:
    def __init__(self, root: str | Path | None = None):
        self.root = Path(root).resolve() if root else paths.engine_root()
        self.dir = paths.data_dir(self.root)
        self.rehearsal_dir = self.dir / "_rehearsal"
        self.quarantine_dir = self.dir / "_quarantine"
        self.lock_path = self.dir / ".writer.lock"
        self._indexes: dict[str, _Index] = {}
        self._lock_depth = 0
        self._lock_fd: int | None = None

    # ---- paths ----------------------------------------------------------------------------
    def table_path(self, table: str, rehearsal: bool = False) -> Path:
        if table not in schema.TABLES:
            raise KeyError(f"unknown table {table!r}")
        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"

    def ensure_files(self) -> None:
        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
        self.dir.mkdir(parents=True, exist_ok=True)
        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            for t in schema.TABLE_NAMES:
                p = self.table_path(t)
                if not p.exists():
                    p.touch()

    # ---- the one writer lock --------------------------------------------------------------
    @contextmanager
    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
        if self._lock_depth:                       # re-entrant inside one process
            self._lock_depth += 1
            try:
                yield
            finally:
                self._lock_depth -= 1
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
        deadline = time.monotonic() + timeout
        try:
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > deadline:
                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
                    time.sleep(0.005)
            self._lock_fd, self._lock_depth = fd, 1
            try:
                yield
            finally:
                self._lock_depth, self._lock_fd = 0, None
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    # ---- quarantine -----------------------------------------------------------------------
    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
        entry = {
            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
            "raw_b64": base64.b64encode(raw).decode("ascii"),
            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
        }
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        with open(qp, "ab") as f:
            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        fsync_dir(self.quarantine_dir)

    def quarantined(self, table: str) -> list[dict]:
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        if not qp.exists():
            return []
        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]

    def _repair_tail(self, table: str, path: Path) -> str | None:
        """Under the lock: handle bytes after the last newline. Returns what was done."""
        if not path.exists() or path.stat().st_size == 0:
            return None
        with open(path, "rb") as f:
            data = f.read()
        if data.endswith(b"\n"):
            return None
        cut = data.rfind(b"\n") + 1
        tail = data[cut:]
        ok = False
        try:
            row = json.loads(tail.decode("utf-8"))
            ok = isinstance(row, dict) and not schema.validate(table, row)
        except (UnicodeDecodeError, json.JSONDecodeError):
            ok = False
        if ok:
            with open(path, "ab") as f:
                f.write(b"\n")
                f.flush()
                os.fsync(f.fileno())
            self._indexes.pop(str(path), None)
            return "newline_added"
        self._quarantine(table, tail, "torn_tail", path)
        fd = os.open(path, os.O_RDWR)
        try:
            os.ftruncate(fd, cut)
            os.fsync(fd)
        finally:
            os.close(fd)
        self._indexes.pop(str(path), None)
        return "quarantined"

    # ---- index ----------------------------------------------------------------------------
    def _index(self, path: Path) -> _Index:
        key = str(path)
        idx = self._indexes.get(key)
        if idx is None:
            idx = self._indexes[key] = _Index()
        try:
            st = path.stat()
        except FileNotFoundError:
            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
            return idx
        if st.st_ino != idx.inode or st.st_size < idx.offset:
            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
        if st.st_size > idx.offset:
            with open(path, "rb") as f:
                f.seek(idx.offset)
                chunk = f.read()
            end = chunk.rfind(b"\n") + 1            # only complete lines
            for line in chunk[:end].splitlines():
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(row, dict):
                    if "id" in row:
                        idx.ids.add(row["id"])
                    if row.get("idempotency_key") is not None:
                        idx.idem.setdefault(row["idempotency_key"], row)
            idx.offset += end
        return idx

    # ---- append ---------------------------------------------------------------------------
    def append(self, table: str, row: dict, *, rehearsal: bool = False,
               idempotency_key: str | None = None) -> AppendResult:
        t = schema.TABLES.get(table)
        if t is None:
            raise KeyError(f"unknown table {table!r}")
        row = dict(row)
        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
"""Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.

Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
row never hides a live one). The primary key is (id, rehearsal).
"""
from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path

from . import schema
from .atomic import fsync_dir
from .data import Store, utc_now

DB_NAME = "engine.sqlite"
USER_VERSION = 1


def db_path(store: Store) -> Path:
    return store.dir / DB_NAME


def _ddl(t: schema.Table) -> list[str]:
    cols = []
    for f in t.all_fields():
        if f.name == "rehearsal":
            continue
        cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    cols.append('"raw" TEXT NOT NULL')
    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
             f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
             f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    return stmts


def _cell(f: schema.Field, v):
    if v is None:
        return None
    if f.type in ("json", "strs"):
        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    if f.type == "bool":
        return 1 if v else 0
    return v


def rebuild(store: Store | None = None) -> dict:
    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    store = store or Store()
    target = db_path(store)
    store.dir.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
        if stale.exists():
            stale.unlink()
    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    con = sqlite3.connect(tmp)
    try:
        con.execute("PRAGMA journal_mode=DELETE")
        for t in schema.TABLES.values():
            for stmt in _ddl(t):
                con.execute(stmt)
            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
                f'VALUES ({", ".join("?" * len(names))})'
            fmap = t.field_map()
            expect = {False: 0, True: 0}
            inserted = {False: 0, True: 0}
            with store.writer_lock():                      # a consistent read of the files
                for flag in (False, True):
                    path = store.table_path(t.name, flag)
                    for _, row, err in store._iter_file(t.name, path):
                        if row is None:
                            report["skipped_lines"] += 1
                            continue
                        expect[flag] += 1
                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
                        con.execute(q, vals)
                        inserted[flag] += 1
            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
            if inserted != expect:
                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
        con.execute(f"PRAGMA user_version={USER_VERSION}")
        con.commit()
    except BaseException:
        con.close()
        tmp.unlink(missing_ok=True)
        raise
    con.close()
    fd = os.open(tmp, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, target)
    fsync_dir(target.parent)
    report["path"] = str(target)
    return report


def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
    store = store or Store()
    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
    try:
        out = {}
        for name in schema.TABLE_NAMES:
            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
            out[name] = {"live": live, "rehearsal": reh}
        return out
    finally:
        con.close()


def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
    store = store or Store()
    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
            for name in schema.TABLE_NAMES}


def verify(store: Store | None = None) -> tuple[bool, list[str]]:
    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
    store = store or Store()
    if not db_path(store).exists():
        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
    a, b = jsonl_counts(store), sqlite_counts(store)
    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
    return not diffs, diffs
648:    "experiments": {
885:    "judgements": {
1233:    "posts": {
1402:    "reviews": {
<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="design-source" content="05-brand/brand.json tokens (canvas, card, accent #847dff, Inter, Cormorant Garamond, Roboto Mono; style origin-nature) as used by 06-templates/review and 06-templates/video/daily-v1">
<title>__TITLE__</title>
<style>
/*__FONTS__*/
:root{
  color-scheme:dark;
  --canvas:#050505; --card:#0f0f0f; --edge:#191919; --rule:#282828; --muted:#555555; --support:#9b9b9b;
  --heading:#fafafa; --white:#ffffff; --accent:#847dff; --accent-2:#219ff8;
  --ok:#5fd39a; --bad:#ff6b6b; --warn:#f3c969;
  --sans:"Inter",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;
  --display:"Cormorant Garamond",Georgia,serif;
  --mono:ui-monospace,"SF Mono",Menlo,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--canvas);color:var(--white);font:500 15px/1.5 var(--sans);-webkit-font-smoothing:antialiased}
a{color:var(--accent)}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px 90px}
header.top{padding:34px 0 10px}
.eyebrow{font:500 12px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support)}
h1{font:300 clamp(36px,6.4vw,64px)/1.02 var(--display);color:var(--heading);margin:8px 0 6px;letter-spacing:-.01em}
h1 em{color:var(--accent);font-style:italic}
h2{font:700 13px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support);margin:0 0 6px;display:flex;align-items:center;gap:10px}
h2 .n{color:var(--accent)}
h3{font:700 12px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support);margin:22px 0 8px}
.sub{color:var(--support);max-width:72ch;margin:0}
.lede{color:var(--support);max-width:72ch;margin:0 0 16px}
nav.find{position:sticky;top:0;z-index:20;background:rgba(5,5,5,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--edge);margin:0 -16px;padding:10px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
nav.find a{padding:8px 14px;border:1px solid var(--rule);border-radius:999px;color:var(--heading);text-decoration:none;font-weight:700;font-size:14px;background:var(--card);min-height:40px;display:inline-flex;align-items:center}
nav.find a:hover,nav.find a:focus-visible{border-color:var(--accent);outline:none;color:var(--white)}
nav.find a.primary{background:var(--accent);border-color:var(--accent);color:#050505}
nav.find .stamp{margin-left:auto;font:500 12px var(--mono);color:var(--support)}
section{margin-top:40px}
.card{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:18px}
.tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:6px;min-height:168px}
.tile.wide{grid-column:span 2}
.tile .k{font:700 11px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support)}
.tile .big{font:300 clamp(40px,5.4vw,60px)/1 var(--display);color:var(--heading);letter-spacing:-.01em}
.tile .big small{font:500 15px var(--sans);color:var(--support);letter-spacing:0}
.tile.na{border-style:dashed;border-color:var(--rule)}
.tile.na .big{font:italic 300 30px/1.1 var(--display);color:var(--support)}
.tile .why{color:var(--support);font-size:13px;margin-top:auto}
.tile .src{font:500 11px var(--mono);color:var(--muted)}
@media(max-width:900px){.tiles{grid-template-columns:1fr 1fr}.tile.wide{grid-column:span 2}}
@media(max-width:560px){.tiles{grid-template-columns:1fr}.tile.wide{grid-column:auto}}
.eng{width:100%;margin-top:6px}
.fig-na{font-style:italic;color:var(--support)}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;font:700 12px var(--mono);letter-spacing:.06em}
.pill.ok{background:rgba(95,211,154,.14);color:var(--ok)} .pill.bad{background:rgba(255,107,107,.14);color:var(--bad)}
.pill.warn{background:rgba(243,201,105,.14);color:var(--warn)} .pill.info{background:rgba(155,155,155,.14);color:var(--support)}
table{border-collapse:collapse;width:100%}
th{font:700 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support);text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);white-space:nowrap}
td{padding:8px 10px;border-bottom:1px solid var(--edge);vertical-align:middle;font-size:14px}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
td.v{font-family:var(--mono);font-size:12.5px;color:var(--support);word-break:break-word}
.scroll{overflow-x:auto}
.banner{margin:0 0 14px;padding:12px 16px;border:1px solid var(--warn);border-radius:10px;color:var(--warn);background:rgba(243,201,105,.06);font-weight:700}
.rehearsal{border:1px solid var(--warn);border-radius:18px;padding:20px;background:linear-gradient(180deg,rgba(243,201,105,.05),rgba(243,201,105,0) 220px)}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:12px 0}
.kpi{background:var(--card);border:1px solid var(--edge);border-radius:12px;padding:14px}
.kpi .k{font:700 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support)}
.kpi .v{font:300 34px/1.1 var(--display);color:var(--heading);margin-top:4px}
@media(max-width:820px){.kpis{grid-template-columns:1fr 1fr}}
.track{position:relative;height:12px;background:#000;border:1px solid var(--rule);border-radius:6px;min-width:150px}
.track .bar{position:absolute;left:0;top:0;bottom:0;border-radius:5px;background:var(--support)}
.track .bar.win{background:var(--ok)} .track .bar.lose{background:var(--bad)}
.track .ref{position:absolute;top:-3px;bottom:-3px;width:0;border-left:1px dashed var(--muted)}
.lv{font:500 12px var(--mono);color:var(--heading);margin-left:8px}
.cell{display:inline-block;min-width:34px;text-align:center}
.st-ok{color:var(--ok)} .st-missed{color:var(--bad)} .st-disputed{color:var(--warn)} .st-open{color:var(--muted)}
.legend{display:flex;gap:16px;flex-wrap:wrap;color:var(--support);font-size:13px;margin-top:10px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
details{margin-top:8px} summary{cursor:pointer;color:var(--support);font:500 12px var(--mono)}
pre{background:#000;border:1px solid var(--rule);border-radius:10px;padding:12px;color:var(--heading);overflow-x:auto;font:500 12px/1.5 var(--mono);white-space:pre-wrap;word-break:break-word}
.muted{color:var(--support)} .mono{font-family:var(--mono)}
.foot{margin-top:50px;color:var(--support);font-size:13px;border-top:1px solid var(--edge);padding-top:16px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="eyebrow">__EYEBROW__</div>
  <h1>What moved a <em>paid pilot</em>?</h1>
  <p class="sub">__LEDE__</p>
</header>
<nav class="find" aria-label="Sections">
  <a class="primary" href="#business">Business measures</a>
  <a href="#content">Content learning</a>
  <a href="#rehearsal">Rehearsal view</a>
  <a href="#production">Production counts</a>
  <a href="#checks">How figures are checked</a>
  <span class="stamp">__STAMP__</span>
</nav>
<!--__BODY__-->
</div>
</body>
</html>
# Dashboard template

`dashboard.template.html` is the shell for `engine learn dashboard`. It holds the style (brand tokens from
`05-brand/brand.json`, style origin-nature: canvas `#050505`, card `#0f0f0f`, accent `#847dff`, Inter, Cormorant Garamond, Roboto Mono)
and four placeholders: `/*__FONTS__*/` (the brand fonts, inlined as base64), `__TITLE__`, `__EYEBROW__`, `__LEDE__`, `__STAMP__`
and `<!--__BODY__-->`. The page loads nothing from the network and runs no script.

Order is fixed (BRIEF section 8): business measures first (paid pilots, accepted work, cash collected, booked calls, citations on
the 20 target prompts), then content learning, then the labelled rehearsal view, then production counts (capacity, not success).
A number that is not known reads "unavailable", never 0. Every figure is a `<span data-figure="id" data-value="...">` with a
SQL line in the "How figures are checked" table; `engine learn spotcheck` re-runs the SQL on `data/engine.sqlite` and compares.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "command -v python3; command -v mise; command -v uv; rg --files -g '*mise*' -g '.python-version' ..; sed -n '1,212p' 03-pipelines/measure/tests/test_measure.py; sed -n '208,241p' 03-pipelines/measure/parsers.py; sed -n '188,225p' 03-pipelines/learn/review.py; sed -n '648,720p' data/schema.json; sed -n '885,960p' data/schema.json; sed -n '1402,1460p' data/schema.json; rg -n 'subject_id|mean|judge' 03-pipelines/judge/{core,store,cli,record,verdict}.py; rg -n 'protect|human|decided_by|experiment' 03-pipelines/_lib/{data,schema,builtin_cli}.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./.local/share/mise/shims/python3
/opt/homebrew/bin/mise
/opt/homebrew/bin/uv
../marketing-engine/07-outputs/acceptance-01/email/bad/bad-promise.eml
"""Measure (P11) in a throwaway store: windows, parsers, replay, late read, dedupe, conflict, unavailable, orphan, hold, H1."""
from __future__ import annotations

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib.data import Store
from measure import business, normalise, parsers, replay, store as mstore, windows
from measure.verify import run_h1

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)


class Windows(unittest.TestCase):
    def test_boundaries(self):
        c = windows.classify
        self.assertIsNone(c(23.9))                 # early: never counts
        self.assertEqual(c(24.0), "24h")
        self.assertEqual(c(30.0), "24h")
        self.assertIsNone(c(30.1))                 # past tolerance
        self.assertEqual(c(48.5), "48h")
        self.assertIsNone(c(41.0))                 # the late first read in the replay
        self.assertEqual(c(168), "7d")
        self.assertEqual(c(180), "7d")
        self.assertIsNone(c(180.5))

    def test_age_counts_from_publication(self):
        self.assertAlmostEqual(windows.age_hours("2026-10-24T18:00:00Z", "2026-10-25T18:30:00-07:00"), 24.5 + 7)
        with self.assertRaises(ValueError):
            windows.parse_ts("2026-10-24T18:00:00")


class Parsers(unittest.TestCase):
    def ig(self, **over):
        vals = {"views": 1000, "reels_skip_rate": 0.4, "ig_reels_avg_watch_time": 8000, "ig_reels_video_view_total_time": 8000000,
                "saved": 10, "shares": 5, "follows": 1}
        vals.update(over)
        return {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
                "data": [{"name": k, "values": [{"value": v}]} for k, v in vals.items() if v is not None]}

    def test_hold_is_one_minus_skip_with_numerator(self):
        (r,), errs = parsers.parse_ig(self.ig())
        self.assertEqual(errs, [])
        c = r.values["three_sec_hold"]
        self.assertAlmostEqual(c["value"], 0.6)
        self.assertEqual((c["numerator"], c["denominator"]), (600, 1000))
        self.assertEqual(c["field"], "reels_skip_rate")

    def test_hold_never_from_average_watch(self):
        (r,), _ = parsers.parse_ig(self.ig(reels_skip_rate=None))
        self.assertNotIn("three_sec_hold", r.values)
        self.assertIn("avg_watch_s", r.values)          # watch time is there; hold is not guessed from it
        self.assertIn("three_sec_hold", r.unavailable)

    def test_missing_metric_is_unavailable_not_zero(self):
        (r,), _ = parsers.parse_ig(self.ig(ig_reels_avg_watch_time=None, ig_reels_video_view_total_time=None))
        self.assertNotIn("avg_watch_s", r.values)
        self.assertEqual(normalise.display("avg_watch_s", None), "unavailable")

    def test_bad_record_is_an_error_not_a_zero(self):
        out, errs = parsers.parse_ig(self.ig(reels_skip_rate=40))      # a percent where a fraction is required
        self.assertEqual(out, [])
        self.assertEqual(len(errs), 1)
        out, errs = parsers.parse_ig(self.ig(views=-3))
        self.assertEqual((out, len(errs)), ([], 1))

    def test_timezone_is_required(self):
        d = self.ig()
        d["timezone"] = ""
        out, errs = parsers.parse_ig(d)
        self.assertEqual(out, [])
        self.assertIn("timezone", errs[0])

    def test_manual_record_needs_confirmation(self):
        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
               "confirmation": {"mode": "fixture", "confirmed": True}, "fields": {"views": 10}}
        out, errs = parsers.parse_manual(rec)                      # fixture mode only inside the rehearsal
        self.assertEqual((out, len(errs)), ([], 1))
        out, errs = parsers.parse_manual(rec, allow_fixture=True)
        self.assertEqual((len(out), errs), (1, []))
        rec["confirmation"] = {"mode": "human", "confirmed": False}
        out, errs = parsers.parse_manual(rec)
        self.assertEqual((out, len(errs)), ([], 1))

    def test_tiktok_has_no_hold(self):
        csv_text = "Video ID,Video title,Video views,Shares,Saves,New followers,Average watch time (s),Total play time (s)\nt1,x,100,5,6,1,7.0,700\n"
        (r,), errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="UTC")
        self.assertEqual(errs, [])
        self.assertNotIn("three_sec_hold", r.values)


class Hardening(unittest.TestCase):
    """The review's defects: bad input must read unavailable or refuse with a reason, never crash and never turn into zero."""

    def test_timezone_must_be_a_real_iana_name(self):
        d = {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "Mars/Olympus",
             "data": [{"name": "views", "values": [{"value": 5}]}]}
        out, errs = parsers.parse_ig(d)
        self.assertEqual(out, [])
        self.assertIn("IANA", errs[0])
        d["timezone"] = "America/Los_Angeles"
        self.assertEqual(len(parsers.parse_ig(d)[0]), 1)

    def test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash(self):
        csv_text = "Video ID,Video views\nt1,100\n"
        out, errs = parsers.parse_file("tiktok_studio_csv", csv_text)
        self.assertEqual(out, [])
        self.assertEqual(len(errs), 1)
        out, errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="Nowhere/Land")
        self.assertEqual((out, len(errs)), ([], 1))

    def test_confirmation_needs_a_reference(self):
        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
               "confirmation": {"mode": "human", "confirmed": True}, "fields": {"views": 10}}
        out, errs = parsers.parse_manual(rec)
        self.assertEqual((out, len(errs)), ([], 1))
        self.assertIn("ref", errs[0])
        rec["confirmation"]["ref"] = "checked against screenshot 3 by a person"
        self.assertEqual(len(parsers.parse_manual(rec)[0]), 1)

    def test_youtube_hold_is_never_inferred_from_average_view_duration(self):
        (r,), errs = parsers.parse_youtube({"video_id": "v1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
                                            "rows": {"views": 100, "averageViewDuration": 20, "estimatedMinutesWatched": 33.3}})
        self.assertEqual(errs, [])
        self.assertNotIn("three_sec_hold", r.values)
        self.assertIn("three_sec_hold", r.unavailable)
        self.assertIn("avg_watch_s", r.values)

    def test_naive_post_time_is_an_orphan_not_a_crash(self):
        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
        self.addCleanup(t.cleanup)
        st = Store(Path(t.name) / "root")
        st.ensure_files()
        replay.run(st, log=lambda m: None)
        idx = {("instagram", "naive-1"): {"id": "p-naive", "posted_at": "2026-11-01T18:00:00"}}
        (r,), _ = parsers.parse_ig({"media_id": "naive-1", "captured_at": "2026-11-05T18:00:00Z", "timezone": "UTC",
                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
        orig = mstore.post_index
        mstore.post_index = lambda store, rehearsal: idx
        try:
            rep = mstore.ingest(st, [r], rehearsal=True)
        finally:
            mstore.post_index = orig
        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
        self.assertIn("timezone-aware", rep["orphans"][0]["reason"])

    def test_bad_now_is_a_clean_message(self):
        from measure import cli
        class A:
            now = "2026-11-19T09:00:00"
        with self.assertRaises(SystemExit) as cm:
            cli._now(A())
        self.assertIn("timezone", str(cm.exception))
        A.now = "2026-11-19T09:00:00Z"
        self.assertEqual(cli._now(A()), datetime(2026, 11, 19, 9, tzinfo=timezone.utc))


class BusinessExport(unittest.TestCase):
    def load(self, text: str, now=NOW):
        t = tempfile.TemporaryDirectory(prefix="measure-biz-")
        self.addCleanup(t.cleanup)
        root = Path(t.name)
        (root / "data").mkdir()
        if text is not None:
            (root / "data" / "business_export.json").write_text(text)
        return business.load(root, now=now)

    def test_missing_file_is_all_unavailable(self):
        r = self.load(None)
        self.assertFalse(r["present"])
        self.assertTrue(all(v is None for v in r["values"].values()))

    def test_nan_infinity_negative_bool_string_and_fraction_are_refused(self):
        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":Infinity,"cash_collected_usd":-5,'
                      '"booked_calls":1.5,"attribution":{"direct":true,"self_reported":"3","unattributed":2}}')
        self.assertTrue(r["present"])
        self.assertTrue(all(v is None for v in r["values"].values()), r["values"])
        self.assertEqual(r["attribution"], {"direct": None, "self_reported": None, "unattributed": 2})
        self.assertGreaterEqual(len(r["problems"]), 6)

    def test_a_list_or_garbage_does_not_crash(self):
        for text in ("[1,2]", "not json", "123", '{"as_of": 5}', '{"as_of": "2026-11-19T00:00:00", "paid_pilots": 3}', '{"attribution": 4}'):
            r = self.load(text)
            self.assertTrue(all(v is None for v in r["values"].values()), (text, r["values"]))
            self.assertTrue(r["problems"], text)

    def test_zero_is_shown_only_when_the_export_says_zero(self):
        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":0,"cash_collected_usd":1500.5}')
        self.assertEqual(r["values"]["paid_pilots"], 0)
        self.assertIsNone(r["values"]["booked_calls"])
        self.assertEqual(business.show("usd", 1500.5), "$1,500")  # display rounds whole dollars
        self.assertEqual(business.show("count", None), "unavailable")

    def test_a_stale_export_is_flagged(self):
        r = self.load('{"as_of":"2026-10-01T00:00:00Z","paid_pilots":1}')
        self.assertTrue(r["stale"])
        self.assertTrue(any("stale" in x for x in r["problems"]))


class Replay(unittest.TestCase):
    """One replay shared by the class: it is the slow part."""

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="measure-test-")
        cls.store = Store(Path(cls._tmp.name) / "root")
        cls.store.ensure_files()
        cls.total = replay.run(cls.store, log=lambda m: None)

    modes = CONFIRM_MODES + (("fixture",) if allow_fixture else ())
    out, errs = [], []
    for i, c in enumerate(recs):
        where = f"{origin}[{i}]"
        try:
            conf = c.get("confirmation") or {}
            if conf.get("confirmed") is not True or conf.get("mode") not in modes:
                raise ParseError(f"not confirmed: needs confirmation.mode in {list(modes)} and confirmed=true")
            if conf["mode"] in CONFIRM_MODES and not (isinstance(conf.get("ref"), str) and conf["ref"].strip()):
                raise ParseError("not confirmed: a jev or human confirmation needs confirmation.ref (the Jev run id or the person's note)")
            f = c["fields"]
            r = Reading(str(c["native_id"]), c["platform"], _ts(c.get("captured_at"), "captured_at"), "manual_screenshot",
                        _tz(c.get("timezone")), c.get("native_window", "as shown in the screenshot"), origin=where,
                        confirmation={"mode": conf["mode"], "ref": conf.get("ref"), "screenshot": c.get("screenshot_ref")})
            views = None
            if f.get("views") is not None:
                r.values["views"] = count_cell(f["views"], "views", "views")
                views = r.values["views"]["value"]
            for col in ("sends", "saves", "follows"):
                if f.get(col) is not None:
                    r.values[col] = count_cell(f[col], col, col)
            if f.get("three_sec_hold") is not None:
                cell = hold_cell(f["three_sec_hold"], views, "three_sec_hold", is_hold=True)
                if cell:
                    r.values["three_sec_hold"] = cell
            if f.get("avg_watch_s") is not None:
                cell = mean_watch_cell(f["avg_watch_s"], f.get("total_watch_s"), views, "avg_watch_s")
                if cell:
                    r.values["avg_watch_s"] = cell
            out.append(finish(r))
        except (ParseError, KeyError, TypeError, AttributeError) as e:
            errs.append(f"{where}: {e}")
    return out, errs

def _shared_line(g: dict, who: str) -> str:
    if not g["n"]:
        return f"No {who} this week."
    allv = "; ".join(f"{k} = {v}" for k, v in g["all"].items()) or "no field is the same across all of them"
    most = "; ".join(f"{k} = {v[0]} ({v[1]} of {g['n']})" for k, v in g["most"].items())
    blocks = ", ".join(g["blocks_all"]) or "none in common"
    s = f"Shared by every {who[:-1]} ({g['n']}): {allv}. Blocks in common: {blocks}."
    return s + (f" Common but not universal: {most}." if most else "")


def render_md(f: dict) -> str:
    rh = f["store"] == "rehearsal"
    L: list[str] = []
    L.append(f"# Monday review, week {f['week']}" + ("  [INTERNAL REHEARSAL]" if rh else ""))
    L.append("")
    if rh:
        L.append("> Internal rehearsal. These readings are synthetic replays of 24 rehearsal posts, planted to exercise the machine. "
                 "They say nothing about how real posts perform. Do not act on them outside the machine.")
        L.append("")
    L.append(f"Computed by `{f['analyst']}` from the {f['store']} tables at {f['generated_for']}, window {f['window']}. "
             f"Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of "
             f"the trailing {f['thresholds']['trailing']} earlier comparable posts (same platform, format and length band, same window), "
             f"and needs at least {f['thresholds']['min_baseline']} of them. Winner: lift {f['thresholds']['win_at']} or more on 3-second hold or average watch. "
             f"Loser: {f['thresholds']['lose_at']} or less.")
    L.append("")
    L.append("## Decide this Monday")
    L.append("")
    L.append("Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.")
    L.append("")
    L.append("## Judge calibration")
    L.append("")
    L.append(f"**{f['calibration']['line']}**")
    L.append("")
    L.append(f"## Winners ({len(f['winners'])})")
    L.append("")
    L += _table(f["winners"]) if f["winners"] else ["No winners this week."]
    L.append("")
    L.append(_shared_line(f["shared_winners"], "winners"))
    "experiments": {
      "doc": "",
      "fields": {
        "created_at": {
          "required": true,
          "type": "ts"
        },
        "data": {
          "required": false,
          "type": "json"
        },
        "ended_at": {
          "required": false,
          "type": "ts"
        },
        "hypothesis": {
          "required": false,
          "type": "str"
        },
        "id": {
          "required": true,
          "type": "str"
        },
        "idempotency_key": {
          "required": false,
          "type": "str"
        },
        "rehearsal": {
          "required": false,
          "type": "bool"
        },
        "result": {
          "required": false,
          "type": "json"
        },
        "rights_note": {
          "required": true,
          "type": "str"
        },
        "source_url": {
          "required": true,
          "type": "str"
        },
        "started_at": {
          "required": false,
          "type": "ts"
        },
        "status": {
          "enum": [
            "proposed",
            "running",
            "stopped",
            "done"
          ],
          "required": true,
          "type": "str"
        },
        "stop_rule": {
          "required": true,
          "type": "str"
        },
        "supersedes": {
          "required": false,
          "type": "str"
        },
        "variable": {
          "required": true,
          "type": "str"
        },
        "week": {
          "required": false,
          "type": "str"
        }
    "judgements": {
      "doc": "",
      "fields": {
        "blind_pack_sha256": {
          "required": false,
          "type": "str"
        },
        "created_at": {
          "required": true,
          "type": "ts"
        },
        "data": {
          "required": false,
          "type": "json"
        },
        "family": {
          "required": false,
          "type": "str"
        },
        "id": {
          "required": true,
          "type": "str"
        },
        "idempotency_key": {
          "required": false,
          "type": "str"
        },
        "judge": {
          "required": true,
          "type": "str"
        },
        "mean": {
          "required": false,
          "type": "float"
        },
        "modality": {
          "required": false,
          "type": "str"
        },
        "passed": {
          "required": false,
          "type": "bool"
        },
        "rehearsal": {
          "required": false,
          "type": "bool"
        },
        "rights_note": {
          "required": true,
          "type": "str"
        },
        "scores": {
          "required": false,
          "type": "json"
        },
        "sealed": {
          "required": false,
          "type": "bool"
        },
        "source_url": {
          "required": true,
          "type": "str"
        },
        "subject_id": {
          "required": true,
          "type": "str"
        },
        "supersedes": {
          "required": false,
          "type": "str"
        },
        "verdict": {
          "required": false,
          "type": "json"
        }
      },
    "reviews": {
      "doc": "",
      "fields": {
        "accepted_changes": {
          "required": false,
          "type": "json"
        },
        "created_at": {
          "required": true,
          "type": "ts"
        },
        "data": {
          "required": false,
          "type": "json"
        },
        "decided_by": {
          "required": false,
          "type": "str"
        },
        "id": {
          "required": true,
          "type": "str"
        },
        "idempotency_key": {
          "required": false,
          "type": "str"
        },
        "kind": {
          "enum": [
            "monday",
            "fable_goal",
            "other"
          ],
          "required": true,
          "type": "str"
        },
        "path": {
          "required": false,
          "type": "str"
        },
        "rehearsal": {
          "required": false,
          "type": "bool"
        },
        "rights_note": {
          "required": true,
          "type": "str"
        },
        "source_url": {
          "required": true,
          "type": "str"
        },
        "supersedes": {
          "required": false,
          "type": "str"
        },
        "week": {
          "required": true,
          "type": "str"
rg: 03-pipelines/judge/store.py: No such file or directory (os error 2)
rg: 03-pipelines/judge/record.py: No such file or directory (os error 2)
rg: 03-pipelines/judge/verdict.py: No such file or directory (os error 2)
03-pipelines/judge/cli.py:1:"""engine judge: blind judge panel, calibration, modality probe and routing check (SPEC 6.3, 3.2)."""
03-pipelines/judge/cli.py:8:SUMMARY = ("blind judge panel: modality probe, per-type calibration, blind packs, sealed key, pass check and "
03-pipelines/judge/cli.py:15:    p = sub.add_parser("probe", help="write which judges accepted text, frames and video (real attempts)")
03-pipelines/judge/cli.py:16:    p.add_argument("--judge", action="append", help="limit to these judges (repeatable)")
03-pipelines/judge/cli.py:21:    p = sub.add_parser("calibrate", help="3 anchors against 3 slop controls per type; drops invalid judges")
03-pipelines/judge/cli.py:24:    p.add_argument("--judge", action="append")
03-pipelines/judge/cli.py:27:                   help="calibration runs in a row (default 3); a judge is active after 3 consecutive valid runs")
03-pipelines/judge/cli.py:34:    p = sub.add_parser("run", help="run every judge that has not locked a ballot on a pack")
03-pipelines/judge/cli.py:36:    p.add_argument("--judge", action="append")
03-pipelines/judge/cli.py:40:    p = sub.add_parser("lock", help="lock one ballot (a JSON file) into a pack, for an attended judge")
03-pipelines/judge/cli.py:42:    p.add_argument("--judge", required=True)
03-pipelines/judge/cli.py:52:    p.add_argument("--candidate", help="the shipped asset; its hash must equal the judged hash")
03-pipelines/judge/cli.py:102:    from judge import core, panel, probe, runs
03-pipelines/judge/cli.py:112:    doc = probe.probe(only=a.judge, modalities=tuple(a.modality or core.MODALITIES), timeout=a.timeout)
03-pipelines/judge/cli.py:114:    print(f"evidence: {core.rel(core.judges_dir() / 'modality.json')}")
03-pipelines/judge/cli.py:126:        doc = runs.calibrate_type(t, only=a.judge, timeout=a.timeout, log=_log, repeat=a.repeat)
03-pipelines/judge/cli.py:129:        for j, v in doc["judges"].items():
03-pipelines/judge/cli.py:132:            if v.get("anchor_means"):
03-pipelines/judge/cli.py:133:                nums = (f" anchors {min(v['anchor_means'].values()):.2f}-{max(v['anchor_means'].values()):.2f}"
03-pipelines/judge/cli.py:134:                        f" slops {min(v['slop_means'].values()):.2f}-{max(v['slop_means'].values()):.2f}")
03-pipelines/judge/cli.py:148:    judges, cal = runs.active_judges(a.type)
03-pipelines/judge/cli.py:156:                          items=items, judges=judges, kind="run")
03-pipelines/judge/cli.py:157:    print(json.dumps({"pack": core.rel(out / "pack"), "pack_id": pub["pack_id"], "judges": [e["judge"] for e in pub["expected_judges"]],
03-pipelines/judge/cli.py:164:    out = panel.run_panel(Path(a.pack), a.judge, timeout=a.timeout, log=_log)
03-pipelines/judge/cli.py:174:    e = core.lock_ballot(Path(a.pack), a.judge, ballot)
03-pipelines/judge/cli.py:175:    print(f"locked {a.judge}: ledger seq {e['seq']} hash {e['hash'][:16]}")
03-pipelines/judge/cli.py:197:        pd = runs.modality_doc() if (core.judges_dir() / "modality.json").is_file() else None
03-pipelines/judge/cli.py:200:            active = sorted(runs.active_judges(pub["type"], registry)[0])
03-pipelines/judge/cli.py:208:        print("FAIL: the modality probe has not been recorded; run `engine judge probe` first", file=sys.stderr)
03-pipelines/judge/cli.py:217:        for j, v in res.get("judges", {}).items():
03-pipelines/judge/cli.py:218:            print(f"  {j:<8}{v['family']:<10}{'pass' if v.get('passed') else 'fail'}  mean {v.get('candidate_mean')}"
03-pipelines/judge/cli.py:228:    res = runs.judge_asset(a.type, subject_id=a.subject, source_url=a.source_url, rights_note=a.rights,
03-pipelines/judge/cli.py:232:    for j, v in res["judges"].items():
03-pipelines/judge/cli.py:233:        print(f"  {j:<8}{v['family']:<10}{'pass' if v.get('passed') else 'fail'}  mean {v.get('candidate_mean')}"
03-pipelines/judge/cli.py:236:        if not f.split(":")[0] in res["judges"]:
03-pipelines/judge/cli.py:242:    from judge import matched
03-pipelines/judge/cli.py:256:    # a pack (or its judges/ folder) is linted the way each judge sees it: one judge folder at a time
03-pipelines/judge/cli.py:257:    jd = p / "judges" if (p / "pack.json").is_file() else (p if p.name == "judges" and p.is_dir() else None)
03-pipelines/judge/cli.py:271:    from judge import routing
03-pipelines/judge/cli.py:273:    mp = core.judges_dir() / "modality.json"
03-pipelines/judge/cli.py:282:                act, _ = runs.active_judges(t)
03-pipelines/judge/cli.py:303:    from judge import routing
03-pipelines/judge/cli.py:328:            cal[t] = {k: c.get(k) for k in ("calibrated_at", "pack", "active", "active_families", "eligible", "modality", "judges")}
03-pipelines/judge/cli.py:329:    probe_doc = core.judges_dir() / "modality.json"
03-pipelines/judge/cli.py:332:        "note": "One scoring pass per judge per item, so a borderline judge can flip between runs. Every drop is in "
03-pipelines/judge/cli.py:333:                "08-audit/judge-runs/dropped.jsonl.", "types": cal})
03-pipelines/judge/core.py:3:Design in one paragraph. A *pack* is a folder. `judges/<judge>/` holds exactly what that judge may see:
03-pipelines/judge/core.py:4:the brief, the items under random labels (a different random order per judge), no model, prompt or QC
03-pipelines/judge/core.py:6:(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
03-pipelines/judge/core.py:7:chain (`ledger.jsonl`). The key opens only when every expected judge has a locked ballot. The pass check
03-pipelines/judge/core.py:54:    "judge_mean_min": 4.4,
03-pipelines/judge/core.py:57:    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison "
03-pipelines/judge/core.py:83:def judges_dir() -> Path:
03-pipelines/judge/core.py:84:    return root() / "04-agents" / "judges"
03-pipelines/judge/core.py:88:    return root() / "08-audit" / "judge-runs"
03-pipelines/judge/core.py:104:# Hard terms: a vendor, a model, or one of our own pipeline file names. Case-insensitive. A judge that
03-pipelines/judge/core.py:116:    r"\bqc\.json\b", r"\bmanifest\.json\b", r"\bjudge\.json\b", r"\bedl\.json\b", r"\bcritique\.json\b",
03-pipelines/judge/core.py:133:    r"|\b(?:made|built|written|drafted|generated|created|produced|rendered|powered|scored|judged)\s+"
03-pipelines/judge/core.py:238:    """One thing a judge sees. `source` is a text file, a folder of frames (+ timeline.json) or a video."""
03-pipelines/judge/core.py:253:    """Write what a judge sees for one item into `dest` (a new folder). Returns the item record
03-pipelines/judge/core.py:303:    """Lint every file a judge can see: names, text, PNG metadata, video tags. Returns findings."""
03-pipelines/judge/core.py:332:def pack_sha256(judge_dir: Path) -> str:
03-pipelines/judge/core.py:333:    """The digest of everything one judge was shown (brief, items, timeline)."""
03-pipelines/judge/core.py:334:    return tree_digest(judge_dir)
03-pipelines/judge/core.py:346:GITIGNORE = (".escrow/\n# calibration packs hold copies of private third-party anchors in the folders judges see\n"
03-pipelines/judge/core.py:347:             "calibration-*/judges/\ncalibration-*/ballots/\n")
03-pipelines/judge/core.py:459:    (`sealed/items`, `sealed/source-snapshot`), where a hash comparison with the labelled judge items gave
03-pipelines/judge/core.py:490:    """What a judge needs to judge a video as a video: timed frames or a clip with sound, and a transcript
03-pipelines/judge/core.py:508:            problems.append(f"the clip lasts {dur:.1f} s; a judged video lasts 3 to 180 s")
03-pipelines/judge/core.py:512:        return ["no timeline.json: frames without timestamps cannot be judged as a video"]
03-pipelines/judge/core.py:549:# ---- positions a judge may cite (review P10 BLOCK) ---------------------------------------------------------
03-pipelines/judge/core.py:590:def extents_for_judge(judge_dir: Path) -> dict[str, dict]:
03-pipelines/judge/core.py:591:    d = Path(judge_dir) / "items"
03-pipelines/judge/core.py:711:               judges: dict[str, str], pack_id: str | None = None, seed: str | None = None,
03-pipelines/judge/core.py:713:    """Create the blind pack. `judges` maps judge id to family. Each judge gets its own random label
03-pipelines/judge/core.py:715:    finds a vendor, model or QC name anywhere a judge can see. Role-named copies of the items are kept in the
03-pipelines/judge/core.py:716:    escrow, never in the pack. The sealed key also commits to the hash of every judge folder."""
03-pipelines/judge/core.py:729:    if not judges:
03-pipelines/judge/core.py:730:        raise JudgeError("a pack needs at least one judge")
03-pipelines/judge/core.py:744:                                 modality=modality, brief=brief, items=items, roles=roles, judges=judges,
03-pipelines/judge/core.py:751:def _build_pack_inner(*, pack_dir, pack_id, seed, rng, type_, modality, brief, items, roles, judges, kind,
03-pipelines/judge/core.py:758:        # judge the bytes we hold, not a path that can change under us: copy first, hash and show the copy
03-pipelines/judge/core.py:778:    # 2. one folder per judge, labels permuted per judge
03-pipelines/judge/core.py:779:    judge_maps: dict[str, dict[str, str]] = {}
03-pipelines/judge/core.py:781:    for jid in sorted(judges):
03-pipelines/judge/core.py:785:        judge_maps[jid] = labels
03-pipelines/judge/core.py:786:        jd = pack_dir / "judges" / jid
03-pipelines/judge/core.py:798:        "roster": {j: f for j, f in sorted(judges.items())},
03-pipelines/judge/core.py:802:        "labels": judge_maps,
03-pipelines/judge/core.py:804:        "judge_pack_sha256": pack_hashes,
03-pipelines/judge/core.py:811:        "expected_judges": [{"judge": j, "family": f} for j, f in sorted(judges.items())],
03-pipelines/judge/core.py:812:        "judge_pack_sha256": pack_hashes, "item_count": len(items),
03-pipelines/judge/core.py:822:    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
03-pipelines/judge/core.py:823:                                     "judge_pack_sha256": pack_hashes, "key_commitment": blob["plain_sha256"],
03-pipelines/judge/core.py:844:    judge's own folder (`extents_for_judge`); without it a citation cannot be checked, so it is required."""
03-pipelines/judge/core.py:905:def ballot_means(ballot: dict) -> dict[str, float]:
03-pipelines/judge/core.py:910:def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
03-pipelines/judge/core.py:911:    """Validate and lock one judge's ballot. A locked ballot cannot change; locking twice is refused
03-pipelines/judge/core.py:915:    exp = {e["judge"]: e["family"] for e in pub["expected_judges"]}
03-pipelines/judge/core.py:916:    if judge not in exp:
03-pipelines/judge/core.py:917:        raise JudgeError(f"{judge} is not an expected judge of {pub['pack_id']}")
03-pipelines/judge/core.py:924:    jdir = pack / "judges" / judge
03-pipelines/judge/core.py:925:    if pack_sha256(jdir) != pub["judge_pack_sha256"][judge]:
03-pipelines/judge/core.py:926:        raise JudgeError(f"the folder of {judge} no longer matches the hash it was packed with")
03-pipelines/judge/core.py:927:    labels = list(_labels_for_judge_pack(pack, judge))
03-pipelines/judge/core.py:928:    errs = validate_ballot(ballot, labels=labels, extents=extents_for_judge(jdir))
03-pipelines/judge/core.py:930:        raise JudgeError(f"ballot of {judge} is not lockable: " + "; ".join(errs[:6]))
03-pipelines/judge/core.py:932:        "judge": judge, "family": exp[judge], "pack_id": pub["pack_id"],
03-pipelines/judge/core.py:933:        "pack_sha256": pub["judge_pack_sha256"][judge],
03-pipelines/judge/core.py:939:    dest = pack / "ballots" / f"{judge}.json"
03-pipelines/judge/core.py:941:    prior = [e for e in rows if e["event"] == "lock" and e["data"]["judge"] == judge]
03-pipelines/judge/core.py:945:        raise JudgeError(f"{judge} already locked a ballot; ballots are never replaced")
03-pipelines/judge/core.py:947:    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
03-pipelines/judge/core.py:948:                                        "mac": _lock_mac(pub["pack_id"], judge, digest)})
03-pipelines/judge/core.py:965:def _lock_mac(pack_id: str, judge: str, ballot_sha256: str) -> str | None:
03-pipelines/judge/core.py:966:    return _event_mac(pack_id, "lock", pack_id, judge, ballot_sha256)
03-pipelines/judge/core.py:970:    """Narrow a calibration pack to the judges that returned a ballot. The row carries a MAC, so the
03-pipelines/judge/core.py:978:def _labels_for_judge_pack(pack: Path, judge: str) -> list[str]:
03-pipelines/judge/core.py:979:    d = Path(pack) / "judges" / judge / "items"
03-pipelines/judge/core.py:981:        raise JudgeError(f"no judge pack for {judge}")
03-pipelines/judge/core.py:985:def locked_judges(pack: Path) -> dict[str, str]:
03-pipelines/judge/core.py:986:    """judge -> ballot sha256 for every lock event (first lock wins)."""
03-pipelines/judge/core.py:990:            out.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
03-pipelines/judge/core.py:994:def narrowed_judges(pack: Path) -> set[str]:
03-pipelines/judge/core.py:1009:    released only after every judge of the *sealed* roster has a locked ballot with a valid lock MAC, a ballot
03-pipelines/judge/core.py:1010:    file whose bytes match its lock, a judge folder that matches the sealed hash, and a ballot that is valid
03-pipelines/judge/core.py:1023:    locks = locked_judges(pack)
03-pipelines/judge/core.py:1024:    skip = narrowed_judges(pack) if allow_narrowed else set()
03-pipelines/judge/core.py:1027:            raise JudgeError(f"lock of {jid}: not a judge of the sealed roster")
03-pipelines/judge/core.py:1034:            lock_rows.setdefault(e["data"]["judge"], e)
03-pipelines/judge/core.py:1043:        jdir = pack / "judges" / jid
03-pipelines/judge/core.py:1044:        if pack_sha256(jdir) != sealed["judge_pack_sha256"][jid]:
03-pipelines/judge/core.py:1045:            raise JudgeError(f"the folder judge {jid} saw differs from the folder sealed at pack time")
03-pipelines/judge/core.py:1047:                               extents=extents_for_judge(jdir))
03-pipelines/judge/core.py:1060:    return [{"judge": j, "family": f} for j, f in sorted((key.get("roster") or {}).items())]
03-pipelines/judge/core.py:1075:    active: {type: [judge ids]} from the latest calibration; a ballot from a judge not active fails.
03-pipelines/judge/core.py:1076:    modality_ok: {judge: {modalities}} from the probe; a ballot whose modality the judge never proved fails.
03-pipelines/judge/core.py:1077:    registry: the current judge registry; a roster family that differs from it fails.
03-pipelines/judge/core.py:1085:        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"ledger: {why}"], "judges": {}}
03-pipelines/judge/core.py:1089:        return {"passed": False, "pack_id": pub["pack_id"], "failures": [str(exc)], "judges": {}, "sealed": True}
03-pipelines/judge/core.py:1091:        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"key: {exc}"], "judges": {}}
03-pipelines/judge/core.py:1094:    if roster != {e["judge"]: e["family"] for e in pub["expected_judges"]}:
03-pipelines/judge/core.py:1095:        failures.append("roster: the judges and families in pack.json differ from the roster sealed at pack time")
03-pipelines/judge/core.py:1096:    if pub.get("judge_pack_sha256") != key.get("judge_pack_sha256"):
03-pipelines/judge/core.py:1097:        failures.append("pack.json: the judge folder hashes differ from the hashes sealed at pack time")
03-pipelines/judge/core.py:1115:            failures.append("candidate: the shipped asset's hash differs from the hash that was judged")
03-pipelines/judge/core.py:1121:            failures.append("candidate: the source file changed after it was judged (hash differs)")
03-pipelines/judge/core.py:1129:    locks = locked_judges(pack)
03-pipelines/judge/core.py:1131:        jid, fam = e["judge"], e["family"]
03-pipelines/judge/core.py:1143:        jdir = pack / "judges" / jid
03-pipelines/judge/core.py:1144:        sealed_hash = key["judge_pack_sha256"][jid]
03-pipelines/judge/core.py:1146:            jf.append("the pack this judge saw has a different hash than the one sealed at pack time")
03-pipelines/judge/core.py:1149:        # particular): a judge folder edited together with its public hash fails here
03-pipelines/judge/core.py:1155:            jf.append("the brief this judge saw differs from the sealed brief")
03-pipelines/judge/core.py:1157:        errs = validate_ballot(ballot, labels=list(labels), extents=extents_for_judge(jdir))
03-pipelines/judge/core.py:1161:        means = ballot_means(ballot)
03-pipelines/judge/core.py:1162:        by_role = {labels[l]: m for l, m in means.items()}
03-pipelines/judge/core.py:1165:        jv["candidate_mean"] = means[cl]
03-pipelines/judge/core.py:1168:        if means[cl] < PASS_RULE["judge_mean_min"]:
03-pipelines/judge/core.py:1169:            jf.append(f"mean {means[cl]} is below {PASS_RULE['judge_mean_min']}")
03-pipelines/judge/core.py:1175:            if not means[cl] > by_role[r]:
03-pipelines/judge/core.py:1176:                jf.append(f"candidate does not strictly beat {r} ({means[cl]} vs {by_role[r]})")
03-pipelines/judge/core.py:1182:            jf.append(f"{jid} is not an active (calibrated) judge for {pub['type']}")
03-pipelines/judge/core.py:1200:            "families_passed": sorted(families), "judges": verdicts, "failures": failures,
03-pipelines/_lib/schema.py:123:        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
03-pipelines/_lib/schema.py:124:    ), doc="Story-miner rows. Every event has an evidence link or a human note (cut rule 9)."),
03-pipelines/_lib/schema.py:168:    Table("experiments", "exp", (
03-pipelines/_lib/schema.py:175:        J("accepted_changes"), S("decided_by"),

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '238,315p' 03-pipelines/_lib/data.py; rg -n 'def current|def read|def verify|def add_input' 03-pipelines/_lib/{data,manifest}.py; cat 08-audit/reviews/P11-fixes.md; sed -n '60,110p' 06-templates/dashboard/dashboard.template.html; cat 07-outputs/learning/README.md; rg -n 'H1|H2|run_h1|run_h2' 03-pipelines/gate -g '*.py'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
        row = dict(row)
        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
        if row.get("rehearsal") is False and rehearsal:
            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
        row.pop("rehearsal", None)
        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
        if idem is not None:
            row["idempotency_key"] = idem
        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
        row.setdefault("created_at", utc_now())
        if t.internal:
            row.setdefault("source_url", schema.INTERNAL_SOURCE)
            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
        if rehearsal:
            row["rehearsal"] = True
        if table == "audit":                       # real values are computed under the lock below
            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
        errs = schema.validate(table, row)
        if errs:
            raise schema.ValidationError(table, errs)
        path = self.table_path(table, rehearsal)
        path.parent.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            repaired = self._repair_tail(table, path)
            idx = self._index(path)
            if idem is not None and idem in idx.idem:
                return AppendResult(idx.idem[idem], False, repaired)
            if row["id"] in idx.ids:
                raise ValueError(f"{table}: id {row['id']!r} already exists")
            if table == "audit":
                row["prev_hash"] = self._last_audit_hash(path)
                row["hash"] = audit_hash(row)
            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
            new_file = not path.exists()
            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
            try:
                n = os.write(fd, line)
                while n < len(line):                       # a short write must not leave a torn row
                    n += os.write(fd, line[n:])
                os.fsync(fd)
            finally:
                os.close(fd)
            if new_file:
                fsync_dir(path.parent)
            return AppendResult(row, True, repaired)

    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
        """The row already written under this idempotency key in this store, or None."""
        path = self.table_path(table, rehearsal)
        with self.writer_lock():
            self._repair_tail(table, path)
            return self._index(path).idem.get(key)

    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
                idempotency_key: str | None = None) -> AppendResult:
        """Append a superseding row: the old row's fields with `changes` applied.

        Runs under the writer lock: the old row must still be current in its own store (live or
        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
        the newest row instead. A repeated idempotency key returns the first result."""
        with self.writer_lock():
            if idempotency_key is not None:
                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
                if hit is not None:
                    return AppendResult(hit, False)
            old = self.get(table, old_id, rehearsal=rehearsal)
            if old is None:
                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
            if newer:
                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
            new = {k: v for k, v in old.items()
                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
            new["supersedes"] = old_id
            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
03-pipelines/_lib/manifest.py:112:    def add_input(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
03-pipelines/_lib/manifest.py:192:def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:408:    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:
# P11 review fixes (measure, learn, dashboard)

Reviewer note: the GPT-6.1 Sol run (`P11-sol.md`) ended with a transcript only: no findings and no exit file. So the findings
below come from an independent audit of the code against the review checklist in `P11-brief.md`. Each defect was first
reproduced with a probe (a crash or a wrong result), then fixed, then covered by a test. Evidence is in the test names.

Root: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| F1 | `business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as "1"; no staleness | Real (BLOCK) | `03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises | `BusinessExport` tests (5), `test_malformed_export_does_not_break_the_build` |
| F2 | Timezone only checked for non-empty | Real (WARN) | `parsers._tz` requires an IANA name (`zoneinfo`) | `test_timezone_must_be_a_real_iana_name` |
| F3 | TikTok CSV with no capture time or timezone raised an uncaught `ParseError` | Real (BLOCK) | `parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get` | `test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash` |
| F4 | Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref` | Real (WARN) | `parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only) | `test_confirmation_needs_a_reference` |
| F5 | `store.ingest` crashed on a post with a naive `posted_at` | Real (BLOCK) | wrapped into an `orphans` entry with a reason; `check_windows` also guards it | `test_naive_post_time_is_an_orphan_not_a_crash` |
| F6 | `--now` with a naive time crashed with a traceback (both CLIs) | Real (WARN) | both `_now` use `windows.parse_ts` and exit with one clear line | `test_bad_now_is_a_clean_message` |
| F7 | H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass | Real (BLOCK) | `demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live | `test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies` |
| F8 | The experiment hypothesis always said "3-second-hold lift" and the stop rule named no metric | Real (WARN) | `experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped | `Experiments.test_metric_follows_the_variable_and_the_stop_rule_names_it` |
| F9 | Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording | Real (WARN) | key now holds a hash of `monday.md` (without its "computed at" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over | `test_a_changed_proposal_supersedes...`, `test_review_row_carries_the_content_hash...` |
| F10 | Markdown table cells did not escape `\|` or line breaks | Real (WARN) | `review._cell` | `test_pipes_in_values_do_not_break_the_table` |
| F11 | `dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice | Real (WARN) | `BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match | `test_dashboard_json_leads_with_the_brief_measures` |
| F12 | SQL strings in `dashboard.json` interpolated the engine name unescaped | Real (WARN) | `_q()` doubles single quotes | `test_sql_in_dashboard_json_escapes_quotes` |
| F13 | No-network check only matched `https?://` and `<script` | Real (WARN) | `network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it | `test_the_network_check_catches_every_way_to_load_something` |
| F14 | Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely | Real | 12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails | `bin/engine test --only measure`, `--only learn` |
| F15 | Dashboard is dark only | False | Brand template is dark; the approved design is kept unchanged | `06-templates/dashboard/dashboard.template.html` |
| F16 | Business export path is fixed, not an argument | False (by design) | A fixed path means no caller can point the engine at another file; read-only | `business.export_path` |
| F17 | Small-n winners and losers are proposed with 2 posts | False | The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays "not tuned" under 30 | `monday.md` calibration and note |
| F18 | `decided_by` is not gated by the learn code | False | A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty | `experiment and review rows stored, nothing applied` |
| F19 | The orphan side effect (a post with no metrics) fails more than the join check in H1 | False | Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it | `test_orphan_post_fails_h1` |

Housekeeping: the rehearsal `reviews` and `experiments` files held rows written before F8 and F9 (an experiment with the old
wording, three review rows in one week). They were synthetic and were backed up to the session scratchpad, emptied and
rewritten by `bin/engine learn build --rehearsal`. They now hold 1 experiment and 1 review row, both `proposed`.

## Re-run evidence

- `ZS_RAW_TESTS=1 bin/engine test --only measure`: 32 tests, OK. `--only learn`: 29 tests, OK.
- `bin/engine measure import --replay` (second run): written 0, deduped 79, no orphans, no parse errors.
- `bin/engine measure verify --rehearsal`: all 8 checks PASS, `H1 PASS`.
- `bin/engine learn build --rehearsal`: H1 true, H2 CMD true. `bin/engine learn verify`: 12 checks PASS, `H2 CMD PASS`;
  109 figures checked, 0 mismatches, sample of 10 all match; lift recomputed independently from SQLite.
- `bin/engine doctor`: PASS. `bin/engine scan secrets`: no hits.
- Full `bin/engine test`: 759 tests, 2 failures, both outside P11 (`engine cut run --new-only` parser refusal in the ops
  test; `product` has no PIPELINE.md). They fail the same on the base.

## Still open

- H2 HUMAN half: the Monday read-through. `07-outputs/acceptance-01/learning/human-H2.md` stays unfilled; only a person may fill it.
- The business export (`data/business_export.json`) does not exist yet; the four business tiles read "unavailable" until zs-business publishes it.
td{padding:8px 10px;border-bottom:1px solid var(--edge);vertical-align:middle;font-size:14px}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
td.v{font-family:var(--mono);font-size:12.5px;color:var(--support);word-break:break-word}
.scroll{overflow-x:auto}
.banner{margin:0 0 14px;padding:12px 16px;border:1px solid var(--warn);border-radius:10px;color:var(--warn);background:rgba(243,201,105,.06);font-weight:700}
.rehearsal{border:1px solid var(--warn);border-radius:18px;padding:20px;background:linear-gradient(180deg,rgba(243,201,105,.05),rgba(243,201,105,0) 220px)}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:12px 0}
.kpi{background:var(--card);border:1px solid var(--edge);border-radius:12px;padding:14px}
.kpi .k{font:700 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support)}
.kpi .v{font:300 34px/1.1 var(--display);color:var(--heading);margin-top:4px}
@media(max-width:820px){.kpis{grid-template-columns:1fr 1fr}}
.track{position:relative;height:12px;background:#000;border:1px solid var(--rule);border-radius:6px;min-width:150px}
.track .bar{position:absolute;left:0;top:0;bottom:0;border-radius:5px;background:var(--support)}
.track .bar.win{background:var(--ok)} .track .bar.lose{background:var(--bad)}
.track .ref{position:absolute;top:-3px;bottom:-3px;width:0;border-left:1px dashed var(--muted)}
.lv{font:500 12px var(--mono);color:var(--heading);margin-left:8px}
.cell{display:inline-block;min-width:34px;text-align:center}
.st-ok{color:var(--ok)} .st-missed{color:var(--bad)} .st-disputed{color:var(--warn)} .st-open{color:var(--muted)}
.legend{display:flex;gap:16px;flex-wrap:wrap;color:var(--support);font-size:13px;margin-top:10px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
details{margin-top:8px} summary{cursor:pointer;color:var(--support);font:500 12px var(--mono)}
pre{background:#000;border:1px solid var(--rule);border-radius:10px;padding:12px;color:var(--heading);overflow-x:auto;font:500 12px/1.5 var(--mono);white-space:pre-wrap;word-break:break-word}
.muted{color:var(--support)} .mono{font-family:var(--mono)}
.foot{margin-top:50px;color:var(--support);font-size:13px;border-top:1px solid var(--edge);padding-top:16px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="eyebrow">__EYEBROW__</div>
  <h1>What moved a <em>paid pilot</em>?</h1>
  <p class="sub">__LEDE__</p>
</header>
<nav class="find" aria-label="Sections">
  <a class="primary" href="#business">Business measures</a>
  <a href="#content">Content learning</a>
  <a href="#rehearsal">Rehearsal view</a>
  <a href="#production">Production counts</a>
  <a href="#checks">How figures are checked</a>
  <span class="stamp">__STAMP__</span>
</nav>
<!--__BODY__-->
</div>
</body>
</html>
# Learning outputs

Live weekly reviews go here, one folder per ISO week (`bin/engine learn build` without `--rehearsal`), each holding `monday.md`,
`review.facts.json`, `dashboard.html`, `dashboard.json`, `spotcheck.json`, `checks/` and `manifest.json`.

There are no live posts yet, so this folder is empty on purpose. The rehearsal run, with 24 synthetic posts, is in
`/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/`.
Rehearsal results are labelled `internal_rehearsal` and never copied here.

codex
I found several issues that the rehearsal checks miss: Monday reviews include the full post history, calibration combines judges instead of evaluating each judge, and the spot check reads business exports without the loader’s validation. I’ll use read-only probes to verify the failure cases.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "mise exec -- env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -B -c 'import unittest
from measure.tests import test_measure as m
from learn.tests import test_learn as l
loader=unittest.defaultTestLoader
suite=unittest.TestSuite()
for cls in (m.Windows,m.Parsers,m.Hardening,l.Lift,l.Calibrate,l.Experiments):
    for test in loader.loadTestsFromTestCase(cls):
        if test._testMethodName "'!= "test_naive_post_time_is_an_orphan_not_a_crash":
            suite.addTest(test)
r=unittest.TextTestRunner(verbosity=1).run(suite)
print("read_only_unit_tests",r.testsRun,"failures",len(r.failures),"errors",len(r.errors))
from pathlib import Path
from _lib.data import Store
from measure.verify import run_h1
from learn.verify import run_h2
from learn import spotcheck
from _lib import manifest
store=Store(Path.cwd()); out=Path("07-outputs/acceptance-01/learning")
h1=run_h1(store,rehearsal=True)
h2=run_h2(store,out,spot=False)
sc=spotcheck.run(store,out,rebuild=False)
print("H1",h1["ok"],h1["failed"])
print("H2_without_writing_spotcheck",h2["ok"],h2["failed"])
print("SPOT_existing_SQLite",sc["ok"],sc["figures_checked"],sc["monday_cells_checked"],sc["mismatches"])
v=manifest.verify(out/"manifest.json")
print("MANIFEST",v)
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.......................
----------------------------------------------------------------------
Ran 23 tests in 0.004s

OK
read_only_unit_tests 23 failures 0 errors 0
H1 True []
H2_without_writing_spotcheck True []
SPOT_existing_SQLite False 109 4 [{'id': 'prod_assets', 'kind': 'sql', 'page': 2.0, 'sql': 4, 'match': False, 'how': 'sql'}]
MANIFEST VerifyReport(ok=False, checked=8, problems=[{'kind': 'outputs', 'path': 'spotcheck.json', 'problem': 'sha256 mismatch', 'expected': 'd251e983b9c332878f196bbafdf521e4ba8423d9f5e1880f9955b7973a05d16a', 'actual': 'ff98ae05aba5cddf26cca0c045b828ec5fee5ab6807002c3ce21a34be1c7bb16'}])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "mise exec -- env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -B -c 'import json, copy
from pathlib import Path
from datetime import datetime, timezone, timedelta
from unittest.mock import patch
from _lib.data import Store
from learn import review, spotcheck, dashboard, calibrate
from learn.verify import run_h2
from measure import business, store as ms, parsers
from learn.join import JPost, join_posts
root=Path.cwd(); store=Store(root); out=root/\"07-outputs/acceptance-01/learning\"
now=datetime(2026,11,19,12,tzinfo=timezone.utc)
a=review.build_facts(store,rehearsal=True,now=now)
b=review.build_facts(store,rehearsal=True,now=now+timedelta(days=14))
print(\"WEEKLY\",a[\"week\"],b[\"week\"],\"same_winners\",[e[\"post_id\"] for e in a[\"winners\"]]==[e[\"post_id\"] for e in b[\"winners\"]],\"post_date_range\",min(e[\"posted_at\"] for e in a[\"entries\"]),max(e[\"posted_at\"] for e in a[\"entries\"]))
read_orig=Path.read_text
def overlay(mapping):
    def read(p,*args,**kw):
        return mapping.get(str(p.resolve()),None) if str(p.resolve()) in mapping else read_orig(p,*args,**kw)
    return read
facts=json.loads((out/\"review.facts.json\").read_text())
md=(out/\"monday.md\").read_text().replace(\"| 1.73 | 1.42 |\",\"| 99.99 | 99.99 |\")
with patch.object(Path,\"read_text\",overlay({str(out/\"monday.md\"):md})):
    print(\"TAMPER_MONDAY_LIFTS\",spotcheck.run(store,out,rebuild=False)[\"mismatches\"],\"H2_no_spot\",run_h2(store,out,spot=False)[\"ok\"])
doc=json.loads((out/\"dashboard.json\").read_text()); doc[\"figures\"][0][\"value\"]=999;doc[\"figures\"][0][\"display\"]=\"999\"
with patch.object(Path,\"read_text\",overlay({str(out/\"dashboard.json\"):json.dumps(doc)})):
    print(\"TAMPER_DASHBOARD_JSON_FIRST_FIGURE\",spotcheck.run(store,out,rebuild=False)[\"mismatches\"])
facts[\"calibration\"].update(tuned=True,n_pairs=30,rho=1,line=\"calibration over 30 posts: Spearman rho 1.00\")
with patch.object(Path,\"read_text\",overlay({str(out/\"review.facts.json\"):json.dumps(facts)})):
    print(\"VALID_30_PAIRS_H2\",run_h2(store,out,spot=False)[\"failed\"])
# Test the real spot checker with an invalid export; no bytes written.
ex=root/\"data/business_export.json\"; ex_orig=Path.exists
def exists(p): return True if p==ex else ex_orig(p)
for text in [\"not json\",\"[]\",json.dumps({\"as_of\":\"2026-11-19T00:00:00Z\",\"paid_pilots\":-3})]:
    with patch.object(Path,\"exists\",exists),patch.object(Path,\"read_text\",overlay({str(ex):text})):
        try:
            r=spotcheck.run(store,out,rebuild=False)
            print(\"EXPORT_SPOT\",text,\"mismatches\",r[\"mismatches\"])
        except Exception as e: print(\"EXPORT_SPOT\",text,\"raises\",type(e).__name__,str(e))
class RowStore:
    def __init__(self, edits): self.edits=edits; self.root=root
    def current(self,t,rehearsal=False): return copy.deepcopy(self.edits.get((t,rehearsal),store.current(t,rehearsal=rehearsal)))
    def read(self,t,rehearsal=False): return self.current(t,rehearsal)
origposts=store.current(\"posts\",rehearsal=True); bad=copy.deepcopy(origposts);bad[0][\"posted_at\"]=\"2026-11-01T18:00:00\"
st=RowStore({(\"posts\",True):bad})
for name,fun in [(\"join_posts\",lambda:join_posts(st,rehearsal=True,now=now)),(\"close_windows\",lambda:ms.close_windows(st,rehearsal=True,now=now))]:
    try: fun(); print(\"NAIVE_POST\",name,\"ok\")
    except Exception as e:print(\"NAIVE_POST\",name,type(e).__name__,str(e))
rows=store.current(\"metrics\",rehearsal=True)
base=next(r for r in rows if r.get(\"window\")==\"7d\" and r.get(\"views\") and not r.get(\"data\",{}).get(\"disputed\"))
dupe=copy.deepcopy(base);dupe.update(id=\"met_second_source\",source=\"manual_screenshot\")
st=RowStore({(\"metrics\",True):rows+[dupe]})
f0,_=dashboard.collect(store,root,now); f1,_=dashboard.collect(st,root,now)
pid=base[\"post_id\"]; plat=next(p[\"platform\"] for p in origposts if p[\"id\"]==pid); key=\"reh_views7d_\"+plat
print(\"SECOND_SOURCE_TOTAL\",key,f0.by_id[key][\"value\"],f1.by_id[key][\"value\"],\"same_post_added\",base[\"views\"])
post=next(p for p in origposts if p[\"id\"]==pid)
row1=copy.deepcopy(base);row1[\"three_sec_hold\"]=None
row2=copy.deepcopy(base);row2[\"captured_at\"]=\"9999-01-01T00:00:00Z\";row2[\"three_sec_hold\"]=0.7
p=JPost(post,{},None,{\"7d\":{\"state\":\"ok\",\"rows\":[row1,row2]}})
print(\"COMPLEMENTARY_READING\",p.metric(\"7d\",\"three_sec_hold\"))
print(\"MARKDOWN_RAW_HTML\",review._cell(\"<img src=//example.invalid/a>\"))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
WEEKLY 2026-W47 2026-W49 same_winners True post_date_range 2026-10-24T16:00:00Z 2026-11-02T17:30:00Z
TAMPER_MONDAY_LIFTS [{'id': 'prod_assets', 'kind': 'sql', 'page': 2.0, 'sql': 4, 'match': False, 'how': 'sql'}] H2_no_spot True
TAMPER_DASHBOARD_JSON_FIRST_FIGURE [{'id': 'prod_assets', 'kind': 'sql', 'page': 2.0, 'sql': 4, 'match': False, 'how': 'sql'}]
VALID_30_PAIRS_H2 ['"not tuned" below 30 posts']
EXPORT_SPOT not json raises JSONDecodeError Expecting value: line 1 column 1 (char 0)
EXPORT_SPOT [] raises AttributeError 'list' object has no attribute 'get'
EXPORT_SPOT {"as_of": "2026-11-19T00:00:00Z", "paid_pilots": -3} mismatches [{'id': 'biz_paid_pilots', 'kind': 'unavailable', 'page': None, 'sql': -3, 'match': False, 'how': 'export file holds no value'}, {'id': 'prod_assets', 'kind': 'sql', 'page': 2.0, 'sql': 4, 'match': False, 'how': 'sql'}]
NAIVE_POST join_posts ValueError timestamp '2026-11-01T18:00:00' has no timezone: write it with Z or an offset
NAIVE_POST close_windows ValueError timestamp '2026-11-01T18:00:00' has no timezone: write it with Z or an offset
SECOND_SOURCE_TOTAL reh_views7d_instagram 76342 84219 same_post_added 7877
COMPLEMENTARY_READING (None, 'unavailable', 'the source did not report it')
MARKDOWN_RAW_HTML <img src=//example.invalid/a>

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/tests/test_ops.py | sed -n '1,240p'; rg -n 'new-only|cut run|def.*lint|PIPELINE' 03-pipelines/{cut/cli.py,ops/*.py,_lib/builtin_cli.py}; rg -n 'request|urllib|httpx|requests|socket|subprocess|shell=True|ANTHROPIC_API_KEY|OPENAI_API_KEY|api\\.anthropic|api\\.openai' 03-pipelines/measure 03-pipelines/learn; sed -n '100,150p' 03-pipelines/_lib/manifest.py; sed -n '192,265p' 03-pipelines/_lib/manifest.py; sed -n '398,430p' 03-pipelines/_lib/data.py; nl -ba 07-outputs/acceptance-01/learning/manifest.json | sed -n '1,90p'; cat 07-outputs/acceptance-01/learning/spotcheck.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import plistlib
     6	import stat
     7	import tempfile
     8	import time
     9	import signal
    10	import unittest
    11	from datetime import datetime
    12	from pathlib import Path
    13	from unittest import mock
    14	
    15	from _lib.tests.helpers import REAL_ROOT, RootCase
    16	from ops import alert, jobs, plist, runner, slots, state
    17	
    18	FAKE_ENGINE = """#!/bin/sh
    19	# fake engine for tests: log the call, fail when $ZS_ENGINE_ROOT/fail exists, flag a leaked billing key
    20	echo "$*" >> "$ZS_ENGINE_ROOT/calls.txt"
    21	[ -n "${ANTHROPIC_API_KEY:-}" ] && echo "LEAK ANTHROPIC_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    22	[ -n "${OPENAI_API_KEY:-}" ] && echo "LEAK OPENAI_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    23	if [ -f "$ZS_ENGINE_ROOT/fail" ] || [ -f "$ZS_ENGINE_ROOT/fail-$1" ]; then echo "boom: step failed with token sk-ant-api03-$(printf 'A%.0s' $(seq 1 40))"; exit 1; fi
    24	exit 0
    25	"""
    26	
    27	
    28	def dt(s: str) -> datetime:
    29	    return datetime.fromisoformat(s)
    30	
    31	
    32	class OpsCase(RootCase):
    33	    """A throwaway engine root with a fake engine binary, its own state and log dirs, and a recording alert."""
    34	
    35	    def setUp(self) -> None:
    36	        super().setUp()
    37	        self.st = Path(tempfile.mkdtemp(prefix="ops-state-"))
    38	        self.lg = Path(tempfile.mkdtemp(prefix="ops-log-"))
    39	        fake = self.root / "fake-engine.sh"
    40	        fake.write_text(FAKE_ENGINE)
    41	        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    42	        patcher = mock.patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.st), "ZS_OPS_LOG_DIR": str(self.lg),
    43	                                               "ZS_OPS_ENGINE_CMD": str(fake), "ANTHROPIC_API_KEY": "sk-test-billing"})
    44	        patcher.start()
    45	        self.addCleanup(patcher.stop)
    46	        self.alerts: list[tuple[str, str]] = []
    47	        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
    48	
    49	    def root_stub_pipelines(self, *names: str) -> None:
    50	        for n in names:
    51	            d = self.root / "03-pipelines" / n
    52	            d.mkdir(parents=True, exist_ok=True)
    53	            (d / "cli.py").write_text("SUMMARY = 'stub'\n")
    54	
    55	    def alert_fn(self, message: str, *, key: str, **kw) -> dict:
    56	        self.alerts.append((message, key))
    57	        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}
    58	
    59	    def go(self, name: str, now: str, **kw):
    60	        return runner.run_job(jobs.get(name), self.root, now=dt(now), store=self.store, alert_fn=self.alert_fn, **kw)
    61	
    62	    def calls(self) -> list[str]:
    63	        p = self.root / "calls.txt"
    64	        return p.read_text().splitlines() if p.exists() else []
    65	
    66	    def rows(self, step: str | None = None, *, with_steps: bool = False) -> list[dict]:
    67	        """Ops rows of the runs table; the per-step completion records are left out unless asked for."""
    68	        return [r for r in self.store.read("runs", rehearsal=None)
    69	                if r.get("pipeline") == "ops" and (step is None or r.get("step") == step)
    70	                and (with_steps or not (r.get("data") or {}).get("step_done"))]
    71	
    72	
    73	class TestSlots(unittest.TestCase):
    74	    def test_keys_and_parse(self):
    75	        brief, inbox = jobs.get("brief"), jobs.get("inbox")
    76	        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
    77	        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
    78	        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
    79	        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
    80	
    81	    def test_weekly_slot_is_only_its_weekday(self):
    82	        week = jobs.get("week")                       # Monday 07:00
    83	        due = slots.due_slots(week, dt("2026-11-26T12:00"), since=dt("2026-11-01T00:00"))
    84	        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])
    85	
    86	    def test_interval_slots_stay_in_the_window(self):
    87	        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
    88	        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
    89	        self.assertEqual(due[0], dt("2026-11-23T07:00"))
    90	        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
    91	        self.assertEqual(len(due), 31)
    92	
    93	    def test_next_slot(self):
    94	        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
    95	        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))
    96	
    97	    def test_catch_up_plan(self):
    98	        brief = jobs.get("brief")                     # catch-up window 14 h
    99	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
   100	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
   101	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
   102	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
   103	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   104	        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
   105	        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
   106	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
   107	
   108	
   109	class TestRunner(OpsCase):
   110	    def test_run_once_then_rerun_is_a_no_op(self):
   111	        o = self.go("measure", "2026-11-23T21:05")
   112	        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
   113	        self.assertEqual(self.calls(), ["measure run --due"])
   114	        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
   115	        rows = self.rows("measure")
   116	        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
   117	        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
   118	        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
   119	        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
   120	        self.assertEqual(self.calls(), ["measure run --due"])
   121	        self.assertEqual(len(self.rows("measure")), 2)
   122	
   123	    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
   124	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
   125	        o = self.go("brief", "2026-11-23T08:00")
   126	        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
   127	        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
   128	        s = state.load(self.root, "brief")
   129	        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   130	        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
   131	        self.assertEqual(len(self.calls()), 1)
   132	
   133	    def test_expired_slot_is_closed_without_a_run(self):
   134	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
   135	        o = self.go("brief", "2026-11-23T22:00")
   136	        self.assertEqual((o.action, o.status), ("expired", "skipped"))
   137	        self.assertEqual(self.calls(), [])
   138	        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
   139	        self.assertEqual(self.alerts, [])
   140	
   141	    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
   142	        (self.root / "fail").write_text("")
   143	        o = self.go("measure", "2026-11-23T21:05")
   144	        self.assertEqual((o.status, o.exit_code), ("failed", 1))
   145	        self.assertEqual(len(self.alerts), 1)
   146	        line, key = self.alerts[0]
   147	        self.assertNotIn("\n", line)
   148	        self.assertIn("measure", line)
   149	        self.assertIn("2026-11-23", line)
   150	        self.assertIn(str(self.lg), line)                      # the log path
   151	        self.assertNotIn("sk-ant-api03", line)                 # redacted
   152	        self.assertEqual(key, "zab-engine:measure:2026-11-23")
   153	        log = next(self.lg.glob("measure-2026-11-23-*.log"))
   154	        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
   155	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   156	        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
   157	        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
   158	        (self.root / "fail").unlink()                          # the next trigger retries the same slot
   159	        o2 = self.go("measure", "2026-11-23T21:35")
   160	        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))
   161	
   162	    def test_child_gets_no_billing_key(self):
   163	        self.go("measure", "2026-11-23T21:05")
   164	        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
   165	
   166	    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
   167	        o = self.go("week", "2026-11-23T08:00", drill=True)
   168	        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
   169	        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
   170	        self.assertEqual(self.calls(), [])
   171	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   172	        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real
   173	
   174	    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
   175	        o = self.go("week", "2026-11-23T08:00", dry_run=True)
   176	        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
   177	        rows = self.rows("week")
   178	        self.assertEqual([r["event"] for r in rows], ["start", "end"])
   179	        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
   180	        self.assertEqual(self.calls(), [])
   181	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   182	        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
   183	        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
   184	        self.assertEqual(len(self.rows("week")), 2)
   185	        # a real run is still due afterwards: the dry run did not close the slot
   186	        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")
   187	
   188	    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
   189	        import shutil
   190	        shutil.rmtree(self.root / "03-pipelines" / "measure")
   191	        o = self.go("measure", "2026-11-23T21:05")
   192	        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
   193	        self.assertEqual((self.alerts, self.calls()), ([], []))
   194	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   195	        self.root_stub_pipelines("measure")
   196	        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
   197	
   198	    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
   199	        self.go("measure", "2026-11-23T21:05")
   200	        (self.st / "measure.json").unlink()
   201	        o = self.go("measure", "2026-11-23T21:40")
   202	        self.assertEqual(o.action, "done")
   203	        self.assertEqual(self.calls(), ["measure run --due"])
   204	
   205	    def test_a_second_process_on_the_same_job_backs_off(self):
   206	        with state.job_lock(self.root, "measure") as got:
   207	            self.assertTrue(got)
   208	            o = self.go("measure", "2026-11-23T21:05")
   209	        self.assertEqual((o.action, o.exit_code), ("busy", 0))
   210	        self.assertEqual(self.calls(), [])
   211	
   212	    def test_weekly_job_runs_its_steps_in_order(self):
   213	        self.go("week", "2026-11-23T07:10")
   214	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   215	
   216	    def test_a_failing_step_stops_the_steps_after_it(self):
   217	        (self.root / "fail").write_text("")
   218	        self.go("week", "2026-11-23T07:10")
   219	        self.assertEqual(self.calls(), ["learn weekly"])
   220	
   221	
   222	class TestQuietScan(OpsCase):
   223	    def inbox(self, text: str | None) -> None:
   224	        (self.root / "data").mkdir(exist_ok=True)
   225	        p = self.root / "data" / "inbox.txt"
   226	        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)
   227	
   228	    def test_quiet_inbox_runs_no_model_step(self):
   229	        self.inbox("# comments only\n")
   230	        o = self.go("inbox", "2026-11-23T09:00")
   231	        self.assertEqual(o.status, "ok")
   232	        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
   233	        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
   234	        self.assertEqual(end["data"]["model_calls"], 0)
   235	        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
   236	
   237	    def test_new_inbox_text_runs_the_model_step_once(self):
   238	        self.inbox("https://example.test/a\n")
   239	        self.go("inbox", "2026-11-23T09:00")
   240	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
03-pipelines/_lib/builtin_cli.py:221:def _pipelines_lint(a) -> int:
03-pipelines/_lib/builtin_cli.py:241:        if not (d / "PIPELINE.md").is_file():
03-pipelines/_lib/builtin_cli.py:242:            issues.append("no PIPELINE.md")
03-pipelines/_lib/builtin_cli.py:359:    s.add_parser("lint", help="each pipeline needs cli.py (SUMMARY, register) and PIPELINE.md").set_defaults(func=_pipelines_lint)
03-pipelines/ops/jobs.py:67:        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
03-pipelines/ops/plist.py:88:def lint(path: Path) -> tuple[bool, str]:
03-pipelines/cut/cli.py:59:    print("next: bin/engine cut run --day %s   (a finished version is never overwritten; this makes the first one for the new footage "
    qc: Any = None
    judge: Any = None
    approval_ref: str | None = None
    internal_rehearsal: bool = False
    extra: dict = field(default_factory=dict)
    _inputs: list = field(default_factory=list)
    _outputs: list = field(default_factory=list)

    def __post_init__(self) -> None:
        self.run_dir = Path(self.run_dir)
        self.run_id = self.run_id or new_run_id(self.pipeline)

    def add_input(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
        self._inputs.append(_file_entry(self.run_dir, path, role))
        return self

    def add_output(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
        self._outputs.append(_file_entry(self.run_dir, path, role))
        return self

    def add_asset_input(self, asset_id: str, sha256: str, role: str | None = None) -> "ManifestBuilder":
        e = {"asset_id": asset_id, "sha256": sha256}
        if role:
            e["role"] = role
        self._inputs.append(e)
        return self

    def add_higgsfield(self, job_id: str, model: str, credits: float, prompt: str,
                       cost_probe: str | None = None) -> "ManifestBuilder":
        j = {"job_id": job_id, "model": model, "credits": credits, "prompt": prompt}
        if cost_probe:
            j["cost_probe"] = cost_probe
        self.higgsfield.append(j)
        self.ai_generated = True
        return self

    def build(self) -> dict:
        from .models import BANNED_MODELS  # local import: models imports runlog imports data
        if self.rights is None:
            raise ManifestError("a manifest needs a rights block (inputs, source, licence, scope, ai_disclosure)")
        validate_rights(self.rights)
        body = {
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "pipeline": self.pipeline,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
            "inputs": self._inputs,
            "models": self.models,
            "prompt_versions": self.prompt_versions,
            "tools": self.tools,
def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
    mp = Path(manifest_path)
    base = mp.parent
    m = json.loads(mp.read_text(encoding="utf-8"))
    problems: list[dict] = []
    digest = m.get("content_digest")
    if digest is None:
        problems.append({"kind": "manifest", "problem": "content_digest missing"})
    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
                "higgsfield", "ai_generated", "rights"):
        if key not in m:
            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
    try:
        validate_rights(m.get("rights") or {})
    except ManifestError as e:
        problems.append({"kind": "rights", "problem": str(e)})
    checked = 0
    for section in ("inputs", "outputs"):
        for e in m.get(section, []):
            checked += 1
            expected = e.get("sha256")
            if "asset_id" in e:
                if asset_index is None:
                    from . import assets
                    asset_index = assets.load_index()
                rec = {a["id"]: a for a in asset_index.get("assets", [])}.get(e["asset_id"])
                if rec is None:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "asset id not in index"})
                    continue
                if rec.get("sha256") != expected:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "index sha256 differs"})
                # Index metadata never stands in for the bytes: the file must be readable here.
                target = Path(rec["resolved_path"]) if rec.get("resolved_path") else None
                if target is None or not target.is_file():
                    problems.append({"kind": section, "asset_id": e["asset_id"],
                                     "problem": "asset file missing or unresolved; cannot re-hash"})
                elif sha256_file(target) != expected:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "file sha256 differs"})
                continue
            p = (base / e["path"]).resolve()
            if not p.is_file():
                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
            elif sha256_file(p) != expected:
                problems.append({"kind": section, "path": e["path"], "problem": "sha256 mismatch",
                                 "expected": expected, "actual": sha256_file(p)})
    return VerifyReport(not problems, checked, problems)

    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
        out: list[dict] = []
        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
                if row is not None:
                    out.append(row)
        return out

    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Rows that no later row supersedes."""
        rows = self.read(table, rehearsal=rehearsal)
        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
        return [r for r in rows if r["id"] not in gone]

    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
        for r in self.read(table, rehearsal=rehearsal):
            if r["id"] == row_id:
                return r
        return None

    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
        return len(self.read(table, rehearsal=rehearsal))

    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}

    # ---- scan / repair --------------------------------------------------------------------
    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
        path = self.table_path(table, rehearsal)
        bad: list[tuple[int, str]] = []
        rows = 0
     1	{
     2	  "ai_generated": false,
     3	  "analyst": "analyst-v1.0.0",
     4	  "approval_ref": null,
     5	  "content_digest": "54e9d02f1cda0e9e5e45423193cc7669899d320e6316ff9deb5d11ed8ba910b0",
     6	  "created_at": "2026-11-19T16:00:31Z",
     7	  "h1_ok": true,
     8	  "h2_cmd_ok": true,
     9	  "higgsfield": [],
    10	  "inputs": [],
    11	  "internal_rehearsal": true,
    12	  "judge": null,
    13	  "models": [],
    14	  "outputs": [
    15	    {
    16	      "bytes": 250445,
    17	      "path": "dashboard.html",
    18	      "role": "learning-file",
    19	      "sha256": "f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7"
    20	    },
    21	    {
    22	      "bytes": 61574,
    23	      "path": "dashboard.json",
    24	      "role": "learning-file",
    25	      "sha256": "ca70f45a5b5245c338c3d4c1bdd739fbad227f5b41bec1e11c14a1dad0f290ec"
    26	    },
    27	    {
    28	      "bytes": 5250,
    29	      "path": "monday.md",
    30	      "role": "learning-file",
    31	      "sha256": "9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e"
    32	    },
    33	    {
    34	      "bytes": 66116,
    35	      "path": "review.facts.json",
    36	      "role": "learning-file",
    37	      "sha256": "a46da33b50fba356ce7fd986a770b95f28034bb4ebcb7034124e1e60043d55b1"
    38	    },
    39	    {
    40	      "bytes": 1951,
    41	      "path": "spotcheck.json",
    42	      "role": "learning-file",
    43	      "sha256": "d251e983b9c332878f196bbafdf521e4ba8423d9f5e1880f9955b7973a05d16a"
    44	    },
    45	    {
    46	      "bytes": 406,
    47	      "path": "rights.json",
    48	      "role": "learning-file",
    49	      "sha256": "484f08ee03b2aa943f1fdb5cd69db68be30a0827c5d9ab51c6c4e9bdd9b7b00c"
    50	    },
    51	    {
    52	      "bytes": 2257,
    53	      "path": "checks/H1.json",
    54	      "role": "learning-file",
    55	      "sha256": "22619387300db25f47b20919fd1572877419dffaa51c9fcf1ad4d11c284775aa"
    56	    },
    57	    {
    58	      "bytes": 3465,
    59	      "path": "checks/H2.json",
    60	      "role": "learning-file",
    61	      "sha256": "dcfdae623e5a443184288611f50234184005bc2bc3c9e55d5da14ded2c3d3449"
    62	    }
    63	  ],
    64	  "pipeline": "learn",
    65	  "prompt_versions": {
    66	    "analyst": "analyst-v1.0.0"
    67	  },
    68	  "qc": null,
    69	  "rights": {
    70	    "ai_disclosure": "none: every figure is computed by code; no model wrote a number",
    71	    "inputs": [
    72	      "data/_rehearsal/metrics.jsonl",
    73	      "data/_rehearsal/posts.jsonl",
    74	      "data/_rehearsal/specs.jsonl",
    75	      "data/_rehearsal/scripts.jsonl"
    76	    ],
    77	    "internal_rehearsal": true,
    78	    "licence": "owned by ZeroSum Solutions",
    79	    "scope": "internal review only",
    80	    "source": "the engine's own rehearsal rows"
    81	  },
    82	  "run_id": "learn-20261119T160030Z-336124",
    83	  "schema_version": 1,
    84	  "tools": {}
    85	}
{
 "ok": false,
 "seed": "zab68-h2",
 "sqlite_rebuilt": true,
 "sqlite": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/data/engine.sqlite",
 "figures_on_page": 109,
 "figures_checked": 109,
 "by_kind": {
  "derived": 51,
  "sql": 50,
  "unavailable": 8
 },
 "sql_figures_checked": 50,
 "monday_cells_checked": 4,
 "mismatches": [
  {
   "id": "prod_assets",
   "kind": "sql",
   "page": 2.0,
   "sql": 4,
   "match": false,
   "how": "sql"
  }
 ],
 "sample_10": [
  {
   "id": "cite_gemini_cited",
   "page": 2.0,
   "sql": 2,
   "match": true
  },
  {
   "id": "views7d:pst_73663a1c486d990b69ae",
   "page": 8002.0,
   "sql": 8002,
   "match": true
  },
  {
   "id": "prod_judgements",
   "page": 146.0,
   "sql": 146,
   "match": true
  },
  {
   "id": "cite_claude_cited",
   "page": 1.0,
   "sql": 1,
   "match": true
  },
  {
   "id": "prod_assets",
   "page": 2.0,
   "sql": 4,
   "match": false
  },
  {
   "id": "reh_watch_na",
   "page": 3.0,
   "sql": 3,
   "match": true
  },
  {
   "id": "views7d:pst_cdcf72ee99b59b611847",
   "page": 11289.0,
   "sql": 11289,
   "match": true
  },
  {
   "id": "reh_disputed",
   "page": 2.0,
   "sql": 2,
   "match": true
  },
  {
   "id": "views7d:pst_1540efe99f5508073e89",
   "page": 8542.0,
   "sql": 8542,
   "match": true
  },
  {
   "id": "views7d:pst_4f58a412c85b43bf127a",
   "page": 11136.0,
   "sql": 11136,
   "match": true
  }
 ],
 "monday_sample": [
  {
   "id": "monday:views7d:pst_4c3219e2022cf5faba8c",
   "kind": "monday",
   "page": "9,075",
   "sql": 9075,
   "match": true,
   "how": "sql"
  },
  {
   "id": "monday:views7d:pst_4bc96c056d904336a6aa",
   "kind": "monday",
   "page": "9,985",
   "sql": 9985,
   "match": true,
   "how": "sql"
  },
  {
   "id": "monday:views7d:pst_d2d7a19f440f7c14b4c9",
   "kind": "monday",
   "page": "5,998",
   "sql": 5998,
   "match": true,
   "how": "sql"
  },
  {
   "id": "monday:views7d:pst_66f2c447016fea2df44d",
   "kind": "monday",
   "page": "5,676",
   "sql": 5676,
   "match": true,
   "how": "sql"
  }
 ]
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/jobs.py | sed -n '42,100p'; rg -n 'test.*(command|parser|built)|new-only|_parser|parse_args' 03-pipelines/ops/tests/test_ops.py; sed -n '221,256p' 03-pipelines/_lib/builtin_cli.py; head -90 bin/engine.py; sed -n '1,80p' 03-pipelines/cut/cli.py; cat 06-templates/dashboard/README.md; cat 03-pipelines/measure/replay/manual_screenshot.json | head -70" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    42	    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
    43	    watch_path: str | None = None # watch jobs: folder relative to the engine root
    44	    settle_s: int = 60            # watch jobs: a file must be this old before it counts
    45	    timeout_s: int = 3600
    46	    extra: dict = field(default_factory=dict)
    47	
    48	    @property
    49	    def label(self) -> str:
    50	        return LABEL_PREFIX + self.name
    51	
    52	    def schedule_text(self) -> str:
    53	        days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    54	        if self.kind == "daily":
    55	            return f"daily {self.hour:02d}:{self.minute:02d}"
    56	        if self.kind == "weekly":
    57	            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
    58	        if self.kind == "interval":
    59	            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
    60	        return f"on a file drop in {self.watch_path}"
    61	
    62	
    63	JOBS: tuple[Job, ...] = (
    64	    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
    65	        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True),), timeout_s=1800),
    66	    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
    67	        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
    68	        timeout_s=3600),
    69	    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
    70	        quiet="inbox_unchanged",
    71	        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
    72	               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    73	    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
    74	        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
    75	    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
    76	        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
    77	    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
    78	        steps=(Step("learn", ("weekly",), models=True, timeout_s=3600),
    79	               Step("plan", ("week", "--from", "{slot}"), models=True, timeout_s=3600),
    80	               Step("script", ("week", "--from", "{slot}"), models=True, timeout_s=7200)), timeout_s=14400),
    81	    Job("aeo", "weekly", "P7 AEO check", weekday=2, hour=7, minute=0, catch_up_h=48,
    82	        steps=(Step("aeo", ("track", "--record"), models=True, timeout_s=3600),), timeout_s=3600),
    83	    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
    84	        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
    85	    Job("verify", "daily", "engine verify --all; a score drop posts to #agent-alerts", hour=23, minute=0,
    86	        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
    87	)
    88	
    89	BY_NAME = {j.name: j for j in JOBS}
    90	NAMES = tuple(j.name for j in JOBS)
    91	
    92	
    93	def get(name: str) -> Job:
    94	    try:
    95	        return BY_NAME[name]
    96	    except KeyError:
    97	        raise SystemExit(f"unknown job {name!r}; jobs: {', '.join(NAMES)}") from None
188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
198:    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
267:        self.assertEqual(self.calls(), ["cut run --new-only"])
451:    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
459:                ap = eng.build_parser(argv[0])
461:                    args = ap.parse_args(argv)
469:    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
def _pipelines_lint(a) -> int:
    problems: list[dict] = []
    ok_names: list[str] = []
    for d in _pipeline_dirs():
        issues = []
        cli = d / "cli.py"
        if not cli.is_file():
            issues.append("no cli.py")
        else:
            try:
                tree = ast.parse(cli.read_text(encoding="utf-8"))
                has_summary = any(isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets)
                                  for n in tree.body)
                has_register = any(isinstance(n, ast.FunctionDef) and n.name == "register" for n in tree.body)
                if not has_summary:
                    issues.append("cli.py has no module-level SUMMARY")
                if not has_register:
                    issues.append("cli.py has no register(parser)")
            except SyntaxError as exc:
                issues.append(f"cli.py does not parse: {exc}")
        if not (d / "PIPELINE.md").is_file():
            issues.append("no PIPELINE.md")
        (problems.append({"pipeline": d.name, "issues": issues}) if issues else ok_names.append(d.name))
    _out({"ok": not problems, "clean": ok_names, "problems": problems})
    return 1 if problems else 0


def _test_run(a) -> int:
    pd = paths.pipelines_dir()
    if str(pd) not in sys.path:
        sys.path.insert(0, str(pd))
    suite = unittest.TestSuite()
    loader = unittest.defaultTestLoader
    dirs = [pd / "_lib" / "tests"] + [d / "tests" for d in _pipeline_dirs()]
    for t in dirs:
        if not t.is_dir():
"""engine: the one command line of the marketing engine.

Subcommands come from two places
  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
    pipelines, test);
  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.

The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
"""
from __future__ import annotations

import argparse
import ast
import importlib.util
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")

ROOT = Path(__file__).resolve().parents[1]
PIPELINES = ROOT / "03-pipelines"
sys.path.insert(0, str(PIPELINES))

from _lib import builtin_cli  # noqa: E402


def discover() -> dict[str, dict]:
    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    found: dict[str, dict] = {}
    if not PIPELINES.is_dir():
        return found
    for d in sorted(PIPELINES.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")):
            continue
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    return found


def _read_summary(cli: Path) -> str | None:
    try:
        tree = ast.parse(cli.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
            try:
                v = ast.literal_eval(node.value)
            except ValueError:
                return None
            return v if isinstance(v, str) else None
    return None


def _load(name: str, cli: Path):
    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(cli.parent))
    spec.loader.exec_module(mod)
    return mod


def _no_cli(args: argparse.Namespace) -> int:
    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    return 2


def build_parser(selected: str | None) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    ap.add_argument("--root", help="engine root (default: this checkout)")
    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    builtin_cli.register_all(sub)
    pipes = discover()
    for name, info in pipes.items():
        if name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
        p.set_defaults(func=_no_cli)
        if selected == name and info["cli"] is not None:
            mod = _load(name, info["cli"])
"""engine cut: footage in, a review pack out. A person approves and posts; the engine never does."""
from __future__ import annotations

import json
from pathlib import Path

SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, default=str))


def _guard(fn):
    from cut.common import CutError

    def wrapped(a) -> int:
        try:
            return fn(a)
        except CutError as exc:
            print(f"cut: {exc}")
            return 2
    return wrapped


@_guard
def cmd_run(a) -> int:
    from cut import run
    out = run.run_day(a.day, ask=not a.no_model)
    print(f"pack: {out['pack']}")
    from qc import runner
    print(runner.render_text(out["qc"]))
    return 0 if out["qc"]["passed"] else 1


@_guard
def cmd_revise(a) -> int:
    from cut import run
    out = run.revise(a.day, a.note, pick=a.pick, hook=a.hook, decide=a.decide)
    print(f"pack: {out['pack']}  ({out['wall_s']:.0f} s, limit 600 s)")
    from qc import runner
    print(runner.render_text(out["qc"]))
    return 0 if out["qc"]["passed"] else 1


@_guard
def cmd_replay(a) -> int:
    from cut import run
    doc = run.replay(a.day, a.version)
    _out(doc)
    return 0 if doc["identical_edl"] else 1


@_guard
def cmd_swap(a) -> int:
    from cut import ingest
    doc = ingest.swap_footage(Path(a.clip), a.day, Path(a.script) if a.script else None, consent=a.consent)
    _out(doc)
    print("next: bin/engine cut run --day %s   (a finished version is never overwritten; this makes the first one for the new footage "
          "after you move the old day folder, or use `cut revise`)" % a.day)
    return 0


@_guard
def cmd_status(a) -> int:
    from cut import common as cm, run
    n = run.latest_version(a.day)
    if not n:
        print(f"day {cm.day_tag(a.day)}: no finished version")
        return 1
    d = cm.pack_dir(a.day, n)
    rep = run.verify_pack(d)
    qc = json.loads((d / "qc.json").read_text())
    _out({"day": cm.day_tag(a.day), "latest": f"v{n}", "pack": str(d), "manifest_verify": rep, "final_absent": rep.get("final_absent", False), "qc_passed": qc["passed"],
          "required": f"{qc['required_passed']}/{qc['required']}", "needs_person": qc["needs_person"]})
    return 0 if rep["ok"] and qc["passed"] else 1


@_guard
def cmd_rehearsal(a) -> int:
# Dashboard template

`dashboard.template.html` is the shell for `engine learn dashboard`. It holds the style (brand tokens from
`05-brand/brand.json`, style origin-nature: canvas `#050505`, card `#0f0f0f`, accent `#847dff`, Inter, Cormorant Garamond, Roboto Mono)
and four placeholders: `/*__FONTS__*/` (the brand fonts, inlined as base64), `__TITLE__`, `__EYEBROW__`, `__LEDE__`, `__STAMP__`
and `<!--__BODY__-->`. The page loads nothing from the network and runs no script.

Order is fixed (BRIEF section 8): business measures first (paid pilots, accepted work, cash collected, booked calls, citations on
the 20 target prompts), then content learning, then the labelled rehearsal view, then production counts (capacity, not success).
A number that is not known reads "unavailable", never 0. Every figure is a `<span data-figure="id" data-value="...">` with a
SQL line in the "How figures are checked" table; `engine learn spotcheck` re-runs the SQL on `data/engine.sqlite` and compares.
[
 {
  "native_id": "rehearsal-tt-04",
  "platform": "tiktok",
  "captured_at": "2026-10-29T20:22:44Z",
  "timezone": "America/Los_Angeles",
  "native_window": "lifetime, as shown in TikTok Studio",
  "screenshot_ref": "rehearsal fixture: no image exists",
  "confirmation": {
   "mode": "fixture",
   "confirmed": true,
   "ref": "rehearsal replay"
  },
  "fields": {
   "views": 7350,
   "avg_watch_s": 7.28,
   "saves": 215,
   "sends": 85,
   "follows": 21
  }
 }
]

codex
The 23 unit tests that can run without writes pass, and H1 passes on the current data. The checked-in learning bundle is stale: its spot check reports `prod_assets` as 2 on the page versus 4 in SQL, and its manifest hash fails. I also confirmed that the scheduler calls measure and learn commands their CLIs do not accept.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "mise exec -- env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -B -c 'import argparse, copy, json, io, contextlib, statistics
from pathlib import Path
from datetime import datetime, timezone, timedelta
from types import SimpleNamespace as NS
from unittest.mock import patch
from measure import cli as mc
from learn import cli as lc, calibrate, lift, review, dashboard
from learn.join import JPost
from measure.windows import parse_ts
from measure.verify import run_h1
from _lib.data import Store
from ops.jobs import JOBS
for module,argv in [(mc,[\"run\",\"--due\"]),(lc,[\"weekly\"])]:
    p=argparse.ArgumentParser();module.register(p)
    with contextlib.redirect_stderr(io.StringIO()):
        try:p.parse_args(argv);print(\"SCHEDULE_PARSE\",module.__name__,\"ok\")
        except SystemExit as e:print(\"SCHEDULE_PARSE\",module.__name__,argv,\"exit\",e.code)
class Judges:
    def current(self,table,rehearsal):
        return [{\"judge\":j,\"subject_id\":f\"p{i}\",\"mean\":s} for i in range(30) for j,s in [(\"good\",1+i/10),(\"bad\",4-i/10)]]
posts=[NS(id=f\"p{i}\",spec={},post={}) for i in range(30)]
lifts={f\"p{i}\":{\"metrics\":{\"three_sec_hold\":{\"lift\":1+i/30}}} for i in range(30)}
print(\"OPPOSING_JUDGES\",calibrate.status(Judges(),posts,lifts,rehearsal=False))
def make(i,ts,v):
    return JPost({\"id\":f\"p{i}\",\"platform\":\"instagram\",\"posted_at\":ts},{\"length_s\":30,\"data\":{\"format\":\"short\"}},None,{\"7d\":{\"state\":\"ok\",\"rows\":[{\"three_sec_hold\":v}]}})
prior=[make(0,\"2026-11-18T14:00:00+14:00\",0.99)]+[make(i,f\"2026-11-18T{i:02d}:00:00Z\",i/10) for i in range(1,11)]
p=make(12,\"2026-11-19T00:00:00Z\",0.85)
got=lift.lift_for(p,prior+[p],\"7d\",\"three_sec_hold\")
expected=lift.lift_value(0.85,[o.metric(\"7d\",\"three_sec_hold\")[0] for o in sorted(prior,key=lambda x:x.dt)])
print(\"OFFSET_BASELINE\",\"actual\",got[\"baseline\"],got[\"lift\"],got[\"baseline_posts\"],\"chronological\",expected[\"baseline\"],expected[\"lift\"])
root=Path.cwd();store=Store(root)
class OrphanStore:
    def current(self,t,rehearsal=False):
        rows=store.current(t,rehearsal=rehearsal)
        return rows+[dict(rows[0],id=\"pst_orphan_probe\")] if t==\"posts\" and rehearsal else rows
r=run_h1(OrphanStore(),rehearsal=True)
print(\"ORPHAN_CONTROL\",r[\"ok\"],r[\"failed\"])
# Empty analytics should be unavailable, not a measured 0.
class Empty:
    root=root
    def current(self,*a,**k): return []
F,ctx=dashboard.collect(Empty(),root,datetime.now(timezone.utc))
print(\"EMPTY_CITATIONS\",F.by_id[\"cite_prompts_cited\"][\"value\"],F.by_id[\"cite_prompts_cited\"][\"display\"],\"per_engine\",F.by_id[\"cite_chatgpt_cited\"][\"display\"])
# Business stale flag is computed but absent from rendered HTML, and the supplied clock is ignored.
ex=root/\"data/business_export.json\"
origread=Path.read_text; origexists=Path.exists; origstat=Path.stat
def read(p,*a,**k):return json.dumps({\"as_of\":\"2026-10-01T00:00:00Z\",\"paid_pilots\":4}) if p==ex else origread(p,*a,**k)
def exists(p):return True if p==ex else origexists(p)
def stat(p,*a,**k):return NS(st_size=100) if p==ex else origstat(p,*a,**k)
with patch.object(Path,\"read_text\",read),patch.object(Path,\"exists\",exists),patch.object(Path,\"stat\",stat):
    F,ctx=dashboard.collect(Empty(),root,parse_ts(\"2026-10-02T00:00:00Z\"))
    section=dashboard.business_section(F,ctx)
    print(\"STALE_EXPORT_UI\",ctx[\"business\"][\"stale\"],\"stale_text_visible\",\"stale\" in section,\"invalid_export_reason_visible\",ctx[\"business\"][\"problems\"])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
SCHEDULE_PARSE measure.cli ['run', '--due'] exit 2
SCHEDULE_PARSE learn.cli ['weekly'] exit 2
OPPOSING_JUDGES {'n_pairs': 30, 'needed': 30, 'tuned': False, 'rho': None, 'line': '30 posts, but the correlation is undefined (no spread in one series). Not tuned.', 'posts': 30}
OFFSET_BASELINE actual 0.6499999999999999 1.307692307692308 ['p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9', 'p10', 'p0'] chronological 0.55 1.5454545454545452
ORPHAN_CONTROL False ['posts join to their spec and script; no orphan post or metric', 'a late first read does not fill a missed window']
EMPTY_CITATIONS 0 0 per_engine unavailable
STALE_EXPORT_UI True stale_text_visible False invalid_export_reason_visible ['export is stale: as of 2026-10-01T00:00:00Z, more than 8 days before this page']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "mise exec -- env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -B -c 'import copy,json,io,contextlib
from pathlib import Path
from datetime import datetime,timezone,timedelta
from unittest.mock import patch
from _lib.data import Store
from learn import review,verify,spotcheck,experiments,dashboard
root=Path.cwd(); st=Store(root); out=root/\"07-outputs/acceptance-01/learning\"
now=datetime(2026,11,19,12,tzinfo=timezone.utc)
exp0=st.current(\"experiments\",rehearsal=True)[0]; rev0=st.current(\"reviews\",rehearsal=True)[0]
class Decided:
    root=root
    def current(self,t,rehearsal=False):
        if t==\"experiments\" and rehearsal:return [dict(exp0,status=\"running\",hypothesis=\"the person approved these exact bytes\")]
        if t==\"reviews\" and rehearsal:return [dict(rev0,decided_by=\"Person\")]
        return st.current(t,rehearsal=rehearsal)
written={}
def write_text(p,s):written[p.name]=s;return p
def write_json(p,s):written[p.name]=s;return p
with patch.object(Path,\"mkdir\",lambda *a,**k:None),patch(\"_lib.atomic.atomic_write_text\",write_text),patch(\"_lib.atomic.atomic_write_json\",write_json):
    r=review.write(Decided(),out,rehearsal=True,now=now,source_url=\"probe\",rights_note=\"probe\")
print(\"DECIDED_REVIEW_REWRITE\",list(written),\"points_at_existing_decided_rows\",r[\"rows\"],\"rendered_status_proposed\",\"**Status:** proposed\" in written[\"monday.md\"],\"approved_hypothesis_preserved\",\"the person approved these exact bytes\" in written[\"monday.md\"])
# Establish that valid whole-number attributes can be displayed falsely without spotcheck noticing.
read_orig=Path.read_text
doc=json.loads((out/\"dashboard.json\").read_text()); page=(out/\"dashboard.html\").read_text()
# Correct the unrelated pre-existing drift IN MEMORY so tamper probes have a clean positive control.
f=next(f for f in doc[\"figures\"] if f[\"id\"]==\"prod_assets\");f.update(value=4,display=\"4\")
page=page.replace('\\''data-figure=\"prod_assets\" data-value=\"2\" data-kind=\"sql\">2</span>'\\'','\\''data-figure=\"prod_assets\" data-value=\"4\" data-kind=\"sql\">4</span>'\\'')
def run(mods,full=False):
    maps={str(out/\"dashboard.json\"):json.dumps(doc),str(out/\"dashboard.html\"):page,**mods}
    def rd(p,*a,**k):return maps.get(str(p.resolve())) if str(p.resolve()) in maps else read_orig(p,*a,**k)
    with patch.object(Path,\"read_text\",rd):
        return spotcheck.run(st,out,rebuild=False)
base=run({})
md=(out/\"monday.md\").read_text().replace(\"| 1.73 | 1.42 |\",\"| 99.99 | 99.99 |\")
badmd=run({str(out/\"monday.md\"):md})
tampered=copy.deepcopy(doc); tampered[\"figures\"][0].update(value=999,display=\"999\")
baddoc=run({str(out/\"dashboard.json\"):json.dumps(tampered)})
print(\"CLEAN_POSITIVE_CONTROL_SPOT\",base[\"ok\"],\"BAD_MD_LIFT_PASSES\",badmd[\"ok\"],\"BAD_JSON_VALUE_PASSES\",baddoc[\"ok\"])
# A forged decided_by also does not fail the H2 nothing-applied check.
r=verify.run_h2(Decided(),out,spot=False)
print(\"H2_DECIDED_ROWS\",r[\"failed\"],next(c for c in r[\"checks\"] if c[\"name\"]==\"experiment and review rows stored, nothing applied\"))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
DECIDED_REVIEW_REWRITE ['monday.md', 'review.facts.json'] points_at_existing_decided_rows {'experiment': 'exp_4ea5b5bd7a5abb53d92d', 'review': 'rev_d96ca97610e84b805292'} rendered_status_proposed True approved_hypothesis_preserved False
CLEAN_POSITIVE_CONTROL_SPOT True BAD_MD_LIFT_PASSES True BAD_JSON_VALUE_PASSES True
H2_DECIDED_ROWS ['experiment and review rows stored, nothing applied'] {'name': 'experiment and review rows stored, nothing applied', 'ok': False, 'detail': "1 experiment row(s) status ['running']; 1 review row(s), decided_by ['Person']"}

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'H1|H2|measure|learn' 03-pipelines/verify; rg --files 03-pipelines/verify; nl -ba 03-pipelines/measure/parsers.py | sed -n '196,213p'; rg -n 'post_id|script_id|render_id' 03-pipelines/gate/{publisher,*.py} | head -40; sed -n '448,469p' 03-pipelines/ops/tests/test_ops.py; ls -l 08-audit/acceptance-01/checks/H1.json 08-audit/acceptance-01/checks/H2.json 03-pipelines/product/PIPELINE.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
03-pipelines/verify/decisions.py:49:    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
03-pipelines/verify/decisions.py:50:     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
03-pipelines/verify/decisions.py:51:     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
03-pipelines/verify/decisions.py:234:    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
03-pipelines/verify/index.py:28:GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
03-pipelines/verify/ctx.py
03-pipelines/verify/__init__.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/decisions.py
03-pipelines/verify/index.py
03-pipelines/verify/codegate.py
03-pipelines/verify/runner.py
03-pipelines/verify/vrubric.py
03-pipelines/verify/findings.py
   196	            out.append(finish(r))
   197	        except (ParseError, KeyError, TypeError) as e:
   198	            errs.append(f"{where}: {e}")
   199	    return out, errs
   200	
   201	
   202	# ---- manual screenshot read ----------------------------------------------------------------------
   203	def parse_manual(doc, *, allow_fixture: bool = False, origin: str = "manual") -> tuple[list[Reading], list[str]]:
   204	    """A screenshot read. It counts only when Jev or a person confirmed it against the image."""
   205	    recs = doc.get("records", doc) if isinstance(doc, dict) else doc
   206	    if isinstance(recs, dict):
   207	        recs = [recs]
   208	    modes = CONFIRM_MODES + (("fixture",) if allow_fixture else ())
   209	    out, errs = [], []
   210	    for i, c in enumerate(recs):
   211	        where = f"{origin}[{i}]"
   212	        try:
   213	            conf = c.get("confirmation") or {}
rg: 03-pipelines/gate/publisher: No such file or directory (os error 2)
        spec.loader.exec_module(mod)
        return mod

    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
        eng = self._engine()
        checked = []
        for job in jobs.JOBS:
            for step in job.steps:
                if not (REAL_ROOT / "03-pipelines" / step.pipeline / "cli.py").is_file():
                    continue                                                       # not built yet: reported by the runner
                argv = [a.replace("{slot}", "2026-11-23") for a in step.argv]
                ap = eng.build_parser(argv[0])
                try:
                    args = ap.parse_args(argv)
                except SystemExit as exc:
                    self.fail(f"job {job.name}: `engine {' '.join(argv)}` is refused by its parser (exit {exc.code})")
                self.assertNotEqual(getattr(args.func, "__name__", ""), "_no_cli", argv)
                checked.append((job.name, " ".join(argv)))
        names = {c[0] for c in checked}
        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered

    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
ls: 08-audit/acceptance-01/checks/H1.json: No such file or directory
ls: 08-audit/acceptance-01/checks/H2.json: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff  4778 Nov 19 08:08 03-pipelines/product/PIPELINE.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '235,318p' 03-pipelines/_lib/schema.py; nl -ba 03-pipelines/measure/business.py | sed -n '70,90p'; nl -ba 03-pipelines/learn/review.py | sed -n '272,300p'; nl -ba 03-pipelines/learn/spotcheck.py | sed -n '127,188p'; mise exec -- env PYTHONDONTWRITEBYTECODE=1 python3 -B bin/engine.py pipelines lint" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
        return isinstance(v, bool)
    if t == "ts":
        return _is_ts(v)
    if t == "json":
        return isinstance(v, (dict, list))
    if t == "strs":
        return isinstance(v, list) and all(isinstance(x, str) for x in v)
    raise ValueError(f"unknown type {t}")


class ValidationError(ValueError):
    def __init__(self, table: str, errors: list[str]):
        self.table, self.errors = table, errors
        super().__init__(f"{table}: " + "; ".join(errors))


def validate(table: str, row: dict) -> list[str]:
    """Return a list of problems (empty = valid)."""
    t = TABLES.get(table)
    if t is None:
        return [f"unknown table {table!r}"]
    errs: list[str] = []
    fm = t.field_map()
    for k in row:
        if k not in fm:
            errs.append(f"unknown field {k!r} (use the `data` object for free-form detail)")
    for name, f in fm.items():
        v = row.get(name)
        if v is None:
            if f.req:
                errs.append(f"missing required field {name!r}")
            continue
        if not _type_ok(f, v):
            errs.append(f"field {name!r} must be {f.type}, got {type(v).__name__}")
            continue
        if f.enum and v not in f.enum:
            errs.append(f"field {name!r} must be one of {list(f.enum)}, got {v!r}")
        if f.type == "str" and f.nonempty and not v.strip():
            errs.append(f"field {name!r} must not be empty")
    if not errs and t.check:
        errs.extend(t.check(row))
    return errs


def ddl_type(f: Field) -> str:
    return {"str": "TEXT", "int": "INTEGER", "float": "REAL", "bool": "INTEGER", "ts": "TEXT",
            "json": "TEXT", "strs": "TEXT"}[f.type]


def schema_document() -> dict:
    """Machine-readable schema (written to data/schema.json by `engine db schema`)."""
    out = {}
    for t in _TABLES:
        out[t.name] = {
            "prefix": t.prefix, "internal": t.internal, "doc": t.doc,
            "fields": {f.name: {"type": f.type, "required": f.req, **({"enum": list(f.enum)} if f.enum else {})}
                       for f in t.all_fields()},
        }
    return {"schema_version": 1, "tables": out}
    70	        base["problems"].append("export file is not a JSON object: every figure is unavailable")
    71	        return base
    72	    base["present"] = True
    73	    src = doc.get("source")
    74	    base["source"] = src if isinstance(src, str) and src.strip() else None
    75	    try:
    76	        as_of = parse_ts(doc["as_of"])
    77	    except (KeyError, TypeError, ValueError, AttributeError):
    78	        base["problems"].append("as_of is missing or not a timezone-aware ISO time: the file cannot be dated, every figure is unavailable")
    79	        return base
    80	    base["as_of"] = iso(as_of)
    81	    if now - as_of > timedelta(days=STALE_DAYS):
    82	        base["stale"] = True
    83	        base["problems"].append(f"export is stale: as of {base['as_of']}, more than {STALE_DAYS} days before this page")
    84	    for k, _, kind in FIELDS:
    85	        v = doc.get(k)
    86	        if v is None:
    87	            continue
    88	        if not (_amount(v) if kind == "usd" else _count(v)):
    89	            base["problems"].append(f"{k}: {v!r} is not a {'non-negative number' if kind == 'usd' else 'whole non-negative count'}, shown as unavailable")
    90	            continue
   272	def write(store: Store, out_dir, *, rehearsal: bool, now: datetime, source_url: str, rights_note: str, record: bool = True) -> dict:
   273	    from pathlib import Path
   274	    from _lib.atomic import atomic_write_json, atomic_write_text
   275	    out = Path(out_dir)
   276	    out.mkdir(parents=True, exist_ok=True)
   277	    facts = build_facts(store, rehearsal=rehearsal, now=now)
   278	    md = render_md(facts)
   279	    p_md = atomic_write_text(out / "monday.md", md)
   280	    atomic_write_json(out / "review.facts.json", facts)
   281	    rows = {}
   282	    if record:
   283	        from _lib import hashing
   284	        # the hash ignores the "computed at" time, so a rerun on unchanged rows is the same review, not a new one
   285	        md_sha = hashing.sha256_bytes(md.replace(facts["generated_for"], "").encode("utf-8"))
   286	        rows["experiment"] = experiments.record(store, facts["experiment"], rehearsal=rehearsal, source_url=source_url, rights_note=rights_note)["id"]
   287	        key = f"review:monday:{facts['week']}:{'reh' if rehearsal else 'live'}:{md_sha[:16]}"
   288	        week_rows = [r for r in store.current("reviews", rehearsal=rehearsal) if r.get("kind") == "monday" and r.get("week") == facts["week"]]
   289	        decided = [r for r in week_rows if r.get("decided_by")]
   290	        row = {"kind": "monday", "week": facts["week"], "path": "monday.md", "source_url": source_url, "rights_note": rights_note,
   291	               "data": {"analyst": VERSION, "label": facts["label"], "changes_proposed": len(facts["changes"]),
   292	                        "experiment": rows["experiment"], "calibration": facts["calibration"]["line"], "monday_md_content_sha256": md_sha,
   293	                        "awaiting": "a person's yes or no on each change"}}
   294	        if decided:                               # a person already ruled on this week: do not write a competing proposal
   295	            rows["review"] = decided[-1]["id"]
   296	        else:
   297	            if week_rows and store.find_idem("reviews", key, rehearsal=rehearsal) is None:
   298	                row["supersedes"] = week_rows[-1]["id"]      # same week, new wording: the old undecided row is replaced, not duplicated
   299	            rows["review"] = store.append("reviews", row, rehearsal=rehearsal, idempotency_key=key).row["id"]
   300	    return {"facts": facts, "path": str(p_md), "rows": rows}
   127	    lifts = sql_lifts(con)
   128	    n_win = sum(1 for per in lifts.values() if _class(per) == "winner")
   129	    n_lose = sum(1 for per in lifts.values() if _class(per) == "loser")
   130	    n_none = sum(1 for per in lifts.values() if _class(per) == "unavailable")
   131	    export = store.root / "data" / "business_export.json"
   132	    ex = json.loads(export.read_text(encoding="utf-8")) if export.exists() else {}
   133	
   134	    for f in doc["figures"]:
   135	        fid = f["id"]
   136	        p = pf.get(fid)
   137	        if p is None:
   138	            record(fid, f["kind"], None, None, False, "figure is not on the page")
   139	            continue
   140	        pv = _num(p["value"])
   141	        if f["kind"] == "sql" and f["sql"]:
   142	            v = con.execute(f["sql"]).fetchone()[0]
   143	            ok = _same(pv, v) and p["text"] == fmt(v, f["fmt"])
   144	            record(fid, "sql", pv, v, ok, "sql")
   145	        elif f["kind"] == "unavailable":
   146	            chk = f.get("check") or {}
   147	            if chk.get("type") == "sql_zero":
   148	                v = con.execute(chk["sql"]).fetchone()[0]
   149	                record(fid, "unavailable", pv, v, pv is None and v == 0 and p["text"] == "unavailable", "sql_zero: nothing was observed, so no count")
   150	            elif chk.get("type") in ("export_field", "export_attr"):
   151	                src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
   152	                v = src.get(chk["field"])
   153	                record(fid, "unavailable", pv, v, pv is None and v is None and p["text"] == "unavailable", "export file holds no value")
   154	            else:
   155	                record(fid, "unavailable", pv, None, False, "no check")
   156	        elif f["kind"] == "export":
   157	            chk = f["check"]
   158	            src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
   159	            v = src.get(chk["field"])
   160	            record(fid, "export", pv, v, _same(pv, v), "export file")
   161	        elif f["kind"] == "state":
   162	            post = fid.split(":", 1)[1]
   163	            n = con.execute(CTE + f"SELECT COUNT(*) FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()[0]
   164	            record(fid, "state", pv, n, pv is None and n == 0, "sql: no clean 7d row")
   165	        elif f["kind"] == "derived":
   166	            if fid.startswith("lift:"):
   167	                _, post, metric, _w = fid.split(":")
   168	                v = (lifts.get(post) or {}).get(metric)
   169	                record(fid, "derived", pv, v, _same(pv, v) and p["text"] == fmt(v, f["fmt"]), "recompute from sqlite rows")
   170	            else:
   171	                v = {"reh_winners": n_win, "reh_losers": n_lose, "reh_nolift": n_none}[fid]
   172	                record(fid, "derived", pv, v, _same(pv, v), "recompute from sqlite rows")
   173	        else:
   174	            record(fid, f["kind"], pv, None, False, "unknown kind")
   175	
   176	    # monday.md per-post views at 7d
   177	    mon = out_dir / "monday.md"
   178	    mrows = []
   179	    if mon.exists():
   180	        for post, cell in _monday_views(mon.read_text(encoding="utf-8")).items():
   181	            v = con.execute(CTE + f"SELECT m.views FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()
   182	            sv = v[0] if v else None
   183	            md = None if cell == "unavailable" or cell.startswith("unavailable") else float(re.sub(r"[^0-9.]", "", cell.split()[0]) or "nan") if re.search(r"\d", cell) else None
   184	            ok = (md is None and sv is None) or (md is not None and sv is not None and abs(md - sv) < 0.5)
   185	            r = {"id": f"monday:views7d:{post}", "kind": "monday", "page": cell, "sql": sv, "match": ok, "how": "sql"}
   186	            mrows.append(r)
   187	            if not ok:
   188	                bad.append(r)
{
  "clean": [
    "aeo",
    "audit",
    "calendar",
    "cut",
    "digest",
    "doctor",
    "email",
    "gate",
    "handoff",
    "intel",
    "judge",
    "learn",
    "links",
    "measure",
    "ops",
    "plan",
    "product",
    "qc",
    "script",
    "send",
    "stills"
  ],
  "ok": false,
  "problems": [
    {
      "issues": [
        "no cli.py",
        "no PIPELINE.md"
      ],
      "pipeline": "verify"
    }
  ]
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -A 14 'def _is_ts' 03-pipelines/_lib/schema.py; nl -ba 03-pipelines/learn/verify.py | sed -n '76,114p'; nl -ba 03-pipelines/learn/cli.py | sed -n '132,151p'; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
216:def _is_ts(v: Any) -> bool:
217-    if not isinstance(v, str):
218-        return False
219-    try:
220-        datetime.fromisoformat(v.replace("Z", "+00:00"))
221-        return True
222-    except ValueError:
223-        return False
224-
225-
226-def _type_ok(f: Field, v: Any) -> bool:
227-    t = f.type
228-    if t == "str":
229-        return isinstance(v, str)
230-    if t == "int":
    76	    # 5 an unavailable figure never shows 0
    77	    zero_na = [f["id"] for f in doc["figures"] if f["kind"] in ("unavailable", "state") and f["display"] != "unavailable"]
    78	    checks.append(_check("unknown figures read unavailable, never 0", not zero_na,
    79	                         f"{doc['figure_counts'].get('unavailable', 0)} unavailable figures all read 'unavailable'" if not zero_na else f"shown as a number: {zero_na[:3]}"))
    80	
    81	    # 6 monday.md structure
    82	    win_h, lose_h = re.search(r"^## Winners \((\d+)\)", md, re.M), re.search(r"^## Losers \((\d+)\)", md, re.M)
    83	    n_win, n_lose = (int(win_h.group(1)) if win_h else -1), (int(lose_h.group(1)) if lose_h else -1)
    84	    sw, sl = facts["shared_winners"], facts["shared_losers"]
    85	    shared_ok = (n_win > 0 and bool(sw["all"] or sw["most"]) and "Shared by every winner" in md) and (n_lose > 0 and bool(sl["all"] or sl["most"]) and "Shared by every loser" in md)
    86	    checks.append(_check("monday.md has winners and losers with shared spec fields", shared_ok,
    87	                         f"{n_win} winners share {sw['all'] or sw['most']}; {n_lose} losers share {sl['all'] or sl['most']}"))
    88	    exp_sec = md.split("## One experiment", 1)[1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    89	    stops = re.findall(r"\*\*Stop rule:\*\* (.+)", exp_sec)
    90	    vars_ = re.findall(r"\*\*Variable:\*\*", exp_sec)
    91	    checks.append(_check("one experiment with a stop rule", len(vars_) == 1 and len(stops) == 1 and len(stops[0]) > 30,
    92	                         f"{len(vars_)} experiment; stop rule: {stops[0] if stops else 'none'}"))
    93	    ch_sec = md.split("## Three proposed changes", 1)[1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    94	    nums = re.findall(r"^(\d+)\. ", ch_sec, re.M)
    95	    checks.append(_check("three proposed changes", nums == ["1", "2", "3"] and len(facts["changes"]) == 3, f"{len(nums)} numbered changes in monday.md, {len(facts['changes'])} in the facts"))
    96	    below = facts["calibration"]["tuned"] is False
    97	    checks.append(_check('"not tuned" below 30 posts', "not tuned" in md and below,
    98	                         facts["calibration"]["line"]))
    99	
   100	    # 7 the review is recorded for a person to decide, not applied
   101	    exps = [e for e in store.current("experiments", rehearsal=facts["store"] == "rehearsal") if e.get("week") == facts["week"]]
   102	    revs = [r for r in store.current("reviews", rehearsal=facts["store"] == "rehearsal") if r.get("kind") == "monday" and r.get("week") == facts["week"]]
   103	    checks.append(_check("experiment and review rows stored, nothing applied", len(exps) >= 1 and len(revs) >= 1 and all(e["status"] == "proposed" for e in exps),
   104	                         f"{len(exps)} experiment row(s) status {sorted({e['status'] for e in exps})}; {len(revs)} review row(s), decided_by {[r.get('decided_by') for r in revs]}"))
   105	
   106	    # 8 spot check against SQL
   107	    if spot:
   108	        sc = spotcheck.run(store, out, rebuild=rebuild)
   109	        (out / "spotcheck.json").write_text(json.dumps(sc, indent=1) + "\n", encoding="utf-8")
   110	        checks.append(_check("figures match the SQL (10-figure spot check plus all)", sc["ok"],
   111	                             f"{sc['figures_checked']} page figures checked ({sc['by_kind']}), {sc['monday_cells_checked']} monday.md cells; mismatches: {len(sc['mismatches'])}; sample of 10 all match: {all(s['match'] for s in sc['sample_10'])}"))
   112	    failed = [c["name"] for c in checks if not c["ok"]]
   113	    return {"id": "H2", "ok": not failed, "out_dir": str(out), "checks": checks, "failed": failed,
   114	            "human": "Monday read-through: a person reads monday.md and says whether the winners and losers make sense; see human-H2.md"}
   132	    out = _out(a, store, now)
   133	    rights_note = REH_RIGHTS if a.rehearsal else "derived from the engine's own rows; no third-party material"
   134	    with runlog.run("learn", "build", store=store, rehearsal=a.rehearsal) as h:
   135	        review.write(store, out, rehearsal=a.rehearsal, now=now, source_url="engine:learn.build", rights_note=rights_note)
   136	        dashboard.build(store, _code_root(), out, now=now)
   137	        h2 = run_h2(store, out)
   138	        h1 = run_h1(store, rehearsal=a.rehearsal, now=now)
   139	        (out / "checks").mkdir(exist_ok=True)
   140	        atomic_write_json(out / "checks" / "H1.json", h1)
   141	        atomic_write_json(out / "checks" / "H2.json", h2)
   142	        rights = mf.rights_line(inputs=["data/_rehearsal/metrics.jsonl", "data/_rehearsal/posts.jsonl", "data/_rehearsal/specs.jsonl", "data/_rehearsal/scripts.jsonl"],
   143	                                source="the engine's own rehearsal rows", licence="owned by ZeroSum Solutions", scope="internal review only",
   144	                                ai_disclosure="none: every figure is computed by code; no model wrote a number", internal_rehearsal=a.rehearsal)
   145	        mf.write_rights_json(out / "rights.json", rights)
   146	        mb = mf.ManifestBuilder("learn", out, run_id=h.run_id, rights=rights, internal_rehearsal=a.rehearsal)
   147	        for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json", "spotcheck.json", "rights.json", "checks/H1.json", "checks/H2.json"):
   148	            if (out / n).exists():
   149	                mb.add_output(out / n, "learning-file")
   150	        mb.prompt_versions = {"analyst": VERSION}
   151	        mb.extra = {"h1_ok": h1["ok"], "h2_cmd_ok": h2["ok"], "analyst": VERSION}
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
/bin/zsh -lc "mise exec -- env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -B -c 'from measure.parsers import parse_file
for k in (\"ig_graph_insights\",\"youtube_analytics\",\"manual_screenshot\"):
    try: print(\"JSON_NULL\",k,parse_file(k,\"null\"))
    except Exception as e: print(\"JSON_NULL\",k,type(e).__name__,str(e))
from _lib import schema
from _lib.data import Store
from pathlib import Path
p=Store(Path.cwd()).current(\"posts\",rehearsal=True)[0].copy()
p[\"posted_at\"]=\"2026-11-01T18:00:00\"
print(\"NAIVE_POST_IS_SCHEMA_VALID\",schema.validate(\"posts\",p))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
JSON_NULL ig_graph_insights TypeError 'NoneType' object is not iterable
JSON_NULL youtube_analytics TypeError 'NoneType' object is not iterable
JSON_NULL manual_screenshot TypeError 'NoneType' object is not iterable
NAIVE_POST_IS_SCHEMA_VALID []

codex
The read-only probes confirm that spot checking still passes after a Monday lift is changed to `99.99` or a `dashboard.json` value is changed to `999`. A decided review can also have its files overwritten while retaining the old decision IDs. I’m consolidating the verified findings now.
codex
23 read-only unit tests passed. H1 passed. The current SQL spot check and manifest verification failed. The full suite and SQLite rebuild were not run.

- BLOCK [measure/cli.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/cli.py:13): The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled commands or update their callers, and test every scheduled command independently.
- BLOCK [learn/review.py:279](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:279): Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes; changed proposals need a new version and decision.
- BLOCK [learn/spotcheck.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:176): Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figure across HTML, JSON, Monday text, facts and independently computed SQL results.
- WARN [learn/dashboard.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:188): Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric before aggregation.
- WARN [learn/join.py:65](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/join.py:65): Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and dispute handling.
- WARN [learn/lift.py:51](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/lift.py:51): Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by parsed timestamps.
- WARN [learn/review.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:140): Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately from historical baseline posts.
- WARN [learn/calibrate.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/calibrate.py:43): Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’s correlation and eligible-post count independently.
- WARN [learn/review.py:149](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:149): Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against its registered rules before proposing the next experiment.
- WARN [learn/spotcheck.py:132](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:132): The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply the validated export contract throughout checking and add end-to-end malformed-export tests.
- WARN [learn/dashboard.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:221): Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reasons beside affected measures.
- WARN [learn/dashboard.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:152): With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separately.
- WARN [measure/store.py:193](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/store.py:193): A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and report invalid posts consistently.
- WARN [measure/parsers.py:247](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/parsers.py:247): Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.
- WARN [learn/verify.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/verify.py:85): H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate rehearsal demonstration requirements from live invariants and evaluate calibration according to eligible counts.
- WARN [learn/spotcheck.py:59](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:59): SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.
- WARN [learn/cli.py:142](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/cli.py:142): Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including business and citation sources, and generate cohort-accurate provenance.
- WARN [manifest.json:8](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/manifest.json:8): The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and verify its hashes before retaining PASS claims.
- WARN [learn/review.py:174](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:174): Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text rendering tests.
hook: Stop
hook: Stop Completed
tokens used
174,436
23 read-only unit tests passed. H1 passed. The current SQL spot check and manifest verification failed. The full suite and SQLite rebuild were not run.

- BLOCK [measure/cli.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/cli.py:13): The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled commands or update their callers, and test every scheduled command independently.
- BLOCK [learn/review.py:279](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:279): Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes; changed proposals need a new version and decision.
- BLOCK [learn/spotcheck.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:176): Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figure across HTML, JSON, Monday text, facts and independently computed SQL results.
- WARN [learn/dashboard.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:188): Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric before aggregation.
- WARN [learn/join.py:65](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/join.py:65): Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and dispute handling.
- WARN [learn/lift.py:51](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/lift.py:51): Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by parsed timestamps.
- WARN [learn/review.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:140): Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately from historical baseline posts.
- WARN [learn/calibrate.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/calibrate.py:43): Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’s correlation and eligible-post count independently.
- WARN [learn/review.py:149](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:149): Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against its registered rules before proposing the next experiment.
- WARN [learn/spotcheck.py:132](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:132): The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply the validated export contract throughout checking and add end-to-end malformed-export tests.
- WARN [learn/dashboard.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:221): Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reasons beside affected measures.
- WARN [learn/dashboard.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/dashboard.py:152): With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separately.
- WARN [measure/store.py:193](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/store.py:193): A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and report invalid posts consistently.
- WARN [measure/parsers.py:247](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/measure/parsers.py:247): Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.
- WARN [learn/verify.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/verify.py:85): H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate rehearsal demonstration requirements from live invariants and evaluate calibration according to eligible counts.
- WARN [learn/spotcheck.py:59](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/spotcheck.py:59): SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.
- WARN [learn/cli.py:142](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/cli.py:142): Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including business and citation sources, and generate cohort-accurate provenance.
- WARN [manifest.json:8](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/learning/manifest.json:8): The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and verify its hashes before retaining PASS claims.
- WARN [learn/review.py:174](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/learn/review.py:174): Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text rendering tests.
