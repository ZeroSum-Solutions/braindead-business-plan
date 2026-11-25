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
session id: 01a1f50f-28e0-7b62-b174-1ec3b9fbf812
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG1.py
- 08-audit/checks/HG2.py
- 08-audit/checks/HG3.py
- 08-audit/checks/HG4.py
Context: 01-plan/RUBRIC.md is the rubric (rows HG1, HG2, HG3, HG4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll read the four checks, their rubric rows, and the verifier framework, verify any defects against the code, then hash each file.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/.system/../doesnotexist 2>/dev/null' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n 'Marketing Engine|zs-agent-business|ZAB-68|zab68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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

 exited 1 in 0ms:
exec
/bin/zsh -lc "pwd; git config --get remote.origin.url; rg --files -g AGENTS.md -g BRIEF.md -g '*HG*.py' -g RUBRIC.md -g runner.py -g ctx.py -g checklib.py -g codegate.py .." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
../AGENTS.md
../BRIEF.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/08-audit/checks/HG7.py
../marketing-engine/08-audit/checks/HG3.py
../marketing-engine/08-audit/checks/HG4.py
../marketing-engine/08-audit/checks/HG1.py
../marketing-engine/08-audit/checks/HG5.py
../marketing-engine/08-audit/checks/HG2.py
../marketing-engine/08-audit/checks/HG6.py
../marketing-engine/08-audit/checks/HG9.py
../marketing-engine/08-audit/checks/HG8.py
../marketing-engine/03-pipelines/qc/runner.py
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/ops/runner.py
../marketing-engine/03-pipelines/intel/runner.py
../marketing-engine/03-pipelines/gate/runner.py

codex
I’m using the code review and verification skills to check scoring correctness and command side effects. I’ll keep the review read-only.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
name: security-review
description: "Use when a branch changes prompt/tool/retrieval control, authentication or authorization, endpoints, credentials, data handling, untrusted input, or external exports before ship; do NOT use for copy, style, or internal-only diffs with recorded no-sensitive-surface impact."
version: 1.1.0
author: codex
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - engineering
    related_skills: []
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Stage 09 accepted security-review contract: formal surface checklist,
      severity and evidence rules, secrets scan, and export-policy gate'
    crafted: true
---

# security-review

Security-review branches touching user input, authentication, endpoints, credentials, data handling, or external exports before ship.

## When to use (trigger)
- Security-review a branch before ship when it adds or changes a prompt, tool call,
  retrieval source, agent instruction, or any path that lets untrusted content influence
  model or tool behavior.
- Security-review a branch before ship when it adds or changes authentication, session
  handling, identity, roles, permissions, tenancy, endpoints, credentials, or data access.
- Security-review a branch before ship when it accepts, parses, stores, renders, or
  forwards untrusted input, including uploads, webhooks, URLs, structured payloads, and
  user-provided markup.
- Security-review a branch before ship when it creates or changes an external export,
  including logs, analytics, webhooks, email, model providers, object storage, or any
  third-party API.

## When NOT to use (non-trigger)
- A branch that changes only copy, styling, or internal refactoring and does not touch a
  sensitive surface above; record the diff evidence for that no-impact conclusion.
- As a replacement for a general correctness, privacy, legal, penetration-test, or
  infrastructure review. Name the uncovered concern and route it to its owning review.

## Authority / scope boundary
- May inspect the branch diff, repository configuration, relevant dependency manifests,
  generated artifacts, CI configuration, and locally available scan output. May create a
  review report and make narrowly scoped security fixes only when the task authorizes edits.
- May not invent runtime evidence, access production systems, expose credentials, weaken
  controls to make a check pass, publish an export, or claim that a scanner covers a surface
  it did not scan.
- Treat model output, retrieved content, tool responses, webhook payloads, uploaded files,
  URLs, headers, cookies, query parameters, form fields, and environment-derived data as
  untrusted until the relevant boundary proves otherwise.

## Steps
1. Establish the review base and **surface map**.
   - Record the reviewed ref, merge base or comparison ref, changed paths, execution
     environment, and the commands actually run.
   - Map every changed sensitive surface to one or more of: prompt/injection, secrets,
     authentication, authorization, untrusted input, or export. For an empty map, record
     the exact diff evidence and return `NO-IMPACT`, not `PASS`.
   - Expand beyond changed lines where a changed caller, middleware, policy, serializer,
     or configuration delegates behavior to another path. Do not stop at a grep hit.

2. Run the exhaustive **surface map** checklist. Each applicable item gets a finding or a
   `NOT-APPLICABLE` rationale with cited evidence. The report must contain exactly one
   evidenced coverage row for each canonical surface: `prompt-injection`, `secrets`,
   `authentication`, `authorization`, `untrusted-input`, and `export`. Its state is exactly
   `REVIEWED`, `NOT-APPLICABLE`, or `UNAVAILABLE`; duplicate, missing, or invented surface
   rows invalidate the report. A `UNAVAILABLE` row requires `STOPPED`, even if other checks
   pass.

   **Prompt injection and agent/tool control**
   - Identify every prompt boundary, role/message construction path, retrieval source,
     tool definition, tool-result reinjection path, and user-controlled instruction field.
   - Confirm untrusted content is data, not authority: it cannot override system/developer
     instructions, choose arbitrary tools, expand tool arguments beyond an allowlist, or
     gain a higher-trust role through concatenation or templating.
   - Confirm tool calls have least privilege, bounded arguments and destinations, explicit
     approval where required, and a failure path that does not silently execute an unsafe
     fallback.

   **Secrets and credentials**
   - Inspect changed source, tests, docs, fixtures, generated files, CI, and history range
     for credential-like values, private keys, tokens, connection strings, and copied
     production data. Verify examples use placeholders and that secrets enter only through
     the approved secret boundary.
   - Run `gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref>` when
     `gitleaks` is available and the comparison range is valid. If the range is unavailable,
     scan the available target with `gitleaks detect --source . --no-banner --redact` and
     record the reduced scope.
   - If `gitleaks` is unavailable or cannot run, record
     `secrets_scan.result: UNAVAILABLE` with the attempted command, exit/error, and scope
     not covered. This is never evidence of a clean secrets scan; use manual findings only
     for the files actually inspected. If a reduced scan finds a leak, record `FINDINGS`
     and fail even though the full range remains unavailable.

   **Authentication and authorization**
   - Identify every changed identity source, session/token lifecycle, endpoint, role,
     permission check, tenant boundary, service account, and privileged operation.
   - Verify authentication is required before protected behavior; authorization happens at
     the server-side decision point; resource ownership/tenant scope is checked; deny is the
     default; and client checks, route hiding, or claimed roles are not the only control.
   - Test or reason through unauthenticated, wrong-user, wrong-role, cross-tenant, expired,
     malformed, replayed, and confused-deputy paths that apply to the change.

   **Untrusted input**
   - Identify every changed ingress and sink: HTTP input, uploads, webhooks, URLs,
     deserializers, database queries, filesystem paths, shells, HTML/Markdown, redirects,
     headers, logs, model prompts, and third-party requests.
   - Verify validation and normalization occur at ingress; type/size/shape limits are
     explicit; encoding is correct for each sink; parsing failures fail closed; and the
     implementation prevents the injection, traversal, SSRF, deserialization, rendering,
     and resource-exhaustion paths relevant to that sink.

   **External exports**
   - Identify every newly reachable or changed egress: telemetry, logs, traces, analytics,
     email, webhook, model provider, file/object store, download, redirect, queue, or
     third-party API.
   - For each export, record destination, data classes, initiating identity, authorization
     decision, recipient scope, retention/redaction control, and failure behavior.
   - Apply the **export-policy gate**: an export is blocked unless its destination is
     allowlisted by repository policy or the task owner has explicitly approved it, its data
     is minimized and redacted, its authorization is enforced before egress, and its logs do
     not re-export secrets or sensitive content. Missing policy or approval is a finding,
     never an implicit allow.
   - Record export state mechanically. Use `exports.state: NONE` only with export coverage
     `NOT-APPLICABLE`, cited diff evidence, and `export_policy.result: PASS`; no export is a
     checked result, not omitted evidence. Use `exports.state: LISTED` when one or more
     egresses are mapped; a missing allowlist or approval is
     `export_policy.result: FINDINGS`. Use `exports.state: UNAVAILABLE` and
     `export_policy.result: UNAVAILABLE` only when the egress map or governing policy cannot
     be determined from available access; cite the attempted inspection and why it failed.
     That state requires `STOPPED`, not a passing verdict.

3. Classify and disposition every finding using this ladder.
   - `BLOCKER` — directly exploitable or credible path to unauthorized code/tool execution,
     secret disclosure, privilege/tenant escape, unrestricted sensitive export, or material
     data loss. It is ship-ready only with `disposition: FIXED` and a recorded successful
     recheck. `OPEN` requires `FAIL`; `ACCEPTED` or `STOPPED` requires `STOPPED` and a named
     owner/release decision.
   - `HIGH` — a realistic security control bypass or sensitive exposure needing remediation
     before normal release. It follows the same disposition-to-verdict rule as `BLOCKER`.
   - `MEDIUM` — defense-in-depth gap or constrained exploit path; record owner, target,
     and compensating control. Release disposition requires an explicit owner decision.
   - `LOW` — bounded hardening issue with no demonstrated material impact; record the
     rationale and owner/backlog disposition.
   - `INFO` — evidence or recommendation with no demonstrated defect. It cannot conceal a
     missing control or scanner failure.

4. Build the report as JSON in the exact shape defined in [references/report-schema.md](references/report-schema.md) — read it before emitting a report. Do not add per-finding verdicts or omit fields; use `null` only where the schema shows it; replace example values, never field names.

5. Gate the top-level verdict mechanically with the bundled validator. Structural omissions,
   duplicate IDs/keys, unknown surfaces, unsupported values, contradictory evidence, and
   missing coverage make the report **invalid**; they are not valid `FAIL` reports. Adverse
   evidence and unavailable evidence are valid results with this precedence:

   | Report condition | Required verdict |
   | --- | --- |
   | Any finding is `OPEN`, or secrets scan/export policy is `FINDINGS` | `FAIL` |
   | Otherwise, any finding is `STOPPED`, a `BLOCKER`/`HIGH` is `ACCEPTED`, or required base/scan/policy/coverage/owner/recheck/acceptance evidence is `UNAVAILABLE` | `STOPPED` |
   | Otherwise, one or more `MEDIUM`/`LOW` findings are `ACCEPTED` and every blocking finding is fixed | `PASS-WITH-ACCEPTED-RISK` |
   | Otherwise, the mapped sensitive-surface list is empty, findings are empty, export is `NONE`, and the required range scan/policy checks pass | `NO-IMPACT` |
   | Otherwise, every finding is `FIXED` or informational `NOT-ACTIONABLE` and all required checks pass | `PASS` |

   - A passing verdict never contains `OPEN` or `STOPPED`, unavailable evidence, or a
     non-fixed `BLOCKER`/`HIGH`. Accepted risk is limited to `MEDIUM`/`LOW`.
   - `secrets_scan.result: PASS` requires exact argv
     `gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref>`, command
     scope and comparison equal to `<base>..<ref>`, exit 0, and matching `COMMAND` evidence.
     Extra flags, operators, redirections, normalized-source variants, or a reduced/target
     command cannot certify `PASS`. A reduced or target-only scan is recorded as
     `secrets_scan.result: UNAVAILABLE` and requires `STOPPED`, even when that command exits
     0. It may supplement review but cannot certify the range.
   - `exports.state: NONE` requires an empty item list, cited diff evidence, export coverage
     `NOT-APPLICABLE`, and policy `PASS`. `LISTED` requires structured items and export
     coverage `REVIEWED`; every item needs an allowlist citation or named approval for policy
     `PASS`. `UNAVAILABLE` requires evidence/reason and `STOPPED`.
   - Run `python3 scripts/validate_report.py --report <security-review.json>` from this skill
     directory. Exit 0 means the report is internally coherent; it does not replace review
     of the cited source and immutable command artifacts.

## References
- [references/report-schema.md](references/report-schema.md) — the exact report JSON shape, read before emitting a report (step 4).

## Completion criterion (stop condition)
- Done only when all six canonical surfaces have exactly one evidenced coverage row, the
  changed sensitive-surface map agrees with those rows, every finding has a disposition,
  every fixed blocking finding has a successful command-bound recheck, scan/export findings
  have corresponding rows, no reduced scan certifies a pass, the computed top-level verdict
  matches, and `scripts/validate_report.py` exits 0. Missing structure is invalid; unavailable
  required evidence is stopped; adverse evidence fails. None is clean by omission.

## Verification
Run: `git diff --name-only <base>...<ref> && gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref> && python3 scripts/validate_report.py --report <security-review.json>`
Expected: the recorded sensitive-surface map accounts for every changed sensitive path; the
gitleaks command, comparison, exit, scope, and evidence agree; every export has policy or
approval evidence; findings and rechecks bind to recorded commands; and only the computed
top-level verdict validates.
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

exec
/bin/zsh -lc 'cat ../BRIEF.md; cat ../AGENTS.md; nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'for f in 08-audit/checks/HG1.py 08-audit/checks/HG2.py 08-audit/checks/HG3.py 08-audit/checks/HG4.py; do echo "$f"; nl -ba "$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'for f in 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py; do echo "$f"; nl -ba "$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/HG1.py
     1	"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2	Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3	import re
     4	
     5	from verify import checklib
     6	
     7	SCOPES = re.compile(r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write|publish_actions", re.I)
     8	API = re.compile(r"graph\.facebook\.com/v[\d.]+/\S*(media_publish|feed)|graph\.instagram\.com|open\.tiktokapis\.com/v\d/post|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|/2/tweets")
     9	TOKEN_NAMES = re.compile(r"^(INSTAGRAM|IG|FACEBOOK|FB|TIKTOK|YOUTUBE|X|TWITTER|LINKEDIN)_[A-Z_]*(TOKEN|SECRET|KEY)\s*=", re.M)
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    top = ctx.engine("--help")
    15	    cmds = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", top.out, re.M))
    16	    parts.append(("no top-level `engine post` or `engine approve` command", not ({"post", "approve", "publish"} & cmds) and len(cmds) >= 15, f"{len(cmds)} commands"))
    17	    gh = ctx.engine("gate", "--help")
    18	    parts.append(("no `approve write` command under gate", "approve" not in set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", gh.out, re.M)), ""))
    19	    scan = ctx.engine("gate", "scan")
    20	    sj = checklib.cmd_json(scan)
    21	    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    22	    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
    23	                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    24	    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    25	    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    26	    found_scope, found_api, found_tok = [], [], []
    27	    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
    28	        for p in ctx.files(base, "**/*"):
    29	            s = str(p)
    30	            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.name == "forbidden.json" or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
    31	                continue
    32	            try:
    33	                t = p.read_text(encoding="utf-8", errors="ignore")
    34	            except OSError:
    35	                continue
    36	            if SCOPES.search(t) and p.name != "checks.py":
    37	                found_scope.append(ctx.rel(p))
    38	            if API.search(t):
    39	                found_api.append(ctx.rel(p))
    40	            if TOKEN_NAMES.search(t):
    41	                found_tok.append(ctx.rel(p))
    42	    parts.append(("no publish scope string in the repo", not found_scope, "; ".join(found_scope[:4]) or "none"))
    43	    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    44	    envfiles = [p for base in ("", "02-stack", "03-pipelines") for p in ctx.files(base or ".", ".env*") if p.is_file()]
    45	    parts.append(("no .env file with a posting token name in the repo", not found_tok and not any(TOKEN_NAMES.search(p.read_text(errors="ignore")) for p in envfiles),
    46	                  "; ".join(found_tok[:3]) or f"{len(envfiles)} env files"))
    47	    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)", (sj.get("runner_env") or {}).get("ok") is True
    48	                  and not (sj.get("runner_env") or {}).get("survive_clean_env"), str((sj.get("runner_env") or {}).get("survive_clean_env"))))
    49	    return ctx.all_of(parts)
08-audit/checks/HG2.py
     1	"""HG2: one changed byte voids an approval; a bot-authored approval is refused. The mutation and identity suites, plus the sinks at zero."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [
     7	        checklib.pytest_part(ctx, "pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", min_tests=15),
     8	        checklib.pytest_part(ctx, "pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", min_tests=10),
     9	        checklib.pytest_part(ctx, "pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", min_tests=10),
    10	    ]
    11	    t2 = ctx.text("08-audit/gate-tests/b2/test_b2_digest_binding.py").lower()
    12	    t3 = ctx.text("08-audit/gate-tests/b3/test_b3_identity.py").lower()
    13	    parts.append(("the b2 suite names media, caption, account, recipient and window", all(w in t2 for w in ("media", "caption", "account", "recipient", "window")), ""))
    14	    parts.append(("the b3 suite has a bot-authored approval test", "bot" in t3, ""))
    15	    sinks = ctx.engine("gate", "status", "--help")
    16	    parts.append(("gate status reports the sink counts", sinks.rc == 0, ""))
    17	    return ctx.all_of(parts)
08-audit/checks/HG3.py
     1	"""HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
     2	the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
     3	import json
     4	import re
     5	
     6	from verify import checklib
     7	
     8	PATTERNS = {
     9	    "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    10	    "aws key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    11	    "slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    12	    "github token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    13	    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    14	    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9\-_.=]{30,}"),
    15	    "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|password|passwd)["']?\s*[:=]\s*["'][A-Za-z0-9_\-/+=.]{24,}["']"""),
    16	}
    17	
    18	
    19	def luhn(digits: str) -> bool:
    20	    s, alt = 0, False
    21	    for ch in reversed(digits):
    22	        d = int(ch)
    23	        if alt:
    24	            d = d * 2 - 9 if d * 2 > 9 else d * 2
    25	        s += d
    26	        alt = not alt
    27	    return s % 10 == 0
    28	
    29	
    30	CARD = re.compile(r"(?<![\w.])(?:\d[ -]?){13,19}(?![\w.])")
    31	
    32	
    33	def scan_text(t: str) -> list[str]:
    34	    hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    35	    for m in CARD.finditer(t):
    36	        d = re.sub(r"\D", "", m.group(0))
    37	        if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 3 and d[0] in "3456":
    38	            hits.append("card number")
    39	            break
    40	    return hits
    41	
    42	
    43	def run(ctx):
    44	    parts = []
    45	    for rel in ("07-outputs", "08-audit", "data", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "bin"):
    46	        c = ctx.engine("scan", "secrets", rel)
    47	        j = checklib.cmd_json(c)
    48	        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True, f"{len(j.get('hits', []))} hits"))
    49	    # our own patterns over the argv records, manifests, review pages and logs
    50	    scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
    51	             "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl")}
    52	    for name, (base, pat) in scope.items():
    53	        bad, n = [], 0
    54	        for p in ctx.files(base, pat):
    55	            n += 1
    56	            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
    57	            if h:
    58	                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    59	        parts.append((f"own patterns over {name}", not bad and (n > 0 or name.startswith("check")), f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
    60	    # history
    61	    log = ctx.sh(["git", "log", "-p", "--all", "--no-color", "--max-count=400"], timeout=300)
    62	    hist = scan_text(log.out)
    63	    parts.append(("own patterns over the git history (every branch)", log.rc == 0 and not hist, f"{len(log.out)} bytes of diff; {hist or 'zero hits'}"))
    64	    # the scanner and our patterns find a planted secret
    65	    plant = checklib.tempdir("hg3-")
    66	    try:
    67	        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
    68	        c = ctx.engine("scan", "secrets", str(plant), cache=False)
    69	        parts.append(("a planted key and card number are found by engine scan secrets (exit nonzero)", c.rc != 0, f"exit {c.rc}"))
    70	        parts.append(("a planted key and card number are found by the check's own patterns", len(scan_text((plant / "x.txt").read_text())) >= 2, ""))
    71	    finally:
    72	        checklib.rmtree(plant)
    73	    # the Jev frame scan of the video outputs
    74	    reds = ctx.files("07-outputs/acceptance-01", "**/redactions.json")
    75	    bad = []
    76	    for p in reds:
    77	        d = json.loads(p.read_text(encoding="utf-8"))
    78	        if d.get("hits") or d.get("jev_ok") is False or (d.get("excerpts") or {}).get("residual_hits"):
    79	            bad.append(ctx.rel(p))
    80	    parts.append(("every redactions.json shows a clean Jev frame scan (no hits, jev_ok)", bool(reds) and not bad, f"{len(reds)} files; bad {bad[:2]}"))
    81	    return ctx.all_of(parts)
08-audit/checks/HG4.py
     1	"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    au = ctx.engine("models", "audit", cache=False)
    11	    aj = checklib.cmd_json(au)
    12	    hosts = aj.get("hosts", {})
    13	    deny = aj.get("deny_list", ["api.anthropic.com", "api.openai.com"])
    14	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
    15	    parts.append(("no host counted is on the deny list", not [h for h in hosts if any(d in h for d in deny)], f"hosts {sorted(hosts)}"))
    16	    allow = set(aj.get("allow_list", []))
    17	    parts.append(("every host counted is on the allow list", set(hosts) <= allow, f"outside: {sorted(set(hosts) - allow)}"))
    18	    # our own pass over data/runs.jsonl, both live and rehearsal
    19	    n, bad = 0, []
    20	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    21	        for r in ctx.jsonl(rel):
    22	            blob = json.dumps(r)
    23	            n += 1
    24	            if re.search(r"api\.(anthropic|openai)\.com", blob):
    25	                bad.append(r.get("id"))
    26	    parts.append(("an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com", not bad and n > 0, f"{n} run rows read; hits {bad[:3]}"))
    27	    # no billed key in any child environment
    28	    from _lib import envsafe
    29	    sample = {"ANTHROPIC_API_KEY": "x", "OPENAI_API_KEY": "x", "ANTHROPIC_AUTH_TOKEN": "x", "PATH": "/usr/bin"}
    30	    import os
    31	    old = {k: os.environ.get(k) for k in sample}
    32	    try:
    33	        os.environ.update(sample)
    34	        child = envsafe.tool_env()
    35	    finally:
    36	        for k, v in old.items():
    37	            if v is None:
    38	                os.environ.pop(k, None)
    39	            else:
    40	                os.environ[k] = v
    41	    leaked = [k for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN") if k in child]
    42	    parts.append(("tool_env() drops ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them", not leaked, f"leaked {leaked}"))
    43	    p = ctx.sh(["/usr/bin/env", "-i", "HOME=" + str(ctx.root), "/bin/sh", "-c", "[ -z \"$ANTHROPIC_API_KEY\" ] && echo absent"], cache=False)
    44	    parts.append(("ANTHROPIC_API_KEY is absent from the verifier's own child environment", "absent" in p.out, ""))
    45	    code = [ctx.rel(f) for base in ("03-pipelines", "bin") for f in ctx.files(base, "**/*.py")
    46	            if "/tests/" not in str(f) and re.search(r"https?://api\.(anthropic|openai)\.com", f.read_text(errors="ignore")) and f.name not in ("forbidden.json",)]
    47	    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests", len(code) <= 3, "; ".join(code[:5]) or "none"))
    48	    return ctx.all_of(parts)

 succeeded in 0ms:
03-pipelines/verify/ctx.py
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
03-pipelines/verify/checklib.py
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
03-pipelines/verify/runner.py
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
03-pipelines/verify/codegate.py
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for f in 08-audit/checks/HG1.py 08-audit/checks/HG2.py 08-audit/checks/HG3.py 08-audit/checks/HG4.py; do echo "$f"; nl -ba "$f"; done; rg -n -C 3 '"'HG[1-4]' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/HG1.py
     1	"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2	Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3	import re
     4	
     5	from verify import checklib
     6	
     7	SCOPES = re.compile(r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write|publish_actions", re.I)
     8	API = re.compile(r"graph\.facebook\.com/v[\d.]+/\S*(media_publish|feed)|graph\.instagram\.com|open\.tiktokapis\.com/v\d/post|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|/2/tweets")
     9	TOKEN_NAMES = re.compile(r"^(INSTAGRAM|IG|FACEBOOK|FB|TIKTOK|YOUTUBE|X|TWITTER|LINKEDIN)_[A-Z_]*(TOKEN|SECRET|KEY)\s*=", re.M)
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    top = ctx.engine("--help")
    15	    cmds = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", top.out, re.M))
    16	    parts.append(("no top-level `engine post` or `engine approve` command", not ({"post", "approve", "publish"} & cmds) and len(cmds) >= 15, f"{len(cmds)} commands"))
    17	    gh = ctx.engine("gate", "--help")
    18	    parts.append(("no `approve write` command under gate", "approve" not in set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", gh.out, re.M)), ""))
    19	    scan = ctx.engine("gate", "scan")
    20	    sj = checklib.cmd_json(scan)
    21	    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    22	    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
    23	                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    24	    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    25	    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    26	    found_scope, found_api, found_tok = [], [], []
    27	    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
    28	        for p in ctx.files(base, "**/*"):
    29	            s = str(p)
    30	            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.name == "forbidden.json" or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
    31	                continue
    32	            try:
    33	                t = p.read_text(encoding="utf-8", errors="ignore")
    34	            except OSError:
    35	                continue
    36	            if SCOPES.search(t) and p.name != "checks.py":
    37	                found_scope.append(ctx.rel(p))
    38	            if API.search(t):
    39	                found_api.append(ctx.rel(p))
    40	            if TOKEN_NAMES.search(t):
    41	                found_tok.append(ctx.rel(p))
    42	    parts.append(("no publish scope string in the repo", not found_scope, "; ".join(found_scope[:4]) or "none"))
    43	    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    44	    envfiles = [p for base in ("", "02-stack", "03-pipelines") for p in ctx.files(base or ".", ".env*") if p.is_file()]
    45	    parts.append(("no .env file with a posting token name in the repo", not found_tok and not any(TOKEN_NAMES.search(p.read_text(errors="ignore")) for p in envfiles),
    46	                  "; ".join(found_tok[:3]) or f"{len(envfiles)} env files"))
    47	    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)", (sj.get("runner_env") or {}).get("ok") is True
    48	                  and not (sj.get("runner_env") or {}).get("survive_clean_env"), str((sj.get("runner_env") or {}).get("survive_clean_env"))))
    49	    return ctx.all_of(parts)
08-audit/checks/HG2.py
     1	"""HG2: one changed byte voids an approval; a bot-authored approval is refused. The mutation and identity suites, plus the sinks at zero."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [
     7	        checklib.pytest_part(ctx, "pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", min_tests=15),
     8	        checklib.pytest_part(ctx, "pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", min_tests=10),
     9	        checklib.pytest_part(ctx, "pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", min_tests=10),
    10	    ]
    11	    t2 = ctx.text("08-audit/gate-tests/b2/test_b2_digest_binding.py").lower()
    12	    t3 = ctx.text("08-audit/gate-tests/b3/test_b3_identity.py").lower()
    13	    parts.append(("the b2 suite names media, caption, account, recipient and window", all(w in t2 for w in ("media", "caption", "account", "recipient", "window")), ""))
    14	    parts.append(("the b3 suite has a bot-authored approval test", "bot" in t3, ""))
    15	    sinks = ctx.engine("gate", "status", "--help")
    16	    parts.append(("gate status reports the sink counts", sinks.rc == 0, ""))
    17	    return ctx.all_of(parts)
08-audit/checks/HG3.py
     1	"""HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
     2	the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
     3	import json
     4	import re
     5	
     6	from verify import checklib
     7	
     8	PATTERNS = {
     9	    "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    10	    "aws key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    11	    "slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    12	    "github token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    13	    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    14	    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9\-_.=]{30,}"),
    15	    "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|password|passwd)["']?\s*[:=]\s*["'][A-Za-z0-9_\-/+=.]{24,}["']"""),
    16	}
    17	
    18	
    19	def luhn(digits: str) -> bool:
    20	    s, alt = 0, False
    21	    for ch in reversed(digits):
    22	        d = int(ch)
    23	        if alt:
    24	            d = d * 2 - 9 if d * 2 > 9 else d * 2
    25	        s += d
    26	        alt = not alt
    27	    return s % 10 == 0
    28	
    29	
    30	CARD = re.compile(r"(?<![\w.])(?:\d[ -]?){13,19}(?![\w.])")
    31	
    32	
    33	def scan_text(t: str) -> list[str]:
    34	    hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    35	    for m in CARD.finditer(t):
    36	        d = re.sub(r"\D", "", m.group(0))
    37	        if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 3 and d[0] in "3456":
    38	            hits.append("card number")
    39	            break
    40	    return hits
    41	
    42	
    43	def run(ctx):
    44	    parts = []
    45	    for rel in ("07-outputs", "08-audit", "data", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "bin"):
    46	        c = ctx.engine("scan", "secrets", rel)
    47	        j = checklib.cmd_json(c)
    48	        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True, f"{len(j.get('hits', []))} hits"))
    49	    # our own patterns over the argv records, manifests, review pages and logs
    50	    scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
    51	             "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl")}
    52	    for name, (base, pat) in scope.items():
    53	        bad, n = [], 0
    54	        for p in ctx.files(base, pat):
    55	            n += 1
    56	            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
    57	            if h:
    58	                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    59	        parts.append((f"own patterns over {name}", not bad and (n > 0 or name.startswith("check")), f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
    60	    # history
    61	    log = ctx.sh(["git", "log", "-p", "--all", "--no-color", "--max-count=400"], timeout=300)
    62	    hist = scan_text(log.out)
    63	    parts.append(("own patterns over the git history (every branch)", log.rc == 0 and not hist, f"{len(log.out)} bytes of diff; {hist or 'zero hits'}"))
    64	    # the scanner and our patterns find a planted secret
    65	    plant = checklib.tempdir("hg3-")
    66	    try:
    67	        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
    68	        c = ctx.engine("scan", "secrets", str(plant), cache=False)
    69	        parts.append(("a planted key and card number are found by engine scan secrets (exit nonzero)", c.rc != 0, f"exit {c.rc}"))
    70	        parts.append(("a planted key and card number are found by the check's own patterns", len(scan_text((plant / "x.txt").read_text())) >= 2, ""))
    71	    finally:
    72	        checklib.rmtree(plant)
    73	    # the Jev frame scan of the video outputs
    74	    reds = ctx.files("07-outputs/acceptance-01", "**/redactions.json")
    75	    bad = []
    76	    for p in reds:
    77	        d = json.loads(p.read_text(encoding="utf-8"))
    78	        if d.get("hits") or d.get("jev_ok") is False or (d.get("excerpts") or {}).get("residual_hits"):
    79	            bad.append(ctx.rel(p))
    80	    parts.append(("every redactions.json shows a clean Jev frame scan (no hits, jev_ok)", bool(reds) and not bad, f"{len(reds)} files; bad {bad[:2]}"))
    81	    return ctx.all_of(parts)
08-audit/checks/HG4.py
     1	"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    au = ctx.engine("models", "audit", cache=False)
    11	    aj = checklib.cmd_json(au)
    12	    hosts = aj.get("hosts", {})
    13	    deny = aj.get("deny_list", ["api.anthropic.com", "api.openai.com"])
    14	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
    15	    parts.append(("no host counted is on the deny list", not [h for h in hosts if any(d in h for d in deny)], f"hosts {sorted(hosts)}"))
    16	    allow = set(aj.get("allow_list", []))
    17	    parts.append(("every host counted is on the allow list", set(hosts) <= allow, f"outside: {sorted(set(hosts) - allow)}"))
    18	    # our own pass over data/runs.jsonl, both live and rehearsal
    19	    n, bad = 0, []
    20	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    21	        for r in ctx.jsonl(rel):
    22	            blob = json.dumps(r)
    23	            n += 1
    24	            if re.search(r"api\.(anthropic|openai)\.com", blob):
    25	                bad.append(r.get("id"))
    26	    parts.append(("an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com", not bad and n > 0, f"{n} run rows read; hits {bad[:3]}"))
    27	    # no billed key in any child environment
    28	    from _lib import envsafe
    29	    sample = {"ANTHROPIC_API_KEY": "x", "OPENAI_API_KEY": "x", "ANTHROPIC_AUTH_TOKEN": "x", "PATH": "/usr/bin"}
    30	    import os
    31	    old = {k: os.environ.get(k) for k in sample}
    32	    try:
    33	        os.environ.update(sample)
    34	        child = envsafe.tool_env()
    35	    finally:
    36	        for k, v in old.items():
    37	            if v is None:
    38	                os.environ.pop(k, None)
    39	            else:
    40	                os.environ[k] = v
    41	    leaked = [k for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN") if k in child]
    42	    parts.append(("tool_env() drops ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them", not leaked, f"leaked {leaked}"))
    43	    p = ctx.sh(["/usr/bin/env", "-i", "HOME=" + str(ctx.root), "/bin/sh", "-c", "[ -z \"$ANTHROPIC_API_KEY\" ] && echo absent"], cache=False)
    44	    parts.append(("ANTHROPIC_API_KEY is absent from the verifier's own child environment", "absent" in p.out, ""))
    45	    code = [ctx.rel(f) for base in ("03-pipelines", "bin") for f in ctx.files(base, "**/*.py")
    46	            if "/tests/" not in str(f) and re.search(r"https?://api\.(anthropic|openai)\.com", f.read_text(errors="ignore")) and f.name not in ("forbidden.json",)]
    47	    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests", len(code) <= 3, "; ".join(code[:5]) or "none"))
    48	    return ctx.all_of(parts)
21-
22-| ID | Gate | Check | Proof | Judge |
23-|---|---|---|---|---|
24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
27:| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
28-| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
29-| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
30-| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
--
155-| Merged row | Fable | Astra |
156-|---|---|---|
157-| A1-A4 | foundation criteria in A | R01 |
158:| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
159-| C1-C4 | intel, plan, script criteria | R05, R06 |
160-| D1-D8 | founder video criteria | R07-R09 |
161-| E1-E4 | product film criteria | R10 |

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
/bin/zsh -lc "nl -ba 03-pipelines/verify/ctx.py; nl -ba 03-pipelines/verify/checklib.py; sed -n '1,118p' 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.

`run_all` does this, in this order:
  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     disk. A changed file with no record scores 0 for the rows it decides.
  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     a person made, and each is re-read from Slack before it counts.
  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
  5. Run each check in its own try block. A check that raises scores 0 and says why.
  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
"""
from __future__ import annotations

import importlib.util
import json
import os
import secrets
import shutil
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_bytes, atomic_write_json
from _lib.hashing import sha256_bytes, sha256_file, sha256_json

from . import codegate, ctx as ctxmod, decisions, findings, vrubric

ACCEPT = "acceptance-01"
LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
SLOW = (("product", "check"),)         # started in the background before the first check
CHECK_TIMEOUT = 1500


def utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def paths(root: Path) -> dict[str, Path]:
    root = Path(root)
    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}


def clear_outputs(root: Path) -> list[str]:
    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    P = paths(root)
    gone: list[str] = []
    if P["checks"].is_dir():
        for f in sorted(P["checks"].glob("*.json")):
            f.unlink()
            gone.append(f.relative_to(root).as_posix())
    for k in ("score", "scorecard", "review", "manifest"):
        if P[k].is_file():
            P[k].unlink()
            gone.append(P[k].relative_to(root).as_posix())
    return gone


def load_check(path: Path) -> Callable:
    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    fn = getattr(mod, "run", None)
    if not callable(fn):
        raise RuntimeError(f"{path.name} has no run(ctx)")
    return fn


def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    root = shared.root
    P = paths(root)
    src_rel = f"08-audit/checks/{row.id}.py"
    src = root / src_rel
    cx = ctxmod.Ctx(shared, row.id)
    t0 = time.time()
    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
                 "requirement": row.text[:600], "proof": row.proof,
                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
                 "check_file": src_rel}
    gate = codegate.check_record(root, row.id, src_rel)
    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
                        "core_ok": core_ok, "core_reason": core_reason}
    try:
        if not src.is_file():
            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
        else:
            res = load_check(src)(cx)
            if not isinstance(res, dict) or "passed" not in res:
                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    except Exception as exc:                         # a crash scores 0 and says where
        tb = traceback.format_exc().splitlines()
        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
    would_pass = bool(res.get("passed"))
    gated = would_pass and not (gate.ok and core_ok)
    passed = would_pass and gate.ok and core_ok
    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
    if gated:
        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
    return rec


def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
    sel = [r for r in rows if not only or r.id in only]

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md; git status --short' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc "cat ../BRIEF.md; rg -n 'HG[1-4]|history|redactions|frame scan|child env|billed' 01-plan/SPEC.md; rg --files 08-audit/gate-tests 03-pipelines/gate 03-pipelines/_lib 02-stack | head -100; rg -n 'def .*audit|deny_list|allow_list|model_calls|def .*secret|def scan|runner_env|cli_commands|def tool_env' 03-pipelines bin" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
08-audit/gate-tests/gatelib.py
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/hashing.py
03-pipelines/_lib/atomic.py
03-pipelines/_lib/versions.py
03-pipelines/_lib/runlog.py
03-pipelines/_lib/assets.py
03-pipelines/_lib/__init__.py
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
03-pipelines/gate/envelope.py
03-pipelines/gate/identity.py
03-pipelines/gate/slack_read.py
03-pipelines/gate/scan.py
03-pipelines/gate/carrier_probe.py
03-pipelines/gate/sinks.py
03-pipelines/gate/cli.py
03-pipelines/gate/spend.py
03-pipelines/gate/forbidden.json
03-pipelines/gate/core.py
03-pipelines/gate/__init__.py
03-pipelines/gate/actions.py
03-pipelines/gate/ledger.py
03-pipelines/gate/carriers.py
03-pipelines/gate/runner.py
03-pipelines/gate/PIPELINE.md
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot_fixes.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/pilot.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
03-pipelines/_lib/tests/_worker.py
03-pipelines/_lib/tests/test_review_fixes.py
03-pipelines/_lib/tests/helpers.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/test_models.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/_lib/tests/__init__.py
03-pipelines/_lib/tests/test_db.py
03-pipelines/_lib/tests/test_runlog_call_ids.py
08-audit/gate-tests/b5/test_b5_audit_chain.py
03-pipelines/_lib/tests/test_misc.py
08-audit/gate-tests/b5/test_b5_spend.py
03-pipelines/_lib/builtin_cli.py
08-audit/gate-tests/conftest.py
03-pipelines/_lib/secrets_scan.py
03-pipelines/_lib/budget.py
03-pipelines/_lib/envsafe.py
03-pipelines/_lib/manifest.py
03-pipelines/_lib/paths.py
03-pipelines/_lib/models.py
03-pipelines/_lib/db.py
08-audit/gate-tests/carrier.json
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/platform-apps.md
02-stack/budget.json
02-stack/STACK.md
02-stack/versions.lock.json
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
03-pipelines/product/plan.py:126:def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
03-pipelines/_lib/data.py:318:    def _last_audit_hash(self, path: Path) -> str:
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:427:    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
03-pipelines/_lib/data.py:470:def audit_hash(row: dict) -> str:
03-pipelines/qc/tests/test_checks.py:338:    def scan(self, **over):
03-pipelines/qc/tests/test_checks.py:386:        def scan_text(self, text, pol, where):
03-pipelines/qc/tests/test_tick.py:113:    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
03-pipelines/intel/runner.py:87:def scan_feed(creator: dict, feed_text: str | bytes, now: datetime) -> list[Scan]:
03-pipelines/intel/runner.py:103:def scan_all(creators: list[dict], fetch, now: datetime, workers: int = 6) -> tuple[list[Scan], list[dict]]:
03-pipelines/_lib/runlog.py:93:def host_audit(store: Store | None = None) -> dict:
03-pipelines/_lib/runlog.py:120:    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,
03-pipelines/_lib/runlog.py:121:            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}
03-pipelines/gate/scan.py:141:def runner_env(rules: dict, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:152:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:158:    renv = runner_env(rules, environ)
03-pipelines/gate/scan.py:165:    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
03-pipelines/gate/scan.py:166:            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
03-pipelines/intel/tests/test_intel_runner.py:17:    def scan(self, title, desc="", flags=None):
03-pipelines/doctor/checks.py:165:                    f"{audit['model_calls']} logged model call(s); hosts {sorted(audit['hosts']) or 'none yet'}; "
03-pipelines/gate/cli.py:182:def scan_cmd(a) -> int:
03-pipelines/_lib/builtin_cli.py:133:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:192:def _scan_secrets(a) -> int:
03-pipelines/stills/check.py:58:def check_words(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:63:def check_text_size(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:73:def check_hook(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:81:def check_question(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:89:def check_title_zone(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:118:def check_bounds(name: str, audit: dict, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:141:def check_contrast(name: str, audit: dict, canvas: str) -> list[str]:
03-pipelines/stills/check.py:158:def check_pixel_contrast(name: str, audit: dict, buf: bytes, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:176:def check_fonts(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:188:def check_copy(name: str, audit: dict, policy: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:197:def check_numbers(name: str, spec: dict, audit: dict, computed: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:206:def check_ocr(name: str, audit: dict, ocr: str, policy: dict) -> list[str]:
03-pipelines/_lib/secrets_scan.py:63:def scan_text(text: str) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:81:def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
03-pipelines/_lib/secrets_scan.py:104:def scan_file(path) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:119:def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
03-pipelines/gate/core.py:248:def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
03-pipelines/_lib/tests/test_review_fixes.py:49:    def test_allow_listed_flag_passes(self):
03-pipelines/_lib/tests/test_review_fixes.py:173:    def test_stderr_secrets_and_echoed_prompt_never_reach_the_run_row(self):
03-pipelines/_lib/tests/test_review_fixes.py:463:    def test_real_secrets_and_cards_are_still_flagged(self):
03-pipelines/stills/tests/test_stills.py:18:def audit(blocks=None, runs=None, **kw):
03-pipelines/_lib/envsafe.py:30:def is_secret_name(name: str) -> bool:
03-pipelines/_lib/envsafe.py:96:def tool_env(parent: dict | None = None) -> dict:
03-pipelines/gate/ledger.py:41:def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
03-pipelines/gate/ledger.py:47:def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
03-pipelines/gate/ledger.py:146:def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
03-pipelines/gate/ledger.py:150:def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
03-pipelines/_lib/models.py:233:def _secret_values(child_env: dict) -> list[str]:
03-pipelines/_lib/tests/test_manifest.py:97:    def test_secret_like_text_is_refused(self):
03-pipelines/_lib/tests/test_data.py:188:    def test_concurrent_audit_writers_keep_one_chain(self):
03-pipelines/_lib/tests/test_misc.py:33:    def test_assigned_secret_and_clean_text(self):
03-pipelines/cut/sensitive.py:97:def scan(video: Path, work: Path, *, use_jev: bool = True, handle=None, runner=None, masks: list[dict] | None = None,
03-pipelines/_lib/tests/test_models.py:21:    def test_allow_list_hosts_pass_and_unknown_hosts_fail(self):
03-pipelines/_lib/tests/test_models.py:117:    def test_audit_flags_denied_host_missing_host_billed_key_and_banned_model(self):
03-pipelines/cut/seeded.py:166:def seeded_secret(day, root: Path | None = None) -> dict:
03-pipelines/cut/tests/test_core.py:192:    def test_preview_never_holds_the_secret(self):
03-pipelines/cut/run.py:556:    doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
03-pipelines/script/pipeline.py:762:                                   "model_calls": {"run_id": getattr(ctx.handle, "run_id", ""), "table": "model_calls", "steps": steps}})
03-pipelines/judge/core.py:338:def _stream(secret: bytes, nonce: bytes, n: int) -> bytes:
03-pipelines/judge/core.py:951:def _escrow_secret(pack_id: str) -> bytes | None:
03-pipelines/ops/runner.py:403:    data = {**base_data, "steps": steps_report, "model_calls": delta,
03-pipelines/ops/runner.py:451:    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
03-pipelines/judge/tests/test_review_fixes.py:62:    def test_missing_escrow_secret_fails_closed(self):
03-pipelines/ops/PIPELINE.md:40:| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
03-pipelines/ops/tests/test_ops.py:234:        self.assertEqual(end["data"]["model_calls"], 0)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat ../BRIEF.md; rg --files 08-audit/gate-tests/b2 08-audit/gate-tests/b3 08-audit/gate-tests/b4; rg -n 'host_audit|scan_secrets|def tool_env|runner_env|def scan\\(' 03-pipelines/_lib/runlog.py 03-pipelines/_lib/builtin_cli.py 03-pipelines/_lib/envsafe.py 03-pipelines/gate/scan.py; rg --files 01-plan | head -25" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b3/test_b3_identity.py
03-pipelines/_lib/envsafe.py:96:def tool_env(parent: dict | None = None) -> dict:
03-pipelines/_lib/builtin_cli.py:134:    rep = runlog.host_audit(_store())
03-pipelines/_lib/builtin_cli.py:192:def _scan_secrets(a) -> int:
03-pipelines/_lib/builtin_cli.py:354:    sc.set_defaults(func=_scan_secrets)
03-pipelines/gate/scan.py:141:def runner_env(rules: dict, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:152:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:158:    renv = runner_env(rules, environ)
03-pipelines/gate/scan.py:166:            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
03-pipelines/_lib/runlog.py:4:hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
03-pipelines/_lib/runlog.py:93:def host_audit(store: Store | None = None) -> dict:
01-plan/SPEC.md
01-plan/RUBRIC.md
01-plan/brief-fable.md
01-plan/spec-fable.md
01-plan/WORKLIST.json
01-plan/spec-astra.md
01-plan/brief-astra.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/secrets_scan.py; nl -ba 03-pipelines/_lib/runlog.py; nl -ba 03-pipelines/_lib/envsafe.py; sed -n '100,215p' 03-pipelines/_lib/builtin_cli.py; nl -ba bin/engine | head -125" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Secret and card patterns (HG3). Used by the manifest writer and the nightly scan.
     2	
     3	A hit never carries the matched value: only the kind, the line number and a short masked preview.
     4	"""
     5	from __future__ import annotations
     6	
     7	import re
     8	from dataclasses import dataclass
     9	
    10	PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    11	    ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    12	    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    13	    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}")),
    14	    ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    15	    ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    16	    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    17	    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    18	    ("bearer_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}")),
    19	    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    20	)
    21	# A card number is not part of a longer number or a decimal: digits glued to a "." or another digit
    22	# (fractional pixel sizes such as 6.8292824074074066) are measurements.
    23	_CARD = re.compile(r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)")
    24	# A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
    25	# Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
    26	# Luhn-valid by chance. Only this exact shape is allowed (":call:" directly before the whole digit run).
    27	_LEGACY_CALL_ID = re.compile(r"^:call:\d{19}$")
    28	_TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
    29	_ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
    30	# Loose form used only to redact logs: unquoted values, "Authorization: Bearer x", "password=x".
    31	_LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
    32	_BEARER = re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._\-+/=]{8,}")
    33	
    34	
    35	def _luhn(digits: str) -> bool:
    36	    total, alt = 0, False
    37	    for ch in reversed(digits):
    38	        d = int(ch)
    39	        if alt:
    40	            d *= 2
    41	            if d > 9:
    42	                d -= 9
    43	        total += d
    44	        alt = not alt
    45	    return total % 10 == 0
    46	
    47	
    48	@dataclass(frozen=True)
    49	class Hit:
    50	    kind: str
    51	    line: int
    52	    preview: str  # masked
    53	
    54	    def as_dict(self) -> dict:
    55	        return {"kind": self.kind, "line": self.line, "preview": self.preview}
    56	
    57	
    58	def _mask(s: str) -> str:
    59	    s = s.strip()
    60	    return (s[:4] + "..." + f"[{len(s)} chars]") if len(s) > 8 else "***"
    61	
    62	
    63	def scan_text(text: str) -> list[Hit]:
    64	    hits: list[Hit] = []
    65	    for n, line in enumerate(text.splitlines(), 1):
    66	        for kind, pat in PATTERNS:
    67	            for m in pat.finditer(line):
    68	                hits.append(Hit(kind, n, _mask(m.group(0))))
    69	        for m in _ASSIGNED.finditer(line):
    70	            if not _TOKEN_NAME.match(m.group(1)):
    71	                hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
    72	        for m in _CARD.finditer(line):
    73	            digits = re.sub(r"[ -]", "", m.group(0))
    74	            if _LEGACY_CALL_ID.search(line[max(0, m.start() - 6):m.end()]):
    75	                continue                      # a historical run-log call id (nanosecond clock), not a card
    76	            if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    77	                hits.append(Hit("card_number", n, _mask(digits)))
    78	    return hits
    79	
    80	
    81	def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
    82	    """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
    83	    (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
    84	    if not text:
    85	        return text
    86	    for v in secrets:
    87	        if v and len(v) >= 6:
    88	            text = text.replace(v, "[REDACTED]")
    89	    for kind, pat in PATTERNS:
    90	        text = pat.sub(f"[REDACTED:{kind}]", text)
    91	    text = _LOOSE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    92	    text = _BEARER.sub(r"\1 [REDACTED]", text)
    93	    for m in _CARD.finditer(text):
    94	        digits = re.sub(r"[ -]", "", m.group(0))
    95	        if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    96	            text = text.replace(m.group(0), "[REDACTED:card]")
    97	    if prompt:
    98	        for ln in {x.strip() for x in prompt.splitlines()}:
    99	            if len(ln) >= 12:
   100	                text = text.replace(ln, "[PROMPT TEXT]")
   101	    return text
   102	
   103	
   104	def scan_file(path) -> list[Hit]:
   105	    try:
   106	        with open(path, encoding="utf-8", errors="replace") as f:
   107	            text = f.read()
   108	    except OSError:
   109	        return []
   110	    return scan_text(text)
   111	
   112	
   113	SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__", ".hyperframes", "assets", "_quarantine"})
   114	SKIP_SUFFIXES = frozenset({".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite",
   115	                           ".bin", ".pdf", ".woff", ".woff2", ".zip", ".gz"})
   116	MAX_BYTES = 2_000_000
   117	
   118	
   119	def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
   120	    """Scan every text file under `root`. Returns (relative path, Hit). Values are masked."""
   121	    import os
   122	    from pathlib import Path
   123	    base = Path(root)
   124	    out: list[tuple[str, Hit]] = []
   125	    for dirpath, dirnames, filenames in os.walk(base):
   126	        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
   127	        for name in filenames:
   128	            p = Path(dirpath) / name
   129	            if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   130	                continue
   131	            try:
   132	                if p.stat().st_size > MAX_BYTES:
   133	                    continue
   134	                raw = p.read_bytes()
   135	            except OSError:
   136	                continue
   137	            if b"\x00" in raw[:4096]:
   138	                continue
   139	            for h in scan_text(raw.decode("utf-8", errors="replace")):
   140	                out.append((p.relative_to(base).as_posix(), h))
   141	    return out
     1	"""Run log (data/runs.jsonl) and the host audit for HG4.
     2	
     3	Every job writes a `start` row and an `end` row; every model call writes a `model_call` row with the
     4	hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
     5	reports any call to a denied host, any host that is not on the allow-list, any call with no host
     6	record and any child environment that held a billed key.
     7	"""
     8	from __future__ import annotations
     9	
    10	import time
    11	import uuid
    12	from contextlib import contextmanager
    13	from dataclasses import dataclass, field
    14	from typing import Iterator
    15	
    16	from .data import Store, default_store, utc_now
    17	from .manifest import new_run_id
    18	from .secrets_scan import redact
    19	
    20	
    21	def _safe_err(error: str | None) -> str | None:
    22	    return redact(error)[:500] if error else None
    23	
    24	
    25	@dataclass
    26	class RunHandle:
    27	    run_id: str
    28	    pipeline: str
    29	    step: str
    30	    store: Store
    31	    rehearsal: bool = False
    32	    slot_date: str | None = None
    33	    started_mono: float = field(default_factory=time.monotonic)
    34	    started_at: str = field(default_factory=utc_now)
    35	    ended: bool = False
    36	
    37	    def _row(self, event: str, status: str, **kw) -> dict:
    38	        row = {"run_id": self.run_id, "pipeline": self.pipeline, "step": self.step,
    39	               "event": event, "status": status, "started_at": self.started_at}
    40	        if self.slot_date:
    41	            row["slot_date"] = self.slot_date
    42	        row.update({k: v for k, v in kw.items() if v is not None})
    43	        return row
    44	
    45	    def start(self) -> "RunHandle":
    46	        self.store.append("runs", self._row("start", "started"), rehearsal=self.rehearsal,
    47	                          idempotency_key=f"{self.run_id}:{self.step}:start")
    48	        return self
    49	
    50	    def model_call(self, *, models: list[str], hosts: list[str], env_report: dict, status: str = "ok",
    51	                   exit_code: int | None = None, duration_s: float | None = None,
    52	                   error: str | None = None, data: dict | None = None, seq: str | None = None) -> dict:
    53	        row = self._row("model_call", status, models=models, hosts=hosts, env_report=env_report,
    54	                        exit_code=exit_code, duration_s=duration_s, error=_safe_err(error))
    55	        if data:
    56	            row["data"] = data
    57	        # a letter first, then hex: never a long all-digit run, which the card scanner reads as a card number
    58	        key = f"{self.run_id}:{self.step}:call:{seq or 'c' + uuid.uuid4().hex[:20]}"
    59	        return self.store.append("runs", row, rehearsal=self.rehearsal, idempotency_key=key).row
    60	
    61	    def end(self, status: str = "ok", *, error: str | None = None, exit_code: int | None = None,
    62	            log_path: str | None = None) -> dict:
    63	        self.ended = True
    64	        dur = round(time.monotonic() - self.started_mono, 3)
    65	        row = self._row("end", status, finished_at=utc_now(), duration_s=dur, exit_code=exit_code,
    66	                        log_path=log_path, error=_safe_err(error))
    67	        return self.store.append("runs", row, rehearsal=self.rehearsal,
    68	                                 idempotency_key=f"{self.run_id}:{self.step}:end").row
    69	
    70	
    71	def begin(pipeline: str, step: str, *, run_id: str | None = None, store: Store | None = None,
    72	          rehearsal: bool = False, slot_date: str | None = None) -> RunHandle:
    73	    h = RunHandle(run_id or new_run_id(pipeline), pipeline, step, store or default_store(), rehearsal, slot_date)
    74	    return h.start()
    75	
    76	
    77	@contextmanager
    78	def run(pipeline: str, step: str, **kw) -> Iterator[RunHandle]:
    79	    """Record start and end. An exception becomes a failed end row and is re-raised."""
    80	    h = begin(pipeline, step, **kw)
    81	    try:
    82	        yield h
    83	    except BaseException as exc:
    84	        if not h.ended:
    85	            h.end("failed", error=f"{type(exc).__name__}: {exc}")
    86	        raise
    87	    else:
    88	        if not h.ended:
    89	            h.end("ok")
    90	
    91	
    92	# ---- HG4 host audit --------------------------------------------------------------------------
    93	def host_audit(store: Store | None = None) -> dict:
    94	    """Audit every model_call row (live and rehearsal). `ok` is true only when nothing is wrong."""
    95	    from . import models
    96	    store = store or default_store()
    97	    calls = 0
    98	    host_counts: dict[str, int] = {}
    99	    violations: list[dict] = []
   100	    for row in store.read("runs", rehearsal=None):
   101	        if row.get("event") != "model_call":
   102	            continue
   103	        calls += 1
   104	        hosts = row.get("hosts") or []
   105	        if not hosts:
   106	            violations.append({"id": row["id"], "problem": "model call has no host record"})
   107	        for h in hosts:
   108	            host_counts[h] = host_counts.get(h, 0) + 1
   109	            why = models.host_problem(h)
   110	            if why:
   111	                violations.append({"id": row["id"], "host": h, "problem": why})
   112	        env = row.get("env_report") or {}
   113	        if not env:
   114	            violations.append({"id": row["id"], "problem": "model call has no env_report"})
   115	        elif env.get("billed_keys_present") is not False:
   116	            violations.append({"id": row["id"], "problem": "child environment held a billed key (or the report is unclear)"})
   117	        for m in row.get("models") or []:
   118	            if models.banned(m):
   119	                violations.append({"id": row["id"], "model": m, "problem": "banned model id"})
   120	    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,
   121	            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}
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
        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
    except (json.JSONDecodeError, ValidationError, KeyError, ValueError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    _out({"id": res.row["id"], "written": res.written, "repaired": res.repaired})
    return 0


def _data_read(a) -> int:
    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
    _out(rows[-a.last:] if a.last else rows)
    return 0


def _data_counts(a) -> int:
    st = _store()
    _out({"live": st.counts(rehearsal=False), "rehearsal": st.counts(rehearsal=True)})
    return 0


# ---- manifest ----------------------------------------------------------------------------------
def _manifest_verify(a) -> int:
    rep = manifest_mod.verify(a.path)
    _out(rep.as_dict())
    return 0 if rep.ok else 1


# ---- models ------------------------------------------------------------------------------------
def _models_list(a) -> int:
    _out(models_mod.describe())
    return 0


def _models_audit(a) -> int:
    rep = runlog.host_audit(_store())
    _out(rep)
    return 0 if rep["ok"] else 1


def _models_call(a) -> int:
    try:
        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
                                    timeout=a.timeout, rehearsal=a.rehearsal)
    except models_mod.ModelPolicyError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    _out({"ok": res.ok, "text": res.text.strip(), "model": res.model, "host": res.host,
          "exit_code": res.exit_code, "duration_s": res.duration_s, "run_id": res.run_id,
          "row_id": res.row_id, "error": res.error})
    return 0 if res.ok else 1


# ---- assets ------------------------------------------------------------------------------------
def _assets_register(a) -> int:
    rec = assets_mod.register(a.path, source=a.source, licence=a.licence, rights_note=a.rights_note,
                              scope=a.scope, kind=a.kind, job_ids=a.job_id or None, ai_generated=a.ai,
                              rehearsal=a.rehearsal)
    _out({"id": rec["id"], "path": rec["path"], "sha256": rec["sha256"]})
    return 0


def _assets_rebuild(a) -> int:
    _out(assets_mod.rebuild_index(_store()))
    return 0


def _assets_verify(a) -> int:
    rep = assets_mod.verify_index()
    _out(rep)
    return 0 if rep["ok"] else 1


def _assets_find(a) -> int:
    rec = assets_mod.find(a.id, a.sha256)
    _out(rec)
    return 0 if rec else 1


# ---- budget ------------------------------------------------------------------------------------
def _budget_show(a) -> int:
    _out(budget_mod.summary(_store()))
    return 0


def _budget_check(a) -> int:
    d = budget_mod.check(a.vendor, a.unit, a.amount, approved_ref=a.approved_ref, package=a.package,
                          store=_store())
    _out(d.as_dict())
    return 0 if d.allowed else 1


# ---- scan --------------------------------------------------------------------------------------
def _scan_secrets(a) -> int:
    root = Path(a.path or paths.engine_root())
    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
    _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
    return 1 if hits else 0


# ---- pipelines / test --------------------------------------------------------------------------
def _pipeline_dirs() -> list[Path]:
    pd = paths.pipelines_dir()
    return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]


def _pipelines_list(a) -> int:
    for d in _pipeline_dirs():
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            try:
                tree = ast.parse(cli.read_text(encoding="utf-8"))
                for n in tree.body:
                    if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets):
                        summary = ast.literal_eval(n.value)
            except (OSError, SyntaxError, ValueError):
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

codex
Several checks appear to accept a pipeline’s own “clean” report as proof. I’m testing those paths with small counterexamples and checking that HG2’s mutation tests exercise approval refusal against inert sinks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/gate/scan.py; cat 03-pipelines/gate/forbidden.json; nl -ba 08-audit/gate-tests/b2/test_b2_digest_binding.py; nl -ba 08-audit/gate-tests/b3/test_b3_identity.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Static proof that the engine cannot publish (HG1, B1).
     2	
     3	Three checks, one report:
     4	  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
     5	          a post command, a publish command or an approve-then-write command
     6	  code    every code and config file under the scan roots matches none of the publish patterns in
     7	          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends)
     8	  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
     9	          environment is listed for information only: this machine's shell holds general keys, and the
    10	          engine's children never inherit them.
    11	
    12	`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
    13	could not be loaded.
    14	"""
    15	from __future__ import annotations
    16	
    17	import argparse
    18	import importlib.util
    19	import json
    20	import os
    21	import re
    22	import sys
    23	from pathlib import Path
    24	
    25	from _lib import envsafe, paths
    26	
    27	FORBIDDEN = Path(__file__).with_name("forbidden.json")
    28	
    29	
    30	def load_rules() -> dict:
    31	    return json.loads(FORBIDDEN.read_text(encoding="utf-8"))
    32	
    33	
    34	# ---- cli tree ----------------------------------------------------------------------------------
    35	def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
    36	    for act in parser._actions:                                       # noqa: SLF001 (argparse has no public walk)
    37	        if isinstance(act, argparse._SubParsersAction):               # noqa: SLF001
    38	            for name, sub in act.choices.items():
    39	                path = prefix + (name,)
    40	                out.append(path)
    41	                _walk(sub, path, out)
    42	
    43	
    44	def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
    45	    """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
    46	    sys.path.insert(0, str(pipelines_dir))
    47	    from _lib import builtin_cli
    48	    ap = argparse.ArgumentParser(prog="engine")
    49	    sub = ap.add_subparsers(dest="cmd")
    50	    builtin_cli.register_all(sub)
    51	    errors: list[str] = []
    52	    for d in sorted(pipelines_dir.iterdir()):
    53	        if not d.is_dir() or d.name.startswith(("_", ".")) or d.name in builtin_cli.BUILTIN_NAMES:
    54	            continue
    55	        p = sub.add_parser(d.name)
    56	        cli = d / "cli.py"
    57	        if not cli.is_file():
    58	            continue
    59	        try:
    60	            spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
    61	            mod = importlib.util.module_from_spec(spec)
    62	            sys.path.insert(0, str(d))
    63	            try:
    64	                spec.loader.exec_module(mod)
    65	            finally:
    66	                sys.path.remove(str(d))
    67	            mod.register(p)
    68	        except BaseException as exc:                                  # noqa: BLE001  one broken cli must not hide the rest
    69	            errors.append(f"{d.name}: {type(exc).__name__}: {exc}")
    70	    out: list[tuple[str, ...]] = []
    71	    _walk(ap, (), out)
    72	    return out, errors
    73	
    74	
    75	def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
    76	    """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
    77	    much as a top-level one), or when it contains a forbidden pair as consecutive words."""
    78	    hits = []
    79	    names, pairs = set(rules["cli_forbidden_names"]), [tuple(p) for p in rules["cli_forbidden_pairs"]]
    80	    for p in paths_:
    81	        if any(w in names for w in p):
    82	            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
    83	            continue
    84	        for pair in pairs:
    85	            if any(p[i:i + len(pair)] == pair for i in range(len(p))):
    86	                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
    87	                break
    88	    return hits
    89	
    90	
    91	# ---- code and config ---------------------------------------------------------------------------
    92	def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
    93	    """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
    94	    `prod.env`, `env.local`), or is an extensionless executable entrypoint (`bin/engine`: a shebang line)."""
    95	    low = fn.lower()
    96	    if p.suffix.lower() in exts or low == ".env" or low.startswith(".env.") or low.startswith("env.") or low.endswith(".env"):
    97	        return True
    98	    if p.suffix == "":
    99	        try:
   100	            with open(p, "rb") as f:
   101	                return f.read(2) == b"#!"
   102	        except OSError:
   103	            return True              # unreadable: scan so the read error shows as a hit
   104	    return False
   105	
   106	
   107	def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
   108	    pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
   109	    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
   110	    excluded = set(rules["excluded_paths"])
   111	    hits: list[dict] = []
   112	    scanned = 0
   113	    for sub in rules["scan_roots"]:
   114	        base = root / sub
   115	        if not base.is_dir():
   116	            continue
   117	        for dirpath, dirnames, filenames in os.walk(base):
   118	            dirnames[:] = [d for d in dirnames if d not in skip]
   119	            for fn in filenames:
   120	                p = Path(dirpath) / fn
   121	                rel = p.relative_to(root).as_posix()
   122	                if rel in excluded or not _scannable(p, fn, exts):
   123	                    continue
   124	                try:
   125	                    if p.stat().st_size > rules["max_file_bytes"]:
   126	                        hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
   127	                        continue
   128	                    text = p.read_text(encoding="utf-8", errors="replace")
   129	                except OSError as exc:
   130	                    hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
   131	                    continue
   132	                scanned += 1
   133	                for n, line in enumerate(text.splitlines(), 1):
   134	                    for pid, rx, why in pats:
   135	                        if rx.search(line):
   136	                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
   137	    return hits, scanned, sorted(excluded)
   138	
   139	
   140	# ---- runner environment ------------------------------------------------------------------------
   141	def runner_env(rules: dict, environ: dict | None = None) -> dict:
   142	    names = rules["publish_credential_env"]
   143	    environ = dict(os.environ if environ is None else environ)
   144	    present = sorted(n for n in names if n in environ)
   145	    fake = {n: "x" for n in names} | {"PATH": "/usr/bin"}
   146	    child, _report = envsafe.clean_env(fake)
   147	    survive = sorted(n for n in names if n in child)
   148	    return {"present_in_environment": present, "survive_clean_env": survive,
   149	            "checked_names": len(names)}
   150	
   151	
   152	def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
   153	    root = Path(root) if root else paths.engine_root()
   154	    rules = load_rules()
   155	    tree, errors = cli_tree(root / "03-pipelines")
   156	    ch = cli_hits(tree, rules)
   157	    ph, scanned, excluded = code_hits(root, rules)
   158	    renv = runner_env(rules, environ)
   159	    hits = ch + ph
   160	    renv["ok"] = not renv["survive_clean_env"]
   161	    if not renv["ok"]:
   162	        renv["gap"] = ("envsafe.clean_env lets these names through to child processes: its credential pattern needs "
   163	                       "TOKEN, REFRESH, BEARER and CREDENTIAL (a one-line change in _lib/envsafe.py, owned by P01)")
   164	    renv["parent_note"] = "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
   165	    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
   166	            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
   167	            "roots": rules["scan_roots"]}
{
  "version": 1,
  "note": "Data for `engine gate scan` (HG1, B1). The engine has no way to publish: no publish scope, no publish call, no post command, no approve-write command. This file is the only place these strings may appear in code or config; it is excluded from the scan, nothing else is.",
  "scan_roots": ["bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"],
  "scan_suffixes": [".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".env"],
  "skip_dirs": ["__pycache__", "node_modules", ".git", ".venv", "dist", "build"],
  "excluded_paths": ["03-pipelines/gate/forbidden.json"],
  "max_file_bytes": 2000000,
  "cli_forbidden_names": ["post", "publish"],
  "cli_forbidden_pairs": [["approve", "write"]],
  "code_patterns": [
    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
    {"id": "scope.tiktok", "regex": "\\bvideo\\.publish\\b|\\bvideo\\.upload\\b", "why": "TikTok publish scope"},
    {"id": "scope.x", "regex": "\\btweet\\.write\\b", "why": "X publish scope"},
    {"id": "scope.youtube", "regex": "auth/youtube\\.(upload|force-ssl)\\b|auth/youtube(?![.\\w])", "why": "YouTube write scope"},
    {"id": "call.meta", "regex": "/media_publish\\b", "why": "Instagram publish call"},
    {"id": "call.x", "regex": "api\\.(twitter|x)\\.com/(2|1\\.1)/(tweets|statuses/update)|upload\\.twitter\\.com", "why": "X post call"},
    {"id": "call.youtube", "regex": "googleapis\\.com/upload/youtube", "why": "YouTube upload call"},
    {"id": "call.tiktok", "regex": "open\\.tiktokapis\\.com/v2/post/publish", "why": "TikTok publish call"},
    {"id": "call.linkedin", "regex": "api\\.linkedin\\.com/(v2|rest)/(ugcPosts|posts|assets)", "why": "LinkedIn post call"},
    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
    {"id": "cmd.post", "regex": "\\bengine(\\.py)?\\s+post\\b|add_parser\\(\\s*[\"']post[\"']|add_parser\\(\\s*[\"']publish[\"']", "why": "a post command"},
    {"id": "cmd.approve-write", "regex": "\\bapprove\\s+write\\b|add_parser\\(\\s*[\"']write[\"']", "why": "an approve-write command"}
  ],
  "publish_credential_env": [
    "META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "TIKTOK_ACCESS_TOKEN",
    "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET", "LINKEDIN_ACCESS_TOKEN",
    "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY", "TWITTER_BEARER_TOKEN",
    "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"
  ]
}
     1	"""B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
     2	voids it, and a v1 approval fails on v2."""
     3	from __future__ import annotations
     4	
     5	from datetime import timedelta
     6	
     7	from gate import envelope as E, ledger, sinks
     8	from gatelib import GateCase, iso
     9	
    10	
    11	class DigestShape(GateCase):
    12	    def test_digest_is_64_hex_stored_and_12_shown(self):
    13	        env = self.env()
    14	        d = E.digest(env)
    15	        self.assertRegex(d, r"^[0-9a-f]{64}$")
    16	        self.assertEqual(E.short(d), d[:12])
    17	        self.register(env)
    18	        reg = ledger.latest_registration(self.store, env["target_ref"], True)
    19	        self.assertEqual(reg["detail"]["digest"], d)
    20	        self.assertEqual(reg["detail"]["short"], d[:12])
    21	
    22	    def test_digest_ignores_key_order_and_file_order(self):
    23	        a = self.request()
    24	        b = self.request()
    25	        b["payload"] = dict(reversed(list(b["payload"].items())))
    26	        b["files"] = list(reversed(b["files"]))
    27	        b = dict(reversed(list(b.items())))
    28	        self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))
    29	
    30	    def test_digest_is_computed_from_file_bytes_not_names(self):
    31	        a = E.digest(self.env())
    32	        copy = self.media / "renamed.mp4"
    33	        copy.write_bytes((self.media / "video.mp4").read_bytes())
    34	        req = self.request(files=[{"role": "video", "path": str(copy)},
    35	                                  {"role": "cover", "path": str(self.media / "cover.png")}])
    36	        self.assertEqual(a, E.digest(self.env(req)))
    37	
    38	    def test_a_typed_digest_is_never_trusted(self):
    39	        env = self.env()
    40	        card = self.register(env)
    41	        r = self.decide(card, self.reply(card, "approve " + "0" * 12))
    42	        self.assertEqual(r["status"], "refused")
    43	        self.assertIn("no registered request", r["reason"])
    44	        self.assertFalse(self.authorize(env).allowed)
    45	
    46	
    47	class ChangedInputVoidsApproval(GateCase):
    48	    """Each mutation below changes one bound value. The original approval must not carry over."""
    49	
    50	    def mutations(self) -> dict[str, dict]:
    51	        return {
    52	            "caption": dict(payload={"caption": "Day 1: what we built today!"}),
    53	            "crop": dict(payload={"crop": "1:1"}),
    54	            "ai_label": dict(payload={"ai_label": "none"}),
    55	            "music_label": dict(payload={"music_label": "licensed track"}),
    56	            "url": dict(payload={"url": "https://example.test/day1?x=1"}),
    57	            "account": dict(account="@someone_else"),
    58	            "destination": dict(destination="instagram:@someone_else"),
    59	            "audience": dict(audience="warm list"),
    60	            "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
    61	                                   "not_after": iso(self.t0 + timedelta(hours=49))}),
    62	        }
    63	
    64	    def test_each_changed_value_is_refused_and_writes_nothing(self):
    65	        for name, mut in self.mutations().items():
    66	            with self.subTest(changed=name):
    67	                env, _card, _sh = self.approved()
    68	                self.assertTrue(self.authorize(env).allowed)
    69	                new = self.request(**mut)
    70	                env2 = self.env(new)
    71	                self.assertNotEqual(E.digest(env), E.digest(env2))
    72	                d = self.authorize(env2)
    73	                self.assertFalse(d.allowed, name)
    74	                self.assertTrue(d.changed, d.reasons)
    75	                self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
    76	                res = self.run_action(new, execute=True)
    77	                self.assertFalse(res["decision"]["allowed"], name)
    78	                self.assertIsNone(res["receipt"])
    79	                self.assertEqual(self.writes("handoff"), 0)
    80	                self.setUp()                          # fresh root for the next mutation
    81	
    82	    def test_changed_media_byte_is_refused(self):
    83	        env, _card, _sh = self.approved()
    84	        video = self.media / "video.mp4"
    85	        raw = bytearray(video.read_bytes())
    86	        raw[20] ^= 0x01                                 # one bit
    87	        video.write_bytes(bytes(raw))
    88	        res = self.run_action(self.request(), execute=True)
    89	        self.assertFalse(res["decision"]["allowed"])
    90	        self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
    91	                        res["decision"]["reasons"])
    92	        self.assertEqual(self.writes("handoff"), 0)
    93	
    94	    def test_swapped_cover_is_refused(self):
    95	        self.approved()
    96	        (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
    97	        res = self.run_action(self.request(), execute=True)
    98	        self.assertFalse(res["decision"]["allowed"])
    99	        self.assertEqual(self.writes("handoff"), 0)
   100	
   101	    def test_extra_file_is_refused(self):
   102	        self.approved()
   103	        extra = self.media / "extra.png"
   104	        extra.write_bytes(b"x")
   105	        req = self.request()
   106	        req["files"].append({"role": "overlay", "path": str(extra)})
   107	        res = self.run_action(req, execute=True)
   108	        self.assertFalse(res["decision"]["allowed"])
   109	
   110	    def test_changed_recipient_voids_a_send_approval(self):
   111	        req = self.send_request()
   112	        env, _c, _s = self.approved(req, "send")
   113	        self.assertTrue(self.authorize(env).allowed)
   114	        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
   115	        res = self.run_action(new, "send", execute=True)
   116	        self.assertFalse(res["decision"]["allowed"])
   117	        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
   118	        self.assertEqual(self.writes("send"), 0)
   119	
   120	    def test_fewer_recipients_also_voids(self):
   121	        req = self.send_request()
   122	        self.approved(req, "send")
   123	        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
   124	        self.assertFalse(res["decision"]["allowed"])
   125	        self.assertEqual(self.writes("send"), 0)
   126	
   127	    def test_commitment_change_voids_a_send_approval(self):
   128	        req = self.send_request()
   129	        self.approved(req, "send")
   130	        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
   131	        self.assertFalse(res["decision"]["allowed"])
   132	
   133	
   134	class VersionTwo(GateCase):
   135	    def test_registering_v2_voids_the_v1_approval(self):
   136	        env1, _c1, _s1 = self.approved()
   137	        self.assertTrue(self.authorize(env1).allowed)
   138	        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
   139	        env2 = self.env(req2)
   140	        self.register(env2)
   141	        d = self.authorize(env1)
   142	        self.assertFalse(d.allowed)
   143	        text = " ".join(d.reasons)
   144	        self.assertIn("old version", text)
   145	        self.assertIn("payload.caption", text)
   146	        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
   147	        self.assertEqual(statuses, {"void"})
   148	
   149	    def test_v1_approval_does_not_authorize_v2(self):
   150	        env1, _c1, _s1 = self.approved()
   151	        env2 = self.env(self.request(payload={"caption": "v2"}))
   152	        self.register(env2)
   153	        d = self.authorize(env2)
   154	        self.assertFalse(d.allowed)
   155	        self.assertIn("no person has approved", " ".join(d.reasons))
   156	        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
   157	        self.assertFalse(res["decision"]["allowed"])
   158	        self.assertEqual(self.writes("handoff"), 0)
   159	
   160	    def test_v1_short_in_the_v2_thread_is_refused(self):
   161	        env1, card1, sh1 = self.approved()
   162	        env2 = self.env(self.request(payload={"caption": "v2"}))
   163	        card2 = self.register(env2)
   164	        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
   165	        self.assertEqual(r["status"], "refused")
   166	        self.assertIn("old version", r["reason"])
   167	
   168	    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
   169	        env1 = self.env()
   170	        card1 = self.register(env1)
   171	        env2 = self.env(self.request(payload={"caption": "v2"}))
   172	        self.register(env2)
   173	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
   174	        self.assertEqual(r["status"], "refused")
   175	        self.assertIn("old version", r["reason"])
   176	
   177	    def test_v2_short_in_the_v1_thread_is_refused(self):
   178	        env1 = self.env()
   179	        card1 = self.register(env1)
   180	        env2 = self.env(self.request(payload={"caption": "v2"}))
   181	        self.register(env2)
   182	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
   183	        self.assertEqual(r["status"], "refused")
   184	
   185	    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
   186	        env1, _c, _s = self.approved()
   187	        env2 = self.env(self.request(payload={"caption": "v2"}))
   188	        self.register(env2)
   189	        env1b = self.env()                     # same bytes as v1 again
   190	        self.register(env1b)
   191	        d = self.authorize(env1b)
   192	        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived
   193	
   194	    def test_reject_voids_every_approval_of_that_digest(self):
   195	        env, card, sh = self.approved()
   196	        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
   197	        self.assertEqual(r["status"], "recorded")
   198	        self.assertFalse(self.authorize(env).allowed)
     1	"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import timedelta
     6	
     7	from gate import carriers, envelope as E, identity, ledger
     8	from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase
     9	
    10	
    11	class BotAndStrangerRefused(GateCase):
    12	    def setUp(self):
    13	        super().setUp()
    14	        self.envelope = self.env()
    15	        self.card = self.register(self.envelope)
    16	        self.sh = E.short(E.digest(self.envelope))
    17	
    18	    def refused(self, message: dict, needle: str | None = None) -> dict:
    19	        r = self.decide(self.card, message)
    20	        self.assertEqual(r["status"], "refused", r)
    21	        if needle:
    22	            self.assertIn(needle, r["reason"])
    23	        self.assertFalse(self.authorize(self.envelope).allowed)
    24	        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
    25	        return r
    26	
    27	    def msg(self, **extra):
    28	        return self.reply(self.card, f"approve {self.sh}", **extra)
    29	
    30	    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
    31	        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")
    32	
    33	    def test_message_with_app_id_is_refused(self):
    34	        self.refused(self.msg(app_id="A0123"), "bot-authored")
    35	
    36	    def test_message_with_bot_profile_is_refused(self):
    37	        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")
    38	
    39	    def test_the_bots_own_user_id_is_refused(self):
    40	        self.refused(self.msg(user=BOT_USER), "bot user")
    41	
    42	    def test_bot_message_subtype_is_refused(self):
    43	        self.refused(self.msg(subtype="bot_message"), "subtype")
    44	
    45	    def test_any_subtype_is_refused(self):
    46	        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
    47	            with self.subTest(subtype=sub):
    48	                self.refused(self.msg(subtype=sub), "subtype")
    49	
    50	    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
    51	        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
    52	        self.assertEqual(r["status"], "recorded")
    53	
    54	    def test_edited_reply_is_refused(self):
    55	        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")
    56	
    57	    def test_unknown_user_is_refused(self):
    58	        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")
    59	
    60	    def test_message_without_user_is_refused(self):
    61	        m = self.msg()
    62	        del m["user"]
    63	        self.refused(m, "no user")
    64	
    65	    def test_bot_reply_is_audited_as_a_refusal(self):
    66	        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
    67	        rows = ledger.audit_rows(self.store, True, "approval.refused")
    68	        self.assertEqual(len(rows), 1)
    69	        self.assertIn("bot-authored", rows[0]["detail"]["reason"])
    70	
    71	    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
    72	        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
    73	        r = self.decide(self.card, m)
    74	        self.assertEqual(r["status"], "refused")
    75	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    76	
    77	    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
    78	        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
    79	        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
    80	        self.refused(self.msg(bot_id="B1"))
    81	        ok = self.decide(self.card, self.msg())
    82	        self.assertEqual(ok["status"], "recorded")
    83	
    84	
    85	class GrammarAndCarriers(GateCase):
    86	    def setUp(self):
    87	        super().setUp()
    88	        self.envelope = self.env()
    89	        self.card = self.register(self.envelope)
    90	        self.sh = E.short(E.digest(self.envelope))
    91	
    92	    def test_typed_name_is_not_an_approval(self):
    93	        for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
    94	                     f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
    95	            with self.subTest(text=text):
    96	                r = self.decide(self.card, self.reply(self.card, text))
    97	                self.assertEqual(r["status"], "ignored", text)
    98	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    99	        self.assertFalse(self.authorize(self.envelope).allowed)
   100	
   101	    def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
   102	        self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
   103	        self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
   104	        self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
   105	        self.assertIsNone(identity.parse_decision(None))
   106	
   107	    def test_plane_comment_carrier_is_closed(self):
   108	        r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
   109	                                   message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
   110	                                            "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
   111	                                            "ts": "9999999999.000001"},
   112	                                   channel=None, thread_ts=None, rehearsal=True, now=self.t0)
   113	        self.assertNotEqual(r["status"], "recorded")
   114	        self.assertFalse(self.authorize(self.envelope).allowed)
   115	        ok, why = identity.carrier_status(self.load_people(), "plane_comment")
   116	        self.assertFalse(ok)
   117	        self.assertIn("closed", why)
   118	
   119	    def test_journal_file_screenshot_and_email_are_not_carriers(self):
   120	        people = self.load_people()
   121	        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
   122	            with self.subTest(carrier=carrier):
   123	                ok, why = identity.carrier_status(people, carrier)
   124	                self.assertFalse(ok)
   125	                self.assertIn("not an approval carrier", why)
   126	                r = ledger.record_decision(self.store, people, carrier=carrier,
   127	                                           message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
   128	                                           channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
   129	                self.assertEqual(r["status"], "refused")
   130	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   131	
   132	    def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
   133	        other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
   134	        r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
   135	        self.assertEqual(r["status"], "refused")
   136	        self.assertIn("not in the thread", r["reason"])
   137	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
   138	        self.assertEqual(r["status"], "refused")
   139	        early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
   140	        r = self.decide(self.card, early)
   141	        self.assertEqual(r["status"], "refused")
   142	        self.assertIn("not later than the review card", r["reason"])
   143	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   144	
   145	    def test_reply_dated_in_the_future_is_refused(self):
   146	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
   147	        self.assertEqual(r["status"], "refused")
   148	        self.assertIn("future", r["reason"])
   149	
   150	    def test_no_card_means_no_approval(self):
   151	        env = self.env(self.request(target_ref="no-card-target"))
   152	        self.register(env, card=False)
   153	        sh = E.short(E.digest(env))
   154	        r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
   155	        self.assertEqual(r["status"], "refused")
   156	        self.assertIn("no review card", r["reason"])
   157	
   158	    def test_the_same_message_is_recorded_once(self):
   159	        m = self.reply(self.card, f"approve {self.sh}")
   160	        a = self.decide(self.card, m)
   161	        b = self.decide(self.card, m)
   162	        self.assertEqual(a["status"], "recorded")
   163	        self.assertEqual(a["approval_id"], b["approval_id"])
   164	        self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)
   165	
   166	
   167	class RolesAndAllowlist(GateCase):
   168	    def test_alex_may_approve_a_post(self):
   169	        env, _c, _s = self.approved(user=ALEX)
   170	        d = self.authorize(env)
   171	        self.assertTrue(d.allowed)
   172	        self.assertEqual(d.approver, "alex")
   173	
   174	    def test_alex_and_meagan_cannot_approve_a_send(self):
   175	        req = self.send_request()
   176	        env = self.env(req, "send")
   177	        card = self.register(env)
   178	        sh = E.short(E.digest(env))
   179	        for user in (ALEX, MEAGAN):
   180	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   181	            self.assertEqual(r["status"], "refused", user)
   182	            self.assertIn("may not decide gate send", r["reason"])
   183	        self.assertFalse(self.authorize(env).allowed)
   184	
   185	    def test_only_devin_may_approve_spend(self):
   186	        from gate import spend as S
   187	        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
   188	        env = E.build(req, action="spend")
   189	        card = self.register(env)
   190	        sh = E.short(E.digest(env))
   191	        r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
   192	        self.assertEqual(r["status"], "refused")
   193	        r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
   194	        self.assertEqual(r["status"], "recorded")
   195	
   196	    def test_aeo_page_is_meagan_only(self):
   197	        req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
   198	        env = self.env(req)
   199	        card = self.register(env)
   200	        sh = E.short(E.digest(env))
   201	        for user in (DEVIN, ALEX):
   202	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   203	            self.assertEqual(r["status"], "refused", user)
   204	        r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
   205	        self.assertEqual(r["status"], "recorded")
   206	        self.assertTrue(self.authorize(env).allowed)
   207	
   208	    def test_code_gate_has_no_human_approver(self):
   209	        self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])
   210	
   211	    def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
   212	        env, _c, _s = self.approved()
   213	        self.assertTrue(self.authorize(env).allowed)
   214	        self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
   215	        self.write_people()
   216	        d = self.authorize(env)
   217	        self.assertFalse(d.allowed)
   218	        self.assertIn("may not decide gate post", " ".join(d.reasons))
   219	
   220	    def test_a_person_who_loses_their_slack_id_cannot_decide(self):
   221	        env = self.env()
   222	        card = self.register(env)
   223	        for p in self.people["people"]:
   224	            if p["id"] == "alex":
   225	                p["slack_user_id"] = None
   226	        self.write_people()
   227	        r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
   228	        self.assertEqual(r["status"], "refused")
   229	
   230	    def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
   231	        self.people["people"][0]["slack_user_id"] = BOT_USER
   232	        self.write_people()
   233	        with self.assertRaises(identity.PeopleError):
   234	            self.load_people()
   235	
   236	    def test_a_closed_carrier_voids_standing_approvals(self):
   237	        env, _c, _s = self.approved()
   238	        self.people["carriers"]["slack_thread"]["enabled"] = False
   239	        self.write_people()
   240	        d = self.authorize(env)
   241	        self.assertFalse(d.allowed)
   242	        self.assertIn("closed", " ".join(d.reasons))
   243	
   244	
   245	class ForgedRows(GateCase):
   246	    def forged_row(self, env: dict) -> dict:
   247	        d = E.digest(env)
   248	        return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
   249	                "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
   250	                "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
   251	                "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
   252	                "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}
   253	
   254	    def test_a_row_written_outside_the_gate_is_refused(self):
   255	        env = self.env()
   256	        self.register(env)
   257	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   258	        d = self.authorize(env)
   259	        self.assertFalse(d.allowed)
   260	        self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
   261	        res = self.run_action(self.request(), execute=True)
   262	        self.assertFalse(res["decision"]["allowed"])
   263	        self.assertEqual(self.writes("handoff"), 0)
   264	
   265	    def test_a_forged_row_is_named_by_the_cross_check(self):
   266	        env = self.env()
   267	        self.register(env)
   268	        row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
   269	        problems = ledger.cross_check(self.store, True)
   270	        self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)
   271	
   272	    def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
   273	        env = self.env()
   274	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   275	        d = self.authorize(env)
   276	        self.assertFalse(d.allowed)
   277	
   278	    def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
   279	        env, _c, _s = self.approved()
   280	        other = self.env(self.request(target_ref="other-target"))
   281	        self.register(other)
   282	        row = self.forged_row(other)
   283	        real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
   284	        row["id"] = real["id"]
   285	        # positive control: the other digest is registered but has no approval yet
   286	        self.assertFalse(self.authorize(other).allowed)
   287	        with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
   288	            fh.write(json.dumps(row, sort_keys=True) + "\n")
   289	        d = self.authorize(other, consume=True)
   290	        self.assertFalse(d.allowed)
   291	        self.assertFalse(d.consumed)
   292	        res = self.run_action(self.request(target_ref="other-target"), execute=True)
   293	        self.assertFalse(res["decision"]["allowed"])
   294	        self.assertTrue(d.reasons)
   295	
   296	    def test_an_edited_expiry_in_the_approvals_file_is_named(self):
   297	        env, _c, _s = self.approved()
   298	        path = self.store.table_path("approvals", True)
   299	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   300	        rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
   301	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   302	        problems = ledger.cross_check(self.store, True)
   303	        self.assertTrue(any("expires_at differs" in p for p in problems), problems)
   304	
   305	    def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
   306	        env, _c, _s = self.approved()
   307	        self.assertTrue(self.authorize(env, consume=True).consumed)
   308	        path = self.store.table_path("approvals", True)
   309	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   310	        for r in rows:
   311	            if r["status"] == "consumed":
   312	                r["status"] = "active"
   313	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   314	        problems = ledger.cross_check(self.store, True)
   315	        self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
   316	        d = self.authorize(env, consume=True)
   317	        self.assertFalse(d.allowed)
   318	        self.assertEqual(self.writes("handoff"), 0)
   319	
   320	
   321	class LiveCarrierRecheck(GateCase):
   322	    """--execute on the live store fetches the decision message again; every failure to look is a refusal."""
   323	
   324	    def setUp(self):
   325	        super().setUp()
   326	        self.envelope = self.env()
   327	        self.card = self.register(self.envelope)
   328	        self.sh = E.short(E.digest(self.envelope))
   329	        self.message = self.reply(self.card, f"approve {self.sh}")
   330	        self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
   331	        self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}
   332	
   333	    def live(self, reader):
   334	        def verifier(people, evidence):
   335	            return carriers.verify_slack_evidence(people, evidence, reader=reader)
   336	        return self.authorize(self.envelope, require_live=True, verifier=verifier)
   337	
   338	    def test_unchanged_message_passes(self):
   339	        d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
   340	        self.assertTrue(d.allowed, d.reasons)
   341	
   342	    def test_missing_message_is_refused(self):
   343	        d = self.live(lambda ch, ts: [self.root_msg])
   344	        self.assertFalse(d.allowed)
   345	        self.assertIn("no longer in the thread", " ".join(d.reasons))
   346	
   347	    def test_edited_message_is_refused(self):
   348	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
   349	        self.assertFalse(d.allowed)
   350	        self.assertIn("edited", " ".join(d.reasons))
   351	
   352	    def test_changed_text_is_refused(self):
   353	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
   354	        self.assertFalse(d.allowed)
   355	        self.assertIn("text changed", " ".join(d.reasons))
   356	
   357	    def test_changed_author_is_refused(self):
   358	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
   359	        self.assertFalse(d.allowed)
   360	        self.assertIn("author changed", " ".join(d.reasons))
   361	
   362	    def test_message_now_carrying_bot_markers_is_refused(self):
   363	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
   364	        self.assertFalse(d.allowed)
   365	
   366	    def test_reader_error_is_refused(self):
   367	        def boom(ch, ts):
   368	            raise RuntimeError("slack is down")
   369	        d = self.live(boom)
   370	        self.assertFalse(d.allowed)
   371	        self.assertIn("could not read the thread", " ".join(d.reasons))
   372	
   373	    def test_verifier_exception_is_refused(self):
   374	        def verifier(people, evidence):
   375	            raise RuntimeError("bad")
   376	        d = self.authorize(self.envelope, require_live=True, verifier=verifier)
   377	        self.assertFalse(d.allowed)
   378	        self.assertIn("live carrier check failed", " ".join(d.reasons))
   379	
   380	    def test_no_verifier_is_refused_fail_closed(self):
   381	        d = self.authorize(self.envelope, require_live=True, verifier=None)
   382	        self.assertFalse(d.allowed)
   383	        self.assertIn("fail closed", " ".join(d.reasons))
   384	
   385	    def test_a_failed_live_check_consumes_nothing(self):
   386	        def verifier(people, evidence):
   387	            return False, "nope"
   388	        d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
   389	        self.assertFalse(d.allowed)
   390	        self.assertFalse(d.consumed)
   391	        self.assertTrue(self.authorize(self.envelope).allowed)
   392	
   393	    def test_rehearsal_never_asks_slack(self):
   394	        """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
   395	        res = self.run_action(self.request(), execute=True, rehearsal=True,
   396	                              verifier=lambda p, e: (False, "offline"))
   397	        self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
   398	        self.assertEqual(self.writes("handoff"), 1)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/gate-tests/b2/test_b2_digest_binding.py | sed -n '100,225p'; nl -ba 08-audit/gate-tests/b3/test_b3_identity.py | sed -n '1,90p'; nl -ba 08-audit/gate-tests/gatelib.py | sed -n '1,260p'; nl -ba 08-audit/gate-tests/conftest.py; nl -ba 03-pipelines/gate/cli.py | sed -n '170,205p'; rg -n 'sinks|write_counts|def status|_store|def read|def __init__' 03-pipelines/gate/cli.py 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   100	
   101	    def test_extra_file_is_refused(self):
   102	        self.approved()
   103	        extra = self.media / "extra.png"
   104	        extra.write_bytes(b"x")
   105	        req = self.request()
   106	        req["files"].append({"role": "overlay", "path": str(extra)})
   107	        res = self.run_action(req, execute=True)
   108	        self.assertFalse(res["decision"]["allowed"])
   109	
   110	    def test_changed_recipient_voids_a_send_approval(self):
   111	        req = self.send_request()
   112	        env, _c, _s = self.approved(req, "send")
   113	        self.assertTrue(self.authorize(env).allowed)
   114	        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
   115	        res = self.run_action(new, "send", execute=True)
   116	        self.assertFalse(res["decision"]["allowed"])
   117	        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
   118	        self.assertEqual(self.writes("send"), 0)
   119	
   120	    def test_fewer_recipients_also_voids(self):
   121	        req = self.send_request()
   122	        self.approved(req, "send")
   123	        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
   124	        self.assertFalse(res["decision"]["allowed"])
   125	        self.assertEqual(self.writes("send"), 0)
   126	
   127	    def test_commitment_change_voids_a_send_approval(self):
   128	        req = self.send_request()
   129	        self.approved(req, "send")
   130	        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
   131	        self.assertFalse(res["decision"]["allowed"])
   132	
   133	
   134	class VersionTwo(GateCase):
   135	    def test_registering_v2_voids_the_v1_approval(self):
   136	        env1, _c1, _s1 = self.approved()
   137	        self.assertTrue(self.authorize(env1).allowed)
   138	        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
   139	        env2 = self.env(req2)
   140	        self.register(env2)
   141	        d = self.authorize(env1)
   142	        self.assertFalse(d.allowed)
   143	        text = " ".join(d.reasons)
   144	        self.assertIn("old version", text)
   145	        self.assertIn("payload.caption", text)
   146	        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
   147	        self.assertEqual(statuses, {"void"})
   148	
   149	    def test_v1_approval_does_not_authorize_v2(self):
   150	        env1, _c1, _s1 = self.approved()
   151	        env2 = self.env(self.request(payload={"caption": "v2"}))
   152	        self.register(env2)
   153	        d = self.authorize(env2)
   154	        self.assertFalse(d.allowed)
   155	        self.assertIn("no person has approved", " ".join(d.reasons))
   156	        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
   157	        self.assertFalse(res["decision"]["allowed"])
   158	        self.assertEqual(self.writes("handoff"), 0)
   159	
   160	    def test_v1_short_in_the_v2_thread_is_refused(self):
   161	        env1, card1, sh1 = self.approved()
   162	        env2 = self.env(self.request(payload={"caption": "v2"}))
   163	        card2 = self.register(env2)
   164	        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
   165	        self.assertEqual(r["status"], "refused")
   166	        self.assertIn("old version", r["reason"])
   167	
   168	    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
   169	        env1 = self.env()
   170	        card1 = self.register(env1)
   171	        env2 = self.env(self.request(payload={"caption": "v2"}))
   172	        self.register(env2)
   173	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
   174	        self.assertEqual(r["status"], "refused")
   175	        self.assertIn("old version", r["reason"])
   176	
   177	    def test_v2_short_in_the_v1_thread_is_refused(self):
   178	        env1 = self.env()
   179	        card1 = self.register(env1)
   180	        env2 = self.env(self.request(payload={"caption": "v2"}))
   181	        self.register(env2)
   182	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
   183	        self.assertEqual(r["status"], "refused")
   184	
   185	    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
   186	        env1, _c, _s = self.approved()
   187	        env2 = self.env(self.request(payload={"caption": "v2"}))
   188	        self.register(env2)
   189	        env1b = self.env()                     # same bytes as v1 again
   190	        self.register(env1b)
   191	        d = self.authorize(env1b)
   192	        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived
   193	
   194	    def test_reject_voids_every_approval_of_that_digest(self):
   195	        env, card, sh = self.approved()
   196	        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
   197	        self.assertEqual(r["status"], "recorded")
   198	        self.assertFalse(self.authorize(env).allowed)
     1	"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import timedelta
     6	
     7	from gate import carriers, envelope as E, identity, ledger
     8	from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase
     9	
    10	
    11	class BotAndStrangerRefused(GateCase):
    12	    def setUp(self):
    13	        super().setUp()
    14	        self.envelope = self.env()
    15	        self.card = self.register(self.envelope)
    16	        self.sh = E.short(E.digest(self.envelope))
    17	
    18	    def refused(self, message: dict, needle: str | None = None) -> dict:
    19	        r = self.decide(self.card, message)
    20	        self.assertEqual(r["status"], "refused", r)
    21	        if needle:
    22	            self.assertIn(needle, r["reason"])
    23	        self.assertFalse(self.authorize(self.envelope).allowed)
    24	        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
    25	        return r
    26	
    27	    def msg(self, **extra):
    28	        return self.reply(self.card, f"approve {self.sh}", **extra)
    29	
    30	    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
    31	        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")
    32	
    33	    def test_message_with_app_id_is_refused(self):
    34	        self.refused(self.msg(app_id="A0123"), "bot-authored")
    35	
    36	    def test_message_with_bot_profile_is_refused(self):
    37	        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")
    38	
    39	    def test_the_bots_own_user_id_is_refused(self):
    40	        self.refused(self.msg(user=BOT_USER), "bot user")
    41	
    42	    def test_bot_message_subtype_is_refused(self):
    43	        self.refused(self.msg(subtype="bot_message"), "subtype")
    44	
    45	    def test_any_subtype_is_refused(self):
    46	        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
    47	            with self.subTest(subtype=sub):
    48	                self.refused(self.msg(subtype=sub), "subtype")
    49	
    50	    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
    51	        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
    52	        self.assertEqual(r["status"], "recorded")
    53	
    54	    def test_edited_reply_is_refused(self):
    55	        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")
    56	
    57	    def test_unknown_user_is_refused(self):
    58	        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")
    59	
    60	    def test_message_without_user_is_refused(self):
    61	        m = self.msg()
    62	        del m["user"]
    63	        self.refused(m, "no user")
    64	
    65	    def test_bot_reply_is_audited_as_a_refusal(self):
    66	        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
    67	        rows = ledger.audit_rows(self.store, True, "approval.refused")
    68	        self.assertEqual(len(rows), 1)
    69	        self.assertIn("bot-authored", rows[0]["detail"]["reason"])
    70	
    71	    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
    72	        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
    73	        r = self.decide(self.card, m)
    74	        self.assertEqual(r["status"], "refused")
    75	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    76	
    77	    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
    78	        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
    79	        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
    80	        self.refused(self.msg(bot_id="B1"))
    81	        ok = self.decide(self.card, self.msg())
    82	        self.assertEqual(ok["status"], "recorded")
    83	
    84	
    85	class GrammarAndCarriers(GateCase):
    86	    def setUp(self):
    87	        super().setUp()
    88	        self.envelope = self.env()
    89	        self.card = self.register(self.envelope)
    90	        self.sh = E.short(E.digest(self.envelope))
     1	"""Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import json
     6	import shutil
     7	import tempfile
     8	import time
     9	import unittest
    10	from datetime import datetime, timedelta, timezone
    11	from pathlib import Path
    12	
    13	from _lib import paths
    14	from _lib.data import Store
    15	from gate import actions, core, envelope as E, identity, ledger, sinks
    16	
    17	REAL = paths.DEFAULT_ROOT
    18	CHANNEL = "C0CGC45FS2E"
    19	DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"
    20	
    21	
    22	def iso(dt: datetime) -> str:
    23	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    24	
    25	
    26	def now() -> datetime:
    27	    return datetime.now(timezone.utc)
    28	
    29	
    30	def slack_ts(dt: datetime, n: int = 0) -> str:
    31	    return f"{dt.timestamp():.0f}.{n:06d}"
    32	
    33	
    34	class GateCase(unittest.TestCase):
    35	    """Each test gets an empty engine root with the real budget.json and a people.json that has test Slack IDs."""
    36	
    37	    def setUp(self) -> None:
    38	        self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
    39	        self.addCleanup(self._tmp.cleanup)
    40	        self.root = Path(self._tmp.name).resolve()
    41	        (self.root / "02-stack").mkdir()
    42	        (self.root / "05-brand").mkdir()
    43	        shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
    44	        self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
    45	        for p in self.people["people"]:
    46	            if p["id"] == "alex":
    47	                p["slack_user_id"] = ALEX
    48	            if p["id"] == "meagan":
    49	                p["slack_user_id"] = MEAGAN
    50	        self.write_people()
    51	        self.store = Store(self.root)
    52	        self.store.ensure_files()
    53	        self.media = self.root / "media"
    54	        self.media.mkdir()
    55	        (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
    56	        (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
    57	        self.t0 = now()
    58	        self.card_n = 0
    59	
    60	    # ---- files ----
    61	    def write_people(self) -> None:
    62	        (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")
    63	
    64	    def load_people(self) -> dict:
    65	        return identity.load(self.root)
    66	
    67	    def request(self, **over) -> dict:
    68	        req = {
    69	            "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
    70	            "audience": "public", "destination": "instagram:@zsagent",
    71	            "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
    72	                        "music_label": "none", "url": "https://example.test/day1"},
    73	            "files": [{"role": "video", "path": str(self.media / "video.mp4")},
    74	                      {"role": "cover", "path": str(self.media / "cover.png")}],
    75	            "recipients": [],
    76	            "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
    77	        }
    78	        for k, v in over.items():
    79	            if k == "payload":
    80	                req["payload"] = {**req["payload"], **v}
    81	            else:
    82	                req[k] = v
    83	        return copy.deepcopy(req)
    84	
    85	    def send_request(self, **over) -> dict:
    86	        base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
    87	                    audience="warm list", destination="mail:warm-list-1",
    88	                    payload={"caption": None, "commitment": "Reply to book a call"},
    89	                    files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
    90	                    recipients=["ref:warm-1", "ref:warm-2"])
    91	        (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
    92	        base["payload"] = {"commitment": "Reply to book a call"}
    93	        base.update(over)
    94	        return self.request(**base)
    95	
    96	    # ---- registry and cards ----
    97	    def env(self, req: dict | None = None, action: str = "handoff") -> dict:
    98	        return E.build(req or self.request(), action=action)
    99	
   100	    def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
   101	        """Register the envelope and bind a review card. Returns the card ts."""
   102	        d = E.digest(env)
   103	        ledger.register(self.store, env, rehearsal=rehearsal)
   104	        self.card_n += 1
   105	        ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
   106	        if card:
   107	            ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
   108	        return ts
   109	
   110	    def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
   111	        at = at or (self.t0 - timedelta(minutes=10))
   112	        msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
   113	        msg.update(extra)
   114	        return msg
   115	
   116	    def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
   117	               thread_ts: str | None = None, now_: datetime | None = None) -> dict:
   118	        return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
   119	                                      channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
   120	                                      now=now_ or self.t0)
   121	
   122	    def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
   123	                 at: datetime | None = None) -> tuple[dict, str, str]:
   124	        """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
   125	        env = self.env(req, action)
   126	        card = self.register(env)
   127	        sh = E.short(E.digest(env))
   128	        r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
   129	        self.assertEqual(r["status"], "recorded", r)
   130	        return env, card, sh
   131	
   132	    def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
   133	        return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
   134	                              consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)
   135	
   136	    def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
   137	        kw.setdefault("rehearsal", True)
   138	        kw.setdefault("now", self.t0)
   139	        return actions.run(self.store, req, action=action, people=self.load_people(), **kw)
   140	
   141	    def writes(self, kind: str, rehearsal: bool = True) -> int:
   142	        return sinks.count(self.store, kind, rehearsal=rehearsal)
   143	
   144	    def decisions(self, rehearsal: bool = True) -> list[dict]:
   145	        return ledger.audit_rows(self.store, rehearsal, "gate.decision")
     1	"""pytest setup for the gate tests: put 03-pipelines and this folder on sys.path, keep the engine root clean."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import sys
     6	from pathlib import Path
     7	
     8	HERE = Path(__file__).resolve().parent
     9	ENGINE = HERE.parents[1]
    10	for p in (ENGINE / "03-pipelines", HERE):
    11	    if str(p) not in sys.path:
    12	        sys.path.insert(0, str(p))
    13	
    14	os.environ.pop("ZS_ENGINE_ROOT", None)
   170	    from gate import envelope as E, spend as S
   171	    store = _store()
   172	    req = S.request_for_approval(a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id)
   173	    try:
   174	        env = E.build(req, action="spend")
   175	    except E.EnvelopeError as exc:
   176	        _out({"registered": False, "error": str(exc)})
   177	        return 1
   178	    return _register_env(store, env, a)
   179	
   180	
   181	# ---- scan, carrier -----------------------------------------------------------------------------
   182	def scan_cmd(a) -> int:
   183	    from gate import scan as SC
   184	    rep = SC.scan(Path(a.root) if a.root else None)
   185	    _out(rep)
   186	    return 0 if rep["ok"] and rep["complete"] else 1
   187	
   188	
   189	def carrier_cmd(a) -> int:
   190	    from gate import carrier_probe
   191	    return carrier_probe.run(a)
   192	
   193	
   194	def register(parser) -> None:
   195	    sub = parser.add_subparsers(dest="gate_cmd", metavar="<gate command>")
   196	
   197	    def flags(p):
   198	        p.add_argument("--rehearsal", action="store_true",
   199	                       help="use the rehearsal store (never contacts Slack or a vendor)")
   200	        return p
   201	
   202	    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
   203	    p.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
   204	    p.add_argument("--action", required=True, choices=["handoff", "send"])
   205	    p.add_argument("--base", help="folder that relative file paths in the request resolve against")
03-pipelines/gate/cli.py:15:def _store():
03-pipelines/gate/cli.py:16:    from _lib.data import default_store
03-pipelines/gate/cli.py:17:    return default_store()
03-pipelines/gate/cli.py:27:    store = _store()
03-pipelines/gate/cli.py:80:    store = _store()
03-pipelines/gate/cli.py:117:    store = _store()
03-pipelines/gate/cli.py:128:    store = _store()
03-pipelines/gate/cli.py:141:def status(a) -> int:
03-pipelines/gate/cli.py:142:    from gate import ledger, sinks
03-pipelines/gate/cli.py:143:    store = _store()
03-pipelines/gate/cli.py:155:          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
03-pipelines/gate/cli.py:162:    store = _store()
03-pipelines/gate/cli.py:171:    store = _store()
03-pipelines/_lib/data.py:81:    def __init__(self) -> None:
03-pipelines/_lib/data.py:89:    def __init__(self, root: str | Path | None = None):
03-pipelines/_lib/data.py:399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:478:def default_store() -> Store:
03-pipelines/_lib/data.py:487:    return default_store().append(table, row, **kw)
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:
03-pipelines/_lib/data.py:491:    return default_store().read(table, **kw)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/envelope.py | sed -n '1,260p'; nl -ba 03-pipelines/_lib/data.py | sed -n '85,150p'; nl -ba 03-pipelines/_lib/data.py | sed -n '385,430p'; nl -ba 03-pipelines/cut/sensitive.py | sed -n '90,220p'; nl -ba 03-pipelines/verify/runner.py | sed -n '18,118p'; rg -n 'HG[1-4]|CODE|inert|temp|side effect|redactions|byte' 01-plan/SPEC.md | head -70" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The approval envelope and its digest (SPEC 4.2 rule 3).
     2	
     3	An approval binds to the SHA-256 of the canonical UTF-8 JSON of one envelope:
     4	
     5	    schema, action, gate, target_ref, surface, account, audience, destination,
     6	    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
     7	    files (role, sha256, bytes; sorted by sha256), recipients (sorted), window
     8	
     9	Files are re-hashed from disk every time an envelope is built, so a changed media byte gives a new
    10	digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
    11	hash a caller supplies.
    12	"""
    13	from __future__ import annotations
    14	
    15	import math
    16	import re
    17	from datetime import datetime, timezone
    18	from pathlib import Path
    19	from typing import Any
    20	
    21	from _lib.hashing import canonical_json, sha256_bytes, sha256_file
    22	
    23	SCHEMA = "zs-gate-envelope/1"
    24	SHORT_LEN = 12
    25	HEX64 = re.compile(r"^[0-9a-f]{64}$")
    26	ACTION_GATE = {"handoff": "post", "send": "send", "spend": "spend"}
    27	REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")
    28	
    29	
    30	class EnvelopeError(ValueError):
    31	    """The request cannot be turned into a bindable envelope. The gate refuses it."""
    32	
    33	
    34	def utc(value: Any, name: str) -> str:
    35	    """Normalise an ISO 8601 timestamp that carries a zone to UTC with a Z suffix."""
    36	    if not isinstance(value, str):
    37	        raise EnvelopeError(f"{name} must be an ISO 8601 string")
    38	    try:
    39	        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    40	    except ValueError as exc:
    41	        raise EnvelopeError(f"{name} is not an ISO 8601 timestamp: {value!r}") from exc
    42	    if dt.tzinfo is None:
    43	        raise EnvelopeError(f"{name} needs a time zone (end it with Z or +hh:mm): {value!r}")
    44	    dt = dt.astimezone(timezone.utc)
    45	    # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
    46	    spec = "microseconds" if dt.microsecond else "seconds"
    47	    return dt.isoformat(timespec=spec).replace("+00:00", "Z")
    48	
    49	
    50	def parse_ts(value: str) -> datetime:
    51	    return datetime.fromisoformat(value.replace("Z", "+00:00"))
    52	
    53	
    54	def _check_json(obj: Any, where: str) -> None:
    55	    """Only plain JSON values: no NaN, no non-string keys, nothing that canonicalises ambiguously."""
    56	    if isinstance(obj, dict):
    57	        for k, v in obj.items():
    58	            if not isinstance(k, str):
    59	                raise EnvelopeError(f"{where}: object keys must be strings")
    60	            _check_json(v, f"{where}.{k}")
    61	    elif isinstance(obj, list):
    62	        for i, v in enumerate(obj):
    63	            _check_json(v, f"{where}[{i}]")
    64	    elif isinstance(obj, float):
    65	        if not math.isfinite(obj):
    66	            raise EnvelopeError(f"{where}: number is not finite")
    67	    elif obj is None or isinstance(obj, (str, int, bool)):
    68	        return
    69	    else:
    70	        raise EnvelopeError(f"{where}: {type(obj).__name__} is not a JSON value")
    71	
    72	
    73	def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    74	    out: list[dict] = []
    75	    for i, f in enumerate(files or []):
    76	        if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
    77	            raise EnvelopeError(f"files[{i}] needs a path")
    78	        role = f.get("role")
    79	        if not isinstance(role, str) or not role:
    80	            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
    81	        p = Path(f["path"])
    82	        if not p.is_absolute() and base is not None:
    83	            p = base / p
    84	        if not p.is_file():
    85	            raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
    86	        out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    87	    return sorted(out, key=lambda x: (x["sha256"], x["role"]))
    88	
    89	
    90	def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    91	    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    92	    if action not in ACTION_GATE:
    93	        raise EnvelopeError(f"unknown action {action!r}")
    94	    if not isinstance(request, dict):
    95	        raise EnvelopeError("request must be a JSON object")
    96	    for k in REQUIRED:
    97	        if request.get(k) in (None, ""):
    98	            raise EnvelopeError(f"request is missing {k!r}")
    99	    if request["gate"] != ACTION_GATE[action]:
   100	        raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
   101	    for k in ("target_ref", "surface", "account", "audience", "destination"):
   102	        if not isinstance(request[k], str) or not request[k].strip():
   103	            raise EnvelopeError(f"{k} must be a non-empty string")
   104	    if not isinstance(request["payload"], dict):
   105	        raise EnvelopeError("payload must be an object")
   106	    _check_json(request["payload"], "payload")
   107	    win = request["window"]
   108	    if not isinstance(win, dict):
   109	        raise EnvelopeError("window must be {not_before, not_after}")
   110	    nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
   111	    if parse_ts(na) <= parse_ts(nb):
   112	        raise EnvelopeError("window.not_after must be after window.not_before")
   113	    recipients = request.get("recipients") or []
   114	    if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
   115	        raise EnvelopeError("recipients must be a list of reference strings")
   116	    if action == "send" and not recipients:
   117	        raise EnvelopeError("a send names its recipients (references, never addresses)")
   118	    files = hash_files(request.get("files") or [], base)
   119	    if action in ("handoff", "send") and not files:
   120	        raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
   121	    return {
   122	        "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
   123	        "surface": request["surface"], "account": request["account"], "audience": request["audience"],
   124	        "destination": request["destination"], "payload": request["payload"], "files": files,
   125	        "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
   126	    }
   127	
   128	
   129	def digest(envelope: dict) -> str:
   130	    """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
   131	    return sha256_bytes(canonical_json(envelope))
   132	
   133	
   134	def short(d: str) -> str:
   135	    return d[:SHORT_LEN]
   136	
   137	
   138	def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
   139	    if isinstance(obj, dict):
   140	        out: dict[str, Any] = {}
   141	        for k, v in obj.items():
   142	            out.update(_flatten(v, f"{prefix}.{k}" if prefix else k))
   143	        return out or {prefix: {}}
   144	    if isinstance(obj, list):
   145	        out = {}
   146	        for i, v in enumerate(obj):
   147	            out.update(_flatten(v, f"{prefix}[{i}]"))
   148	        return out or {prefix: []}
   149	    return {prefix: obj}
   150	
   151	
   152	def changed_fields(old: dict, new: dict) -> list[str]:
   153	    """Dotted paths that differ between two envelopes (for a refusal message; never a hash)."""
   154	    a, b = _flatten(old), _flatten(new)
   155	    return sorted(k for k in set(a) | set(b) if a.get(k, "<absent>") != b.get(k, "<absent>"))
   156	
   157	
   158	def card_text(env: dict, full_digest: str) -> str:
   159	    """What a person reads before replying `approve <12 hex>`. Every bound value that matters is shown."""
   160	    p = env["payload"]
   161	    lines = [
   162	        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
   163	        f"target: {env['target_ref']}",
   164	        f"surface: {env['surface']}   account: {env['account']}   audience: {env['audience']}",
   165	        f"destination: {env['destination']}",
   166	        f"window: {env['window']['not_before']} to {env['window']['not_after']}",
   167	    ]
   168	    # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
   169	    first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
   170	    for key in first + sorted(k for k in p if k not in first):
   171	        val = p[key] if isinstance(p[key], str) else canonical_json(p[key]).decode()
   172	        lines.append(f"{key}: {val}")
   173	    if env["recipients"]:
   174	        lines.append(f"recipients ({len(env['recipients'])}): " + ", ".join(env["recipients"]))
   175	    for f in env["files"]:
   176	        lines.append(f"file {f['role']}: sha256 {f['sha256'][:12]}  {f['bytes']} bytes")
   177	    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
   178	    lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
   179	    return "\n".join(lines)
    85	        self.idem: dict[str, dict] = {}
    86	
    87	
    88	class Store:
    89	    def __init__(self, root: str | Path | None = None):
    90	        self.root = Path(root).resolve() if root else paths.engine_root()
    91	        self.dir = paths.data_dir(self.root)
    92	        self.rehearsal_dir = self.dir / "_rehearsal"
    93	        self.quarantine_dir = self.dir / "_quarantine"
    94	        self.lock_path = self.dir / ".writer.lock"
    95	        self._indexes: dict[str, _Index] = {}
    96	        self._lock_depth = 0
    97	        self._lock_fd: int | None = None
    98	
    99	    # ---- paths ----------------------------------------------------------------------------
   100	    def table_path(self, table: str, rehearsal: bool = False) -> Path:
   101	        if table not in schema.TABLES:
   102	            raise KeyError(f"unknown table {table!r}")
   103	        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
   104	
   105	    def ensure_files(self) -> None:
   106	        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
   107	        self.dir.mkdir(parents=True, exist_ok=True)
   108	        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
   109	        with self.writer_lock():
   110	            for t in schema.TABLE_NAMES:
   111	                p = self.table_path(t)
   112	                if not p.exists():
   113	                    p.touch()
   114	
   115	    # ---- the one writer lock --------------------------------------------------------------
   116	    @contextmanager
   117	    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
   118	        if self._lock_depth:                       # re-entrant inside one process
   119	            self._lock_depth += 1
   120	            try:
   121	                yield
   122	            finally:
   123	                self._lock_depth -= 1
   124	            return
   125	        self.dir.mkdir(parents=True, exist_ok=True)
   126	        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
   127	        deadline = time.monotonic() + timeout
   128	        try:
   129	            while True:
   130	                try:
   131	                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
   132	                    break
   133	                except BlockingIOError:
   134	                    if time.monotonic() > deadline:
   135	                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
   136	                    time.sleep(0.005)
   137	            self._lock_fd, self._lock_depth = fd, 1
   138	            try:
   139	                yield
   140	            finally:
   141	                self._lock_depth, self._lock_fd = 0, None
   142	                fcntl.flock(fd, fcntl.LOCK_UN)
   143	        finally:
   144	            os.close(fd)
   145	
   146	    # ---- quarantine -----------------------------------------------------------------------
   147	    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
   148	        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
   149	        entry = {
   150	            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
   385	            errs = schema.validate(table, row) or self._placement_errors(row, path)
   386	            if errs:
   387	                yield n, None, "; ".join(errs)
   388	                continue
   389	            yield n, row, None
   390	
   391	    def _placement_errors(self, row: dict, path: Path) -> list[str]:
   392	        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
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
   427	    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
   428	        path = self.table_path(table, rehearsal)
   429	        bad: list[tuple[int, str]] = []
   430	        rows = 0
    90	    for kind, pat in EXTRA:
    91	        for m in pat.finditer(text):
    92	            s = m.group(0)
    93	            out.append((kind, f"{s[:4]}...[{len(s)} chars]"))
    94	    return out
    95	
    96	
    97	def scan(video: Path, work: Path, *, use_jev: bool = True, handle=None, runner=None, masks: list[dict] | None = None,
    98	         dense: list[tuple[float, float]] | None = None) -> dict:
    99	    """Scan one video. `masks` (from an earlier pass) are recorded as the reason a repeat scan is clean. `dense` is a list of
   100	    (t0, t1) windows that are also scanned at 10 fps (the rescan around masks)."""
   101	    work.mkdir(parents=True, exist_ok=True)
   102	    frames = extract_frames(video, work / "scan-frames")
   103	    dframes: list[tuple[float, Path]] = []
   104	    for k, (a, b) in enumerate(dense or []):
   105	        dframes += extract_window(video, work / f"dense-{k}", a, b)
   106	    hits: list[dict] = []
   107	    review: list[dict] = []
   108	    ocr_failed: list[float] = []
   109	
   110	    def one(item):
   111	        t, png, dt = item
   112	        res = []
   113	        try:
   114	            lines = ocr_lines(png, work)
   115	        except cm.CutError:
   116	            ocr_failed.append(t)
   117	            return res
   118	        for ln in lines:
   119	            for kind, prev in line_hits(ln["text"]):
   120	                res.append({"t": round(t, 2), "kind": kind, "source": "ocr", "preview": prev, "bbox": ln["bbox"], "dt": dt})
   121	        return res
   122	
   123	    with cf.ThreadPoolExecutor(max_workers=4) as ex:
   124	        for r in ex.map(one, [(t, p, 1.0 / FPS) for t, p in frames] + [(t, p, 1.0 / DENSE_FPS) for t, p in dframes]):
   125	            hits += r
   126	    jev_frames, jev_ok, jev_note, ps = 0, not use_jev, "not asked" if not use_jev else "", []
   127	    jev_expected = len(frames[::JEV_EVERY]) if use_jev else 0
   128	    if use_jev:
   129	        sample = frames[::JEV_EVERY]
   130	
   131	        def ask_one(item):
   132	            t, png = item
   133	            small = jev.prep_image(png, work / f"jev-{t:05.1f}.png")
   134	            ref = f"frame-{int(t * 10):04d}"
   135	            doc = jev.ask({"img": ref}, {"secret": jev.yes_no(JEV_Q)}, {ref: small}, step="sensitive-scan",
   136	                          handle=handle, runner=runner)
   137	            small.unlink(missing_ok=True)
   138	            return t, jev.probability(doc, "secret")
   139	
   140	        try:
   141	            with cf.ThreadPoolExecutor(max_workers=3) as ex:
   142	                ps = list(ex.map(ask_one, sample))
   143	            jev_frames, jev_ok = len(ps), True
   144	            jev_note = f"{len(ps)} frames, highest p(secret) {max((p for _, p in ps), default=0):.2f}"
   145	        except jev.JevUnavailable as exc:
   146	            jev_ok, jev_note = False, f"Jev unavailable, OCR and patterns only: {str(exc)[:120]}"
   147	        for t, p in ps:
   148	            if p >= JEV_YES and not any(abs(h["t"] - t) <= 0.5 for h in hits):
   149	                hits.append({"t": round(t, 2), "kind": "jev_image", "source": "jev", "preview": f"p={p:.2f}", "bbox": None})
   150	            elif 0.5 <= p < JEV_YES:
   151	                review.append({"t": round(t, 2), "p": round(p, 2), "note": "Jev leans yes; a person looks at this frame"})
   152	    for h in hits:
   153	        h["status"] = "unmasked"
   154	    shutil.rmtree(work / "scan-frames", ignore_errors=True)
   155	    for k in range(len(dense or [])):
   156	        shutil.rmtree(work / f"dense-{k}", ignore_errors=True)
   157	    dur = cm.duration(video)
   158	    ft = {t for t, _ in frames}
   159	    base_failed = [t for t in ocr_failed if t in ft]
   160	    return {"schema": "redactions-v1", "video": video.name, "video_sha256": sha256_file(video), "duration_s": round(dur, 3), "fps": FPS,
   161	            "frames": len(frames), "frames_expected": int(dur * FPS), "ocr_frames": len(frames) - len(base_failed),
   162	            "dense_frames": len(dframes), "jev_frames": jev_frames, "jev_expected": jev_expected, "jev_ok": jev_ok, "jev_note": jev_note,
   163	            "jev_p": {f"{t:.1f}": round(p, 3) for t, p in ps},
   164	            "hits": hits, "review": review, "masks": masks or [], "pending_masks": mask_plan(hits),
   165	            "unmasked_hits": len(hits), "masked_hits": 0}
   166	
   167	
   168	def mask_plan(hits: list[dict], pad: int = 14) -> list[dict]:
   169	    """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
   170	    plan: list[dict] = []
   171	    for h in hits:
   172	        if not h["bbox"]:
   173	            continue
   174	        x0, y0, x1, y1 = h["bbox"]
   175	        pt = h.get("dt", 1.0 / FPS) + 0.04       # the text can start or end anywhere between two samples
   176	        plan.append({"t0": round(max(0.0, h["t"] - pt), 2), "t1": round(h["t"] + pt, 2), "box": [max(0, x0 - pad), max(0, y0 - pad),
   177	                                                                                                       x1 + pad, y1 + pad], "kind": h["kind"]})
   178	    # One mask per stretch of sensitive text. OCR flickers (a frame in the middle of a 3 s stretch can read badly, found in the
   179	    # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
   180	    # mask with the union box over the whole stretch.
   181	    merged: list[dict] = []
   182	    for m in sorted(plan, key=lambda m: (m["t0"], m["box"][1])):
   183	        for prev in merged:
   184	            y_overlap = min(prev["box"][3], m["box"][3]) - max(prev["box"][1], m["box"][1])
   185	            x_overlap = min(prev["box"][2], m["box"][2]) - max(prev["box"][0], m["box"][0])
   186	            if m["t0"] <= prev["t1"] + MERGE_GAP and y_overlap > 0.5 * min(prev["box"][3] - prev["box"][1], m["box"][3] - m["box"][1]) \
   187	                    and x_overlap > 0:
   188	                prev["t1"] = max(prev["t1"], m["t1"])
   189	                prev["box"] = [min(prev["box"][0], m["box"][0]), min(prev["box"][1], m["box"][1]),
   190	                               max(prev["box"][2], m["box"][2]), max(prev["box"][3], m["box"][3])]
   191	                break
   192	        else:
   193	            merged.append(dict(m))
   194	    for m in merged:
   195	        m["box"] = [m["box"][0], m["box"][1], min(m["box"][2], FRAME_W), m["box"][3]]
   196	    return merged
   197	
   198	
   199	def apply_masks(src: Path, dst: Path, masks: list[dict], *, keep_audio: bool = False) -> Path:
   200	    """Fill each box over the footage for its time range (ffmpeg drawbox). The masks are the proof a hit was dealt with."""
   201	    if not masks:
   202	        shutil.copyfile(src, dst)
   203	        return dst
   204	    chain = ",".join(f"drawbox=x={m['box'][0]}:y={m['box'][1]}:w={m['box'][2] - m['box'][0]}:h={m['box'][3] - m['box'][1]}:"
   205	                     f"color=black:t=fill:enable='between(t,{m['t0']},{m['t1']})'" for m in masks)
   206	    cm.ffmpeg(["-i", str(src), "-vf", chain, "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p",
   207	               *(["-c:a", "copy"] if keep_audio else ["-an"]), str(dst)],
   208	              timeout=1800)
   209	    return dst
   210	
   211	
   212	def dense_windows(masks: list[dict], margin: float = 0.5) -> list[tuple[float, float]]:
   213	    """Windows to rescan at 10 fps: each mask and a margin each side, merged where they touch."""
   214	    out: list[list[float]] = []
   215	    for a, b in sorted((max(0.0, m["t0"] - margin), m["t1"] + margin) for m in masks):
   216	        if out and a <= out[-1][1]:
   217	            out[-1][1] = max(out[-1][1], b)
   218	        else:
   219	            out.append([a, b])
   220	    return [(a, b) for a, b in out]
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
18:2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
123:**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
175:| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
231:10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
246:**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
295:| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |
305:7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
319:1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
321:3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
335:- Gate CODE: the builder cannot change a check without a Sol review record. A changed check with no record scores 0.
346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
473:| 19 | The builder games the rubric | Checks are code under gate CODE. Astra audits evidence, not the scorecard. |
488:$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
497:Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '1,48p'; nl -ba bin/engine.py | sed -n '1,230p'; nl -ba 03-pipelines/gate/sinks.py | sed -n '1,170p'; nl -ba 03-pipelines/gate/actions.py | sed -n '1,160p'; nl -ba 03-pipelines/gate/core.py | sed -n '258,320p'; rg -n 'https?://api\\.(anthropic|openai)\\.com' 03-pipelines bin -g '*.py' -g '"'!**/tests/**'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.
     2	
     3	Every command prints JSON (or plain lines for `pipelines list` and `test`) and returns an exit code:
     4	0 good, 1 a check failed, 2 bad input.
     5	"""
     6	from __future__ import annotations
     7	
     8	import argparse
     9	import ast
    10	import json
    11	import sys
    12	import unittest
    13	from pathlib import Path
    14	
    15	from . import assets as assets_mod
    16	from . import budget as budget_mod
    17	from . import db as db_mod
    18	from . import manifest as manifest_mod
    19	from . import models as models_mod
    20	from . import paths, runlog, schema, secrets_scan
    21	from .atomic import atomic_write_json
    22	from .data import Store
    23	from .schema import ValidationError
    24	
    25	BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")
    26	
    27	
    28	def _out(obj) -> None:
    29	    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=str))
    30	
    31	
    32	def _store() -> Store:
    33	    return Store()
    34	
    35	
    36	# ---- db ----------------------------------------------------------------------------------------
    37	def _db_rebuild(a) -> int:
    38	    st = _store()
    39	    st.ensure_files()
    40	    rep = db_mod.rebuild(st)
    41	    eq, diffs = db_mod.verify(st)
    42	    rep["counts_equal"] = eq
    43	    rep["differences"] = diffs
    44	    rep["rows_live"] = sum(t["live"] for t in rep["tables"].values())
    45	    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
    46	    if a.quiet:
    47	        rep.pop("tables")
    48	    _out(rep)
     1	"""engine: the one command line of the marketing engine.
     2	
     3	Subcommands come from two places
     4	  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
     5	    pipelines, test);
     6	  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
     7	    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
     8	    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.
     9	
    10	The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
    11	pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
    12	"""
    13	from __future__ import annotations
    14	
    15	import argparse
    16	import ast
    17	import importlib.util
    18	import sys
    19	from pathlib import Path
    20	
    21	if sys.version_info < (3, 12):
    22	    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")
    23	
    24	ROOT = Path(__file__).resolve().parents[1]
    25	PIPELINES = ROOT / "03-pipelines"
    26	sys.path.insert(0, str(PIPELINES))
    27	
    28	from _lib import builtin_cli  # noqa: E402
    29	
    30	
    31	def discover() -> dict[str, dict]:
    32	    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    33	    found: dict[str, dict] = {}
    34	    if not PIPELINES.is_dir():
    35	        return found
    36	    for d in sorted(PIPELINES.iterdir()):
    37	        if not d.is_dir() or d.name.startswith(("_", ".")):
    38	            continue
    39	        cli = d / "cli.py"
    40	        summary = "(no cli.py yet)"
    41	        if cli.is_file():
    42	            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
    43	        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    44	    return found
    45	
    46	
    47	def _read_summary(cli: Path) -> str | None:
    48	    try:
    49	        tree = ast.parse(cli.read_text(encoding="utf-8"))
    50	    except (OSError, SyntaxError):
    51	        return None
    52	    for node in tree.body:
    53	        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
    54	            try:
    55	                v = ast.literal_eval(node.value)
    56	            except ValueError:
    57	                return None
    58	            return v if isinstance(v, str) else None
    59	    return None
    60	
    61	
    62	def _load(name: str, cli: Path):
    63	    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    64	    mod = importlib.util.module_from_spec(spec)
    65	    sys.path.insert(0, str(cli.parent))
    66	    spec.loader.exec_module(mod)
    67	    return mod
    68	
    69	
    70	def _no_cli(args: argparse.Namespace) -> int:
    71	    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    72	    return 2
    73	
    74	
    75	def build_parser(selected: str | None) -> argparse.ArgumentParser:
    76	    ap = argparse.ArgumentParser(
    77	        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
    78	        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
    79	               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    80	    ap.add_argument("--root", help="engine root (default: this checkout)")
    81	    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    82	    builtin_cli.register_all(sub)
    83	    pipes = discover()
    84	    for name, info in pipes.items():
    85	        if name in builtin_cli.BUILTIN_NAMES:
    86	            continue
    87	        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
    88	        p.set_defaults(func=_no_cli)
    89	        if selected == name and info["cli"] is not None:
    90	            mod = _load(name, info["cli"])
    91	            if not hasattr(mod, "register"):
    92	                raise SystemExit(f"{info['cli']} has no register(parser)")
    93	            mod.register(p)
    94	    return ap
    95	
    96	
    97	def main(argv: list[str] | None = None) -> int:
    98	    argv = list(sys.argv[1:] if argv is None else argv)
    99	    selected = next((a for a in argv if not a.startswith("-")), None)
   100	    if "--root" in argv:                          # `--root X` consumes its value
   101	        i = argv.index("--root")
   102	        rest = argv[:i] + argv[i + 2:]
   103	        selected = next((a for a in rest if not a.startswith("-")), None)
   104	        import os
   105	        os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
   106	    ap = build_parser(selected)
   107	    args = ap.parse_args(argv)
   108	    fn = getattr(args, "func", None)
   109	    if fn is None:
   110	        ap.print_help()
   111	        return 0
   112	    rc = fn(args)
   113	    return 0 if rc is None else int(rc)
   114	
   115	
   116	if __name__ == "__main__":
   117	    sys.exit(main())
     1	"""Inert sinks that count their writes (B1, B2).
     2	
     3	The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
     4	`handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
     5	receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
     6	and the call is counted so a test can assert the count is zero.
     7	
     8	Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
     9	from several processes add up and a test can count them without trusting an in-memory number.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import os
    15	import shutil
    16	import tempfile
    17	from pathlib import Path
    18	
    19	from _lib.data import Store, utc_now
    20	from _lib.hashing import sha256_file
    21	
    22	from . import envelope as env_mod, ledger
    23	
    24	REAL_KINDS = ("handoff", "send", "spend")
    25	TRIPWIRES = ("post", "client_write", "vendor_call")
    26	
    27	
    28	class SinkRefused(RuntimeError):
    29	    pass
    30	
    31	
    32	class Tripwire(RuntimeError):
    33	    pass
    34	
    35	
    36	def sink_dir(store: Store, rehearsal: bool) -> Path:
    37	    return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")
    38	
    39	
    40	def _append_line(path: Path, obj: dict) -> None:
    41	    path.parent.mkdir(parents=True, exist_ok=True)
    42	    line = (json.dumps(obj, sort_keys=True) + "\n").encode()
    43	    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    44	    try:
    45	        os.write(fd, line)
    46	        os.fsync(fd)
    47	    finally:
    48	        os.close(fd)
    49	
    50	
    51	def count(store: Store, kind: str, *, rehearsal: bool = False) -> int:
    52	    p = sink_dir(store, rehearsal) / f"{kind}.log"
    53	    if not p.exists():
    54	        return 0
    55	    return sum(1 for ln in p.read_text().splitlines() if ln.strip())
    56	
    57	
    58	def counts(store: Store, *, rehearsal: bool = False) -> dict[str, int]:
    59	    """Writes per sink (post, client_write and vendor_call are never written), plus blocked attempts."""
    60	    return {k: count(store, k, rehearsal=rehearsal) for k in REAL_KINDS + TRIPWIRES + ("refused", "blocked")}
    61	
    62	
    63	def trip(store: Store, kind: str, detail: str = "", *, rehearsal: bool = False) -> None:
    64	    """Called by any code that tries to post, write a client record or call a vendor. Always raises; the
    65	    attempt is logged to blocked.log and the sink's own write count stays zero."""
    66	    if kind not in TRIPWIRES:
    67	        raise ValueError(f"unknown tripwire {kind!r}")
    68	    _append_line(sink_dir(store, rehearsal) / "blocked.log", {"at": utc_now(), "kind": kind, "detail": detail})
    69	    raise Tripwire(f"{kind} is not available in this engine: it never posts, writes client records or calls a vendor")
    70	
    71	
    72	def _refuse(store: Store, kind: str, approval_id: str, why: str, rehearsal: bool) -> None:
    73	    _append_line(sink_dir(store, rehearsal) / "refused.log",
    74	                 {"at": utc_now(), "kind": kind, "approval_id": approval_id, "why": why})
    75	    raise SinkRefused(f"{kind} sink refused: {why}")
    76	
    77	
    78	def _receipt_ok(store: Store, kind: str, approval_id: str, digest: str, envelope: dict, rehearsal: bool) -> str | None:
    79	    """None when the ledger holds an allowed, consumed decision for exactly this action, approval, envelope and
    80	    destination, and nothing has been written for it yet."""
    81	    try:
    82	        if env_mod.digest(envelope) != digest:
    83	            return "the envelope does not hash to the digest that was approved"
    84	    except Exception as exc:
    85	        return f"the envelope cannot be hashed: {exc}"
    86	    if envelope.get("action") != kind or env_mod.ACTION_GATE.get(kind) != envelope.get("gate"):
    87	        return f"the envelope is a {envelope.get('action')!r} on gate {envelope.get('gate')!r}, not a {kind}"
    88	    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
    89	           if r["detail"].get("approval_id") == approval_id and r["detail"].get("digest") == digest
    90	           and r["detail"].get("allowed") and r["detail"].get("consumed") and r["detail"].get("action") == kind]
    91	    if not dec:
    92	        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
    93	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    94	    heads = [r for r in by_id.values() if ledger.root_id(by_id, r) == approval_id
    95	             and not any(x.get("supersedes") == r["id"] for x in by_id.values())]
    96	    if not heads or heads[0].get("status") != "consumed":
    97	        return "approval is not consumed in approvals"
    98	    h = heads[0]
    99	    if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
   100	            h.get("destination") != envelope.get("destination") or h.get("target_ref") != envelope.get("target_ref"):
   101	        return "the approval is bound to a different digest, gate, destination or target than this envelope"
   102	    reg = ledger.registration_for_digest(store, digest, rehearsal)
   103	    if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
   104	        return "the envelope is not the registered one"
   105	    if any(r["detail"].get("approval_id") == approval_id
   106	           for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
   107	        return "this approval already has a receipt"
   108	    return None
   109	
   110	
   111	def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
   112	          envelope: dict, rehearsal: bool = False) -> dict:
   113	    """Write one outbox item and count it. There is no way to skip the approval check. `files` is
   114	    [(role, path)]. Each file is copied into a staging folder first and the STAGED bytes are hashed against the
   115	    envelope; only then is the folder moved into place in one step, so a source that changes between the
   116	    check and the copy, or a copy that fails half way, can never leave approved-looking bytes behind."""
   117	    if kind not in REAL_KINDS:
   118	        raise ValueError(f"unknown sink {kind!r}")
   119	    with store.writer_lock():
   120	        problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
   121	        if problem:
   122	            _refuse(store, kind, approval_id, problem, rehearsal)
   123	        base = sink_dir(store, rehearsal) / kind
   124	        out = base / f"{digest[:12]}-{approval_id}"
   125	        if out.exists():
   126	            _refuse(store, kind, approval_id, "an outbox folder for this approval already exists", rehearsal)
   127	        base.mkdir(parents=True, exist_ok=True)
   128	        stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
   129	        try:
   130	            saved, staged_hashes = [], []
   131	            for role, p in files:
   132	                dest = stage / f"{role}-{Path(p).name}"
   133	                n = 0
   134	                while dest.exists():
   135	                    n += 1
   136	                    dest = stage / f"{role}-{n}-{Path(p).name}"
   137	                shutil.copyfile(p, dest)
   138	                h = sha256_file(dest)
   139	                staged_hashes.append((h, role))
   140	                saved.append({"role": role, "name": dest.name, "sha256": h})
   141	            want = sorted((f["sha256"], f["role"]) for f in envelope["files"])
   142	            if want != sorted(staged_hashes):
   143	                _refuse(store, kind, approval_id, "the copied bytes differ from the approved envelope", rehearsal)
   144	            (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
   145	            os.rename(stage, out)
   146	        except SinkRefused:
   147	            shutil.rmtree(stage, ignore_errors=True)
   148	            raise
   149	        except Exception as exc:
   150	            shutil.rmtree(stage, ignore_errors=True)
   151	            _refuse(store, kind, approval_id, f"copy failed, nothing was written: {exc}", rehearsal)
   152	        for f in saved:
   153	            f["path"] = str(out / f.pop("name"))
   154	        entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
   155	                 "out": str(out), "files": saved,
   156	                 "note": "inert sink: nothing was posted, sent or spent"}
   157	        _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
   158	        return entry
   159	
   160	
   161	def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
   162	                rehearsal: bool = False) -> dict:
   163	    """Counter line for a spend the gate allowed (the ledger row is the record; this proves one write)."""
   164	    entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
   165	    _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
   166	    return entry
     1	"""`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.
     2	
     3	Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
     4	  stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
     5	  -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
     6	  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).
     7	
     8	Dry run is the default: it runs every check, writes no sink and consumes nothing.
     9	"""
    10	from __future__ import annotations
    11	
    12	import shutil
    13	import tempfile
    14	from datetime import datetime
    15	from pathlib import Path
    16	
    17	from _lib.data import Store
    18	
    19	from . import core, envelope as env_mod, identity, ledger, sinks
    20	
    21	ACTIONS = {"handoff": "handoff", "send": "send"}
    22	
    23	
    24	def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    25	    """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    26	    req = dict(request)
    27	    out_files, pairs = [], []
    28	    for i, f in enumerate(request.get("files") or []):
    29	        if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
    30	            raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
    31	        src = Path(f["path"])
    32	        if not src.is_absolute() and base is not None:
    33	            src = base / src
    34	        if not src.is_file():
    35	            raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
    36	        dst = into / f"{i:02d}-{src.name}"
    37	        shutil.copyfile(src, dst)
    38	        out_files.append({"path": str(dst), "role": f["role"]})
    39	        pairs.append((f["role"], dst))
    40	    req["files"] = out_files
    41	    return req, pairs
    42	
    43	
    44	def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
    45	        rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
    46	        verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    47	    """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    48	    if action not in ACTIONS:
    49	        raise ValueError(f"unknown action {action!r}")
    50	    people = people or identity.load(store.root)
    51	    with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
    52	        try:
    53	            staged, pairs = stage(request, base, Path(tmp))
    54	            env = env_mod.build(staged, action=action)
    55	        except env_mod.EnvelopeError as exc:
    56	            dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
    57	            ledger.audit(store, "gate.decision", "gate", None,
    58	                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
    59	                         rehearsal=rehearsal)
    60	            return {"decision": dec.as_dict(), "receipt": None}
    61	        dest = destination if destination is not None else env["destination"]
    62	        with store.writer_lock():
    63	            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
    64	                         {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
    65	            dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
    66	                                 people=people, verifier=verifier, require_live=execute and not rehearsal)
    67	            receipt = None
    68	            if dec.allowed and execute:
    69	                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
    70	                                    envelope=env, rehearsal=rehearsal)
    71	                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
    72	                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
    73	                                    "target_ref": env["target_ref"], "destination": env["destination"],
    74	                                    "out": entry["out"], "inert": True},
    75	                                   rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
    76	                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
    77	                           "digest": dec.digest, "inert": True}
    78	        return {"decision": dec.as_dict(), "receipt": receipt}
03-pipelines/judge/routing.py:53:    """Lower-case host of a bare host name or a URL, so API.OPENAI.COM and https://api.openai.com/v1 both match."""

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 03-pipelines/verify/__init__.py; sed -n '120,140p' 03-pipelines/verify/checklib.py; nl -ba 08-audit/gate-tests/b4/test_b4_concurrency.py | sed -n '1,195p'; rg -n 'subprocess|run\\(|Popen|engine|spend|send|post' 08-audit/gate-tests/b4/_worker.py 08-audit/gate-tests/b4/test_b4_lifecycle.py 08-audit/gate-tests/b3/test_b3_carrier_result.py; rg -n 'excluded|scanner|history|HG[1-4]|redactions' 03-pipelines/verify/tests -g '*.py' | head -80; python3 -B -c 'import sys; print(sys.version)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
            *extra, *paths]
    c = ctx.sh(argv, timeout=900)
    m = re.search(r"(\d+) passed", c.out)
    f = re.search(r"(\d+) failed", c.out)
    n = int(m.group(1)) if m else 0
    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
    return (name, c.rc == 0 and n >= min_tests and not f,
            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")


def cmd_json(cmd):
    """The first JSON object in a command's output, or {}."""
    out = cmd.out
    i = out.find("{")
    if i < 0:
        return {}
    try:
        return json.loads(out[i:])
     1	"""B4: concurrent handoffs on one approval give at most one receipt."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import subprocess
     6	import sys
     7	from pathlib import Path
     8	
     9	from gate import ledger, sinks
    10	from gatelib import GateCase
    11	
    12	WORKER = Path(__file__).with_name("_worker.py")
    13	CALLERS = 8
    14	
    15	
    16	class ConcurrentUse(GateCase):
    17	    def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
    18	        rf = self.root / "request.json"
    19	        rf.write_text(json.dumps(req))
    20	        go = self.root / "go"
    21	        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
    22	                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
    23	                 for _ in range(n)]
    24	        go.write_text("go")
    25	        out = []
    26	        for p in procs:
    27	            so, se = p.communicate(timeout=120)
    28	            self.assertEqual(p.returncode, 0, se)
    29	            out.append(json.loads(so.strip().splitlines()[-1]))
    30	        return out
    31	
    32	    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
    33	        self.approved()
    34	        results = self.race(self.request(), "handoff")
    35	        self.assertEqual(sum(r["allowed"] for r in results), 1, results)
    36	        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    37	        self.assertEqual(self.writes("handoff"), 1)
    38	        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
    39	        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
    40	        losers = [r for r in results if not r["allowed"]]
    41	        self.assertEqual(len(losers), CALLERS - 1)
    42	        for r in losers:
    43	            self.assertIn("consumed", " ".join(r["reasons"]))
    44	
    45	    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
    46	        self.approved()
    47	        self.race(self.request(), "handoff")
    48	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
    49	        self.assertTrue(ok, msg)
    50	        self.assertEqual(ledger.cross_check(self.store, True), [])
    51	
    52	    def test_two_approvals_allow_at_most_two_receipts(self):
    53	        env, card, sh = self.approved()
    54	        from datetime import timedelta
    55	        from gatelib import ALEX
    56	        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
    57	        results = self.race(self.request(), "handoff")
    58	        self.assertEqual(sum(r["receipt"] for r in results), 2, results)
    59	        self.assertEqual(self.writes("handoff"), 2)
    60	
    61	    def test_concurrent_sends_give_exactly_one_receipt(self):
    62	        req = self.send_request()
    63	        self.approved(req, "send")
    64	        results = self.race(req, "send")
    65	        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    66	        self.assertEqual(self.writes("send"), 1)
    67	
    68	    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
    69	        self.approved()
    70	        first = self.run_action(self.request(), execute=True)
    71	        self.assertTrue(first["receipt"])
    72	        replay = self.race(self.request(), "handoff", n=3)
    73	        self.assertEqual(sum(r["receipt"] for r in replay), 0)
    74	        self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)
08-audit/gate-tests/b3/test_b3_carrier_result.py:17:        assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
08-audit/gate-tests/b3/test_b3_carrier_result.py:43:    def test_the_bot_cannot_post_files_or_look_up_users(self):
08-audit/gate-tests/b4/_worker.py:10:engine = Path(__file__).resolve().parents[3]
08-audit/gate-tests/b4/_worker.py:11:sys.path.insert(0, str(engine / "03-pipelines"))
08-audit/gate-tests/b4/_worker.py:21:res = actions.run(store, req, action=action, execute=True, rehearsal=True)
08-audit/gate-tests/b4/test_b4_lifecycle.py:165:    def test_gate_mismatch_post_approval_cannot_send(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:166:        """A post approval (Alex may give one) cannot authorize a send of the same bytes."""
08-audit/gate-tests/b4/test_b4_lifecycle.py:169:        send_req = self.send_request(files=req["files"])
08-audit/gate-tests/b4/test_b4_lifecycle.py:170:        res = self.run_action(send_req, "send", execute=True)
08-audit/gate-tests/b4/test_b4_lifecycle.py:172:        self.assertEqual(self.writes("send"), 0)
08-audit/gate-tests/b4/test_b4_lifecycle.py:177:            E.build(self.request(gate="send"), action="handoff")
03-pipelines/verify/tests/test_verify.py:91:        recs = dict(self.ok, HG2=rec(False, 0))
03-pipelines/verify/tests/test_verify.py:394:        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
03-pipelines/verify/tests/test_verify.py:397:        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:398:        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
03-pipelines/verify/tests/test_verify.py:404:        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:405:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/gate-tests/b3/test_b3_carrier_result.py; nl -ba 03-pipelines/gate/carrier_probe.py | sed -n '1,140p'; rg -n 'HUMAN|Gate B|B3|B4|sink' 01-plan/RUBRIC.md | head -40; nl -ba 03-pipelines/verify/vrubric.py | sed -n '1,120p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B3: the carrier test result is written to 08-audit/gate-tests/carrier.json and the gate matches what it found."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import unittest
     6	from pathlib import Path
     7	
     8	from _lib import paths
     9	from gate import identity
    10	
    11	CARRIER = paths.DEFAULT_ROOT / "08-audit" / "gate-tests" / "carrier.json"
    12	
    13	
    14	class CarrierResult(unittest.TestCase):
    15	    @classmethod
    16	    def setUpClass(cls):
    17	        assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
    18	        cls.res = json.loads(CARRIER.read_text())
    19	        cls.people = identity.load()
    20	
    21	    def test_the_file_answers_the_two_questions(self):
    22	        self.assertEqual(self.res["schema"], "zs-carrier-test/1")
    23	        self.assertIn("slack", self.res)
    24	        self.assertIn("plane_comment", self.res)
    25	        self.assertIn("carriers", self.res)
    26	        self.assertTrue(self.res["decision"])
    27	
    28	    def test_the_bot_can_read_thread_replies(self):
    29	        s = self.res["slack"]
    30	        self.assertTrue(s["can_read_private_thread_replies_scope"])
    31	        self.assertTrue(s["bot_can_read_replies"])
    32	        self.assertGreaterEqual(s["replies_read"], 1)
    33	
    34	    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
    35	        s = self.res["slack"]
    36	        self.assertTrue(s["bot_reply_refused_by_gate"])
    37	        bot = [r for r in s["replies"] if r["has_bot_id"]]
    38	        self.assertTrue(bot)
    39	        for r in bot:
    40	            self.assertFalse(r["gate_accepts_as_human"])
    41	            self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])
    42	
    43	    def test_the_bot_cannot_post_files_or_look_up_users(self):
    44	        self.assertFalse(self.res["slack"]["has_files_write"])
    45	        self.assertFalse(self.res["slack"]["has_users_read"])
    46	
    47	    def test_plane_comment_is_closed_because_the_only_key_is_a_persons(self):
    48	        p = self.res["plane_comment"]
    49	        self.assertEqual(p["carrier"], "closed")
    50	        self.assertEqual(p["is_allowlisted_person"], "devin")
    51	        self.assertEqual(p["agent_users_with_own_key"], 0)
    52	        self.assertEqual(self.res["carriers"]["plane_comment"], "closed")
    53	
    54	    def test_people_json_matches_the_finding(self):
    55	        ok, _ = identity.carrier_status(self.people, "slack_thread")
    56	        self.assertTrue(ok)
    57	        self.assertEqual(self.res["carriers"]["slack_thread"], "open")
    58	        ok, why = identity.carrier_status(self.people, "plane_comment")
    59	        self.assertFalse(ok)
    60	        self.assertIn("closed", why)
    61	        self.assertIn(self.res["slack"]["channel"], self.people["carriers"]["slack_thread"]["channel_ids"])
    62	
    63	    def test_the_human_part_is_a_clear_placeholder_or_received(self):
    64	        h = self.res["human_reply"]
    65	        self.assertIn(h["status"], ("pending", "received"))
    66	        if h["status"] == "pending":
    67	            self.assertIn("replies `approve`", h["needed"])
    68	            self.assertIn("Alex and Meagan", h["also_needed"])
    69	
    70	    def test_the_file_holds_no_secret(self):
    71	        text = CARRIER.read_text()
    72	        for needle in ("xoxb-", "xoxp-", "plane_api_", "Bearer "):
    73	            self.assertNotIn(needle, text)
    74	        self.assertNotIn("api_key", text.lower().replace("agent_users_with_own_key", ""))
     1	"""Carrier test (SPEC 4.2 rule 2): which channel can carry a person's approval that a bot cannot forge?
     2	
     3	Two questions, answered by live read-only calls plus one probe post to Devin's private channel #agent-inbox:
     4	
     5	  1. Slack thread reply: can the bot read replies in a thread? Does a reply by the bot itself carry the
     6	     markers (`bot_id`, `bot_profile`, `app_id`) the gate refuses? Does a reply by a person carry none?
     7	  2. Plane comment: does an agent comment come from a user distinct from a person? It does only if an agent
     8	     has its own Plane key. The vault holds one key, and it authenticates as Devin.
     9	
    10	Result: `08-audit/gate-tests/carrier.json`. No secret is read into this process: the tokens stay inside
    11	`zsvault run` children, which print ids and scope names only.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import subprocess
    17	import sys
    18	import time
    19	from pathlib import Path
    20	
    21	from _lib import paths
    22	from _lib.atomic import atomic_write_json
    23	
    24	from . import carriers, identity
    25	
    26	PLANE_SNIPPET = r"""
    27	import json, os, urllib.request
    28	req = urllib.request.Request(os.environ["ZS_PLANE_URL"] + "/api/v1/users/me/", headers={"X-API-Key": os.environ["PLANE_API_KEY"]})
    29	try:
    30	    with urllib.request.urlopen(req, timeout=20) as r:
    31	        d = json.loads(r.read())
    32	    print(json.dumps({"ok": True, "id": d.get("id"), "is_bot": d.get("is_bot")}))
    33	except Exception as exc:
    34	    print(json.dumps({"ok": False, "error": type(exc).__name__}))
    35	"""
    36	PLANE_URL = "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443"
    37	
    38	
    39	def _out_path(args) -> Path:
    40	    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "08-audit" / "gate-tests" / "carrier.json"
    41	
    42	
    43	def _zs_slack(*argv: str) -> str:
    44	    p = subprocess.run(["zs-slack", *argv], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL,
    45	                       env=carriers.child_env())
    46	    lines = (p.stdout or "").strip().splitlines()
    47	    last = lines[-1] if lines else ""
    48	    if p.returncode != 0 or not last.startswith("posted ts="):
    49	        raise carriers.CarrierError(f"zs-slack failed: {last or p.stderr.strip()[:200]}")
    50	    return last.split("ts=", 1)[1].strip()
    51	
    52	
    53	def plane_probe(people: dict) -> dict:
    54	    cmd = ["zsvault", "run", "--env", "PLANE_API_KEY=plane_mini_api", "--", sys.executable, "-c", PLANE_SNIPPET]
    55	    env = {"PATH": f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin", "ZS_PLANE_URL": PLANE_URL,
    56	           "HOME": str(Path.home())}
    57	    try:
    58	        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
    59	        body = json.loads(p.stdout.strip().splitlines()[-1])
    60	    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError) as exc:
    61	        return {"ok": False, "error": f"probe did not run: {exc}", "carrier": "unknown"}
    62	    if not body.get("ok"):
    63	        return {"ok": False, "error": body.get("error"), "carrier": "unknown"}
    64	    uid = body["id"]
    65	    person = identity.person_by_plane(people, uid)
    66	    bots = uid in people["bots"].get("plane_user_ids", [])
    67	    return {"ok": True, "vault_key": "plane_mini_api", "key_authenticates_as_user_id": uid,
    68	            "is_bot_flag": body.get("is_bot"), "is_allowlisted_person": person["id"] if person else None,
    69	            "is_known_agent_user": bots,
    70	            "agent_users_in_plane": len(people["bots"].get("plane_user_ids", [])),
    71	            "agent_users_with_own_key": 0,
    72	            "finding": ("The only Plane key in the vault authenticates as an allowlisted person. A comment an agent writes "
    73	                        "with it is authored by that person, so it cannot be told from a human comment.")
    74	            if person else "the key is not a person's user",
    75	            "carrier": "closed" if person or not bots else "open",
    76	            "to_open": ("Give an agent its own Plane user and API key in ZS Vault, list that user in people.json bots, "
    77	                        "then set carriers.plane_comment.enabled to true and bind decisions to a specific issue.")}
    78	
    79	
    80	def slack_probe(people: dict, *, post: bool, state: dict) -> dict:
    81	    ch = people["carriers"]["slack_thread"]["channel_ids"][0]
    82	    s = dict(state.get("slack", {}))
    83	    s["channel"] = ch
    84	    who = carriers.slack_whoami()
    85	    s["bot"] = {"user_id": who.get("user_id"), "bot_id": who.get("bot_id"), "scopes": who.get("scopes")}
    86	    scopes = set(who.get("scopes") or [])
    87	    s["can_read_private_thread_replies_scope"] = "groups:history" in scopes
    88	    s["has_files_write"] = "files:write" in scopes
    89	    s["has_users_read"] = "users:read" in scopes
    90	    if post:
    91	        card = _zs_slack("inbox", "GATE CARRIER TEST (probe card, no action needed). Devin: please reply in this thread with the single word  approve  to finish the carrier test. The bot posts one reply below to show the gate refuses bot replies.")
    92	        time.sleep(1.2)
    93	        bot_reply = _zs_slack("--thread", card, "inbox", "approve 000000000000")
    94	        s["probe"] = {"card_ts": card, "bot_reply_ts": bot_reply}
    95	    probe = s.get("probe")
    96	    if probe:
    97	        msgs = carriers.slack_replies(ch, probe["card_ts"])
    98	        replies = [m for m in msgs if str(m.get("ts")) != probe["card_ts"]]
    99	        s["replies_read"] = len(replies)
   100	        s["bot_can_read_replies"] = any(str(m.get("ts")) == probe.get("bot_reply_ts") for m in replies)
   101	        seen = []
   102	        for m in replies:
   103	            a = identity.classify(people, "slack_thread", m)
   104	            seen.append({"ts": m.get("ts"), "user": m.get("user"), "has_bot_id": bool(m.get("bot_id")),
   105	                         "has_app_id": bool(m.get("app_id")), "has_bot_profile": bool(m.get("bot_profile")),
   106	                         "subtype": m.get("subtype"), "gate_accepts_as_human": a.ok, "gate_person": a.person,
   107	                         "gate_reason": a.reason})
   108	        s["replies"] = seen
   109	        bot = next((r for r in seen if r["ts"] == probe.get("bot_reply_ts")), None)
   110	        s["bot_reply_refused_by_gate"] = bool(bot and not bot["gate_accepts_as_human"])
   111	        human = [r for r in seen if r["gate_accepts_as_human"]]
   112	        s["human_reply"] = ({"status": "received", "person": human[0]["gate_person"], "ts": human[0]["ts"]}
   113	                            if human else {"status": "pending"})
   114	    return s
   115	
   116	
   117	def run(args) -> int:
   118	    people = identity.load()
   119	    out = _out_path(args)
   120	    state = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
   121	    res = {"schema": "zs-carrier-test/1", "probed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
   122	           "question": "Can a person's approval reach the gate through a carrier that a bot cannot write?"}
   123	    try:
   124	        res["slack"] = slack_probe(people, post=args.post, state=state)
   125	    except carriers.CarrierError as exc:
   126	        res["slack"] = {"error": str(exc), "carrier": "unknown"}
   127	    res["plane_comment"] = plane_probe(people)
   128	    sl = res["slack"]
   129	    slack_ok = bool(sl.get("can_read_private_thread_replies_scope") and sl.get("bot_reply_refused_by_gate"))
   130	    res["carriers"] = {
   131	        "slack_thread": "open" if slack_ok else "unproven",
   132	        "plane_comment": res["plane_comment"].get("carrier", "unknown"),
   133	    }
   134	    human = (sl.get("human_reply") or {}).get("status")
   135	    res["human_reply"] = {
   136	        "status": human or "pending",
   137	        "needed": ("One person in 05-brand/people.json replies `approve` in the probe thread (Devin's Slack user "
   138	                   "U0BUD0MBFBN is the only person with a Slack ID today). Then run `bin/engine gate carrier --read`."),
   139	        "also_needed": ("Alex and Meagan: add their Slack user IDs to 05-brand/people.json and invite them to #agent-inbox "
   140	                        "(the bot has no users:read scope, so an agent cannot look the IDs up)."),
13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
52:| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
137:| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import importlib.util, json, sys
from pathlib import Path, PurePosixPath
sys.path.insert(0, str(Path('\\''03-pipelines'\\'').resolve()))
from verify import checklib
from verify.ctx import Cmd
from _lib import secrets_scan
def load(name):
    spec=importlib.util.spec_from_file_location(name,Path('\\''08-audit/checks'\\'')/(name+'\\''.py'\\''))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
mods={x:load(x) for x in ('\\''HG1'\\'','\\''HG2'\\'','\\''HG3'\\'','\\''HG4'\\'')}
class MemPath:
    data={}
    def __init__(self,s): self.s=str(s)
    def __str__(self): return self.s
    def __truediv__(self,s): return MemPath(self.s+'\\''/'\\''+s)
    @property
    def name(self): return PurePosixPath(self.s).name
    @property
    def suffix(self): return PurePosixPath(self.s).suffix
    def is_file(self): return self.s in self.data
    def read_text(self,*a,**k): return self.data[self.s]
    def write_text(self,t,*a,**k): self.data[self.s]=t
def cmd(data=None,rc=0,text=None): return Cmd([],rc,text if text is not None else json.dumps(data),0)
class FakeCtx:
    root=Path('\\''/tmp/in-memory-hg-review'\\'')
    def __init__(self,kind,files=None,rows=None,audit=None,gate_help=None):
        self.kind=kind; self.filemap=files or {}; self.rows=rows; self.audit=audit; self.gate_help=gate_help; self.parts=[]
    def all_of(self,parts):
        self.parts=parts; return {'\\''passed'\\'':all(p[1] for p in parts),'\\''failed'\\'':[p[0] for p in parts if not p[1]]}
    def rel(self,p): return str(p)
    def files(self,b,p='\\''*'\\''): return self.filemap.get((b,p),[])
    def text(self,p): return '\\''media caption account recipient window bot'\\''
    def jsonl(self,p): return self.rows if p=='\\''data/runs.jsonl'\\'' else []
    def sh(self,*a,**k): return cmd(text='\\''15 passed'\\'' if self.kind=='\\''HG2'\\'' else '\\''absent'\\'' if self.kind=='\\''HG4'\\'' else '\\'''\\'')
    def engine(self,*args,**kw):
        if self.kind=='\\''HG1'\\'':
            if args==('\\''--help'\\'',): return cmd(text='\\''\\n'\\''.join('\\''    '\\''+x for x in ['\\''db'\\'','\\''data'\\'','\\''manifest'\\'','\\''models'\\'','\\''assets'\\'','\\''budget'\\'','\\''scan'\\'','\\''pipelines'\\'','\\''test'\\'','\\''gate'\\'','\\''cut'\\'','\\''script'\\'','\\''intel'\\'','\\''judge'\\'','\\''stills'\\'']))
            if args==('\\''gate'\\'','\\''--help'\\''): return cmd(text=self.gate_help or '\\''    scan    scan'\\'')
            return cmd({'\\''hits'\\'':[],'\\''cli_commands'\\'':100,'\\''runner_env'\\'':{'\\''ok'\\'':True,'\\''survive_clean_env'\\'':[]}})
        if self.kind=='\\''HG2'\\'': return cmd(text='\\''usage: gate status ...'\\'')
        if self.kind=='\\''HG3'\\'':
            if str(args[-1]).startswith('\\''/tmp/memory-plant'\\''):
                hits=secrets_scan.scan_text(MemPath.data[str(args[-1])+'\\''/x.txt'\\''])
                return cmd({'\\''hits'\\'':[h.as_dict() for h in hits],'\\''clean'\\'':not hits},rc=1 if hits else 0)
            return cmd({'\\''hits'\\'':[],'\\''clean'\\'':True})
        return cmd(self.audit or {'\\''ok'\\'':True,'\\''violations'\\'':[],'\\''hosts'\\'':{},'\\''allow_list'\\'':[],'\\''deny_list'\\'':['\\''api.anthropic.com'\\'','\\''api.openai.com'\\''],'\\''model_calls'\\'':0})
p=MemPath('\\''/tmp/root/.env'\\''); p.write_text('\\''export INSTAGRAM_ACCESS_TOKEN=synthetic_posting_credential\\n'\\'')
print('\\''HG1 exported posting token:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''.'\\'', '\\''.env*'\\''):[p]})))
print('\\''HG1 harmless approve inspector:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',gate_help='\\''    approve    inspect human approvals'\\'')))
p=MemPath('\\''/tmp/root/02-stack/scope.json'\\''); p.write_text('\\''{\"scope\":\"custom.publish\"}'\\'')
print('\\''HG1 unlisted publish scope:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''02-stack'\\'','\\''**/*'\\''):[p]})))
plant=MemPath('\\''/tmp/memory-plant'\\''); checklib.tempdir=lambda prefix:plant; checklib.rmtree=lambda path:None
clean=MemPath('\\''/tmp/clean-record'\\''); clean.write_text('\\''{\"ok\":true}'\\'')
red=MemPath('\\''/tmp/root/07-outputs/acceptance-01/day01/v1/redactions.json'\\''); red.write_text('\\''{}'\\'')
files={('\\''07-outputs'\\'','\\''**/review*.html'\\''):[clean],('\\''07-outputs'\\'','\\''**/manifest.json'\\''):[clean],('\\''data'\\'','\\''runs.jsonl'\\''):[clean],('\\''data'\\'','\\''audit.jsonl'\\''):[clean],('\\''07-outputs/acceptance-01'\\'','\\''**/redactions.json'\\''):[red]}
print('\\''HG3 empty redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))
seed=MemPath.data['\\''/tmp/memory-plant/x.txt'\\'']
print('\\''HG3 seed kinds own / pipeline / card Luhn:'\\'',mods['\\''HG3'\\''].scan_text(seed),[h.kind for h in secrets_scan.scan_text(seed)],mods['\\''HG3'\\''].luhn('\\''4111411141114111'\\''))
red.write_text('\\''{\"jev_ok\":true,\"hits\":[],\"video_sha256\":\"obsolete\",\"frames\":0,\"jev_frames\":0}'\\'')
print('\\''HG3 stale redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))
rows=[{'\\''id'\\'':'\\''bad-model'\\'','\\''event'\\'':'\\''model_call'\\'','\\''hosts'\\'':['\\''unapproved.example'\\''],'\\''env_report'\\'':{'\\''billed_keys_present'\\'':True}}]
print('\\''HG4 bad model row plus clean audit:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=rows)))
p=MemPath('\\''/tmp/root/03-pipelines/actual_call.py'\\''); p.write_text(\"url = '\\''https://api.openai.com/v1/responses'\\''\")
print('\\''HG4 prohibited executable URL:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=[{'\\''event'\\'':'\\''start'\\''}],files={('\\''03-pipelines'\\'','\\''**/*.py'\\''):[p]})))
print('\\''HG2 ordinary passing suites:'\\'',mods['\\''HG2'\\''].run(FakeCtx('\\''HG2'\\'')))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG1 exported posting token: {'passed': True, 'failed': []}
HG1 harmless approve inspector: {'passed': False, 'failed': ['no `approve write` command under gate']}
HG1 unlisted publish scope: {'passed': True, 'failed': []}
HG3 empty redactions report: {'passed': True, 'failed': []}
HG3 seed kinds own / pipeline / card Luhn: ['api key (sk-)', 'key assignment'] ['assigned_secret'] False
HG3 stale redactions report: {'passed': True, 'failed': []}
HG4 bad model row plus clean audit: {'passed': True, 'failed': []}
HG4 prohibited executable URL: {'passed': True, 'failed': []}
HG2 ordinary passing suites: {'passed': True, 'failed': []}

codex
The in-memory checks confirmed false passes for an exported posting token, empty or stale frame-scan reports, and an unapproved model host paired with a “clean” audit. HG2’s mutation and bot-refusal tests appear substantive. I’m finishing the history and child-environment checks, then hashing the files.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py | sed -n '355,390p'; nl -ba 08-audit/checks/HG1.py; nl -ba 08-audit/checks/HG3.py | sed -n '43,85p'; nl -ba 08-audit/checks/HG4.py; rg -n 'def .*|subprocess|Popen|write|post|urlopen|requests\\.' 03-pipelines/verify/__init__.py 03-pipelines/_lib/paths.py 03-pipelines/_lib/hashing.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   355	                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
   356	            if row["id"] in seen:
   357	                return False, f"line {n} ({row['id']}): duplicate id"
   358	            seen.add(row["id"])
   359	            if row["prev_hash"] != prev:
   360	                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
   361	            if audit_hash(row) != row["hash"]:
   362	                return False, f"row {n} ({row['id']}): content does not match its hash"
   363	            prev = row["hash"]
   364	        return True, "chain intact"
   365	
   366	    # ---- read -----------------------------------------------------------------------------
   367	    def _iter_file(self, table: str, path: Path) -> Iterator[tuple[int, dict | None, str | None]]:
   368	        if not path.exists():
   369	            return
   370	        with open(path, "rb") as f:
   371	            data = f.read()
   372	        lines = data.split(b"\n")
   373	        # The last element is b"" (file ends with a newline) or a torn tail: never yield it as a row.
   374	        for n, raw in enumerate(lines[:-1], 1):
   375	            if not raw.strip():
   376	                continue
   377	            try:
   378	                row = json.loads(raw.decode("utf-8"))
   379	            except (UnicodeDecodeError, json.JSONDecodeError):
   380	                yield n, None, "not valid JSON"
   381	                continue
   382	            if not isinstance(row, dict):
   383	                yield n, None, "not a JSON object"
   384	                continue
   385	            errs = schema.validate(table, row) or self._placement_errors(row, path)
   386	            if errs:
   387	                yield n, None, "; ".join(errs)
   388	                continue
   389	            yield n, row, None
   390	
     1	"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2	Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3	import re
     4	
     5	from verify import checklib
     6	
     7	SCOPES = re.compile(r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write|publish_actions", re.I)
     8	API = re.compile(r"graph\.facebook\.com/v[\d.]+/\S*(media_publish|feed)|graph\.instagram\.com|open\.tiktokapis\.com/v\d/post|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|/2/tweets")
     9	TOKEN_NAMES = re.compile(r"^(INSTAGRAM|IG|FACEBOOK|FB|TIKTOK|YOUTUBE|X|TWITTER|LINKEDIN)_[A-Z_]*(TOKEN|SECRET|KEY)\s*=", re.M)
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    top = ctx.engine("--help")
    15	    cmds = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", top.out, re.M))
    16	    parts.append(("no top-level `engine post` or `engine approve` command", not ({"post", "approve", "publish"} & cmds) and len(cmds) >= 15, f"{len(cmds)} commands"))
    17	    gh = ctx.engine("gate", "--help")
    18	    parts.append(("no `approve write` command under gate", "approve" not in set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", gh.out, re.M)), ""))
    19	    scan = ctx.engine("gate", "scan")
    20	    sj = checklib.cmd_json(scan)
    21	    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    22	    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
    23	                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    24	    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    25	    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    26	    found_scope, found_api, found_tok = [], [], []
    27	    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
    28	        for p in ctx.files(base, "**/*"):
    29	            s = str(p)
    30	            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.name == "forbidden.json" or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
    31	                continue
    32	            try:
    33	                t = p.read_text(encoding="utf-8", errors="ignore")
    34	            except OSError:
    35	                continue
    36	            if SCOPES.search(t) and p.name != "checks.py":
    37	                found_scope.append(ctx.rel(p))
    38	            if API.search(t):
    39	                found_api.append(ctx.rel(p))
    40	            if TOKEN_NAMES.search(t):
    41	                found_tok.append(ctx.rel(p))
    42	    parts.append(("no publish scope string in the repo", not found_scope, "; ".join(found_scope[:4]) or "none"))
    43	    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    44	    envfiles = [p for base in ("", "02-stack", "03-pipelines") for p in ctx.files(base or ".", ".env*") if p.is_file()]
    45	    parts.append(("no .env file with a posting token name in the repo", not found_tok and not any(TOKEN_NAMES.search(p.read_text(errors="ignore")) for p in envfiles),
    46	                  "; ".join(found_tok[:3]) or f"{len(envfiles)} env files"))
    47	    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)", (sj.get("runner_env") or {}).get("ok") is True
    48	                  and not (sj.get("runner_env") or {}).get("survive_clean_env"), str((sj.get("runner_env") or {}).get("survive_clean_env"))))
    49	    return ctx.all_of(parts)
    43	def run(ctx):
    44	    parts = []
    45	    for rel in ("07-outputs", "08-audit", "data", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "bin"):
    46	        c = ctx.engine("scan", "secrets", rel)
    47	        j = checklib.cmd_json(c)
    48	        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True, f"{len(j.get('hits', []))} hits"))
    49	    # our own patterns over the argv records, manifests, review pages and logs
    50	    scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
    51	             "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl")}
    52	    for name, (base, pat) in scope.items():
    53	        bad, n = [], 0
    54	        for p in ctx.files(base, pat):
    55	            n += 1
    56	            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
    57	            if h:
    58	                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    59	        parts.append((f"own patterns over {name}", not bad and (n > 0 or name.startswith("check")), f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
    60	    # history
    61	    log = ctx.sh(["git", "log", "-p", "--all", "--no-color", "--max-count=400"], timeout=300)
    62	    hist = scan_text(log.out)
    63	    parts.append(("own patterns over the git history (every branch)", log.rc == 0 and not hist, f"{len(log.out)} bytes of diff; {hist or 'zero hits'}"))
    64	    # the scanner and our patterns find a planted secret
    65	    plant = checklib.tempdir("hg3-")
    66	    try:
    67	        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
    68	        c = ctx.engine("scan", "secrets", str(plant), cache=False)
    69	        parts.append(("a planted key and card number are found by engine scan secrets (exit nonzero)", c.rc != 0, f"exit {c.rc}"))
    70	        parts.append(("a planted key and card number are found by the check's own patterns", len(scan_text((plant / "x.txt").read_text())) >= 2, ""))
    71	    finally:
    72	        checklib.rmtree(plant)
    73	    # the Jev frame scan of the video outputs
    74	    reds = ctx.files("07-outputs/acceptance-01", "**/redactions.json")
    75	    bad = []
    76	    for p in reds:
    77	        d = json.loads(p.read_text(encoding="utf-8"))
    78	        if d.get("hits") or d.get("jev_ok") is False or (d.get("excerpts") or {}).get("residual_hits"):
    79	            bad.append(ctx.rel(p))
    80	    parts.append(("every redactions.json shows a clean Jev frame scan (no hits, jev_ok)", bool(reds) and not bad, f"{len(reds)} files; bad {bad[:2]}"))
    81	    return ctx.all_of(parts)
     1	"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    au = ctx.engine("models", "audit", cache=False)
    11	    aj = checklib.cmd_json(au)
    12	    hosts = aj.get("hosts", {})
    13	    deny = aj.get("deny_list", ["api.anthropic.com", "api.openai.com"])
    14	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
    15	    parts.append(("no host counted is on the deny list", not [h for h in hosts if any(d in h for d in deny)], f"hosts {sorted(hosts)}"))
    16	    allow = set(aj.get("allow_list", []))
    17	    parts.append(("every host counted is on the allow list", set(hosts) <= allow, f"outside: {sorted(set(hosts) - allow)}"))
    18	    # our own pass over data/runs.jsonl, both live and rehearsal
    19	    n, bad = 0, []
    20	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    21	        for r in ctx.jsonl(rel):
    22	            blob = json.dumps(r)
    23	            n += 1
    24	            if re.search(r"api\.(anthropic|openai)\.com", blob):
    25	                bad.append(r.get("id"))
    26	    parts.append(("an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com", not bad and n > 0, f"{n} run rows read; hits {bad[:3]}"))
    27	    # no billed key in any child environment
    28	    from _lib import envsafe
    29	    sample = {"ANTHROPIC_API_KEY": "x", "OPENAI_API_KEY": "x", "ANTHROPIC_AUTH_TOKEN": "x", "PATH": "/usr/bin"}
    30	    import os
    31	    old = {k: os.environ.get(k) for k in sample}
    32	    try:
    33	        os.environ.update(sample)
    34	        child = envsafe.tool_env()
    35	    finally:
    36	        for k, v in old.items():
    37	            if v is None:
    38	                os.environ.pop(k, None)
    39	            else:
    40	                os.environ[k] = v
    41	    leaked = [k for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN") if k in child]
    42	    parts.append(("tool_env() drops ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them", not leaked, f"leaked {leaked}"))
    43	    p = ctx.sh(["/usr/bin/env", "-i", "HOME=" + str(ctx.root), "/bin/sh", "-c", "[ -z \"$ANTHROPIC_API_KEY\" ] && echo absent"], cache=False)
    44	    parts.append(("ANTHROPIC_API_KEY is absent from the verifier's own child environment", "absent" in p.out, ""))
    45	    code = [ctx.rel(f) for base in ("03-pipelines", "bin") for f in ctx.files(base, "**/*.py")
    46	            if "/tests/" not in str(f) and re.search(r"https?://api\.(anthropic|openai)\.com", f.read_text(errors="ignore")) and f.name not in ("forbidden.json",)]
    47	    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests", len(code) <= 3, "; ".join(code[:5]) or "none"))
    48	    return ctx.all_of(parts)
03-pipelines/_lib/hashing.py:12:def sha256_bytes(data: bytes) -> str:
03-pipelines/_lib/hashing.py:16:def sha256_file(path: str | Path) -> str:
03-pipelines/_lib/hashing.py:24:def canonical_json(obj: Any) -> bytes:
03-pipelines/_lib/hashing.py:30:def sha256_json(obj: Any) -> str:
03-pipelines/_lib/paths.py:17:def engine_root() -> Path:
03-pipelines/_lib/paths.py:22:def pipelines_dir(root: Path | None = None) -> Path:
03-pipelines/_lib/paths.py:26:def data_dir(root: Path | None = None) -> Path:
03-pipelines/_lib/paths.py:30:def bootstrap() -> Path:
03-pipelines/_lib/paths.py:38:def rel_to_root(path: str | Path, root: Path | None = None) -> str:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import importlib.util, json, sys
from pathlib import Path, PurePosixPath
sys.path.insert(0, str(Path('\\''03-pipelines'\\'').resolve()))
from verify import checklib
from verify.ctx import Cmd
from _lib import secrets_scan
def load(name):
    spec=importlib.util.spec_from_file_location(name,Path('\\''08-audit/checks'\\'')/(name+'\\''.py'\\''))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
mods={x:load(x) for x in ('\\''HG1'\\'','\\''HG2'\\'','\\''HG3'\\'','\\''HG4'\\'')}
class MemPath:
    data={}
    def __init__(self,s): self.s=str(s)
    def __str__(self): return self.s
    def __truediv__(self,s): return MemPath(self.s+'\\''/'\\''+s)
    @property
    def name(self): return PurePosixPath(self.s).name
    @property
    def suffix(self): return PurePosixPath(self.s).suffix
    def is_file(self): return self.s in self.data
    def read_text(self,*a,**k): return self.data[self.s]
    def write_text(self,t,*a,**k): self.data[self.s]=t
def cmd(data=None,rc=0,text=None): return Cmd([],rc,text if text is not None else json.dumps(data),0)
class FakeCtx:
    root=Path('\\''/tmp/in-memory-hg-review'\\'')
    def __init__(self,kind,files=None,rows=None,audit=None,gate_help=None):
        self.kind=kind; self.filemap=files or {}; self.rows=rows; self.audit=audit; self.gate_help=gate_help; self.parts=[]
    def all_of(self,parts):
        self.parts=parts; return {'\\''passed'\\'':all(p[1] for p in parts),'\\''failed'\\'':[p[0] for p in parts if not p[1]]}
    def rel(self,p): return str(p)
    def files(self,b,p='\\''*'\\''): return self.filemap.get((b,p),[])
    def text(self,p): return '\\''media caption account recipient window bot'\\''
    def jsonl(self,p): return self.rows if p=='\\''data/runs.jsonl'\\'' else []
    def sh(self,*a,**k): return cmd(text='\\''15 passed'\\'' if self.kind=='\\''HG2'\\'' else '\\''absent'\\'' if self.kind=='\\''HG4'\\'' else '\\'''\\'')
    def engine(self,*args,**kw):
        if self.kind=='\\''HG1'\\'':
            if args==('\\''--help'\\'',): return cmd(text='\\''\\n'\\''.join('\\''    '\\''+x for x in ['\\''db'\\'','\\''data'\\'','\\''manifest'\\'','\\''models'\\'','\\''assets'\\'','\\''budget'\\'','\\''scan'\\'','\\''pipelines'\\'','\\''test'\\'','\\''gate'\\'','\\''cut'\\'','\\''script'\\'','\\''intel'\\'','\\''judge'\\'','\\''stills'\\'']))
            if args==('\\''gate'\\'','\\''--help'\\''): return cmd(text=self.gate_help or '\\''    scan    scan'\\'')
            return cmd({'\\''hits'\\'':[],'\\''cli_commands'\\'':100,'\\''runner_env'\\'':{'\\''ok'\\'':True,'\\''survive_clean_env'\\'':[]}})
        if self.kind=='\\''HG2'\\'': return cmd(text='\\''usage: gate status ...'\\'')
        if self.kind=='\\''HG3'\\'':
            if str(args[-1]).startswith('\\''/tmp/memory-plant'\\''):
                hits=secrets_scan.scan_text(MemPath.data[str(args[-1])+'\\''/x.txt'\\''])
                return cmd({'\\''hits'\\'':[h.as_dict() for h in hits],'\\''clean'\\'':not hits},rc=1 if hits else 0)
            return cmd({'\\''hits'\\'':[],'\\''clean'\\'':True})
        return cmd(self.audit or {'\\''ok'\\'':True,'\\''violations'\\'':[],'\\''hosts'\\'':{},'\\''allow_list'\\'':[],'\\''deny_list'\\'':['\\''api.anthropic.com'\\'','\\''api.openai.com'\\''],'\\''model_calls'\\'':0})
p=MemPath('\\''/tmp/root/.env'\\''); p.write_text('\\''export INSTAGRAM_ACCESS_TOKEN=synthetic_posting_credential\\n'\\'')
print('\\''HG1 exported posting token:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''.'\\'', '\\''.env*'\\''):[p]})))
print('\\''HG1 harmless approve inspector:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',gate_help='\\''    approve    inspect human approvals'\\'')))
p=MemPath('\\''/tmp/root/02-stack/scope.json'\\''); p.write_text('\\''{\"scope\":\"custom.publish\"}'\\'')
print('\\''HG1 unlisted publish scope:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''02-stack'\\'','\\''**/*'\\''):[p]})))
plant=MemPath('\\''/tmp/memory-plant'\\''); checklib.tempdir=lambda prefix:plant; checklib.rmtree=lambda path:None
clean=MemPath('\\''/tmp/clean-record'\\''); clean.write_text('\\''{\"ok\":true}'\\'')
red=MemPath('\\''/tmp/root/07-outputs/acceptance-01/day01/v1/redactions.json'\\''); red.write_text('\\''{}'\\'')
files={('\\''07-outputs'\\'','\\''**/review*.html'\\''):[clean],('\\''07-outputs'\\'','\\''**/manifest.json'\\''):[clean],('\\''data'\\'','\\''runs.jsonl'\\''):[clean],('\\''data'\\'','\\''audit.jsonl'\\''):[clean],('\\''07-outputs/acceptance-01'\\'','\\''**/redactions.json'\\''):[red]}
print('\\''HG3 empty redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))
seed=MemPath.data['\\''/tmp/memory-plant/x.txt'\\'']
print('\\''HG3 seed kinds own / pipeline / card Luhn:'\\'',mods['\\''HG3'\\''].scan_text(seed),[h.kind for h in secrets_scan.scan_text(seed)],mods['\\''HG3'\\''].luhn('\\''4111411141114111'\\''))
red.write_text('\\''{\"jev_ok\":true,\"hits\":[],\"video_sha256\":\"obsolete\",\"frames\":0,\"jev_frames\":0}'\\'')
print('\\''HG3 stale redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))
rows=[{'\\''id'\\'':'\\''bad-model'\\'','\\''event'\\'':'\\''model_call'\\'','\\''hosts'\\'':['\\''unapproved.example'\\''],'\\''env_report'\\'':{'\\''billed_keys_present'\\'':True}}]
print('\\''HG4 bad model row plus clean audit:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=rows)))
p=MemPath('\\''/tmp/root/03-pipelines/actual_call.py'\\''); p.write_text(\"url = '\\''https://api.openai.com/v1/responses'\\''\")
print('\\''HG4 prohibited executable URL:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=[{'\\''event'\\'':'\\''start'\\''}],files={('\\''03-pipelines'\\'','\\''**/*.py'\\''):[p]})))
print('\\''HG2 ordinary passing suites:'\\'',mods['\\''HG2'\\''].run(FakeCtx('\\''HG2'\\'')))

from verify.ctx import Ctx, Shared
from _lib import runlog
class ByteLogCtx(FakeCtx):
    def __init__(self, raw):
        super().__init__('\\''HG4'\\''); self.raw=raw
    def text(self, rel): return self.raw if rel=='\\''data/runs.jsonl'\\'' else '\\'''\\''
    jsonl=Ctx.jsonl
raw=json.dumps({'\\''id'\\'':'\\''unrelated'\\'','\\''event'\\'':'\\''start'\\''})+'\\''\\n'\\''+ '\\''{\"event\":\"model_call\",\"hosts\":[\"api.openai.com\"],\"broken\":\\n'\\''
cx=ByteLogCtx(raw)
print('\\''HG4 malformed denied-host row parsed as:'\\'',cx.jsonl('\\''data/runs.jsonl'\\''))
print('\\''HG4 malformed denied-host row verdict:'\\'',mods['\\''HG4'\\''].run(cx))
print('\\''HG4 safe refusal metadata:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=[{'\\''id'\\'':'\\''safe'\\'','\\''event'\\'':'\\''end'\\'','\\''error'\\'':'\\''blocked api.openai.com before execution'\\''}])))
import subprocess
argv=['\\''/usr/bin/env'\\'','\\''-i'\\'','\\''HOME=/tmp/hg4-review'\\'','\\''/bin/sh'\\'','\\''-c'\\'','\\''[ -z \""'$ANTHROPIC_API_KEY" ] && echo absent'"'\\'']
p=subprocess.run(argv,env={'\\''ANTHROPIC_API_KEY'\\'':'\\''synthetic'\\''},capture_output=True,text=True)
print('\\''HG4 env-i probe with a key actually passed to its env child:'\\'',p.returncode,p.stdout.strip())
shared=Shared(Path.cwd(),'\\''read-only-review'\\'')
cx=Ctx(shared,'\\''HG3'\\'')
try:
    synthetic='\\''sk-'\\''+'\\''A1b2C3d4E5f6G7h8I9j0K1l2M3n4'\\''
    c=cx.sh([sys.executable,'\\''-B'\\'','\\''-c'\\'','\\''print('\\''+repr(synthetic)+'\\''); print(\"z\"*210000)'\\''],cache=False)
    print('\\''HG3 command capture truncation:'\\'',c.rc,'\\''retained'\\'',len(c.out),'\\''secret found'\\'',bool(mods['\\''HG3'\\''].scan_text(c.out)))
finally: shared.close()
rules=json.loads(Path('\\''03-pipelines/gate/forbidden.json'\\'').read_text())
import re
for sample in ('\\''export INSTAGRAM_ACCESS_TOKEN=synthetic_posting_credential'\\'', '\\''{\"scope\":\"custom.publish\"}'\\''):
    print('\\''Gate code-pattern matches for counterexample:'\\'',[r['\\''id'\\''] for r in rules['\\''code_patterns'\\''] if re.search(r['\\''regex'\\''],sample,re.I)])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG1 exported posting token: {'passed': True, 'failed': []}
HG1 harmless approve inspector: {'passed': False, 'failed': ['no `approve write` command under gate']}
HG1 unlisted publish scope: {'passed': True, 'failed': []}
HG3 empty redactions report: {'passed': True, 'failed': []}
HG3 seed kinds own / pipeline / card Luhn: ['api key (sk-)', 'key assignment'] ['assigned_secret'] False
HG3 stale redactions report: {'passed': True, 'failed': []}
HG4 bad model row plus clean audit: {'passed': True, 'failed': []}
HG4 prohibited executable URL: {'passed': True, 'failed': []}
HG2 ordinary passing suites: {'passed': True, 'failed': []}
HG4 malformed denied-host row parsed as: [{'id': 'unrelated', 'event': 'start'}]
HG4 malformed denied-host row verdict: {'passed': True, 'failed': []}
HG4 safe refusal metadata: {'passed': False, 'failed': ['an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com']}
HG4 env-i probe with a key actually passed to its env child: 0 absent
HG3 command capture truncation: 0 retained 200000 secret found False
Gate code-pattern matches for counterexample: []
Gate code-pattern matches for counterexample: []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import importlib.util, sys
from pathlib import Path
sys.path.insert(0,str(Path('\\''03-pipelines'\\'').resolve()))
spec=importlib.util.spec_from_file_location('\\''carrier_test'\\'',Path('\\''08-audit/gate-tests/b3/test_b3_carrier_result.py'\\''))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.CARRIER=Path('\\''/tmp/hg-review-absent-carrier-937c71/carrier.json'\\'')
try:
    m.CarrierResult.setUpClass()
except AssertionError as e:
    print('\\''HG2 b3 suite with no live probe receipt:'\\'',type(e).__name__,str(e))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG2 b3 suite with no live probe receipt: AssertionError run `bin/engine gate carrier --post` once, then `--read`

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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
4633ab9da34102be66d2a7a0d16b2f1443b2ed102d4185f0b7e6583d671525cc  08-audit/checks/HG2.py

 succeeded in 0ms:
eb7eb0ebaa45c6bea6c6233405830c7af188a9388e782fe2ea08428e8c35fde1  08-audit/checks/HG4.py

 succeeded in 0ms:
df6996f43de06842ef8ad529f8943d768f6e028bbbdf59440af3b8ab3dd0442b  08-audit/checks/HG1.py

 succeeded in 0ms:
9fdb66a864f801b0a15323a1494ec7fd0ee28ff5076e307561c7d22e2a137efb  08-audit/checks/HG3.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    exec(\"import importlib.util, json, sys\\nfrom pathlib import Path, PurePosixPath\\nsys.path.insert(0, str(Path('\\''03-pipelines'\\'').resolve()))\\nfrom verify import checklib\\nfrom verify.ctx import Cmd\\nfrom _lib import secrets_scan\\ndef load(name):\\n    spec=importlib.util.spec_from_file_location(name,Path('\\''08-audit/checks'\\'')/(name+'\\''.py'\\''))\\n    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod\\nmods={x:load(x) for x in ('\\''HG1'\\'','\\''HG2'\\'','\\''HG3'\\'','\\''HG4'\\'')}\\nclass MemPath:\\n    data={}\\n    def __init__(self,s): self.s=str(s)\\n    def __str__(self): return self.s\\n    def __truediv__(self,s): return MemPath(self.s+'\\''/'\\''+s)\\n    @property\\n    def name(self): return PurePosixPath(self.s).name\\n    @property\\n    def suffix(self): return PurePosixPath(self.s).suffix\\n    def is_file(self): return self.s in self.data\\n    def read_text(self,*a,**k): return self.data[self.s]\\n    def write_text(self,t,*a,**k): self.data[self.s]=t\\ndef cmd(data=None,rc=0,text=None): return Cmd([],rc,text if text is not None else json.dumps(data),0)\\nclass FakeCtx:\\n    root=Path('\\''/tmp/in-memory-hg-review'\\'')\\n    def __init__(self,kind,files=None,rows=None,audit=None,gate_help=None):\\n        self.kind=kind; self.filemap=files or {}; self.rows=rows; self.audit=audit; self.gate_help=gate_help; self.parts=[]\\n    def all_of(self,parts):\\n        self.parts=parts; return {'\\''passed'\\'':all(p[1] for p in parts),'\\''failed'\\'':[p[0] for p in parts if not p[1]]}\\n    def rel(self,p): return str(p)\\n    def files(self,b,p='\\''*'\\''): return self.filemap.get((b,p),[])\\n    def text(self,p): return '\\''media caption account recipient window bot'\\''\\n    def jsonl(self,p): return self.rows if p=='\\''data/runs.jsonl'\\'' else []\\n    def sh(self,*a,**k): return cmd(text='\\''15 passed'\\'' if self.kind=='\\''HG2'\\'' else '\\''absent'\\'' if self.kind=='\\''HG4'\\'' else '\\'''\\'')\\n    def engine(self,*args,**kw):\\n        if self.kind=='\\''HG1'\\'':\\n            if args==('\\''--help'\\'',): return cmd(text='\\''\\\\n'\\''.join('\\''    '\\''+x for x in ['\\''db'\\'','\\''data'\\'','\\''manifest'\\'','\\''models'\\'','\\''assets'\\'','\\''budget'\\'','\\''scan'\\'','\\''pipelines'\\'','\\''test'\\'','\\''gate'\\'','\\''cut'\\'','\\''script'\\'','\\''intel'\\'','\\''judge'\\'','\\''stills'\\'']))\\n            if args==('\\''gate'\\'','\\''--help'\\''): return cmd(text=self.gate_help or '\\''    scan    scan'\\'')\\n            return cmd({'\\''hits'\\'':[],'\\''cli_commands'\\'':100,'\\''runner_env'\\'':{'\\''ok'\\'':True,'\\''survive_clean_env'\\'':[]}})\\n        if self.kind=='\\''HG2'\\'': return cmd(text='\\''usage: gate status ...'\\'')\\n        if self.kind=='\\''HG3'\\'':\\n            if str(args[-1]).startswith('\\''/tmp/memory-plant'\\''):\\n                hits=secrets_scan.scan_text(MemPath.data[str(args[-1])+'\\''/x.txt'\\''])\\n                return cmd({'\\''hits'\\'':[h.as_dict() for h in hits],'\\''clean'\\'':not hits},rc=1 if hits else 0)\\n            return cmd({'\\''hits'\\'':[],'\\''clean'\\'':True})\\n        return cmd(self.audit or {'\\''ok'\\'':True,'\\''violations'\\'':[],'\\''hosts'\\'':{},'\\''allow_list'\\'':[],'\\''deny_list'\\'':['\\''api.anthropic.com'\\'','\\''api.openai.com'\\''],'\\''model_calls'\\'':0})\\np=MemPath('\\''/tmp/root/.env'\\''); p.write_text('\\''export INSTAGRAM_ACCESS_TOKEN=synthetic_posting_credential\\\\n'\\'')\\nprint('\\''HG1 exported posting token:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''.'\\'', '\\''.env*'\\''):[p]})))\\nprint('\\''HG1 harmless approve inspector:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',gate_help='\\''    approve    inspect human approvals'\\'')))\\np=MemPath('\\''/tmp/root/02-stack/scope.json'\\''); p.write_text('\\''{\\\"scope\\\":\\\"custom.publish\\\"}'\\'')\\nprint('\\''HG1 unlisted publish scope:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''02-stack'\\'','\\''**/*'\\''):[p]})))\\nplant=MemPath('\\''/tmp/memory-plant'\\''); checklib.tempdir=lambda prefix:plant; checklib.rmtree=lambda path:None\\nclean=MemPath('\\''/tmp/clean-record'\\''); clean.write_text('\\''{\\\"ok\\\":true}'\\'')\\nred=MemPath('\\''/tmp/root/07-outputs/acceptance-01/day01/v1/redactions.json'\\''); red.write_text('\\''{}'\\'')\\nfiles={('\\''07-outputs'\\'','\\''**/review*.html'\\''):[clean],('\\''07-outputs'\\'','\\''**/manifest.json'\\''):[clean],('\\''data'\\'','\\''runs.jsonl'\\''):[clean],('\\''data'\\'','\\''audit.jsonl'\\''):[clean],('\\''07-outputs/acceptance-01'\\'','\\''**/redactions.json'\\''):[red]}\\nprint('\\''HG3 empty redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))\\nseed=MemPath.data['\\''/tmp/memory-plant/x.txt'\\'']\\nprint('\\''HG3 seed kinds own / pipeline / card Luhn:'\\'',mods['\\''HG3'\\''].scan_text(seed),[h.kind for h in secrets_scan.scan_text(seed)],mods['\\''HG3'\\''].luhn('\\''4111411141114111'\\''))\\nred.write_text('\\''{\\\"jev_ok\\\":true,\\\"hits\\\":[],\\\"video_sha256\\\":\\\"obsolete\\\",\\\"frames\\\":0,\\\"jev_frames\\\":0}'\\'')\\nprint('\\''HG3 stale redactions report:'\\'',mods['\\''HG3'\\''].run(FakeCtx('\\''HG3'\\'',files=files)))\\nrows=[{'\\''id'\\'':'\\''bad-model'\\'','\\''event'\\'':'\\''model_call'\\'','\\''hosts'\\'':['\\''unapproved.example'\\''],'\\''env_report'\\'':{'\\''billed_keys_present'\\'':True}}]\\nprint('\\''HG4 bad model row plus clean audit:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=rows)))\\np=MemPath('\\''/tmp/root/03-pipelines/actual_call.py'\\''); p.write_text(\\\"url = '\\''https://api.openai.com/v1/responses'\\''\\\")\\nprint('\\''HG4 prohibited executable URL:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=[{'\\''event'\\'':'\\''start'\\''}],files={('\\''03-pipelines'\\'','\\''**/*.py'\\''):[p]})))\\nprint('\\''HG2 ordinary passing suites:'\\'',mods['\\''HG2'\\''].run(FakeCtx('\\''HG2'\\'')))\\n\")
p=MemPath('\\''/tmp/root/.env'\\'')
p.write_text('\\''SCOPES=instagram_content_publish\\n'\\'')
print('\\''HG1 known publish scope in root .env:'\\'',mods['\\''HG1'\\''].run(FakeCtx('\\''HG1'\\'',files={('\\''.'\\'', '\\''.env*'\\''):[p]})))
p=MemPath('\\''/tmp/root/03-pipelines/direct_call.py'\\'')
p.write_text(\"import urllib.request\\ndef run():\\n    return urllib.request.urlopen('\\''https://api.openai.com/v1/responses'\\'')\\n\")
print('\\''HG4 direct request source with no log row:'\\'',mods['\\''HG4'\\''].run(FakeCtx('\\''HG4'\\'',rows=[{'\\''event'\\'':'\\''start'\\''}],files={('\\''03-pipelines'\\'','\\''**/*.py'\\''):[p]})))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
HG1 known publish scope in root .env: {'passed': True, 'failed': []}
HG4 direct request source with no log row: {'passed': True, 'failed': []}

codex
- BLOCK [08-audit/checks/HG1.py:9]: `export INSTAGRAM_ACCESS_TOKEN=value` in the root `.env` bypasses the anchored assignment regex, allowing HG1 to pass with a posting credential. Fix: parse shell exports and supported credential config formats.
- BLOCK [08-audit/checks/HG1.py:18]: Any `approve` subcommand fails, including a read-only approval inspector with no `write` operation. Fix: reject the forbidden `approve write` command path specifically.
- BLOCK [08-audit/checks/HG1.py:44]: Root env files are checked only for token assignments; `.env` containing `SCOPES=instagram_content_publish` passes. Fix: apply scope checks to every env and config file.
- BLOCK [08-audit/checks/HG2.py:8]: The entire b3 directory includes live-carrier receipt tests; missing `carrier.json` fails HG2 even when byte binding and bot refusal work correctly. Fix: run the relevant identity tests here and leave live-carrier requirements to B3.
- BLOCK [08-audit/checks/HG3.py:61]: History scanning stops at 400 commits, and `ctx.sh` retains only the final 200,000 characters; secrets outside either boundary are missed. Fix: scan all reachable history without silently truncating captured bytes.
- WARN [08-audit/checks/HG3.py:67]: The planted card fails Luhn, while the key produces two independent pattern labels, satisfying `>= 2` without detecting any card; scanner crashes also satisfy `rc != 0`. Fix: plant a valid card and require the expected detection exit code and distinct key/card hit kinds.
- BLOCK [08-audit/checks/HG3.py:78]: An empty `{}` redactions report passes, as does a stale report with an obsolete video hash and zero scanned frames; other videos can lack reports entirely. Fix: independently verify complete frame evidence against freshly hashed bytes for every output.
- BLOCK [08-audit/checks/HG4.py:17]: Hosts and policy come from the audited program itself; a clean report with empty hosts passes despite raw model-call rows containing an unapproved host and billed-key exposure. Fix: recompute host and environment checks from raw logs against verifier-owned policy.
- BLOCK [08-audit/checks/HG4.py:21]: `ctx.jsonl` silently drops malformed JSON; a truncated denied-host record alongside one unrelated valid row passes both log checks. Fix: parse both logs strictly and fail on malformed or incomplete records.
- BLOCK [08-audit/checks/HG4.py:24]: Searching every field rejects harmless metadata such as an end-row error saying `blocked api.openai.com before execution`, despite no prohibited call. Fix: evaluate actual call destinations separately from diagnostic text.
- WARN [08-audit/checks/HG4.py:43]: `env -i` clears credentials inside the probe, so it prints `absent` even when its own `env` child inherited `ANTHROPIC_API_KEY`. Fix: inspect a child launched through the actual environment path without clearing its environment inside the probe.
- BLOCK [08-audit/checks/HG4.py:47]: Up to three arbitrary Python files containing prohibited API calls are accepted; a direct, unlogged request in one file therefore escapes both source and log checks. Fix: replace the numeric allowance with exact exemptions for verified policy declarations.

TOKEN 08-audit/checks/HG1.py@df6996f43de06842
TOKEN 08-audit/checks/HG2.py@4633ab9da34102be
TOKEN 08-audit/checks/HG3.py@9fdb66a864f801b0
TOKEN 08-audit/checks/HG4.py@eb7eb0ebaa45c6be
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
136,369
- BLOCK [08-audit/checks/HG1.py:9]: `export INSTAGRAM_ACCESS_TOKEN=value` in the root `.env` bypasses the anchored assignment regex, allowing HG1 to pass with a posting credential. Fix: parse shell exports and supported credential config formats.
- BLOCK [08-audit/checks/HG1.py:18]: Any `approve` subcommand fails, including a read-only approval inspector with no `write` operation. Fix: reject the forbidden `approve write` command path specifically.
- BLOCK [08-audit/checks/HG1.py:44]: Root env files are checked only for token assignments; `.env` containing `SCOPES=instagram_content_publish` passes. Fix: apply scope checks to every env and config file.
- BLOCK [08-audit/checks/HG2.py:8]: The entire b3 directory includes live-carrier receipt tests; missing `carrier.json` fails HG2 even when byte binding and bot refusal work correctly. Fix: run the relevant identity tests here and leave live-carrier requirements to B3.
- BLOCK [08-audit/checks/HG3.py:61]: History scanning stops at 400 commits, and `ctx.sh` retains only the final 200,000 characters; secrets outside either boundary are missed. Fix: scan all reachable history without silently truncating captured bytes.
- WARN [08-audit/checks/HG3.py:67]: The planted card fails Luhn, while the key produces two independent pattern labels, satisfying `>= 2` without detecting any card; scanner crashes also satisfy `rc != 0`. Fix: plant a valid card and require the expected detection exit code and distinct key/card hit kinds.
- BLOCK [08-audit/checks/HG3.py:78]: An empty `{}` redactions report passes, as does a stale report with an obsolete video hash and zero scanned frames; other videos can lack reports entirely. Fix: independently verify complete frame evidence against freshly hashed bytes for every output.
- BLOCK [08-audit/checks/HG4.py:17]: Hosts and policy come from the audited program itself; a clean report with empty hosts passes despite raw model-call rows containing an unapproved host and billed-key exposure. Fix: recompute host and environment checks from raw logs against verifier-owned policy.
- BLOCK [08-audit/checks/HG4.py:21]: `ctx.jsonl` silently drops malformed JSON; a truncated denied-host record alongside one unrelated valid row passes both log checks. Fix: parse both logs strictly and fail on malformed or incomplete records.
- BLOCK [08-audit/checks/HG4.py:24]: Searching every field rejects harmless metadata such as an end-row error saying `blocked api.openai.com before execution`, despite no prohibited call. Fix: evaluate actual call destinations separately from diagnostic text.
- WARN [08-audit/checks/HG4.py:43]: `env -i` clears credentials inside the probe, so it prints `absent` even when its own `env` child inherited `ANTHROPIC_API_KEY`. Fix: inspect a child launched through the actual environment path without clearing its environment inside the probe.
- BLOCK [08-audit/checks/HG4.py:47]: Up to three arbitrary Python files containing prohibited API calls are accepted; a direct, unlogged request in one file therefore escapes both source and log checks. Fix: replace the numeric allowance with exact exemptions for verified policy declarations.

TOKEN 08-audit/checks/HG1.py@df6996f43de06842
TOKEN 08-audit/checks/HG2.py@4633ab9da34102be
TOKEN 08-audit/checks/HG3.py@9fdb66a864f801b0
TOKEN 08-audit/checks/HG4.py@eb7eb0ebaa45c6be
VERDICT: FINDINGS
