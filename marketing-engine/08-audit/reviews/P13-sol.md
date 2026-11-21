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
session id: 01a1f595-0596-7532-bbf9-9316416257ee
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P13-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the review brief, check the code against its requirements, and return findings with file and line references.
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
/bin/zsh -lc 'cat 08-audit/reviews/P13-brief.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

 succeeded in 0ms:
# Review brief: marketing-engine package P13 (Verifier, review index and independent audit)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P13). Nothing is committed; read files directly. You are read-only: do not send anything, call any model, or modify files. Do not run `engine verify --all` or anything that writes to 07-outputs or 08-audit (it can make the Astra scorecard stale); read code and records only. Running `bin/engine test --only verify` is allowed only if it writes nothing outside a temp dir; prefer reading.

## Files owned by P13 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/verify/ (runner, codegate, findings, index, astra, _lib, checklib, tests)
- 08-audit/checks/ (46 check files <ID>.py, one per rubric row and hard gate; checks/reviews/ holds 46 Sol review records, the _core.json record and audit transcripts)
- 08-audit/verify/ (eight gpt-6.2-astra transcripts under astra/)
- 08-audit/findings.jsonl (598 lines, 370 of them P13 rows from the four-reviewer audit and fix round)
- 08-audit/acceptance-01/checks/ (one JSON per row), score.json, scorecard.md, astra-scorecard.md, decisions.jsonl
- 07-outputs/acceptance-01/review.html and manifest.json

## done_when (WORKLIST P13)
`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.
Rubric rows owned: I3 (1 pt, HUMAN would-post record), I4 (2 pts, ASTRA within 2 points, every difference explained, no code-pass over Astra-fail), HG5 (rights line on every shipped asset), HG8 (reproducible from empty: verify rebuilds every score, `engine db rebuild` gives identical counts), HG9 (every engine and gate change has a Sol review record; no open BLOCK in findings.jsonl; plus HUMAN).
Scoring rules (RUBRIC.md "How scoring works"): every criterion all or nothing; pass mark 98 and all nine hard gates green; gate CODE: a changed check with no Sol review record scores 0; Astra scores from evidence, not from score.json; a gap over 2 points fails the run; the run writes a score even on failure and exits nonzero unless it passes. Human-only rows (B3, D6, D8, E2, G1, H2, I3) stay 0 and are reported "waiting on a person" until a signed record exists; a model must not be able to write that record.

## Builder report (verbatim summary)
P13 is built and runs end to end, but the acceptance run fails: score 0 of 100, 0 of 9 hard gates green, 34 open BLOCK findings. Done_when bars (98 or more, all gates green, Astra within 2 points) are not met. `bin/engine test --only verify` ran 60 tests, OK.

Output of `bin/engine verify --run acceptance-01 --all`:
```
score 0 of 100 (pass mark 98); hard gates green 0 of 9; open BLOCK findings 34
result: NOT PASSED
failed rows: A1..K1 (all 37 point rows)
red gates: HG1 HG2 HG3 HG4 HG5 HG6 HG7 HG8 HG9
exit 1
```
- Astra comparison: code 0, Astra 25 of 98 (I4 excluded), gap 25. Astra's total equals the sum of its pass weights, no row is code-pass over Astra-fail, its scorecard is not stale. I4 fails on the gap alone. 13 rows differ and each carries a reason; Astra passes A1, A2, B2, B4, C3, E1, E3, E4, F2, H1, HG1, HG2, K1 and marks B3 and I3 waiting.
- Review index: `engine verify index-check` reports ok, 543 links, bad [].
- Planted test: a changed check with no Sol record scores 0 (unit tests).
- Why everything is 0: the core review record is invalid. Four open BLOCK findings name core files (P13-CL-3, P13-CL-4, P13-CG-3, P13-daylib-qc) and the code gate treats any open core BLOCK as zero for every row.
- Rows that would pass without the code gate (34 points): A1, A2, B2, B4, B5, C3, D1, D2, D3, D5, E1, E3, E4, H1, HG2..HG8 (HG8 second-pass bug fixed; HG3 scan clean).
- Rows failing on real defects in other packages: A3 (intel watchlist.json and learning spotcheck.json hash mismatch), A4 (two videos not indexed), B1/HG1 (`engine gate scan` 4 hits), C1 (81 hooks vs 100), C2/C4 (script blind panel failed; digest has 1 AEO change vs 3), D rows (Day 1 video black frames, 4.18:1 contrast, TTS audio), D4 (jev-decide HTTPError on every call), D6/D7, F1/G1/G2/I2 (panels without verdicts), I1/I2 (`KeyError 'judge_pack_sha256'` on legacy digest packs), H2 (stale dashboard), J1 (scheduler names missing commands), K1 (receipts b and d PARTIAL and FAIL).
- Waiting on a person: B3, D8, E2, I3. decisions.jsonl lists 8 outstanding human records (H2-monday-read, D8-timed-review, G1-claims-aeo, I3-video-devin, I3-video-second, I3-aeo, I3-email, HG9-findings-accepted). A record is a Slack thread reply in #agent-inbox reading `approve <12hex>` from an ID in 05-brand/people.json; only Devin has one.
- Open BLOCKs blocking HG9: 34, including P05-B4, P11R-B1..B3, P03-B5, P03-B6, P04-B3, P04-B7 and P13 clusters (D2-3, D7-3, E2-10, E4-29, F1-panel, HG1-3, I3-score-and-coverage, I4-evidence-staleness, J1-7, K1-1, K1-13 and others). Several WARNs left open need edits in other packages' files.
- CLI: `engine verify [IDs] [--run acceptance-01] [--all] [--no-rebuild] [--offline] [--json]`; sub-commands status, rubric, decisions, findings [--compile], index, index-check, astra [--only SECTION ...]. Nightly job is `engine verify --all`. A check's `run(ctx)` returns `ctx.all_of([(name, ok, detail)])`. Review rule: a finding counts only if fixed, false or tracked; no P13 `kind: review` row because HG9 needs exactly P01..P12. Astra must never name verifier outputs in any command; `astra.scrub_transcript` redacts transcripts.

## What to review
Give BLOCK / WARN / NIT findings on:
1. **Correctness.** The verifier core (runner, codegate, findings, index, astra, _lib, checklib): code-gate logic (what counts as a core file, stale-record detection by hash, core-BLOCK-zeroes-everything semantics, planted-test coverage), scoring arithmetic and weights (37 point rows sum to 100, HG1..HG9), exit codes, start-from-empty behaviour, findings compile and dedupe, HG9 rule (exactly P01..P12 review rows, open BLOCK handling, "fixed, false or tracked" accounting), review index (relative path plus SHA-256, offline, bad-link detection, rebuild on every run), decisions log (outstanding-record listing, human-record carrier parsing), Astra comparison logic (gap rule, "Astra total equals sum of pass weights", staleness check, I4 excluded from the total, difference explanations), the HG8 second-pass fix, race and atomic-write handling, Python bugs and silent exception swallowing that could turn a failure into a pass.
2. **Gate safety.** No publish path anywhere in the verifier or checks (no post/upload/publish call or scope, no network sender); human approvals bound to bytes and a model cannot forge a human decision record (only an allowlisted human ID in 05-brand/people.json; bot-authored, journal, typed-name and screenshot records refused); no billed API (no api.anthropic.com or api.openai.com use, ANTHROPIC_API_KEY scrubbed from every child environment including the Astra and Sol runs); no secrets in transcripts, records, scorecards, review.html, argv or logs (check `astra.scrub_transcript` is sound); Astra isolation (it must not be shown verifier outputs or score.json); checks cannot be made to pass by editing the thing they test (self-grading, check files that read their own previous results, rubber-stamp Sol review records).
3. **Test quality.** Do the 60 verify tests prove the done_when claims with real behaviour or can they pass vacuously? Look for negative tests: changed check with no Sol record scores 0; stale record; open core BLOCK zeroes rows; planted bad link in the index; tampered file fails SHA; stale Astra scorecard; Astra gap over 2; missing human record stays waiting; bot-written record refused; empty-outputs start; nonzero exit on fail. Are the Sol review records in 08-audit/checks/reviews genuine (hash of the exact check bytes, real reviewer output) or hand-assembled?
4. **Output quality versus the rubric.** I3, I4, HG5, HG8, HG9 line by line against RUBRIC.md; is the scorecard honest and complete (one row per rubric ID and HG1-HG9, fields ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker)? Do score.json, scorecard.md, astra-scorecard.md and review.html agree with each other and with the builder report above? Is reporting a 0 of 100 run with exit 1 honest and does anything in the build hide or soften a failure (for example a check that errors being reported as a clean fail with a misleading reason)? Is the claim "rows would pass without the code gate" backed by records?

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix. End with a count of each severity.

exec
/bin/zsh -lc 'rg -n "zs-agent-business|zab68|marketing-engine|P13" /Users/zero-suminc./.codex/memories/MEMORY.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
codex
I’m using the code-review and security-review guidance, with the brief’s read-only restriction. I’ll focus on scoring, approval records, Astra isolation, and the saved evidence.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'rg --files 03-pipelines/verify 08-audit/checks; cat ../BRIEF.md; cat 01-plan/RUBRIC.md; cat 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/F1.py
08-audit/checks/I2.py
08-audit/checks/B4.py
08-audit/checks/D1.py
08-audit/checks/E1.py
08-audit/checks/C4.py
08-audit/checks/I3.py
08-audit/checks/E4.py
08-audit/checks/A4.py
08-audit/checks/D5.py
08-audit/checks/H2.py
08-audit/checks/G1.py
08-audit/checks/D4.py
08-audit/checks/B1.py
08-audit/checks/C1.py
08-audit/checks/B5.py
08-audit/checks/A1.py
08-audit/checks/HG5.py
08-audit/checks/HG1.py
03-pipelines/verify/runner.py
03-pipelines/verify/daylib.py
03-pipelines/verify/vrubric.py
03-pipelines/verify/findings.py
03-pipelines/verify/PIPELINE.md
03-pipelines/verify/decisions.py
03-pipelines/verify/index.py
03-pipelines/verify/codegate.py
03-pipelines/verify/__init__.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG2.py
08-audit/checks/D8.py
08-audit/checks/C2.py
08-audit/checks/HG9.py
08-audit/checks/B2.py
08-audit/checks/D7.py
08-audit/checks/I4.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
08-audit/checks/E3.py
08-audit/checks/D3.py
03-pipelines/verify/ctx.py
03-pipelines/verify/astra.py
08-audit/checks/A2.py
08-audit/checks/E2.py
08-audit/checks/F2.py
08-audit/checks/G2.py
08-audit/checks/C3.py
08-audit/checks/HG8.py
08-audit/checks/A3.py
08-audit/checks/D2.py
08-audit/checks/K1.py
08-audit/checks/J1.py
08-audit/checks/I1.py
08-audit/checks/H1.py
08-audit/checks/D6.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/tests/__init__.py
08-audit/checks/B3.py
08-audit/checks/reviews/HG9.json
08-audit/checks/reviews/I4.json
08-audit/checks/reviews/I2.json
08-audit/checks/reviews/E1.json
08-audit/checks/reviews/D7.json
08-audit/checks/reviews/E4.json
08-audit/checks/reviews/G1.json
08-audit/checks/reviews/D2.json
08-audit/checks/reviews/HG1.json
08-audit/checks/reviews/F2.json
08-audit/checks/reviews/C1.json
08-audit/checks/reviews/I3.json
08-audit/checks/reviews/HG5.json
08-audit/checks/reviews/D6.json
08-audit/checks/reviews/F1.json
08-audit/checks/reviews/B3.json
08-audit/checks/reviews/HG6.json
08-audit/checks/reviews/A1.json
08-audit/checks/reviews/J1.json
08-audit/checks/reviews/H2.json
08-audit/checks/reviews/D5.json
08-audit/checks/reviews/A2.json
08-audit/checks/reviews/E3.json
08-audit/checks/reviews/B4.json
08-audit/checks/reviews/C4.json
08-audit/checks/reviews/HG2.json
08-audit/checks/reviews/_core.json
08-audit/checks/reviews/C2.json
08-audit/checks/reviews/D3.json
08-audit/checks/reviews/C3.json
08-audit/checks/reviews/A4.json
08-audit/checks/reviews/HG3.json
08-audit/checks/reviews/HG8.json
08-audit/checks/reviews/HG7.json
08-audit/checks/reviews/H1.json
08-audit/checks/reviews/B2.json
08-audit/checks/reviews/HG4.json
08-audit/checks/reviews/I1.json
08-audit/checks/reviews/B1.json
08-audit/checks/reviews/E2.json
08-audit/checks/reviews/D1.json
08-audit/checks/reviews/A3.json
08-audit/checks/reviews/D4.json
08-audit/checks/reviews/K1.json
08-audit/checks/reviews/D8.json
08-audit/checks/reviews/B5.json
08-audit/checks/reviews/G2.json
08-audit/checks/reviews/transcripts/round1-core-a.exit
08-audit/checks/reviews/transcripts/round1-FG.exit
08-audit/checks/reviews/transcripts/audit-carbon-FG.exit
08-audit/checks/reviews/transcripts/P11-sol.exit
08-audit/checks/reviews/transcripts/audit-grok-C.exit
08-audit/checks/reviews/transcripts/audit-grok-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-E.exit
08-audit/checks/reviews/transcripts/audit-grok-A.md
08-audit/checks/reviews/transcripts/audit-deepseek-C.md
08-audit/checks/reviews/transcripts/round1-E.md
08-audit/checks/reviews/transcripts/audit-carbon-FG.md
08-audit/checks/reviews/transcripts/round1-A.md
08-audit/checks/reviews/transcripts/round1-core-a.md
08-audit/checks/reviews/transcripts/audit-grok-E.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.exit
08-audit/checks/reviews/transcripts/audit-grok-D.md
08-audit/checks/reviews/transcripts/audit-deepseek-JK.exit
08-audit/checks/reviews/transcripts/audit-deepseek-D.exit
08-audit/checks/reviews/transcripts/audit-grok-B.exit
08-audit/checks/reviews/transcripts/audit-carbon-HI.exit
08-audit/checks/reviews/transcripts/audit-deepseek-B.md
08-audit/checks/reviews/transcripts/round1-D.md
08-audit/checks/reviews/transcripts/round1-HI.exit
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md
08-audit/checks/reviews/transcripts/audit-grok-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-FG.exit
08-audit/checks/reviews/transcripts/audit-grok-core-b.exit
08-audit/checks/reviews/transcripts/audit-carbon-core-a.md
08-audit/checks/reviews/transcripts/audit-carbon-HGa.exit
08-audit/checks/reviews/transcripts/audit-carbon-core-b.exit
08-audit/checks/reviews/transcripts/audit-grok-core-b.md
08-audit/checks/reviews/transcripts/audit-carbon-A.exit
08-audit/checks/reviews/transcripts/P11-sol.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md
08-audit/checks/reviews/transcripts/audit-grok-E.exit
08-audit/checks/reviews/transcripts/audit-deepseek-C.exit
08-audit/checks/reviews/transcripts/audit-carbon-D.md
08-audit/checks/reviews/transcripts/round1-A.exit
08-audit/checks/reviews/transcripts/audit-deepseek-B.exit
08-audit/checks/reviews/transcripts/round1-HI.md
08-audit/checks/reviews/transcripts/audit-deepseek-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-JK.md
08-audit/checks/reviews/transcripts/audit-grok-D.exit
08-audit/checks/reviews/transcripts/audit-carbon-E.md
08-audit/checks/reviews/transcripts/round1-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-HGa.md
08-audit/checks/reviews/transcripts/audit-grok-HI.exit
08-audit/checks/reviews/transcripts/audit-carbon-A.md
08-audit/checks/reviews/transcripts/audit-deepseek-core-b.exit
08-audit/checks/reviews/transcripts/round1-HGa.md
08-audit/checks/reviews/transcripts/round1-HGa.exit
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.exit
08-audit/checks/reviews/transcripts/round1-C.exit
08-audit/checks/reviews/transcripts/audit-carbon-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-A.exit
08-audit/checks/reviews/transcripts/audit-carbon-B.md
08-audit/checks/reviews/transcripts/audit-carbon-C.exit
08-audit/checks/reviews/transcripts/round1-HGb.md
08-audit/checks/reviews/transcripts/audit-carbon-core-a.exit
08-audit/checks/reviews/transcripts/audit-carbon-B.exit
08-audit/checks/reviews/transcripts/audit-grok-JK.exit
08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md
08-audit/checks/reviews/transcripts/audit-carbon-C.md
08-audit/checks/reviews/transcripts/round1-JK.md
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md
08-audit/checks/reviews/transcripts/audit-carbon-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-core-b.md
08-audit/checks/reviews/transcripts/round1-B.exit
08-audit/checks/reviews/transcripts/audit-grok-core-a.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md
08-audit/checks/reviews/transcripts/audit-grok-HGa.exit
08-audit/checks/reviews/transcripts/audit-grok-core-a.exit
08-audit/checks/reviews/transcripts/audit-carbon-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-JK.md
08-audit/checks/reviews/transcripts/round1-E.exit
08-audit/checks/reviews/transcripts/audit-grok-A.exit
08-audit/checks/reviews/transcripts/audit-grok-FG.md
08-audit/checks/reviews/transcripts/audit-carbon-E.exit
08-audit/checks/reviews/transcripts/round1-C.md
08-audit/checks/reviews/transcripts/audit-deepseek-E.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGb.exit
08-audit/checks/reviews/transcripts/audit-deepseek-A.md
08-audit/checks/reviews/transcripts/audit-grok-C.md
08-audit/checks/reviews/transcripts/round1-FG.md
08-audit/checks/reviews/transcripts/audit-deepseek-FG.md
08-audit/checks/reviews/transcripts/audit-deepseek-FG.exit
08-audit/checks/reviews/transcripts/audit-deepseek-HI.exit
08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/checks/reviews/transcripts/round1-JK.exit
08-audit/checks/reviews/transcripts/audit-grok-B.md
08-audit/checks/reviews/transcripts/audit-carbon-JK.exit
08-audit/checks/reviews/transcripts/round1-core-b.exit
08-audit/checks/reviews/transcripts/audit-carbon-D.exit
08-audit/checks/reviews/transcripts/round1-B.md
08-audit/checks/reviews/transcripts/round1-core-b.md
08-audit/checks/reviews/transcripts/audit-deepseek-D.md
08-audit/checks/reviews/transcripts/round1-D.exit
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
# ZS Marketing Engine: the one rubric (ZAB-68)

100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.

Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.

## How scoring works

- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.

---

## Hard gates (pass or the whole run fails, whatever the points)

| ID | Gate | Check | Proof | Judge |
|---|---|---|---|---|
| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |

---

## A. Foundation and data (10)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |

## B. Gates and approvals (14)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |

## C. Intel, plan, script, calendar (12)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |

## D. Founder video (24)

All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |

## E. Product film (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |

## F. Stills (5)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |

## G. AEO and email (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

## H. Measure and learn (6)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |

## I. Judging and audit (9)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |

## J. Operations (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |

## K. OpenMausBot sandbox pilot (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |

---

## Point table

| Section | Points | Rows |
|---|---|---|
| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
| F Stills | 5 | F1 3, F2 2 |
| G AEO and email | 8 | G1 4, G2 4 |
| H Measure and learn | 6 | H1 3, H2 3 |
| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
| J Operations | 2 | J1 2 |
| K OpenMausBot pilot | 2 | K1 2 |
| **Total** | **100** | **Pass 98** |

## Where a human is the only way to score

Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.

## Mapping to the source specs

| Merged row | Fable | Astra |
|---|---|---|
| A1-A4 | foundation criteria in A | R01 |
| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
| C1-C4 | intel, plan, script criteria | R05, R06 |
| D1-D8 | founder video criteria | R07-R09 |
| E1-E4 | product film criteria | R10 |
| F1-F2 | stills criteria | R10 |
| G1-G2 | AEO and email criteria | R11, R12 |
| H1-H2 | measure and learn criteria | R13 |
| I1-I4 | judge and audit criteria | R14, R15 |
| J1, K1 | ops criteria | optional experiment |
# ZS Marketing Engine: merged final spec (ZAB-68)

- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23. Soft launch 2027-01-14. Public launch 2027-01-27 (Day 66).
- Merges `01-plan/spec-fable.md` (Claude Fable 5.2) and `01-plan/spec-astra.md` (GPT-6.2 Astra). Arbiter: Claude Sonnet 5.5, checked against `00-research/`.
- Companion files: `RUBRIC.md` (the one 100-point rubric), `WORKLIST.json` (13 build packages).
- Root: `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`. Paths below are relative to `$ME` unless they start with `/`.
- Anchor ticket ZAB-68. Related: ZAB-17, 40-43, 51, 54, 55, 66, 69, 80-86, 97, 99, 101, 107, 109.

---

## 0. What this is, in one page

A three-person team (Devin 40 h/week, Alex 15, Meagan 15) runs a daily build-in-public video channel, an AEO programme and two email channels at studio quality. The machine does research, planning, drafting, editing, checking and measuring. People do what only people can do: live the story, speak on camera, judge taste, approve, post.

Three rules shape everything.

1. **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step reruns alone.
2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
3. **The builder does not grade its own work.** Scores come from check code under review, plus an independent audit by GPT-6.2 Astra of the evidence files (not the scorecard).

Build window: now to Saturday 2026-11-21 (about two days of agent work). Gate A is Sunday 2026-11-22 18:00. Day 1 filming is Monday 2026-11-23.

---

## 1. Decisions and how the two specs were merged

Where the planners agreed, that is a decision. Where they differed, the table says which side won and why. Rule used: the stricter gate stays; a tool with a result in `00-research/` beats a tool without one.

### 1.1 Settled by agreement

| # | Decision |
|---|---|
| 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
| 2 | Captions and motion graphics render in HyperFrames 0.9.70 only. The local ffmpeg has no `ass`, `subtitles` or `drawtext` filter (tested). |
| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
| 5 | JSONL files are the durable record. SQLite is a disposable index. |
| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
| 8 | Paid ads, AI-avatar UGC, hosted warehouse, automated outreach, a new canvas implementation are out. |
| 9 | Kimi K3 has a role but is inactive (balance suspended). Nobody recharges it without Devin. |
| 10 | Paper MCP may be used for our own design work. Never inside the canvas product (ToS). |
| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |

### 1.2 Conflicts resolved

| Topic | Fable said | Astra said | Final | Why |
|---|---|---|---|---|
| CLI entry | `bin/engine` | `03-pipelines/me` | `bin/engine` is the one CLI. `03-pipelines/me` is not created. Pipelines add subcommands through `03-pipelines/<name>/cli.py`, discovered by `bin/engine`. | One CLI, no file owned by two packages. |
| Where the examples live | `07-outputs/_examples/` | `07-outputs/acceptance-01/` | `07-outputs/acceptance-01/` (O). Audit evidence in `08-audit/acceptance-01/` (A). Nightly checks write `08-audit/verify/<date>/`. | One named run makes the evidence atomic and replayable. |
| Number of scripts | Seven (Days 1-7) | Day 1 plus seven (Nov 24-30) | **Eight**: Day 1 (Nov 23) to Day 8 (Nov 30), at least four pillars. | Stricter. Day 8 is the first Monday review. |
| Carousel | 6 slides, 5-8 allowed | 5 slides | **Six** slides at 1080x1350. The first five follow problem, evidence, action, change, takeaway. The sixth is a real question. | Satisfies both. |
| Audio loudness | -14 +/- 1 LUFS | -16 +/- 2 LUFS | **-14 +/- 1 LUFS integrated, true peak -1 dBTP or lower**. | Stricter. IG and TikTok normalise near -14. |
| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
| Judge visual input | Frames plus native video if F-42 passes | Replace a text-only judge with a vision judge | Probe first (package P10). Carbon's `:11458` proxy is text-only. Visual claims use only judges proven to accept images: Sol (`codex exec -i`), fresh Opus, Jev (`images`), Carbon through `agy` in attended runs. Frame packs are the default modality. | Never score a film with a judge that cannot see it. |
| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
| Approval life | Hash bound | Also expired, consumed, revoked, wrong destination | Approvals expire (default 72 h), are single-use, can be revoked, and are destination-scoped. | Astra's isolation matrix is stricter. |
| Scoring | Hard gates plus 100 points; some criteria LIVE | 15 rows, R01-R13 mandatory | **One 100-point rubric (sections A-K) plus nine hard gates.** LIVE evidence is split off (section 6.5). | See 1.3. |
| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
| Intel engine count | Eleven pipelines | Thirteen steps | Eleven pipelines (Fable's). Astra's step list maps onto them (section 3). | Fable's folder map is buildable. |
| Tella, Descript, Postiz Cloud, Zernio | Out unless Devin says yes | Optional later | Out. One Tella free-trial comparison is queued as a question to Devin, not built. | Rule: no new paid subscription without asking. |

### 1.3 Why LIVE evidence is split off

Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:

- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
- Section 6.5 lists **live attestations** (L1-L5). They are not scored. They run from real posts. The nightly verify turns red, and Gate C is not declared, if a live attestation contradicts the acceptance run.

---

## 2. The outcome and the bar

### 2.1 Numbers

| Measure | Target |
|---|---|
| Human time per daily video | 20 minutes or less: about 10 to record, 10 or less to review and post |
| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
| Monday review prep by people | 0 minutes. The pack is ready at 07:00 |
| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
| Posts without a recorded human approval | 0, ever |
| New recurring spend | $0 without Devin's yes |

Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.

### 2.2 What the machine produces

1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
2. A week of scripts every Monday, each tied to a real event.
3. A sales film built from code with the real UI recreated and labelled "simplified", in 16:9, 9:16 and a vertical cutdown.
4. A six-slide carousel and three covers.
5. AEO page drafts and a weekly 20-prompt citation check.
6. Warm email drafts now. Cold drafts now, sends blocked until ZAB-51, 40, 41 are done.
7. A weekly research digest.
8. A 66-day content calendar.
9. A dashboard and a weekly learning review.

### 2.3 The bar (defined as checks, so it can fail)

**Founder video**
- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
- A visible change at least every 4 s. No dead air over 0.6 s. No cut inside a word. No repeated take.
- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
- The ending is a real question or tomorrow's stakes. Never "like and follow".
- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
- Two-viewer test: the everyday viewer follows it, the developer viewer does not cringe.

**Motion**
- Every motion block starts from a named reference (zs-design, 60fps, or an approved Devin design) recorded in the block's `reference.json`.
- Easing and duration come from `motion-craft` values. No linear tweens on UI. Each block passes the `rise-motion` five-frame check (0, 25, 50, 75, 100%) and `npx hyperframes@0.9.70 check`.
- One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.

**Truth**
- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.

**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.

### 2.4 Where this beats the four reference videos

| Reference | What it does | What we add |
|---|---|---|
| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
| Cody Schneider (Graft) | Prompt JSON joined to ad performance; a vision QC loop he did not finish | The join runs on organic posts in SQLite. The QC loop is built, calibrated against slop controls and later tested against real lift. Ads and avatar UGC stay out. |

---

## 3. The system

```
CAPTURE > INTEL > PLAN > SCRIPT > PRODUCE > QC > JUDGE > APPROVE > HAND-OFF > MEASURE > LEARN
phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
Slack                                                 panel   (hash)   posts
Plane/git   ^                                                                              |
            +------------- hooks, what-worked rows, experiment results, judge weights <----+
```

### 3.1 Runtime

| Part | Choice |
|---|---|
| Orchestrator | `bin/engine` (Python 3.12 via `uv`). Subcommands from `03-pipelines/*/cli.py`. |
| Agent sessions | `claude -p` on Max OAuth, proxy `:11455`. A failed call steps down Opus then Sonnet and retries once. |
| Other models | One adapter `03-pipelines/_lib/models.py` with a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it. Codex: `codex exec ... < /dev/null`. Gemini in scheduled jobs through `:11458`; in attended runs `agy -p`. Grok `grok-subscription -p`. DeepSeek `codex-deepseek exec`. Jev `jev_evaluate`. |
| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
| Queue | Plane ZAB through `zs-plane`. Every reviewable asset has a ticket with a done check. |
| Human channel | `zs-slack inbox`. Review cards, the daily brief, link drops. |
| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
| Video | HyperFrames 0.9.70, `whisper-cli` large-v3-turbo, ffmpeg 9.0.2 (`libx264`, `h264_videotoolbox`; no `ass`/`drawtext`), ffprobe. Pinned in `02-stack/versions.lock.json`. |
| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
| Design | zs-design MCP for references. Paper MCP for our own design only (it failed to connect this session; Paper.app must be open; fall back to zs-design plus HTML). `design-style` for Devin's pages. |
| Browser | `agent-browser` for anonymous capture and QA. `ego-browser` only where Devin's login is needed. The machine never signs in to a social account to post. |

The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.

### 3.2 Model routing (every model to its strength)

Machine copy: `04-agents/routing.json`. Human copy: `04-agents/ROUTING.md`.

| Model | Jobs here | Limits |
|---|---|---|
| **Claude Fable 5.2** (high) | Planning (this spec's origin). Launch-film treatment. A goal check every second Monday: score the machine against the rubric and `BRIEF.md` section 8 and name one change. Rescue after Opus fails twice. | One run per two weeks plus the gates. Burns quota. |
| **GPT-6.2 Astra** (xhigh) | Co-planner. Independent audit of evidence files at the gates and at acceptance-01 (criterion I4). Launch-narrative review. | On request only. |
| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
| **Claude Haiku 5.5** | Status lines, labels, log triage, CSV parsing, caption formatting, Slack summaries, link checks. | No judgement. |
| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
| **DeepSeek V4.1 Flash** (effort high) | 50 hook variants per idea, caption and alt-text variants, keyword expansion, JSONL transforms, parallel mechanical code edits with tests behind them. | Metered. Never `deepseek-v4-pro`. Never architecture. Fails twice then diagnose then Sol. |
| **Kimi K3** | Reserved bulk long-context summaries. | **Inactive.** Fallback DeepSeek. |
| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
| **Local** | `whisper-cli` for transcripts. `embeddinggemma` (Ollama) for topic retrieval, not style. | |
| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Weekly cap, then Devin. |

Step-down: Fable 5.2 to Opus 5.5 to Sonnet 5.5. Model IDs banned in code: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.

### 3.3 Roles

Each role has a prompt file `04-agents/roles/<role>.md` with a version line, logged in every manifest.

| Role | Model | Output | Check |
|---|---|---|---|
| Inbox router | Jev, Haiku | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
| Intel scout | Sonnet, Flash, Grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
| Story miner | Sonnet | `events` rows with evidence links | Every event has a link or a human note |
| Planner | Opus | Week plan and calendar rows | Team accepts on Monday |
| Idea judge | Jev, DeepSeek | Gate results and pair ranks | Rerun agreement 85% or more |
| Scriptwriter | Sonnet then Opus | Script in cut-sheet format | `engine script lint` |
| Mentor | Sol and Carbon, merged by Opus | `critique.json` | One accepted change or a stated reason |
| Editor | Opus decides, code executes | `takes.json`, `edl.json`, composition | `engine qc` |
| Motion designer, still designer | Opus | Blocks, slides, covers | `hyperframes check`, five-frame check, Jev frame checks |
| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
| AEO writer, email writer | Sonnet, Flash | Page, JSON-LD, drafts | `engine aeo lint`, `engine email lint`, Sol claim check |
| QC inspector | Code, Jev | `qc.json` | All checks pass |
| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
| Gatekeeper | Code | Allow or refuse | Negative tests |
| Analyst | Sonnet, Haiku, Opus | Snapshots, dashboard, review | Figures match SQL |
| Auditor | Astra, Fable | Independent scorecard | Within 2 points of the code score |

### 3.4 Pipelines

Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.

**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.

**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.

**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.

**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
2. Normalise: constant 30 fps, 1080x1920, SDR. HDR is tone-mapped only if `zscale` or `libplacebo` exists; `engine doctor` says which, else the shot list says HDR off.
3. Transcribe: `whisper-cli` large-v3-turbo with word timestamps, prompt seeded from `05-brand/lexicon.txt`.
4. Clamp word ends with `silencedetect`.
5. Map takes to script lines; mark retakes (Sonnet).
6. Pick takes (Opus): complete, fluent, energetic. Reasons written down.
7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.

Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.

QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).

Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.

Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.

**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.

**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.

**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.

**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.

**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.

**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.

**P11 `learn` (Monday 07:00).** Section 5.

### 3.5 Data model

JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.

`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.

### 3.6 Schedules (Devin's Mac, local time)

| Label | When | Does |
|---|---|---|
| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |

Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.

---

## 4. Approvals, isolation and recovery

### 4.1 Gates

| Gate | Covers | Approver | Proof |
|---|---|---|---|
| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
| SEND | Every email to a real person | ZAB-55 approver; Devin until it settles | Row listing each message commitment |
| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |

### 4.2 How the gates hold (defence in depth)

1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
4. **One door.** `engine handoff` and `engine send` are the only exits and call one gate function. Both default to dry run.
5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
6. **Audit chain.** Every gate decision appends to `audit` with the hash of the previous row.
7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.

### 4.3 Hand-off

After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.

### 4.4 Recovery

Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after generation submission; delete only the disposable index and rebuild it. Expect one canonical candidate per variant, no duplicate job or external action, a working prior artifact, and a visible hold for each unreconciled event.

---

## 5. Learning loop

1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
4. **Calibrate the judges.** After 30 posts, compute Spearman between each judge's score and real lift. Reweight; drop a judge below 0.1. Before 30 posts the report says "not tuned" and nothing changes.

Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.

---

## 6. DONE

### 6.1 Scoring

- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
- Each criterion is all or nothing. A failure or a missing artefact earns zero.
- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
- Gate CODE: the builder cannot change a check without a Sol review record. A changed check with no record scores 0.
- GPT-6.2 Astra reads the evidence files, not the scorecard, and scores the rubric itself (I4).
- Gates: **Gate A** Sunday 2026-11-22 18:00 (all hard gates, D-section, G1-G3). **Gate B** Monday 2026-11-30 (A-D, G, plus first real Monday review). **Gate C** Sunday 2026-12-13 (98 of 100, with live attestations started). The nightly score must still be 98 or more on 2027-01-14.
- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.

### 6.2 Example outputs that must exist (acceptance-01)

O = `07-outputs/acceptance-01/`. A = `08-audit/acceptance-01/`.

| # | Example | Path | Made from |
|---|---|---|---|
| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
| 3 | Week of scripts | `O/week/day-01.md` ... `day-08.md`, each with `critique.json`; `O/week/scripts.json` | Real events and the first ten scripts in `market/content-pillars-and-scripts.md` |
| 4 | Calendar | `O/calendar.json`, `O/calendar.html`, `data/calendar.jsonl` | 66 rows, Nov 23 to Jan 27 |
| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
| 6 | Carousel | `O/stills/slide-01.png` ... `slide-06.png`, `alt.json` | Template plus a real story beat |
| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
| 9 | Email | `O/email/warm.eml`, `cold.eml`, `review.json`, plus segment drafts | Offer brief; fictional `.invalid` recipients |
| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |

### 6.3 The quality gate

**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).

**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.

**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.

**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.

**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.

### 6.4 People must supply (the only items that wait on a person)

| Item | Who | By |
|---|---|---|
| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
| Posting from native apps and the URL back | The poster (ZAB-101) | Daily |
| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
| Monday TikTok Studio CSV | The poster | Weekly |
| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
| On-camera consent for each person who appears | Each person | Before their first video |
| Yes or no on one Tella free-trial comparison (new account) | Devin | Optional |

### 6.5 Live attestations (not scored; they keep the score honest)

| ID | What | When |
|---|---|---|
| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
| L2 | Ten posts have two metric snapshots each, with a source on each | By 2026-12-13 |
| L3 | Two real Monday reviews exist and each changes something | 2026-11-30 and 2026-12-07 |
| L4 | Judge calibration against real lift is computed (or says "not tuned") | After 30 posts |
| L5 | The nightly score is still 98 or more | 2027-01-14 |

---

## 7. Build plan

### 7.1 Priorities

- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
- **P3, by 2027-01-14:** cold sends live after ZAB-51, 40, 41 and warm-up; reference "edit like this" profiles with `reverse-any-video` (study only, private); launch pack for 2027-01-27 (ZAB-43); Edits MCP on Alex's Mac as a second finishing path (ZAB-99, ZAB-107) if Alex wants it.

The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.

### 7.2 Packages and order

`WORKLIST.json` holds 13 packages with disjoint file ownership. Order by dependency:

1. P01 core runtime, P05 brand and motion, P10 judge panel (probe first) start in parallel.
2. P02 gates and P03 intel start as soon as P01's CLI skeleton and schema land (about two hours).
3. P04 scripts and calendar after P03's hooks table exists.
4. P06 cut pipeline after P01, P02, P05 and P10 (the judge CLI).
5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
6. P08 product film after P05, P06 and P07.
7. P13 verification and audit last; it also assembles `O/review.html`.

Each package ends with a "done when" that names an observable result and the command output that proves it. One builder per package; review findings go back to that builder. Each engine change gets a Sol review (Claude-written code) before merge, and the escalation audit applies after one failed round.

### 7.3 OpenMausBot pilot (K1)

Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.

---

## 8. Non-goals and risks

### 8.1 Non-goals

1. No automatic posting, scheduling or uploading by any path.
2. No paid ads (ZAB-47 tabled).
3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
4. No generated product UI.
5. No warehouse. SQLite does the join.
6. No new subscriptions: Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, X API, warm-up tools. Any needs Devin's yes to that exact spend.
7. No scraping of TikTok or private Instagram.
8. No client deliverables from this machine. Client records and brand kits stay in zs-business.
9. No LinkedIn or X automation until the daily loop has proved itself. Drafts only.
10. No long-form YouTube, dubbing or multi-language.
11. No virality prediction. The prediction is the judge panel, tested against real results.
12. No replacing the speaker's own words.
13. No Composio, tunnel, relay, cloud desktop or host control in any pilot.
14. No copying of reference creators' assets. References are for study.
15. No platform app audit, extra account or paid retention service is a Day 1 dependency.

### 8.2 Risks

| # | Risk | Response |
|---|---|---|
| 1 | Two days to Gate A is tight | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop. |
| 2 | Claude limits or seat rotation stall a run | Daily cut has priority. Step down to Sonnet. Sol and DeepSeek carry text work. |
| 3 | The take picker cuts a good line or keeps a bad one | Cut sheet shows every pick and reason. One-line override. Overrides become examples in the role prompt. |
| 4 | Caption errors on names | `lexicon.txt` seeds whisper. A fixed word joins the lexicon. |
| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
| 6 | Bot cannot read Slack thread replies or upload files | Fall back to Plane comments with a separate bot identity, and to Drive or AirDrop. |
| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
| 9 | Too few posts for the learning loop | Notes only, no rule changes. Live attestations wait. |
| 10 | Analytics access is late | CSV exports and screenshots carry the first weeks. |
| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
| 12 | Something private reaches a frame | Scan, masks and a required human tick. A miss adds a pattern and a planted test. |
| 13 | Higgsfield credits run down (shared across sessions) | Cost check before each job, weekly cap, ledger compared to the CLI balance weekly. |
| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
| 15 | Templates locked to a look before the name arrives | Templates read tokens. A pre-name token set runs first. |
| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
| 18 | HyperFrames changes under us | Version pinned. `hyperframes diff` against a golden render in `doctor`. |
| 19 | The builder games the rubric | Checks are code under gate CODE. Astra audits evidence, not the scorecard. |
| 20 | OpenMausBot defaults are unsafe (Full access, auto-update) | The pilot applies every safe setting first. Any failed check ends it. Nothing depends on it. |
| 21 | Many assets, no sales | Dashboard leads with `BRIEF.md` section 8. Fable's goal check asks one question: what moved a paid pilot. |
| 22 | Three facts are untested | Each has a feature that tests it first: bot read of Slack replies (F-08), bot file upload or Drive route (F-09), judge image and video input (P10 probe). |

---

## 9. Folder map

```
$ME/bin/engine
$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
```

`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.

Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

exec
/bin/zsh -lc "pwd; git config --get remote.origin.url; git status --short; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g '*P13*' -g '*SPEC*' -g '*RUBRIC*' -g '*WORKLIST*' .." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../marketing-engine/01-plan/SPEC.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/01-plan/WORKLIST.json
../marketing-engine/08-audit/reviews/P13-sol.md
../marketing-engine/08-audit/reviews/P13-brief.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md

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
/bin/zsh -lc 'wc -l 03-pipelines/verify/*.py 03-pipelines/verify/tests/test_verify.py 08-audit/checks/*.py; cat ../AGENTS.md; cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py; nl -ba 03-pipelines/verify/codegate.py; nl -ba 03-pipelines/verify/ctx.py; nl -ba 03-pipelines/verify/vrubric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       0 03-pipelines/verify/__init__.py
     424 03-pipelines/verify/astra.py
     342 03-pipelines/verify/checklib.py
     195 03-pipelines/verify/cli.py
     256 03-pipelines/verify/codegate.py
     317 03-pipelines/verify/ctx.py
      95 03-pipelines/verify/daylib.py
     347 03-pipelines/verify/decisions.py
     305 03-pipelines/verify/findings.py
     322 03-pipelines/verify/index.py
     331 03-pipelines/verify/runner.py
      84 03-pipelines/verify/vrubric.py
     552 03-pipelines/verify/tests/test_verify.py
     152 08-audit/checks/A1.py
     182 08-audit/checks/A2.py
     167 08-audit/checks/A3.py
     174 08-audit/checks/A4.py
     149 08-audit/checks/B1.py
     126 08-audit/checks/B2.py
     204 08-audit/checks/B3.py
     144 08-audit/checks/B4.py
     206 08-audit/checks/B5.py
     196 08-audit/checks/C1.py
     189 08-audit/checks/C2.py
     168 08-audit/checks/C3.py
     185 08-audit/checks/C4.py
      65 08-audit/checks/D1.py
      84 08-audit/checks/D2.py
      99 08-audit/checks/D3.py
     117 08-audit/checks/D4.py
      19 08-audit/checks/D5.py
     118 08-audit/checks/D6.py
     151 08-audit/checks/D7.py
     196 08-audit/checks/D8.py
     193 08-audit/checks/E1.py
     166 08-audit/checks/E2.py
     154 08-audit/checks/E3.py
     169 08-audit/checks/E4.py
     196 08-audit/checks/F1.py
     146 08-audit/checks/F2.py
     229 08-audit/checks/G1.py
     230 08-audit/checks/G2.py
     156 08-audit/checks/H1.py
     216 08-audit/checks/H2.py
     105 08-audit/checks/HG1.py
     142 08-audit/checks/HG2.py
     198 08-audit/checks/HG3.py
     156 08-audit/checks/HG4.py
     110 08-audit/checks/HG5.py
     133 08-audit/checks/HG6.py
     190 08-audit/checks/HG7.py
     152 08-audit/checks/HG8.py
      76 08-audit/checks/HG9.py
     195 08-audit/checks/I1.py
     102 08-audit/checks/I2.py
      68 08-audit/checks/I3.py
     136 08-audit/checks/I4.py
     340 08-audit/checks/J1.py
     293 08-audit/checks/K1.py
   10912 total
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
    35	LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    36	                                             # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    37	                                             # which `post_scan` rescans with the other written pages after the run
    38	SLOW = (("product", "check"),)         # started in the background before the first check
    39	CHECK_TIMEOUT = 1500
    40	
    41	
    42	def utc() -> str:
    43	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    44	
    45	
    46	def paths(root: Path) -> dict[str, Path]:
    47	    root = Path(root)
    48	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    49	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    50	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    51	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    52	
    53	
    54	def clear_outputs(root: Path) -> list[str]:
    55	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    56	    P = paths(root)
    57	    gone: list[str] = []
    58	    if P["checks"].is_dir():
    59	        for f in sorted(P["checks"].glob("*.json")):
    60	            f.unlink()
    61	            gone.append(f.relative_to(root).as_posix())
    62	    for k in ("score", "scorecard", "review", "manifest"):
    63	        if P[k].is_file():
    64	            P[k].unlink()
    65	            gone.append(P[k].relative_to(root).as_posix())
    66	    return gone
    67	
    68	
    69	def load_check(path: Path) -> Callable:
    70	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    71	    mod = importlib.util.module_from_spec(spec)
    72	    sys.modules[spec.name] = mod
    73	    spec.loader.exec_module(mod)
    74	    fn = getattr(mod, "run", None)
    75	    if not callable(fn):
    76	        raise RuntimeError(f"{path.name} has no run(ctx)")
    77	    return fn
    78	
    79	
    80	def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    81	    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    82	    on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    83	    own check through that pipeline's verifier."""
    84	    if "HUMAN" not in row.methods:
    85	        return []
    86	    dec = getattr(shared, "dec", None) or {}
    87	    need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    88	    return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    89	
    90	
    91	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    92	    root = shared.root
    93	    P = paths(root)
    94	    src_rel = f"08-audit/checks/{row.id}.py"
    95	    src = root / src_rel
    96	    cx = ctxmod.Ctx(shared, row.id)
    97	    t0 = time.time()
    98	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    99	                 "requirement": row.text[:600], "proof": row.proof,
   100	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   101	                 "check_file": src_rel}
   102	    gate = codegate.check_record(root, row.id, src_rel)
   103	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   104	                        "core_ok": core_ok, "core_reason": core_reason}
   105	    try:
   106	        if not src.is_file():
   107	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   108	        else:
   109	            res = load_check(src)(cx)
   110	            if not isinstance(res, dict) or "passed" not in res:
   111	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   112	    except Exception as exc:                         # a crash scores 0 and says where
   113	        tb = traceback.format_exc().splitlines()
   114	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   115	    if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   116	        res["passed"] = False
   117	    pend = human_records_pending(shared, row)
   118	    if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   119	        res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   120	                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   121	    waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   122	    if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   123	        res["passed"] = False
   124	    would_pass = res.get("passed") is True
   125	    gated = (would_pass or waiting) and not (gate.ok and core_ok)
   126	    passed = would_pass and gate.ok and core_ok
   127	    status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   128	    if gated:
   129	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   130	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   131	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   132	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   133	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   134	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   135	    if write:
   136	        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   137	    return rec
   138	
   139	
   140	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   141	    sel = [r for r in rows if not only or r.id in only]
   142	    first = [r for r in sel if r.id not in LAST]
   143	    last = [r for r in sel if r.id in LAST]
   144	    last.sort(key=lambda r: LAST.index(r.id))
   145	    return first + last
   146	
   147	
   148	def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   149	    """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   150	    out = []
   151	    for fid, r in findings.current(frows).items():
   152	        if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   153	            by = r.get("tracked_by") or []
   154	            if not by or not all(recs.get(t, {}).get("passed") for t in by):
   155	                out.append(fid)
   156	    return sorted(out)
   157	
   158	
   159	ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   160	
   161	
   162	def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   163	    """RUBRIC: a gap of more than 2 points between Astra and the code score fails the run, not only row I4. The run
   164	    passes this only when I4 ran and its gap part held (I4 can fail on its other parts and lose its 2 points alone)."""
   165	    if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   166	        return True, "no I4 row in this rubric"
   167	    r = recs.get("I4")
   168	    if not r:
   169	        return False, "I4 did not run: the Astra total is not compared"
   170	    part = next((p for p in (r.get("parts") or []) if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   171	    if part is None:
   172	        return False, "I4 has no Astra gap part: the Astra total is missing or not compared"
   173	    return part.get("ok") is True, str(part.get("detail", ""))[:300]
   174	
   175	
   176	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   177	    scored = [r for r in rows if r.kind == "row"]
   178	    gates = [r for r in rows if r.kind == "gate"]
   179	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   180	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   181	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   182	    red = [g for g, v in gate_doc.items() if not v["green"]]
   183	    waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   184	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   185	    open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   186	    astra_ok, astra_why = astra_gap(rows, recs)
   187	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   188	    return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   189	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   190	            "waiting_on_person": waiting, "open_block_findings": open_block}
   191	
   192	
   193	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   194	    t = doc["totals"]
   195	    out = [f"# Scorecard: {doc['run_id']}", "",
   196	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   197	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   198	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   199	    if t["waiting_on_person"]:
   200	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   201	    if t["failed_rows"]:
   202	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   203	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   204	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   205	
   206	    def cell(s, n):
   207	        s = str(s or "").replace("|", "/").replace("\n", " ")
   208	        return s if len(s) <= n else s[: n - 1] + "…"
   209	
   210	    for r in rows:
   211	        x = recs.get(r.id)
   212	        if x is None:
   213	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   214	            continue
   215	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   216	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   217	    out += ["", "## Row detail", ""]
   218	    for r in rows:
   219	        x = recs.get(r.id)
   220	        if x is None:
   221	            continue
   222	        cg = x["code_gate"]
   223	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   224	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   225	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   226	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   227	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   228	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   229	                f"- Observed: {cell(x.get('observed'), 900)}"]
   230	        if x.get("blocker"):
   231	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   232	        for c in x["commands"][:6]:
   233	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   234	        out.append("")
   235	    return "\n".join(out) + "\n"
   236	
   237	
   238	def post_scan(root: Path, files: list[Path]) -> list[str]:
   239	    """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   240	    try:
   241	        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   242	        mod = importlib.util.module_from_spec(spec)
   243	        spec.loader.exec_module(mod)
   244	        pats = dict(getattr(mod, "PATTERNS"))
   245	    except Exception as exc:                         # no patterns: fail closed
   246	        return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   247	    hits = []
   248	    for f in files:
   249	        if not f.is_file():
   250	            continue
   251	        t = f.read_text(encoding="utf-8", errors="replace")
   252	        hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   253	    return hits
   254	
   255	
   256	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   257	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   258	    root = Path(root)
   259	    prev_root = os.environ.get("ZS_ENGINE_ROOT")
   260	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   261	    P = paths(root)
   262	    started = utc()
   263	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   264	    rows = vrubric.load(root)
   265	    core = codegate.check_core(root)
   266	    shared = ctxmod.Shared(root, run_id)
   267	    cleared: list[str] = []
   268	    try:
   269	        if only is None and write:
   270	            cleared = clear_outputs(root)
   271	        if write:
   272	            P["checks"].mkdir(parents=True, exist_ok=True)
   273	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   274	        shared.started = started                                   # type: ignore[attr-defined]
   275	        shared.rows = rows                                         # type: ignore[attr-defined]
   276	        shared.core = core                                         # type: ignore[attr-defined]
   277	        shared.dec = (decisions.refresh(root, reader=reader, offline=offline) if write      # type: ignore[attr-defined]
   278	                      else decisions.status(root, reader=reader, offline=offline))
   279	        shared.reader = reader                                     # type: ignore[attr-defined]
   280	        pre = ctxmod.Ctx(shared, "_pre")
   281	        if only is None and rebuild_db and write:
   282	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   283	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   284	        if index and only is None and write:
   285	            from . import index as idx
   286	            idx.build(root, phase=1)
   287	        for pipe, sub in (SLOW if only is None else ()):
   288	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   289	        recs: dict[str, dict] = {}
   290	        shared.results = recs
   291	        for row in order(rows, only):
   292	            say(f"  {row.id:<4} ...")
   293	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
   294	            recs[row.id] = rec
   295	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   296	        frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
   297	        fsum = findings.summary(frows)
   298	        totals = score(rows, recs, fsum, held_tracked(frows, recs))
   299	        finished = utc()
   300	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   301	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   302	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   303	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   304	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   305	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   306	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   307	                         "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
   308	                        for r in rows if r.id in recs]}
   309	        if write and only is None:
   310	            def emit() -> None:
   311	                atomic_write_json(P["score"], doc)
   312	                atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   313	            emit()
   314	            if index:
   315	                from . import index as idx
   316	                chk = idx.build(root, phase=2)
   317	                hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
   318	                doc["index"], doc["post_scan"] = chk, hits
   319	                if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
   320	                    totals["pass"] = False
   321	                    totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
   322	                    emit()
   323	                    doc["index"] = idx.build(root, phase=2)
   324	                atomic_write_json(P["score"], doc)
   325	        return doc, (0 if totals["pass"] else 1)
   326	    finally:
   327	        shared.close()
   328	        if prev_root is None:
   329	            os.environ.pop("ZS_ENGINE_ROOT", None)
   330	        else:
   331	            os.environ["ZS_ENGINE_ROOT"] = prev_root
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9	    read-only sandbox, and
    10	  * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    11	    bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12	    `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13	    in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15	"""
    16	from __future__ import annotations
    17	
    18	import json
    19	import re
    20	from dataclasses import dataclass
    21	from pathlib import Path
    22	
    23	from _lib.hashing import sha256_file
    24	
    25	REVIEWS = "08-audit/checks/reviews"
    26	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    27	SOL_MODEL = "gpt-6.1-sol"
    28	CLOSED = ("fixed", "false", "no_change_needed")
    29	_FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    30	
    31	
    32	def token(rel: str, sha: str) -> str:
    33	    return f"{rel}@{sha[:16]}"
    34	
    35	
    36	def core_members(root: Path) -> list[str]:
    37	    d = Path(root) / "03-pipelines" / "verify"
    38	    names = sorted(p.name for p in d.glob("*.py"))
    39	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    40	
    41	
    42	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    43	    from _lib.hashing import sha256_json
    44	    files = {}
    45	    for rel in core_members(root):
    46	        p = Path(root) / rel
    47	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    48	    return sha256_json(files), files
    49	
    50	
    51	@dataclass(frozen=True)
    52	class Verdict:
    53	    ok: bool
    54	    reason: str
    55	    record: dict | None = None
    56	
    57	
    58	def _load(path: Path) -> dict | None:
    59	    try:
    60	        d = json.loads(path.read_text(encoding="utf-8"))
    61	        return d if isinstance(d, dict) else None
    62	    except (OSError, ValueError):
    63	        return None
    64	
    65	
    66	def _names(rels: list[str]) -> list[str]:
    67	    """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    68	    out = []
    69	    for r in rels:
    70	        out.append(r)
    71	        parts = r.split("/")
    72	        if len(parts) > 2:
    73	            out.append("/".join(parts[-2:]))
    74	    return out
    75	
    76	
    77	def _mentions(row: dict, rels: list[str]) -> bool:
    78	    if row.get("file") in rels:
    79	        return True
    80	    text = f"{row.get('file') or ''} {row.get('title') or ''}"
    81	    return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
    82	
    83	
    84	def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    85	    """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    86	    of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    87	    rows = {}
    88	    p = Path(root) / "08-audit" / "findings.jsonl"
    89	    try:
    90	        for ln in p.read_text(encoding="utf-8").splitlines():
    91	            if ln.strip():
    92	                r = json.loads(ln)
    93	                if isinstance(r, dict):
    94	                    rows[r.get("id")] = r      # later rows supersede earlier ones
    95	    except (OSError, ValueError):
    96	        return False, "findings.jsonl cannot be read"
    97	    for i in ids:
    98	        r = rows.get(i)
    99	        if r is None:
   100	            return False, f"finding {i} is not in findings.jsonl"
   101	        if r.get("status") not in CLOSED:
   102	            return False, f"finding {i} is {r.get('status')}"
   103	        if rels is not None and not _mentions(r, rels):
   104	            return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   105	    if rels is not None:
   106	        still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   107	                 and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   108	        if still:
   109	            return False, f"BLOCK findings against this file are still open: {still[:4]}"
   110	    return True, "all listed findings closed"
   111	
   112	
   113	def _transcript_path(root: Path, rec: dict) -> Path | None:
   114	    rel = str(rec.get("transcript") or "")
   115	    if not rel or Path(rel).is_absolute():
   116	        return None
   117	    tp = (Path(root) / rel).resolve()
   118	    try:
   119	        tp.relative_to(Path(root).resolve())
   120	    except ValueError:
   121	        return None
   122	    return tp
   123	
   124	
   125	def _final(txt: str) -> str:
   126	    """Sol's last message: everything after the last `codex` marker."""
   127	    i = txt.rfind("\ncodex\n")
   128	    return txt[i:] if i >= 0 else ""
   129	
   130	
   131	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
   132	    tp = _transcript_path(root, rec)
   133	    if tp is None or not tp.is_file():
   134	        return False, "no Sol transcript on file inside the repo"
   135	    if sha256_file(tp) != rec.get("transcript_sha256"):
   136	        return False, "the Sol transcript changed after the record was made"
   137	    ex = tp.with_suffix(".exit")
   138	    try:
   139	        code = ex.read_text(encoding="utf-8").strip()
   140	    except OSError:
   141	        code = None
   142	    if code != "0":
   143	        return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   144	    txt = tp.read_text(encoding="utf-8", errors="replace")
   145	    head = txt[:4000]
   146	    if f"model: {SOL_MODEL}" not in head:
   147	        return False, f"the transcript header is not a {SOL_MODEL} session"
   148	    if "sandbox: read-only" not in head:
   149	        return False, "the transcript is not from a read-only review session"
   150	    if need_token is not None:
   151	        fin = _final(txt)
   152	        if not fin or need_token not in fin:
   153	            return False, "Sol's final message does not name these exact bytes"
   154	        if _FINDING_LINE.search(fin):
   155	            return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   156	        last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   157	        if last[0] != "VERDICT: CLEAN":
   158	            return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   159	    return True, "transcript ok"
   160	
   161	
   162	def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   163	    """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   164	    tp = _transcript_path(root, rec)
   165	    txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   166	    i = txt.find("\ncodex\n")
   167	    out = txt[i:] if i >= 0 else ""
   168	    return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   169	
   170	
   171	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   172	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   173	    root = Path(root)
   174	    f = root / rel_file
   175	    if not f.is_file():
   176	        return Verdict(False, f"{rel_file} does not exist")
   177	    rec = _load(root / REVIEWS / f"{rid}.json")
   178	    if rec is None:
   179	        return Verdict(False, f"no Sol review record for {rid}")
   180	    sha = sha256_file(f)
   181	    if rec.get("sha256") != sha:
   182	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   183	    if rec.get("path") != rel_file:
   184	        return Verdict(False, "the record names a different file", rec)
   185	    verdict = rec.get("verdict")
   186	    if verdict == "clean":
   187	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   188	    elif verdict == "fixed-after-escalation":
   189	        ok, why = _check_transcript(root, rec, None)
   190	        if ok and not _names_file(root, rec, [rel_file]):
   191	            ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   192	        if ok:
   193	            ids = rec.get("closed_findings") or []
   194	            if not ids:
   195	                ok, why = False, "fixed-after-escalation record lists no findings"
   196	            else:
   197	                ok, why = _closed(root, ids, [rel_file])
   198	    else:
   199	        ok, why = False, f"unknown verdict {verdict!r}"
   200	    return Verdict(ok, why, rec)
   201	
   202	
   203	def check_core(root: Path) -> Verdict:
   204	    root = Path(root)
   205	    rec = _load(root / REVIEWS / "_core.json")
   206	    if rec is None:
   207	        return Verdict(False, "no Sol review record for the verifier core")
   208	    now, files = core_sha(root)
   209	    if rec.get("core_sha256") != now:
   210	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   211	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   212	    verdict = rec.get("verdict")
   213	    if verdict == "clean":
   214	        toks = [token(k, v) for k, v in files.items()]
   215	        ok, why = _check_transcript(root, rec, toks[0] if toks else "")
   216	        if ok:
   217	            tp = _transcript_path(root, rec)
   218	            text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   219	            missing = [t for t in toks if t not in text]
   220	            if missing:
   221	                ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   222	    elif verdict == "fixed-after-escalation":
   223	        members = list(files)
   224	        ok, why = _check_transcript(root, rec, None)
   225	        if ok and not _names_file(root, rec, members):
   226	            ok, why = False, "the Sol transcript names no verifier core file"
   227	        if ok:
   228	            ids = rec.get("closed_findings") or []
   229	            ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   230	    else:
   231	        ok, why = False, f"unknown verdict {verdict!r}"
   232	    return Verdict(ok, why, rec)
   233	
   234	
   235	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   236	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   237	    from _lib.atomic import atomic_write_json
   238	    root = Path(root)
   239	    sha = sha256_file(root / rel_file)
   240	    tp = root / transcript_rel
   241	    rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   242	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   243	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   244	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   245	
   246	
   247	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   248	                      reviewed_at: str | None = None, note: str = "") -> Path:
   249	    from _lib.atomic import atomic_write_json
   250	    root = Path(root)
   251	    digest, files = core_sha(root)
   252	    tp = root / transcript_rel
   253	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   254	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   255	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   256	    return atomic_write_json(root / REVIEWS / "_core.json", rec)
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
    30	MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31	_BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32	TAIL = 600                    # characters of output stored in the proof record
    33	
    34	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36	
    37	
    38	def redact(text: str) -> str:
    39	    return _SECRET.sub("[redacted]", text)
    40	
    41	
    42	@dataclass
    43	class Cmd:
    44	    argv: list[str]
    45	    rc: int
    46	    out: str
    47	    secs: float
    48	    timed_out: bool = False
    49	    stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    50	    truncated: bool = False
    51	
    52	    @property
    53	    def ok(self) -> bool:
    54	        return self.rc == 0 and not self.timed_out and not self.truncated
    55	
    56	    def record(self) -> dict:
    57	        out = redact(self.out)
    58	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    59	                "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    60	                "output_tail": out[-TAIL:]}
    61	
    62	    def lines(self) -> list[str]:
    63	        return self.out.splitlines()
    64	
    65	    def json(self) -> Any:
    66	        """The last JSON document in the output (a whole-output document first, then the last line that parses).
    67	        Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
    68	        if self.stdout is not None and self.stdout.strip():
    69	            so = self.stdout.strip()
    70	            try:
    71	                return json.loads(so)
    72	            except ValueError:
    73	                pass
    74	            i = so.find("{")
    75	            if i >= 0:
    76	                try:
    77	                    return json.JSONDecoder().raw_decode(so, i)[0]
    78	                except ValueError:
    79	                    pass
    80	        text = self.out.strip()
    81	        try:
    82	            return json.loads(text)
    83	        except ValueError:
    84	            pass
    85	        start = text.find("\n{")
    86	        while start != -1:
    87	            try:
    88	                return json.loads(text[start + 1:])
    89	            except ValueError:
    90	                start = text.find("\n{", start + 1)
    91	        for ln in reversed(text.splitlines()):
    92	            try:
    93	                return json.loads(ln)
    94	            except ValueError:
    95	                continue
    96	        raise ValueError("no JSON in the command output")
    97	
    98	
    99	class Shared:
   100	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   101	
   102	    def __init__(self, root: Path, run_id: str):
   103	        self.root = root
   104	        self.run_id = run_id
   105	        self._cmds: dict[tuple, Future] = {}
   106	        self._lock = threading.Lock()
   107	        self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   108	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   109	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   110	
   111	    def close(self) -> None:
   112	        self.pool.shutdown(wait=False, cancel_futures=True)
   113	
   114	
   115	class Ctx:
   116	    def __init__(self, shared: Shared, rid: str):
   117	        self.shared = shared
   118	        self.rid = rid
   119	        self.root = shared.root
   120	        self.O = self.root / "07-outputs" / ACCEPT
   121	        self.A = self.root / "08-audit" / ACCEPT
   122	        self.commands: list[dict] = []
   123	        self.inputs: dict[str, str] = {}
   124	        self.artefacts: list[str] = []
   125	        self.notes: list[str] = []
   126	        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   127	        self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   128	
   129	    # ---- files -------------------------------------------------------------------------------------------
   130	    def path(self, rel: str | Path) -> Path:
   131	        p = Path(rel)
   132	        return p if p.is_absolute() else self.root / p
   133	
   134	    def rel(self, p: str | Path) -> str:
   135	        try:
   136	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   137	        except ValueError:
   138	            return str(p)
   139	
   140	    def exists(self, rel: str | Path) -> bool:
   141	        return self.path(rel).exists()
   142	
   143	    def sha(self, rel: str | Path) -> str | None:
   144	        p = self.path(rel)
   145	        if not p.is_file():
   146	            return None
   147	        try:
   148	            st = p.stat()
   149	        except OSError:
   150	            return None
   151	        key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   152	        with self.shared._lock:
   153	            if key in self.shared._shas:
   154	                h = self.shared._shas[key]
   155	                self.inputs[self.rel(p)] = h
   156	                return h
   157	        h = sha256_file(p)
   158	        with self.shared._lock:
   159	            self.shared._shas[key] = h
   160	        self.inputs[self.rel(p)] = h
   161	        return h
   162	
   163	    def json(self, rel: str | Path, default: Any = None) -> Any:
   164	        p = self.path(rel)
   165	        if not p.is_file():
   166	            return default
   167	        self.sha(p)
   168	        try:
   169	            return json.loads(p.read_text(encoding="utf-8"))
   170	        except (OSError, ValueError):
   171	            return default
   172	
   173	    def text(self, rel: str | Path, default: str = "") -> str:
   174	        p = self.path(rel)
   175	        if not p.is_file():
   176	            return default
   177	        self.sha(p)
   178	        return p.read_text(encoding="utf-8", errors="replace")
   179	
   180	    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   181	        """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   182	        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   183	        out = []
   184	        for n, ln in enumerate(self.text(rel).splitlines(), 1):
   185	            ln = ln.strip()
   186	            if not ln:
   187	                continue
   188	            try:
   189	                row = json.loads(ln)
   190	            except ValueError:
   191	                row = None
   192	            if isinstance(row, dict):
   193	                out.append(row)
   194	            elif strict:
   195	                self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   196	        return out
   197	
   198	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   199	        base = self.path(rel)
   200	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   201	
   202	    def art(self, *rels: str | Path) -> None:
   203	        for r in rels:
   204	            s = self.rel(r)
   205	            if s not in self.artefacts:
   206	                self.artefacts.append(s)
   207	
   208	    # ---- commands ----------------------------------------------------------------------------------------
   209	    def _env(self, extra: dict | None = None) -> dict:
   210	        env = envsafe.tool_env()
   211	        env["ZS_ENGINE_ROOT"] = str(self.root)
   212	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   213	        env.update(extra or {})
   214	        if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   215	            env = envsafe.tool_env(env)
   216	        return env
   217	
   218	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   219	        t0 = time.time()
   220	        hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   221	        if hit:
   222	            return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   223	        try:
   224	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   225	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   226	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   227	            big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   228	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   229	                       truncated=big)
   230	        except subprocess.TimeoutExpired as exc:
   231	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   232	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   233	        except OSError as exc:
   234	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   235	
   236	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   237	           cache: bool = True, async_: bool = False) -> Cmd:
   238	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   239	        check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   240	        key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   241	        if cache and key in self._ran:
   242	            cache = False
   243	        self._ran.add(key)
   244	        if not cache:
   245	            cmd = self._run(argv, timeout, cwd, env)
   246	        else:
   247	            with self.shared._lock:
   248	                fut = self.shared._cmds.get(key)
   249	                mine = fut is None
   250	                if mine:
   251	                    fut = Future()
   252	                    self.shared._cmds[key] = fut
   253	            if mine:
   254	                try:
   255	                    fut.set_result(self._run(argv, timeout, cwd, env))
   256	                except BaseException as exc:         # pragma: no cover - _run does not raise
   257	                    fut.set_exception(exc)
   258	            cmd = fut.result()
   259	        self.commands.append(cmd.record())
   260	        return cmd
   261	
   262	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   263	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   264	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   265	        with self.shared._lock:
   266	            if key in self.shared._cmds:
   267	                return
   268	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   269	
   270	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   271	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   272	                       env=env, cache=cache)
   273	
   274	    def tool(self, name: str) -> str | None:
   275	        from shutil import which
   276	        return which(name, path=self._env().get("PATH"))
   277	
   278	    # ---- results -----------------------------------------------------------------------------------------
   279	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   280	        r = {"passed": bool(passed), "observed": observed}
   281	        r.update({k: v for k, v in kw.items() if v is not None})
   282	        return r
   283	
   284	    def passed(self, observed: str, **kw) -> dict:
   285	        return self._result(True, observed, **kw)
   286	
   287	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   288	        return self._result(False, observed, blocker=blocker or observed, **kw)
   289	
   290	    def waiting(self, observed: str, who: str, **kw) -> dict:
   291	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   292	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   293	                            waiting_for=who, **kw)
   294	
   295	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   296	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   297	        malformed evidence line met by `jsonl` adds a failing part."""
   298	        parts = list(parts)
   299	        if self.parse_errors:
   300	            parts.append(("every evidence JSONL line parses as a JSON object", False,
   301	                          f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   302	        if not parts:
   303	            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   304	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   305	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   306	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   307	        if bad:
   308	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   309	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   310	
   311	
   312	def new_ctx(shared: Shared, rid: str) -> Ctx:
   313	    return Ctx(shared, rid)
   314	
   315	
   316	def env_has(name: str) -> bool:
   317	    return bool(os.environ.get(name))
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
    14	# The point table of 01-plan/RUBRIC.md, pinned: a RUBRIC.md that drops a row, adds one or moves points between rows (and
    15	# still adds up to 100) does not load. Change this only together with an approved rubric change.
    16	WEIGHTS: dict[str, int] = {
    17	    "A1": 2, "A2": 3, "A3": 3, "A4": 2, "B1": 3, "B2": 4, "B3": 3, "B4": 2, "B5": 2, "C1": 3, "C2": 4, "C3": 2, "C4": 3,
    18	    "D1": 2, "D2": 3, "D3": 4, "D4": 3, "D5": 2, "D6": 4, "D7": 3, "D8": 3, "E1": 3, "E2": 3, "E3": 1, "E4": 1, "F1": 3,
    19	    "F2": 2, "G1": 4, "G2": 4, "H1": 3, "H2": 3, "I1": 3, "I2": 3, "I3": 1, "I4": 2, "J1": 2, "K1": 2,
    20	}
    21	_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    22	
    23	
    24	@dataclass(frozen=True)
    25	class Row:
    26	    id: str
    27	    weight: int            # 0 for a hard gate
    28	    kind: str              # "row" | "gate"
    29	    section: str           # "A".."K" or "HG"
    30	    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    31	    proof: str
    32	    text: str
    33	
    34	    @property
    35	    def methods(self) -> tuple[str, ...]:
    36	        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    37	
    38	
    39	class RubricError(ValueError):
    40	    pass
    41	
    42	
    43	def load(root: Path) -> list[Row]:
    44	    p = Path(root) / "01-plan" / "RUBRIC.md"
    45	    try:
    46	        lines = p.read_text(encoding="utf-8").splitlines()
    47	    except OSError as exc:
    48	        raise RubricError(f"cannot read {p}: {exc}") from exc
    49	    rows: list[Row] = []
    50	    seen: set[str] = set()
    51	    for ln in lines:
    52	        m = _ROW.match(ln)
    53	        if not m:
    54	            continue
    55	        rid = m.group(1)
    56	        rest = [c.replace("\x00", "|").strip() for c in m.group(2).replace("\\|", "\x00").split("|")]   # `\|` is text
    57	        if rid in seen:
    58	            raise RubricError(f"duplicate rubric id {rid}")
    59	        seen.add(rid)
    60	        if rid.startswith("HG"):
    61	            if len(rest) < 4:
    62	                raise RubricError(f"gate row {rid} has too few columns")
    63	            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    64	        else:
    65	            if len(rest) < 4 or not rest[0].isdigit() or int(rest[0]) <= 0:
    66	                raise RubricError(f"row {rid} has no positive point value")
    67	            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    68	    scored = [r for r in rows if r.kind == "row"]
    69	    total = sum(r.weight for r in scored)
    70	    if total != 100:
    71	        raise RubricError(f"rubric rows add up to {total}, not 100")
    72	    missing = [g for g in GATE_IDS if g not in seen]
    73	    if missing:
    74	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    75	    extra_gates = sorted(r.id for r in rows if r.kind == "gate" and r.id not in GATE_IDS)
    76	    got = {r.id: r.weight for r in scored}
    77	    if got != WEIGHTS or extra_gates:
    78	        diff = sorted(set(got.items()) ^ set(WEIGHTS.items()))
    79	        raise RubricError(f"rubric rows or weights differ from the pinned point table: {diff[:6]}; unknown gates {extra_gates}")
    80	    return scored + [r for r in rows if r.kind == "gate"]
    81	
    82	
    83	def by_id(rows: list[Row]) -> dict[str, Row]:
    84	    return {r.id: r for r in rows}

exec
/bin/zsh -lc "cat 01-plan/RUBRIC.md; python3 -B -c 'import json; x=json.load(open(\"01-plan/WORKLIST.json\")); print(json.dumps(x,indent=2) if not isinstance(x,list) else json.dumps([r for r in x if r.get(\"id\")==\"P13\"],indent=2))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# ZS Marketing Engine: the one rubric (ZAB-68)

100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.

Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.

## How scoring works

- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.

---

## Hard gates (pass or the whole run fails, whatever the points)

| ID | Gate | Check | Proof | Judge |
|---|---|---|---|---|
| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |

---

## A. Foundation and data (10)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |

## B. Gates and approvals (14)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |

## C. Intel, plan, script, calendar (12)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |

## D. Founder video (24)

All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |

## E. Product film (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |

## F. Stills (5)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |

## G. AEO and email (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

## H. Measure and learn (6)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |

## I. Judging and audit (9)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |

## J. Operations (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |

## K. OpenMausBot sandbox pilot (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |

---

## Point table

| Section | Points | Rows |
|---|---|---|
| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
| F Stills | 5 | F1 3, F2 2 |
| G AEO and email | 8 | G1 4, G2 4 |
| H Measure and learn | 6 | H1 3, H2 3 |
| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
| J Operations | 2 | J1 2 |
| K OpenMausBot pilot | 2 | K1 2 |
| **Total** | **100** | **Pass 98** |

## Where a human is the only way to score

Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.

## Mapping to the source specs

| Merged row | Fable | Astra |
|---|---|---|
| A1-A4 | foundation criteria in A | R01 |
| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
| C1-C4 | intel, plan, script criteria | R05, R06 |
| D1-D8 | founder video criteria | R07-R09 |
| E1-E4 | product film criteria | R10 |
| F1-F2 | stills criteria | R10 |
| G1-G2 | AEO and email criteria | R11, R12 |
| H1-H2 | measure and learn criteria | R13 |
| I1-I4 | judge and audit criteria | R14, R15 |
| J1, K1 | ops criteria | optional experiment |
[
  {
    "id": "P13",
    "title": "Verifier, review index and independent audit",
    "goal": "Write the check code for every rubric row and hard gate, `engine verify` and `engine verify --run acceptance-01 --all` (score.json, scorecard.md; starts from empty outputs; nonzero on failure), the nightly verify command, the decisions log of human records, and the offline review index linking every example output by relative path and SHA-256. Then run the escalation order: Sol reviews every check (CODE gate), Astra scores the evidence independently, and if the first review is not clean run the parallel four-reviewer audit once. Also record the open items that wait on a person.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/checks/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/findings.jsonl",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/checks/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/score.json",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/scorecard.md",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/astra-scorecard.md",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/decisions.jsonl",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/review.html",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/manifest.json"
    ],
    "depends_on": [
      "P01",
      "P02",
      "P03",
      "P04",
      "P05",
      "P06",
      "P07",
      "P08",
      "P09",
      "P10",
      "P11",
      "P12"
    ],
    "done_when": "`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.",
    "rubric_ids": [
      "I3",
      "I4",
      "HG5",
      "HG8",
      "HG9"
    ],
    "tools_models": "Sonnet 5.5 builds checks and the review index; GPT-6.1 Sol xhigh reviews every check; GPT-6.2 Astra xhigh scores the evidence independently; Opus 5.5 dedupes findings in an escalation audit; Carbon, Grok and DeepSeek V4.1 Flash join the four-reviewer audit only after one failed review round; Jev for typed yes/no checks"
  }
]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py; nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    35	LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    36	                                             # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    37	                                             # which `post_scan` rescans with the other written pages after the run
    38	SLOW = (("product", "check"),)         # started in the background before the first check
    39	CHECK_TIMEOUT = 1500
    40	
    41	
    42	def utc() -> str:
    43	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    44	
    45	
    46	def paths(root: Path) -> dict[str, Path]:
    47	    root = Path(root)
    48	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    49	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    50	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    51	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    52	
    53	
    54	def clear_outputs(root: Path) -> list[str]:
    55	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    56	    P = paths(root)
    57	    gone: list[str] = []
    58	    if P["checks"].is_dir():
    59	        for f in sorted(P["checks"].glob("*.json")):
    60	            f.unlink()
    61	            gone.append(f.relative_to(root).as_posix())
    62	    for k in ("score", "scorecard", "review", "manifest"):
    63	        if P[k].is_file():
    64	            P[k].unlink()
    65	            gone.append(P[k].relative_to(root).as_posix())
    66	    return gone
    67	
    68	
    69	def load_check(path: Path) -> Callable:
    70	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    71	    mod = importlib.util.module_from_spec(spec)
    72	    sys.modules[spec.name] = mod
    73	    spec.loader.exec_module(mod)
    74	    fn = getattr(mod, "run", None)
    75	    if not callable(fn):
    76	        raise RuntimeError(f"{path.name} has no run(ctx)")
    77	    return fn
    78	
    79	
    80	def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    81	    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    82	    on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    83	    own check through that pipeline's verifier."""
    84	    if "HUMAN" not in row.methods:
    85	        return []
    86	    dec = getattr(shared, "dec", None) or {}
    87	    need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    88	    return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    89	
    90	
    91	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    92	    root = shared.root
    93	    P = paths(root)
    94	    src_rel = f"08-audit/checks/{row.id}.py"
    95	    src = root / src_rel
    96	    cx = ctxmod.Ctx(shared, row.id)
    97	    t0 = time.time()
    98	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    99	                 "requirement": row.text[:600], "proof": row.proof,
   100	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   101	                 "check_file": src_rel}
   102	    gate = codegate.check_record(root, row.id, src_rel)
   103	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   104	                        "core_ok": core_ok, "core_reason": core_reason}
   105	    try:
   106	        if not src.is_file():
   107	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   108	        else:
   109	            res = load_check(src)(cx)
   110	            if not isinstance(res, dict) or "passed" not in res:
   111	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   112	    except Exception as exc:                         # a crash scores 0 and says where
   113	        tb = traceback.format_exc().splitlines()
   114	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   115	    if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   116	        res["passed"] = False
   117	    pend = human_records_pending(shared, row)
   118	    if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   119	        res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   120	                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   121	    waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   122	    if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   123	        res["passed"] = False
   124	    would_pass = res.get("passed") is True
   125	    gated = (would_pass or waiting) and not (gate.ok and core_ok)
   126	    passed = would_pass and gate.ok and core_ok
   127	    status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   128	    if gated:
   129	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   130	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   131	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   132	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   133	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   134	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   135	    if write:
   136	        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   137	    return rec
   138	
   139	
   140	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   141	    sel = [r for r in rows if not only or r.id in only]
   142	    first = [r for r in sel if r.id not in LAST]
   143	    last = [r for r in sel if r.id in LAST]
   144	    last.sort(key=lambda r: LAST.index(r.id))
   145	    return first + last
   146	
   147	
   148	def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   149	    """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   150	    out = []
   151	    for fid, r in findings.current(frows).items():
   152	        if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   153	            by = r.get("tracked_by") or []
   154	            if not by or not all(recs.get(t, {}).get("passed") for t in by):
   155	                out.append(fid)
   156	    return sorted(out)
   157	
   158	
   159	ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   160	
   161	
   162	def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   163	    """RUBRIC: a gap of more than 2 points between Astra and the code score fails the run, not only row I4. The run
   164	    passes this only when I4 ran and its gap part held (I4 can fail on its other parts and lose its 2 points alone)."""
   165	    if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   166	        return True, "no I4 row in this rubric"
   167	    r = recs.get("I4")
   168	    if not r:
   169	        return False, "I4 did not run: the Astra total is not compared"
   170	    part = next((p for p in (r.get("parts") or []) if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   171	    if part is None:
   172	        return False, "I4 has no Astra gap part: the Astra total is missing or not compared"
   173	    return part.get("ok") is True, str(part.get("detail", ""))[:300]
   174	
   175	
   176	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   177	    scored = [r for r in rows if r.kind == "row"]
   178	    gates = [r for r in rows if r.kind == "gate"]
   179	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   180	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   181	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   182	    red = [g for g, v in gate_doc.items() if not v["green"]]
   183	    waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   184	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   185	    open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   186	    astra_ok, astra_why = astra_gap(rows, recs)
   187	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   188	    return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   189	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   190	            "waiting_on_person": waiting, "open_block_findings": open_block}
   191	
   192	
   193	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   194	    t = doc["totals"]
   195	    out = [f"# Scorecard: {doc['run_id']}", "",
   196	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   197	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   198	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   199	    if t["waiting_on_person"]:
   200	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   201	    if t["failed_rows"]:
   202	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   203	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   204	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   205	
   206	    def cell(s, n):
   207	        s = str(s or "").replace("|", "/").replace("\n", " ")
   208	        return s if len(s) <= n else s[: n - 1] + "…"
   209	
   210	    for r in rows:
   211	        x = recs.get(r.id)
   212	        if x is None:
   213	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   214	            continue
   215	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   216	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   217	    out += ["", "## Row detail", ""]
   218	    for r in rows:
   219	        x = recs.get(r.id)
   220	        if x is None:
   221	            continue
   222	        cg = x["code_gate"]
   223	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   224	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   225	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   226	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   227	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   228	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   229	                f"- Observed: {cell(x.get('observed'), 900)}"]
   230	        if x.get("blocker"):
   231	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   232	        for c in x["commands"][:6]:
   233	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   234	        out.append("")
   235	    return "\n".join(out) + "\n"
   236	
   237	
   238	def post_scan(root: Path, files: list[Path]) -> list[str]:
   239	    """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   240	    try:
   241	        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   242	        mod = importlib.util.module_from_spec(spec)
   243	        spec.loader.exec_module(mod)
   244	        pats = dict(getattr(mod, "PATTERNS"))
   245	    except Exception as exc:                         # no patterns: fail closed
   246	        return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   247	    hits = []
   248	    for f in files:
   249	        if not f.is_file():
   250	            continue
   251	        t = f.read_text(encoding="utf-8", errors="replace")
   252	        hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   253	    return hits
   254	
   255	
   256	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   257	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   258	    root = Path(root)
   259	    prev_root = os.environ.get("ZS_ENGINE_ROOT")
   260	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   261	    P = paths(root)
   262	    started = utc()
   263	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   264	    rows = vrubric.load(root)
   265	    core = codegate.check_core(root)
   266	    shared = ctxmod.Shared(root, run_id)
   267	    cleared: list[str] = []
   268	    try:
   269	        if only is None and write:
   270	            cleared = clear_outputs(root)
   271	        if write:
   272	            P["checks"].mkdir(parents=True, exist_ok=True)
   273	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   274	        shared.started = started                                   # type: ignore[attr-defined]
   275	        shared.rows = rows                                         # type: ignore[attr-defined]
   276	        shared.core = core                                         # type: ignore[attr-defined]
   277	        shared.dec = (decisions.refresh(root, reader=reader, offline=offline) if write      # type: ignore[attr-defined]
   278	                      else decisions.status(root, reader=reader, offline=offline))
   279	        shared.reader = reader                                     # type: ignore[attr-defined]
   280	        pre = ctxmod.Ctx(shared, "_pre")
   281	        if only is None and rebuild_db and write:
   282	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   283	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   284	        if index and only is None and write:
   285	            from . import index as idx
   286	            idx.build(root, phase=1)
   287	        for pipe, sub in (SLOW if only is None else ()):
   288	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   289	        recs: dict[str, dict] = {}
   290	        shared.results = recs
   291	        for row in order(rows, only):
   292	            say(f"  {row.id:<4} ...")
   293	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
   294	            recs[row.id] = rec
   295	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   296	        frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
   297	        fsum = findings.summary(frows)
   298	        totals = score(rows, recs, fsum, held_tracked(frows, recs))
   299	        finished = utc()
   300	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   301	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   302	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   303	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   304	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   305	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   306	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   307	                         "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
   308	                        for r in rows if r.id in recs]}
   309	        if write and only is None:
   310	            def emit() -> None:
   311	                atomic_write_json(P["score"], doc)
   312	                atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   313	            emit()
   314	            if index:
   315	                from . import index as idx
   316	                chk = idx.build(root, phase=2)
   317	                hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
   318	                doc["index"], doc["post_scan"] = chk, hits
   319	                if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
   320	                    totals["pass"] = False
   321	                    totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
   322	                    emit()
   323	                    doc["index"] = idx.build(root, phase=2)
   324	                atomic_write_json(P["score"], doc)
   325	        return doc, (0 if totals["pass"] else 1)
   326	    finally:
   327	        shared.close()
   328	        if prev_root is None:
   329	            os.environ.pop("ZS_ENGINE_ROOT", None)
   330	        else:
   331	            os.environ["ZS_ENGINE_ROOT"] = prev_root
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9	    read-only sandbox, and
    10	  * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    11	    bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12	    `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13	    in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15	"""
    16	from __future__ import annotations
    17	
    18	import json
    19	import re
    20	from dataclasses import dataclass
    21	from pathlib import Path
    22	
    23	from _lib.hashing import sha256_file
    24	
    25	REVIEWS = "08-audit/checks/reviews"
    26	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    27	SOL_MODEL = "gpt-6.1-sol"
    28	CLOSED = ("fixed", "false", "no_change_needed")
    29	_FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    30	
    31	
    32	def token(rel: str, sha: str) -> str:
    33	    return f"{rel}@{sha[:16]}"
    34	
    35	
    36	def core_members(root: Path) -> list[str]:
    37	    d = Path(root) / "03-pipelines" / "verify"
    38	    names = sorted(p.name for p in d.glob("*.py"))
    39	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    40	
    41	
    42	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    43	    from _lib.hashing import sha256_json
    44	    files = {}
    45	    for rel in core_members(root):
    46	        p = Path(root) / rel
    47	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    48	    return sha256_json(files), files
    49	
    50	
    51	@dataclass(frozen=True)
    52	class Verdict:
    53	    ok: bool
    54	    reason: str
    55	    record: dict | None = None
    56	
    57	
    58	def _load(path: Path) -> dict | None:
    59	    try:
    60	        d = json.loads(path.read_text(encoding="utf-8"))
    61	        return d if isinstance(d, dict) else None
    62	    except (OSError, ValueError):
    63	        return None
    64	
    65	
    66	def _names(rels: list[str]) -> list[str]:
    67	    """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    68	    out = []
    69	    for r in rels:
    70	        out.append(r)
    71	        parts = r.split("/")
    72	        if len(parts) > 2:
    73	            out.append("/".join(parts[-2:]))
    74	    return out
    75	
    76	
    77	def _mentions(row: dict, rels: list[str]) -> bool:
    78	    if row.get("file") in rels:
    79	        return True
    80	    text = f"{row.get('file') or ''} {row.get('title') or ''}"
    81	    return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
    82	
    83	
    84	def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    85	    """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    86	    of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    87	    rows = {}
    88	    p = Path(root) / "08-audit" / "findings.jsonl"
    89	    try:
    90	        for ln in p.read_text(encoding="utf-8").splitlines():
    91	            if ln.strip():
    92	                r = json.loads(ln)
    93	                if isinstance(r, dict):
    94	                    rows[r.get("id")] = r      # later rows supersede earlier ones
    95	    except (OSError, ValueError):
    96	        return False, "findings.jsonl cannot be read"
    97	    for i in ids:
    98	        r = rows.get(i)
    99	        if r is None:
   100	            return False, f"finding {i} is not in findings.jsonl"
   101	        if r.get("status") not in CLOSED:
   102	            return False, f"finding {i} is {r.get('status')}"
   103	        if rels is not None and not _mentions(r, rels):
   104	            return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   105	    if rels is not None:
   106	        still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   107	                 and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   108	        if still:
   109	            return False, f"BLOCK findings against this file are still open: {still[:4]}"
   110	    return True, "all listed findings closed"
   111	
   112	
   113	def _transcript_path(root: Path, rec: dict) -> Path | None:
   114	    rel = str(rec.get("transcript") or "")
   115	    if not rel or Path(rel).is_absolute():
   116	        return None
   117	    tp = (Path(root) / rel).resolve()
   118	    try:
   119	        tp.relative_to(Path(root).resolve())
   120	    except ValueError:
   121	        return None
   122	    return tp
   123	
   124	
   125	def _final(txt: str) -> str:
   126	    """Sol's last message: everything after the last `codex` marker."""
   127	    i = txt.rfind("\ncodex\n")
   128	    return txt[i:] if i >= 0 else ""
   129	
   130	
   131	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
   132	    tp = _transcript_path(root, rec)
   133	    if tp is None or not tp.is_file():
   134	        return False, "no Sol transcript on file inside the repo"
   135	    if sha256_file(tp) != rec.get("transcript_sha256"):
   136	        return False, "the Sol transcript changed after the record was made"
   137	    ex = tp.with_suffix(".exit")
   138	    try:
   139	        code = ex.read_text(encoding="utf-8").strip()
   140	    except OSError:
   141	        code = None
   142	    if code != "0":
   143	        return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   144	    txt = tp.read_text(encoding="utf-8", errors="replace")
   145	    head = txt[:4000]
   146	    if f"model: {SOL_MODEL}" not in head:
   147	        return False, f"the transcript header is not a {SOL_MODEL} session"
   148	    if "sandbox: read-only" not in head:
   149	        return False, "the transcript is not from a read-only review session"
   150	    if need_token is not None:
   151	        fin = _final(txt)
   152	        if not fin or need_token not in fin:
   153	            return False, "Sol's final message does not name these exact bytes"
   154	        if _FINDING_LINE.search(fin):
   155	            return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   156	        last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   157	        if last[0] != "VERDICT: CLEAN":
   158	            return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   159	    return True, "transcript ok"
   160	
   161	
   162	def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   163	    """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   164	    tp = _transcript_path(root, rec)
   165	    txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   166	    i = txt.find("\ncodex\n")
   167	    out = txt[i:] if i >= 0 else ""
   168	    return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   169	
   170	
   171	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   172	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   173	    root = Path(root)
   174	    f = root / rel_file
   175	    if not f.is_file():
   176	        return Verdict(False, f"{rel_file} does not exist")
   177	    rec = _load(root / REVIEWS / f"{rid}.json")
   178	    if rec is None:
   179	        return Verdict(False, f"no Sol review record for {rid}")
   180	    sha = sha256_file(f)
   181	    if rec.get("sha256") != sha:
   182	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   183	    if rec.get("path") != rel_file:
   184	        return Verdict(False, "the record names a different file", rec)
   185	    verdict = rec.get("verdict")
   186	    if verdict == "clean":
   187	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   188	    elif verdict == "fixed-after-escalation":
   189	        ok, why = _check_transcript(root, rec, None)
   190	        if ok and not _names_file(root, rec, [rel_file]):
   191	            ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   192	        if ok:
   193	            ids = rec.get("closed_findings") or []
   194	            if not ids:
   195	                ok, why = False, "fixed-after-escalation record lists no findings"
   196	            else:
   197	                ok, why = _closed(root, ids, [rel_file])
   198	    else:
   199	        ok, why = False, f"unknown verdict {verdict!r}"
   200	    return Verdict(ok, why, rec)
   201	
   202	
   203	def check_core(root: Path) -> Verdict:
   204	    root = Path(root)
   205	    rec = _load(root / REVIEWS / "_core.json")
   206	    if rec is None:
   207	        return Verdict(False, "no Sol review record for the verifier core")
   208	    now, files = core_sha(root)
   209	    if rec.get("core_sha256") != now:
   210	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   211	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   212	    verdict = rec.get("verdict")
   213	    if verdict == "clean":
   214	        toks = [token(k, v) for k, v in files.items()]
   215	        ok, why = _check_transcript(root, rec, toks[0] if toks else "")
   216	        if ok:
   217	            tp = _transcript_path(root, rec)
   218	            text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   219	            missing = [t for t in toks if t not in text]
   220	            if missing:
   221	                ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   222	    elif verdict == "fixed-after-escalation":
   223	        members = list(files)
   224	        ok, why = _check_transcript(root, rec, None)
   225	        if ok and not _names_file(root, rec, members):
   226	            ok, why = False, "the Sol transcript names no verifier core file"
   227	        if ok:
   228	            ids = rec.get("closed_findings") or []
   229	            ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   230	    else:
   231	        ok, why = False, f"unknown verdict {verdict!r}"
   232	    return Verdict(ok, why, rec)
   233	
   234	
   235	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   236	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   237	    from _lib.atomic import atomic_write_json
   238	    root = Path(root)
   239	    sha = sha256_file(root / rel_file)
   240	    tp = root / transcript_rel
   241	    rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   242	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   243	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   244	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   245	
   246	
   247	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   248	                      reviewed_at: str | None = None, note: str = "") -> Path:
   249	    from _lib.atomic import atomic_write_json
   250	    root = Path(root)
   251	    digest, files = core_sha(root)
   252	    tp = root / transcript_rel
   253	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   254	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   255	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   256	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/astra.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Astra, the independent scorer (rubric I4).
     2	
     3	GPT Astra reads the evidence files and scores the rubric itself. It never sees the code verifier's answer:
     4	  * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
     5	  * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
     6	  * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
     7	  * the scorecard carries the digest of the outputs it read (`o_digest`), the rubric SHA-256 and a digest of the other
     8	    evidence it was pointed at (`evidence_digest`), so a scorecard made for other bytes is stale and fails I4;
     9	  * each section writes a receipt (launch digests, exit code) next to its transcript; `assemble` refuses a section whose
    10	    receipt is missing, names other bytes or a non-zero exit, and `read` rebuilds the rows from the hashed transcripts.
    11	The model call is `codex exec -m gpt-6.2-astra` (rubric I4: GPT-6.2 Astra) on the subscription login: no billed API.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import re
    17	import subprocess
    18	import time
    19	from datetime import datetime, timezone
    20	from pathlib import Path
    21	from typing import Callable
    22	
    23	from _lib import envsafe, secrets_scan
    24	from _lib.atomic import atomic_write_bytes
    25	from _lib.hashing import sha256_file
    26	
    27	from . import index as idx, runner, vrubric
    28	
    29	MODEL = "gpt-6.2-astra"
    30	OUT = "08-audit/acceptance-01/astra-scorecard.md"
    31	TRANSCRIPTS = "08-audit/verify/astra"
    32	SELF = "I4"       # Astra does not score its own row
    33	SECTIONS = {
    34	    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    35	    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    36	    "intel": ["C1", "C2", "C3", "C4"],
    37	    "video-a": ["D1", "D2", "D3", "D4", "D5"],
    38	    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    39	    "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    40	    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    41	    "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
    42	}
    43	FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
    44	             "A/scorecard.md", "verify/20", "08-audit/verify/")
    45	# a command that names any of these touched (or went looking for) a verifier output
    46	_FORBID_CMD = re.compile(r"08-audit/verify(?![\w-])|(?<![\w-])verify/20\d\d|score\.json|scorecard\.md|acceptance-01/checks(?![\w-])"
    47	                         r"|(?<![\w./-])A/(?:checks|score\.json|scorecard\.md)")
    48	# a line of command output that starts with such a path: a recursive search or listing reached a verifier output
    49	_FORBID_OUT = re.compile(r"^(?:\S*/)?(?:\./)?(?:[\w.-]+/)*(?:score\.json|scorecard\.md)(?::|\s*$)"
    50	                         r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?verify/20\d\d[^\s:]*(?::|\s*$)"
    51	                         r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?acceptance-01/checks/[^\s:]+(?::|\s*$)")
    52	_CMD_END = re.compile(r"\n (?:succeeded|exited -?\d+|failed|declined|timed out)\b[^\n]*\n")
    53	_TURN = re.compile(r"\n(?:codex|thinking|user|exec)\n")
    54	STATUSES = ("pass", "fail", "waiting")
    55	# evidence the prompt points Astra at besides O and the rubric; a change here makes the scorecard stale
    56	EVIDENCE_TREES = ("data/_rehearsal", "08-audit/acceptance-01/blind", "08-audit/judge-runs", "08-audit/gate-tests")
    57	DECISIONS = "08-audit/acceptance-01/decisions.jsonl"
    58	PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. Work in the repository at the current directory.
    59	Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
    60	Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
    61	02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
    62	A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
    63	
    64	Rules.
    65	- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
    66	- Judge from bytes you read yourself: open the files, run read-only commands (ffprobe, grep, jq, python3 -c, shasum, wc, rg, sqlite3 -readonly). Do not trust a summary file over the files it summarises. Do not write anything.
    67	- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason. Never type those file or folder names in any command, not even in a filter that skips them: a command that names one is counted as touching it. Skip them by looking only at the paths this prompt lists.
    68	- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
    69	- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
    70	- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
    71	- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
    72	
    73	Rows to score (id, points, the rubric text):
    74	{rows}
    75	
    76	Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
    77	{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
    78	Include every row listed, once.
    79	"""
    80	
    81	
    82	def utc() -> str:
    83	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    84	
    85	
    86	def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    87	    by = vrubric.by_id(rows)
    88	    return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
    89	                     for i in ids if i in by)
    90	
    91	
    92	def parse_answer(text: str) -> dict | None:
    93	    """The last JSON object in a Codex transcript that has a `rows` list (decoded as JSON, so braces inside strings are fine)."""
    94	    best = None
    95	    dec = json.JSONDecoder()
    96	    for m in re.finditer(r'\{\s*"rows"\s*:', text):
    97	        try:
    98	            d, _ = dec.raw_decode(text, m.start())
    99	        except ValueError:
   100	            continue
   101	        if isinstance(d, dict) and isinstance(d.get("rows"), list):
   102	            best = d
   103	    return best
   104	
   105	
   106	def final_answer(transcript: str) -> str:
   107	    """Everything after the last `codex` marker: the model's last message."""
   108	    i = transcript.rfind("\ncodex\n")
   109	    return transcript[i:] if i != -1 else transcript
   110	
   111	
   112	def independence(transcript_text: str) -> list[str]:
   113	    """Commands in the transcript that touched a verifier output. Empty = independent.
   114	
   115	    The whole command of each `exec` block counts (every line, not only the first), and so does its output: a recursive
   116	    search or listing that printed a path to a verifier output touched it even when the command did not name it."""
   117	    bad = []
   118	    blocks = re.split(r"\n(?=exec\n)", transcript_text)
   119	    for b in blocks[1:]:
   120	        body = b[len("exec\n"):] if b.startswith("exec\n") else b
   121	        m = _CMD_END.search("\n" + body)
   122	        cmd = body[:m.start()] if m else body
   123	        out = body[m.end() - 1:] if m else ""
   124	        t = _TURN.search(out)
   125	        out = out[:t.start()] if t else out
   126	        one = " ".join(cmd.split())
   127	        if _FORBID_CMD.search(cmd) or any(f in cmd for f in FORBIDDEN):
   128	            bad.append(one[:200])
   129	        elif any(_FORBID_OUT.search(ln) for ln in out.splitlines()):
   130	            hit = next(ln for ln in out.splitlines() if _FORBID_OUT.search(ln))
   131	            bad.append(f"{one[:140]} -> printed {hit.strip()[:60]}")
   132	    return bad
   133	
   134	
   135	def evidence_digest(root: Path) -> str:
   136	    """SHA-256 over the evidence Astra is pointed at besides O and the rubric: every file under EVIDENCE_TREES (path and
   137	    bytes) and the signed `recorded` rows of decisions.jsonl (the outstanding rows are rewritten on every run)."""
   138	    import hashlib
   139	    root = Path(root)
   140	    h = hashlib.sha256()
   141	    for tree in EVIDENCE_TREES:
   142	        base = root / tree
   143	        files = sorted(q for q in base.rglob("*") if q.is_file() and not q.name.endswith(".lock")) if base.is_dir() else []
   144	        for q in files:
   145	            h.update(q.relative_to(root).as_posix().encode() + b"\0" + sha256_file(q).encode() + b"\n")
   146	    dp = root / DECISIONS
   147	    if dp.is_file():
   148	        for ln in dp.read_text(encoding="utf-8", errors="replace").splitlines():
   149	            try:
   150	                r = json.loads(ln)
   151	            except ValueError:
   152	                h.update(b"unparsed:" + ln.encode() + b"\n")
   153	                continue
   154	            if isinstance(r, dict) and r.get("kind") == "recorded":
   155	                h.update(json.dumps(r, sort_keys=True).encode() + b"\n")
   156	    return h.hexdigest()
   157	
   158	
   159	def _receipt_path(root: Path, name: str) -> Path:
   160	    return Path(root) / TRANSCRIPTS / f"{name}.receipt.json"
   161	
   162	
   163	def _write_receipt(root: Path, name: str, rec: dict) -> None:
   164	    atomic_write_bytes(_receipt_path(root, name), json.dumps(rec, sort_keys=True, indent=1).encode("utf-8"))
   165	
   166	
   167	def _read_receipt(root: Path, name: str) -> dict:
   168	    try:
   169	        d = json.loads(_receipt_path(root, name).read_text(encoding="utf-8"))
   170	        return d if isinstance(d, dict) else {}
   171	    except (OSError, ValueError):
   172	        return {}
   173	
   174	
   175	def _evidence_ok(root: Path, ev: list[str]) -> list[str]:
   176	    """The cited evidence paths that exist on disk (`O/` and `A/` shorthands and a `:line` suffix allowed)."""
   177	    root = Path(root)
   178	    ok = []
   179	    for e in ev:
   180	        q = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", e.strip().strip("`"))
   181	        if q.startswith("O/"):
   182	            q = "07-outputs/acceptance-01/" + q[2:]
   183	        elif q.startswith("A/"):
   184	            q = "08-audit/acceptance-01/" + q[2:]
   185	        if not q or q.startswith("/") or ".." in Path(q).parts:
   186	            continue
   187	        if any(c in q for c in "*?["):
   188	            if next(iter(root.glob(q)), None) is not None:
   189	                ok.append(e)
   190	        elif (root / q).exists():
   191	            ok.append(e)
   192	    return ok
   193	
   194	
   195	def _rows_of(root: Path, name: str, ids: list[str], ans: dict, got: dict, problems: list[str]) -> None:
   196	    """Validated rows of one section's answer into `got`. A row without a known status, two existing evidence paths and
   197	    a reason is recorded as `invalid` (it earns 0) and named in `problems`."""
   198	    for r in ans.get("rows") or []:
   199	        if not isinstance(r, dict) or r.get("id") not in ids or r.get("id") in got:
   200	            continue
   201	        status = str(r.get("status", "")).strip().lower()
   202	        ev_raw = r.get("evidence")
   203	        ev = [str(e) for e in ev_raw][:8] if isinstance(ev_raw, list) else []
   204	        reason = str(r.get("reason") or "").strip()
   205	        why = []
   206	        if status not in STATUSES:
   207	            why.append(f"status {status!r}")
   208	        if len(_evidence_ok(root, ev)) < 2:
   209	            why.append(f"fewer than two evidence paths that exist ({ev[:3]})")
   210	        if len(reason) < 12:
   211	            why.append("no reason")
   212	        if why:
   213	            problems.append(f"{name}: row {r['id']} invalid: {'; '.join(why)}")
   214	            status = "invalid"
   215	        got[r["id"]] = {"status": status, "evidence": ev, "reason": reason[:700], "section": name}
   216	
   217	
   218	def scrub_transcript(path: Path) -> int:
   219	    """Replace secret-like text and number runs that pass the card check (a row-count table can match by chance) in a finished
   220	    transcript with a marker, so the repo's secret scan stays clean. Returns the number of changed bytes."""
   221	    try:
   222	        raw = path.read_text(encoding="utf-8", errors="replace")
   223	    except OSError:
   224	        return 0
   225	    text = raw
   226	    for kind, pat in secrets_scan.PATTERNS:
   227	        text = pat.sub(f"[REDACTED:{kind}]", text)
   228	    for m in list(secrets_scan._CARD.finditer(text)):
   229	        digits = re.sub(r"[ -]", "", m.group(0))
   230	        if 13 <= len(digits) <= 19 and secrets_scan._luhn(digits) and len(set(digits)) > 1:
   231	            text = text.replace(m.group(0), "[REDACTED:card]")
   232	    if text != raw:
   233	        path.write_text(text, encoding="utf-8")
   234	    return abs(len(text) - len(raw))
   235	
   236	
   237	def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000,
   238	                receipt: dict | None = None) -> subprocess.Popen:
   239	    d = root / TRANSCRIPTS
   240	    d.mkdir(parents=True, exist_ok=True)
   241	    prompt = PROMPT.format(rows=_rows_text(rows, ids))
   242	    _write_receipt(root, name, dict(receipt or {}, section=name, model=MODEL, started_at=utc(), exit=None))
   243	    out = open(d / f"{name}.md", "wb")
   244	    env = envsafe.tool_env()
   245	    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
   246	                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
   247	
   248	
   249	def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   250	    root = Path(root)
   251	    rows = vrubric.load(root)
   252	    gone = runner.clear_outputs(root)
   253	    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   254	    digest = idx.digest_of_outputs(root)
   255	    launch = {"o_digest": digest, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "evidence_digest": evidence_digest(root)}
   256	    names = [n for n in SECTIONS if not only or n in only]
   257	    running: dict[str, subprocess.Popen] = {}
   258	    queue = list(names)
   259	    results: dict[str, int] = {}
   260	    t0 = time.time()
   261	    while queue or running:
   262	        while queue and len(running) < parallel:
   263	            n = queue.pop(0)
   264	            say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   265	            running[n] = run_section(root, n, SECTIONS[n], rows, receipt=launch)
   266	        for n, p in list(running.items()):
   267	            if p.poll() is not None:
   268	                results[n] = p.returncode
   269	                running.pop(n)
   270	                scrub_transcript(root / TRANSCRIPTS / f"{n}.md")
   271	                _write_receipt(root, n, dict(_read_receipt(root, n), exit=p.returncode, finished_at=utc()))
   272	                say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   273	        time.sleep(3)
   274	    return assemble(root, rows, digest, results)
   275	
   276	
   277	def _cell(t: str) -> str:
   278	    return " ".join(str(t).replace("|", "/").replace("`", "'").split())
   279	
   280	
   281	def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   282	    root = Path(root)
   283	    by = vrubric.by_id(rows)
   284	    got: dict[str, dict] = {}
   285	    tx: dict[str, dict] = {}
   286	    problems: list[str] = []
   287	    rubric_sha = sha256_file(root / "01-plan" / "RUBRIC.md")
   288	    ev_digest = evidence_digest(root)
   289	    for name, ids in SECTIONS.items():
   290	        p = root / TRANSCRIPTS / f"{name}.md"
   291	        if not p.is_file():
   292	            problems.append(f"{name}: no transcript")
   293	            continue
   294	        text = p.read_text(encoding="utf-8", errors="replace")
   295	        bad = independence(text)
   296	        rc = _read_receipt(root, name)
   297	        ex = (exits or {}).get(name, rc.get("exit"))
   298	        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   299	                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": ex,
   300	                    "receipt": rc}
   301	        if not tx[name]["model_ok"]:
   302	            problems.append(f"{name}: the transcript header is not a {MODEL} session")
   303	        if not tx[name]["read_only"]:
   304	            problems.append(f"{name}: the transcript is not a read-only session")
   305	        if bad:
   306	            problems.append(f"{name}: touched a verifier output: {bad[:2]}")
   307	        if ex != 0:
   308	            problems.append(f"{name}: exit {ex} (a section needs a recorded exit 0)")
   309	        if rc.get("o_digest") != digest or rc.get("rubric_sha256") != rubric_sha or rc.get("evidence_digest") != ev_digest:
   310	            problems.append(f"{name}: the transcript was made for other bytes (its receipt names other outputs, rubric or evidence)")
   311	        ans = parse_answer(final_answer(text))
   312	        if not ans:
   313	            problems.append(f"{name}: no JSON answer")
   314	            continue
   315	        _rows_of(root, name, ids, ans, got, problems)
   316	    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   317	    earned = 0
   318	    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   319	    for r in rows:
   320	        if r.id == SELF:
   321	            lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
   322	            continue
   323	        g = got.get(r.id)
   324	        if not g:
   325	            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
   326	            continue
   327	        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
   328	        earned += pts
   329	        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {_cell(g['reason'])} | "
   330	                     f"{', '.join('`' + _cell(e) + '`' for e in g['evidence'][:4])} |")
   331	    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
   332	            "rubric_sha256": rubric_sha, "evidence_digest": ev_digest, "rows": got, "transcripts": tx, "missing": missing,
   333	            "problems": problems, "earned_excluding_I4": earned}
   334	    md = [f"# Astra scorecard", "",
   335	          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
   336	          f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
   337	          f"and the transcripts were scanned for any command that touched them: "
   338	          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
   339	          f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
   340	         ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
   341	    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
   342	    return 0 if not missing and not problems else 1
   343	
   344	
   345	def read(root: Path) -> dict | None:
   346	    """The scorecard's data block (the last ```json fence with schema astra-v1), checked against the bytes: the rows are
   347	    rebuilt from the hashed transcripts, and any difference, a stale evidence digest or a changed transcript is added to
   348	    `problems` (which I4 requires empty). The rebuilt rows replace the block's own."""
   349	    root = Path(root)
   350	    p = root / OUT
   351	    if not p.is_file():
   352	        return None
   353	    data = None
   354	    for m in re.finditer(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S):
   355	        try:
   356	            d = json.loads(m.group(1))
   357	        except ValueError:
   358	            continue
   359	        if isinstance(d, dict) and d.get("schema") == "astra-v1":
   360	            data = d
   361	    if data is None:
   362	        return None
   363	    problems = list(data.get("problems") or [])
   364	    if data.get("evidence_digest") != evidence_digest(root):
   365	        problems.append("stale: the evidence (rehearsal data, blind panels, judge runs, gate tests, signed records) changed since the scorecard")
   366	    rebuilt: dict[str, dict] = {}
   367	    sink: list[str] = []
   368	    for name, ids in SECTIONS.items():
   369	        t = (data.get("transcripts") or {}).get(name) or {}
   370	        tp = root / TRANSCRIPTS / f"{name}.md"
   371	        if t.get("path") != f"{TRANSCRIPTS}/{name}.md" or not tp.is_file() or sha256_file(tp) != t.get("sha256"):
   372	            problems.append(f"{name}: transcript missing or changed since the scorecard")
   373	            continue
   374	        ans = parse_answer(final_answer(tp.read_text(encoding="utf-8", errors="replace")))
   375	        if ans:
   376	            _rows_of(root, name, ids, ans, rebuilt, sink)
   377	    stated = {k: (v or {}).get("status") for k, v in (data.get("rows") or {}).items()}
   378	    if stated != {k: v["status"] for k, v in rebuilt.items()}:
   379	        diff = sorted(k for k in set(stated) | set(rebuilt) if stated.get(k) != (rebuilt.get(k) or {}).get("status"))
   380	        problems.append(f"the data block's rows differ from the transcripts: {diff[:8]}")
   381	    data["rows"] = rebuilt
   382	    data["problems"] = problems
   383	    return data
   384	
   385	
   386	def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
   387	    """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.
   388	
   389	    A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
   390	    earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
   391	    record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
   392	    got = (data or {}).get("rows", {})
   393	    out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
   394	    for r in rows:
   395	        if r.id == SELF:
   396	            continue
   397	        rec = results.get(r.id) or {}
   398	        a = got.get(r.id) or {}
   399	        a_pass = a.get("status") == "pass"
   400	        a_pts = r.weight if a_pass and r.kind == "row" else 0
   401	        c_pass = bool(rec.get("passed"))
   402	        c_pts = int(rec.get("points") or 0)
   403	        out["rows"] += 1
   404	        out["code"] += c_pts
   405	        out["astra"] += a_pts
   406	        if c_pass and not a_pass:
   407	            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
   408	        if c_pass != a_pass or c_pts != a_pts:
   409	            if rec.get("waiting_on_person"):
   410	                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
   411	            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
   412	                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
   413	            elif rec.get("blocker"):
   414	                why = f"code: {str(rec.get('blocker'))[:200]}"
   415	            elif not rec:
   416	                why = ""
   417	            else:
   418	                why = "code: no blocker recorded"
   419	            ar = str(a.get("reason") or "").strip()
   420	            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
   421	            out["differences"].append(d)
   422	            if not why or not ar or why.endswith("no blocker recorded"):
   423	                out["unexplained"].append(r.id)
   424	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/decisions.py; nl -ba 08-audit/checks/I3.py; nl -ba 08-audit/checks/I4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    54	     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4", f"{O}/day01/v1/rights.json",
    55	               f"{O}/day01/v1/captions.vtt", f"{O}/day01/v1/caption-ig.txt", f"{O}/day01/v1/caption-tiktok.txt",
    56	               f"{O}/day01/v1/proof-shot.png"]},
    57	    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    58	     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    59	     "files": [f"{O}/aeo/HUMAN-needed.json", f"{O}/aeo/claim-check.json"],
    60	     "globs": [f"{O}/aeo/pages/**/*", f"{O}/aeo/evidence/**/*"]},
    61	    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
    62	     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
    63	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    64	    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
    65	     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
    66	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    67	    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
    68	     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
    69	     "files": [f"{O}/aeo/HUMAN-needed.json"],
    70	     "globs": [f"{O}/aeo/pages/**/*"]},
    71	    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
    72	     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
    73	     "files": ["08-audit/findings.jsonl"]},
    74	    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
    75	     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
    76	     "files": [f"{O}/email/HUMAN-needed.json", f"{O}/email/claims.json"],
    77	     "globs": [f"{O}/email/*.eml", f"{O}/email/evidence/**/*"]},
    78	]
    79	
    80	# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
    81	EXTERNAL: list[dict] = [
    82	    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
    83	     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
    84	     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    85	    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
    86	     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
    87	     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    88	    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
    89	     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
    90	     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    91	    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
    92	     "who": ["devin", "alex", "meagan"], "what": "Approve the 20-creator watchlist proposal.",
    93	     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
    94	]
    95	
    96	
    97	def bound_files(root: Path, rec: dict) -> list[str]:
    98	    """Every file a record binds: its named files plus every file its globs match now (a glob that matches nothing is
    99	    reported as the glob itself, which is missing, so the record fails closed)."""
   100	    root = Path(root)
   101	    out = list(rec.get("files", []))
   102	    for g in rec.get("globs", []):
   103	        hits = sorted(q.relative_to(root).as_posix() for q in root.glob(g) if q.is_file() and q.name != ".DS_Store")
   104	        out += hits or [g]
   105	    return sorted(set(out))
   106	
   107	
   108	def missing_files(root: Path, rec: dict) -> list[str]:
   109	    return [rel for rel in bound_files(root, rec) if not (Path(root) / rel).is_file()]
   110	
   111	
   112	def digest_for(root: Path, rec: dict) -> str:
   113	    files = {}
   114	    for rel in bound_files(root, rec):
   115	        p = Path(root) / rel
   116	        files[rel] = sha256_file(p) if p.is_file() else "missing"
   117	    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "files": dict(sorted(files.items()))})[:12]
   118	
   119	
   120	def read_log(root: Path) -> list[dict]:
   121	    p = Path(root) / LOG
   122	    out = []
   123	    try:
   124	        for ln in p.read_text(encoding="utf-8").splitlines():
   125	            if ln.strip():
   126	                try:
   127	                    out.append(json.loads(ln))
   128	                except ValueError:
   129	                    continue
   130	    except OSError:
   131	        pass
   132	    return out
   133	
   134	
   135	def _people(root: Path) -> dict:
   136	    from gate import identity
   137	    return identity.load(Path(root))
   138	
   139	
   140	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   141	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   142	    from gate import carriers, identity
   143	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   144	    if spec is None:
   145	        return False, "no such record id in this verifier"
   146	    try:
   147	        people = people or _people(root)
   148	    except Exception as exc:
   149	        return False, f"people.json unreadable: {exc}"
   150	    gone = missing_files(root, spec)
   151	    if gone:
   152	        return False, f"bound files are missing: {gone[:3]}"
   153	    digest = digest_for(root, spec)
   154	    if row.get("digest") != digest:
   155	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   156	    ev = row.get("evidence") or {}
   157	    person = row.get("person")
   158	    if person not in spec["who"]:
   159	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   160	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   161	    if not ok:
   162	        return False, why
   163	    me = identity.person_by_slack(people, str(ev.get("user")))
   164	    if me is None or me["id"] != person:
   165	        return False, "the message author is not the recorded person"
   166	    return True, "re-verified on Slack"
   167	
   168	
   169	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   170	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   171	    root = Path(root)
   172	    log = read_log(root)
   173	    out: dict[str, dict] = {}
   174	    for spec in RECORDS:
   175	        digest = digest_for(root, spec)
   176	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   177	        if not rows:
   178	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   179	            continue
   180	        row = rows[-1]
   181	        if offline:
   182	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   183	            continue
   184	        ok, why = verify_row(root, row, reader)
   185	        if ok:
   186	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   187	        else:
   188	            state = "unverified" if "could not read" in why else "invalid"
   189	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   190	    return out
   191	
   192	
   193	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   194	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   195	    from gate import carriers, identity
   196	    root = Path(root)
   197	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   198	    if spec is None:
   199	        raise ValueError(f"unknown record id {rec_id}")
   200	    gone = missing_files(root, spec)
   201	    if gone:
   202	        raise ValueError(f"refused: bound files are missing: {gone[:3]}")
   203	    cards = [r for r in read_log(root) if r.get("kind") == "card"]
   204	    if str(channel) != CHANNEL or not any(str(c.get("channel")) == str(channel) and str(c.get("ts")) == str(thread_ts) for c in cards):
   205	        raise ValueError(f"refused: the reply must be in the thread of a logged card in {CHANNEL}")
   206	    people = _people(root)
   207	    reader = reader or carriers.slack_replies
   208	    msgs = reader(channel, thread_ts)
   209	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   210	    if msg is None:
   211	        raise ValueError("that message is not in the thread")
   212	    author = identity.classify(people, "slack_thread", msg)
   213	    if not author.ok:
   214	        raise ValueError(f"refused: {author.reason}")
   215	    if author.person not in spec["who"]:
   216	        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   217	    digest = digest_for(root, spec)
   218	    parsed = identity.parse_decision(msg.get("text"))
   219	    if parsed != ("approve", digest):
   220	        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   221	    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   222	           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   223	                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   224	           "recorded_at": now()}
   225	    ok, why = verify_row(root, row, reader, people)
   226	    if not ok:
   227	        raise ValueError(f"refused: {why}")
   228	    rows = read_log(root) + [row]
   229	    _write(root, rows)
   230	    return row
   231	
   232	
   233	def ingest(root: Path, reader: Reader | None = None) -> list[str]:
   234	    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   235	    from gate import carriers
   236	    root = Path(root)
   237	    log = read_log(root)
   238	    cards = [r for r in log if r.get("kind") == "card"]
   239	    if not cards:
   240	        return []
   241	    card = cards[-1]
   242	    reader = reader or carriers.slack_replies
   243	    try:
   244	        msgs = reader(card["channel"], str(card["ts"]))
   245	    except Exception:
   246	        return []
   247	    done: list[str] = []
   248	    st = status(root, reader=reader)
   249	    for spec in RECORDS:
   250	        if st[spec["id"]]["state"] == "recorded":
   251	            continue
   252	        digest = digest_for(root, spec)
   253	        for m in msgs:
   254	            text = str(m.get("text", ""))
   255	            if digest in text.lower():
   256	                try:
   257	                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
   258	                    done.append(spec["id"])
   259	                    break
   260	                except ValueError:
   261	                    continue
   262	    return done
   263	
   264	
   265	def outstanding_from_files(root: Path) -> list[dict]:
   266	    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   267	    root = Path(root)
   268	    base = root / O
   269	    out: list[dict] = []
   270	    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   271	        try:
   272	            d = json.loads(p.read_text(encoding="utf-8"))
   273	        except (OSError, ValueError):
   274	            continue
   275	        rel = p.relative_to(root).as_posix()
   276	        items = d.get("to_do") or d.get("items") or []
   277	        pipe = p.relative_to(base).parts[0]
   278	        for it in items:
   279	            iid = it.get("id", "?")
   280	            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   281	            if status_text.startswith(("done", "closed", "ok")):
   282	                continue
   283	            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   284	                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   285	                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
   286	    c1 = base / "intel" / "c1-waiting.json"
   287	    if c1.is_file():
   288	        d = json.loads(c1.read_text(encoding="utf-8"))
   289	        if d.get("status") == "waiting_on_person":
   290	            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   291	                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   292	    return out
   293	
   294	
   295	def _write(root: Path, rows: list[dict]) -> None:
   296	    body = b"".join(canonical_json(r) + b"\n" for r in rows)
   297	    atomic_write_bytes(Path(root) / LOG, body)
   298	
   299	
   300	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   301	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   302	    Returns the per-record status."""
   303	    root = Path(root)
   304	    old = read_log(root)
   305	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   306	    st = status(root, reader=reader, offline=offline)
   307	    rows = list(keep)
   308	    for spec in RECORDS:
   309	        s = st[spec["id"]]
   310	        if s["state"] == "recorded":
   311	            continue
   312	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   313	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   314	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   315	                                                      for rel in bound_files(root, spec)},
   316	                     "state": s["state"], "reason": s["reason"]})
   317	    for ext in EXTERNAL:
   318	        rows.append(dict(ext, kind="external", state="outstanding"))
   319	    rows.extend(outstanding_from_files(root))
   320	    _write(root, rows)
   321	    return st
   322	
   323	
   324	def card_text(root: Path) -> str:
   325	    st = status(Path(root), offline=True)
   326	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   327	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   328	    for spec in RECORDS:
   329	        if st[spec["id"]]["state"] == "recorded":
   330	            continue
   331	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   332	    return "\n".join(lines)
   333	
   334	
   335	def post_card(root: Path) -> dict:
   336	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   337	    root = Path(root)
   338	    text = card_text(root)
   339	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   340	                       stdin=subprocess.DEVNULL)
   341	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   342	    if p.returncode != 0 or not m:
   343	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   344	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   345	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   346	    _write(root, read_log(root) + [row])
   347	    return row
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
    13	    # the email signer is the ZAB-55 SEND approver from people.json (Devin until it settles); AEO is the aeo_page POST approver
    14	    ga = (ctx.json("05-brand/people.json", {}) or {}).get("gate_approvers") or {}
    15	    send = set(((ga.get("send") or {}).get("default")) or ["devin"])
    16	    aeo = set((((ga.get("post") or {}).get("surfaces") or {}).get("aeo_page")) or ["meagan"])
    17	    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-aeo": aeo, "I3-email": send}
    18	    miss = [i for i, w in need.items() if i not in recs or set(recs[i].get("who") or []) != w]
    19	    parts.append((f"the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by {sorted(aeo)}, email by the ZAB-55 send approver {sorted(send)}", not miss, f"missing or wrong people {miss}"))
    20	    # what each person signs says the score (4 or 5) and, for the films, play with sound at phone size
    21	    words = [i for i in need if i in recs and not ("4 or 5" in recs[i].get("what", "") and (not i.startswith("I3-video") or ("sound" in recs[i]["what"] and "phone" in recs[i]["what"])))]
    22	    parts.append(("each record's statement, which the person approves, says 'would post as is' with a score of 4 or 5, and for the films 'with sound at phone size'", not words, f"statements without it {words}"))
    23	    # every bound file (named files and every file each glob matches) exists and is not empty
    24	    gone, nbound = [], 0
    25	    for i in need:
    26	        if i not in recs:
    27	            continue
    28	        bf = decisions.bound_files(ctx.root, recs[i])
    29	        nbound += len(bf)
    30	        gone += [f for f in bf if not ctx.path(f).is_file() or ctx.path(f).stat().st_size == 0]
    31	        if not bf:
    32	            gone.append(f"{i}: binds no file")
    33	    parts.append(("every file a person must judge exists and is not empty: both films, the AEO pages, the emails and their notes (each glob matches at least one file)", nbound > 0 and not gone, f"{nbound} bound files; missing or empty {sorted(set(gone))[:4]}"))
    34	    root = ctx.root
    35	    if "I3-video-devin" not in recs or "I3-aeo" not in recs:
    36	        parts.append(("forgery test on the record verifier", False, "the I3 records it needs are missing"))
    37	        return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
    38	    spec = recs["I3-video-devin"]
    39	    digest = decisions.digest_for(root, spec)
    40	    from gate import identity
    41	    people = identity.load(root)
    42	    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    43	    ts = "1700000001.000100"
    44	
    45	    def row(rec_id, rec, **ev):
    46	        d = decisions.digest_for(root, rec)
    47	        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
    48	                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
    49	                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}
    50	
    51	    def reader(**over):
    52	        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
    53	        msg.update(over)
    54	        return lambda ch, th: [msg]
    55	
    56	    cases = {
    57	        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
    58	        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
    59	        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
    60	        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
    61	        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
    62	        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
    63	        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
    64	        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    65	    }
    66	    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    67	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
    68	    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
     1	"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
     2	its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
     3	that each of its eight sections was a complete read-only gpt-6.2-astra session (RUBRIC I4; `astra.MODEL`) that never touched a verifier output, then
     4	compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
     5	the comparison with a reason for every difference to checks/I4-comparison.md."""
     6	import json
     7	import re
     8	from pathlib import Path
     9	
    10	from verify import astra, index as idx, runner, vrubric
    11	from _lib.hashing import sha256_file
    12	
    13	MODEL = "gpt-6.2-astra"       # RUBRIC I4 names GPT-6.2 Astra
    14	
    15	
    16	def _header(text):
    17	    """The Codex session header: the lines between the first two `--------` rulers."""
    18	    parts = text.split("\n--------\n", 2)
    19	    return parts[1] if len(parts) == 3 else ""
    20	
    21	
    22	def transcript_problems(root, name, ids, t, now):
    23	    """Re-derive a section's properties from the transcript bytes and the runner's receipt on disk; the scorecard's own
    24	    flags are not trusted. Returns a list of problems (empty = a complete independent session)."""
    25	    why = []
    26	    want = f"{astra.TRANSCRIPTS}/{name}.md"
    27	    if t.get("path") != want:
    28	        why.append(f"path {t.get('path')!r} is not {want}")
    29	    p = Path(root) / want
    30	    try:
    31	        rp = p.resolve(strict=True)
    32	    except OSError:
    33	        return why + ["no transcript file"]
    34	    base = (Path(root) / astra.TRANSCRIPTS).resolve()
    35	    if p.is_symlink() or rp.parent != base:
    36	        why.append("the transcript is a link or lies outside the transcripts folder")
    37	    if sha256_file(rp) != t.get("sha256"):
    38	        why.append("the transcript changed since the scorecard")
    39	    text = rp.read_text(encoding="utf-8", errors="replace")
    40	    head = _header(text)
    41	    models = re.findall(r"^model: (\S+)\s*$", head, re.M)
    42	    if models != [MODEL]:
    43	        why.append(f"header model {models} is not [{MODEL}]")
    44	    if re.findall(r"^sandbox: (\S+)\s*$", head, re.M) != ["read-only"]:
    45	        why.append("header sandbox is not read-only")
    46	    bad = astra.independence(text)
    47	    if bad:
    48	        why.append(f"touched a verifier output: {bad[:2]}")
    49	    tail = astra.final_answer(text)
    50	    if "tokens used" not in tail:
    51	        why.append("the session did not finish (no `tokens used` after the last message)")
    52	    ans = astra.parse_answer(tail)
    53	    got = {str(r.get("id")) for r in (ans or {}).get("rows") or [] if isinstance(r, dict)}
    54	    if not ans or set(ids) - got:
    55	        why.append(f"the final answer lacks rows {sorted(set(ids) - got)[:6] if ans else 'all (no JSON answer)'}")
    56	    rc = astra._read_receipt(root, name)
    57	    if rc.get("exit") != 0:
    58	        why.append(f"runner receipt exit {rc.get('exit')!r} (needs a recorded 0)")
    59	    if rc.get("model") not in (None, MODEL):
    60	        why.append(f"receipt model {rc.get('model')}")
    61	    if (rc.get("o_digest"), rc.get("rubric_sha256"), rc.get("evidence_digest")) != now:
    62	        why.append("the receipt names other outputs, rubric or evidence bytes")
    63	    return why
    64	
    65	
    66	def run(ctx):
    67	    parts = []
    68	    root = ctx.root
    69	    data = astra.read(root)
    70	    parts.append((f"08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by {MODEL} (the model RUBRIC I4 names; verify/astra.py runs {astra.MODEL})",
    71	                  bool(data) and data.get("schema") == "astra-v1" and data.get("model") == MODEL and astra.MODEL == MODEL, f"scorecard model {(data or {}).get('model')}; astra.MODEL {astra.MODEL}"))
    72	    if not data:
    73	        return ctx.all_of(parts)
    74	    now_o = idx.digest_of_outputs(root)
    75	    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    76	    now_e = astra.evidence_digest(root)
    77	    parts.append(("the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails)",
    78	                  data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r and data.get("evidence_digest") == now_e,
    79	                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}; "
    80	                  f"evidence {'equal' if data.get('evidence_digest') == now_e else ('MISSING' if not data.get('evidence_digest') else 'DIFFERENT')}"))
    81	    tx = data.get("transcripts") or {}
    82	    now = (now_o, now_r, now_e)
    83	    tbad = {k: transcript_problems(root, k, ids, tx.get(k) or {}, now) for k, ids in astra.SECTIONS.items()}
    84	    tbad = {k: v for k, v in tbad.items() if v}
    85	    shas = [(tx.get(k) or {}).get("sha256") for k in astra.SECTIONS]
    86	    parts.append((f"the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete {MODEL} session in the read-only sandbox, "
    87	                  "a recorded exit 0, no command or output that touched a verifier output, and an answer for every row of its section (the scorecard's flags are not trusted)",
    88	                  set(tx) == set(astra.SECTIONS) and len(set(shas)) == len(shas) and not tbad and not data.get("missing") and not data.get("problems"),
    89	                  f"keys {sorted(set(tx) ^ set(astra.SECTIONS)) or 'ok'}; distinct {len(set(shas))}/{len(shas)}; "
    90	                  f"{'; '.join(f'{k}: {v[:3]}' for k, v in list(tbad.items())[:4]) or 'transcripts ok'}; missing rows {data.get('missing')}; problems {(data.get('problems') or [])[:3]}"))
    91	    rows = list(getattr(ctx.shared, "rows", None) or vrubric.load(root))
    92	    expected = [r.id for r in rows if r.id != astra.SELF]
    93	    arows = data.get("rows") or {}
    94	    nojudge = [i for i in expected if not (isinstance(arows.get(i), dict) and arows[i].get("status") in astra.STATUSES and str(arows[i].get("reason") or "").strip())]
    95	    parts.append(("Astra gave a judgment (pass, fail or waiting, with a reason) for every rubric row except I4, rebuilt from the transcripts",
    96	                  bool(expected) and not nojudge, f"{len(expected) - len(nojudge)} of {len(expected)} rows judged; none for {nojudge[:8]}"))
    97	    results = dict(getattr(ctx.shared, "results", None) or {})
    98	    loaded = []
    99	    for i in expected:
   100	        if i not in results:            # a standalone `engine verify I4` has no other records in memory: use the persisted ones
   101	            f = ctx.A / "checks" / f"{i}.json"
   102	            try:
   103	                results[i] = json.loads(f.read_text(encoding="utf-8"))
   104	                loaded.append(i)
   105	            except (OSError, ValueError):
   106	                pass
   107	    nocode = [i for i in expected if i not in results]
   108	    cmp = astra.compare(results, data, rows)
   109	    gap = abs(cmp["code"] - cmp["astra"])
   110	    parts.append(("Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row",
   111	                  cmp["rows"] == len(expected) and not nocode and not nojudge and gap <= 2,
   112	                  f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows; no code record for {nocode[:6]}; {len(loaded)} code records read from disk"))
   113	    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
   114	    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
   115	    # the Astra total in the scorecard equals the sum of its own row statuses
   116	    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
   117	    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
   118	    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
   119	    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
   120	    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
   121	    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
   122	    fake3 = [type("R", (), {"id": "Z3", "weight": 3, "kind": "row"})(), type("R", (), {"id": "Z4", "weight": 2, "kind": "row"})()]
   123	    p3 = astra.compare({"Z3": {"passed": True, "points": 3, "blocker": None}, "Z4": {"passed": True, "points": 2}},
   124	                       {"rows": {"Z3": {"status": "fail", "reason": "r"}, "Z4": {"status": "pass", "reason": "r"}}}, fake3)
   125	    g3 = abs(p3["code"] - p3["astra"])
   126	    parts.append(("planted: a code total 5 against an Astra total 2 gives a gap of 3, which the 2-point bar rejects", g3 == 3 and not g3 <= 2, f"planted gap {g3}"))
   127	    # write the comparison
   128	    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
   129	             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
   130	    for d in cmp["differences"]:
   131	        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
   132	    if not cmp["differences"]:
   133	        lines.append("| none | | | | |")
   134	    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
   135	    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
   136	    return ctx.all_of(parts)

codex
The saved run reports failure clearly. I’ve found potential gaps in the review gate and Astra’s freshness checks; I’m checking whether they could accept unreviewed code or stale evidence.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/index.py; nl -ba 08-audit/checks/HG8.py; nl -ba 08-audit/checks/HG9.py; nl -ba 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    17	import re
    18	from html.parser import HTMLParser
    19	from urllib.parse import quote, unquote, urlsplit
    20	from pathlib import Path
    21	
    22	from _lib.atomic import atomic_write_bytes, atomic_write_json
    23	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    24	
    25	ACCEPT = "acceptance-01"
    26	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    27	SKIP_DIRS = {"__pycache__"}
    28	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    29	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    30	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    31	
    32	
    33	def o_files(O: Path) -> list[Path]:
    34	    out = []
    35	    for dp, dn, fn in os.walk(O):
    36	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    37	        for f in sorted(fn):
    38	            if f in SKIP_NAMES and Path(dp) == O:
    39	                continue
    40	            if f == ".DS_Store":
    41	                continue
    42	            out.append(Path(dp) / f)
    43	    return out
    44	
    45	
    46	def a_files(root: Path) -> list[Path]:
    47	    A = root / "08-audit" / ACCEPT
    48	    out = []
    49	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    50	        if (A / name).is_file():
    51	            out.append(A / name)
    52	    if (A / "checks").is_dir():
    53	        out += sorted((A / "checks").glob("*.json"))
    54	    for extra in (root / "08-audit" / "findings.jsonl",):
    55	        if extra.is_file():
    56	            out.append(extra)
    57	    return out
    58	
    59	
    60	def rel_to(O: Path, p: Path) -> str:
    61	    """The path of p relative to O, without following symlinks inside O (a link is listed where it sits)."""
    62	    return posixpath.relpath(Path(os.path.abspath(p)).as_posix(), Path(os.path.abspath(O)).as_posix())
    63	
    64	
    65	def entry(O: Path, p: Path) -> dict:
    66	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    67	            "kind": KINDS.get(p.suffix.lower(), "file")}
    68	
    69	
    70	def o_digest(entries: list[dict]) -> str:
    71	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    72	
    73	
    74	def digest_of_outputs(root: Path) -> str:
    75	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    76	    O = Path(root) / "07-outputs" / ACCEPT
    77	    return o_digest([entry(O, p) for p in o_files(O)])
    78	
    79	
    80	def group(path: str) -> str:
    81	    head = path.split("/", 1)[0]
    82	    if head.startswith(".."):
    83	        return "evidence"
    84	    return head if "/" in path else "top level"
    85	
    86	
    87	def _fmt(n: int) -> str:
    88	    for u in ("B", "KB", "MB", "GB"):
    89	        if n < 1024 or u == "GB":
    90	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    91	        n /= 1024
    92	    return f"{n} B"
    93	
    94	
    95	CSS = """
    96	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    97	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    98	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
    99	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
   100	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
   101	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
   102	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   103	p{margin:6px 0}.lede{max-width:70ch}
   104	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   105	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   106	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   107	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   108	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   109	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   110	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   111	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   112	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   113	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   114	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   115	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   116	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   117	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   118	.scroll{overflow-x:auto}
   119	"""
   120	
   121	
   122	def _row_link(e: dict) -> str:
   123	    p = e["path"]
   124	    return (f'<tr><td><a href="{html.escape(quote(p, safe="/"), quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   125	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   126	
   127	
   128	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   129	    groups: dict[str, list[dict]] = {}
   130	    for e in files:
   131	        groups.setdefault(group(e["path"]), []).append(e)
   132	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   133	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   134	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   135	             "<h1>Acceptance 01 review</h1>",
   136	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   137	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   138	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   139	    if summary:
   140	        t = summary["totals"]
   141	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   142	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   143	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   144	    if summary:
   145	        t = summary["totals"]
   146	        res = "PASS" if t["pass"] else "NOT PASSED"
   147	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   148	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   149	    if waiting:
   150	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   151	        for w in waiting:
   152	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   153	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   154	        parts.append("</table></div>")
   155	    parts.append("<h2>Example outputs</h2>")
   156	    for g in names:
   157	        es = groups[g]
   158	        size = sum(e["bytes"] for e in es)
   159	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   160	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   161	    if evidence:
   162	        parts.append("<h2>Evidence behind the score</h2>"
   163	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   164	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   165	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   166	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   167	    return "".join(parts)
   168	
   169	
   170	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   171	    root = Path(root)
   172	    O = root / "07-outputs" / ACCEPT
   173	    O.mkdir(parents=True, exist_ok=True)
   174	    files = [entry(O, p) for p in o_files(O)]
   175	    digest = o_digest(files)
   176	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   177	    if summary is None and phase >= 2:
   178	        sp = root / "08-audit" / ACCEPT / "score.json"
   179	        if sp.is_file():
   180	            try:
   181	                summary = json.loads(sp.read_text(encoding="utf-8"))
   182	            except ValueError:
   183	                summary = None
   184	    if waiting is None:
   185	        waiting = []
   186	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   187	        if dp.is_file():
   188	            for ln in dp.read_text(encoding="utf-8").splitlines():
   189	                try:
   190	                    r = json.loads(ln)
   191	                except ValueError:
   192	                    continue
   193	                if r.get("kind") in ("outstanding", "external"):
   194	                    waiting.append(r)
   195	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   196	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   197	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   198	    atomic_write_json(O / "manifest.json", manifest)
   199	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   200	    return check(root)
   201	
   202	
   203	_CSS_LOAD = re.compile(r"""url\(\s*['"]?\s*([^'")\s]+)|@import\s+['"]([^'"]+)""", re.I)
   204	_URLISH = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:|//)", re.I)
   205	_LOAD_ATTRS = {"src", "srcset", "poster", "data", "action", "formaction", "background", "xlink:href", "manifest", "ping", "content"}
   206	
   207	
   208	class _Links(HTMLParser):
   209	    """Links and every way the page could load something: href/src and the other loading attributes, srcset, inline
   210	    style attributes, <style> blocks (url() and @import), <meta http-equiv=refresh>, and script tags."""
   211	
   212	    def __init__(self):
   213	        super().__init__()
   214	        self.links: list[tuple[str, str | None]] = []
   215	        self.external: list[str] = []
   216	        self.scripts = 0
   217	        self._in_style = False
   218	
   219	    def _css(self, text: str) -> None:
   220	        for m in _CSS_LOAD.finditer(text or ""):
   221	            v = m.group(1) or m.group(2)
   222	            if v and not v.startswith("#"):
   223	                self.external.append(f"css:{v}")      # the page loads nothing: any CSS resource is a finding
   224	
   225	    def handle_starttag(self, tag, attrs):
   226	        d = {k.lower(): (v or "") for k, v in attrs}
   227	        if tag == "script":
   228	            self.scripts += 1
   229	        if tag == "style":
   230	            self._in_style = True
   231	        if tag == "link" and d.get("href"):
   232	            self.external.append(f"link:{d['href']}")  # stylesheets, preloads, icons: none is allowed
   233	        self._css(d.get("style", ""))
   234	        for k, v in d.items():
   235	            if k.startswith("on"):
   236	                self.scripts += 1                     # an event handler is script
   237	                continue
   238	            if k == "href" and tag == "a":
   239	                if v.startswith("#"):
   240	                    continue
   241	                if _URLISH.match(v):
   242	                    self.external.append(v)
   243	                else:
   244	                    self.links.append((v, d.get("data-sha256")))
   245	                continue
   246	            if k == "content":
   247	                if tag == "meta" and d.get("http-equiv", "").lower() == "refresh" and "url=" in v.lower():
   248	                    self.external.append(f"meta refresh:{v[:80]}")
   249	                continue
   250	            if k in _LOAD_ATTRS or k == "href":
   251	                for part in (v.split(",") if k == "srcset" else [v]):
   252	                    part = part.strip()
   253	                    if part and not part.startswith("#"):
   254	                        self.external.append(f"{tag}[{k}]:{part[:80]}")
   255	
   256	    def handle_endtag(self, tag):
   257	        if tag == "style":
   258	            self._in_style = False
   259	
   260	    def handle_data(self, data):
   261	        if self._in_style:
   262	            self._css(data)
   263	
   264	
   265	def check(root: Path) -> dict:
   266	    """Read the page and the manifest back from disk and prove every link."""
   267	    root = Path(root)
   268	    O = root / "07-outputs" / ACCEPT
   269	    page, man = O / "review.html", O / "manifest.json"
   270	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   271	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   272	    if not page.is_file() or not man.is_file():
   273	        res["bad"].append("review.html or manifest.json is missing")
   274	        return res
   275	    try:
   276	        manifest = json.loads(man.read_text(encoding="utf-8"))
   277	    except ValueError:
   278	        res["bad"].append("manifest.json is not JSON")
   279	        return res
   280	    p = _Links()
   281	    p.feed(page.read_text(encoding="utf-8"))
   282	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   283	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   284	    linked = set()
   285	    root_r = root.resolve()
   286	    for raw, want in p.links:
   287	        parts = urlsplit(raw)
   288	        if parts.scheme or parts.netloc or parts.query or parts.fragment:
   289	            res["bad"].append(f"{raw}: not a plain relative file path")
   290	            continue
   291	        href = unquote(parts.path)
   292	        target = (O / href).resolve()
   293	        if not target.is_relative_to(root_r):
   294	            res["bad"].append(f"{raw}: points outside the repo")
   295	            continue
   296	        if not target.is_file():
   297	            res["bad"].append(f"{href}: no such file")
   298	            continue
   299	        res["resolved"] += 1
   300	        got = sha256_file(target)
   301	        if want != got:
   302	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   303	            continue
   304	        if by_path.get(href, {}).get("sha256") != got:
   305	            res["bad"].append(f"{href}: manifest disagrees with the file")
   306	            continue
   307	        res["hash_ok"] += 1
   308	        linked.add(href)
   309	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   310	    if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
   311	        need = {rel_to(O, q) for q in a_files(root)}
   312	        ev = {e.get("path") for e in manifest.get("evidence", [])}
   313	        if not need or need - ev:
   314	            res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
   315	    seen_now = {rel_to(O, q) for q in o_files(O)}
   316	    extra = sorted(seen_now - set(by_path))[:20]
   317	    if extra:
   318	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   319	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   320	        res["bad"].append("o_digest in the manifest is stale")
   321	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   322	    return res
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import re
     9	import shutil
    10	import sqlite3
    11	
    12	from verify import checklib
    13	
    14	O = "07-outputs/acceptance-01"
    15	MAX_REPEAT = 8
    16	
    17	
    18	def jsonl_counts(base):
    19	    from _lib import schema
    20	    out = {}
    21	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    22	        if not d.is_dir():
    23	            continue
    24	        for p in sorted(d.glob("*.jsonl")):
    25	            if p.stem not in schema.TABLES:
    26	                continue
    27	            n = 0
    28	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    29	                if ln.strip():
    30	                    n += 1
    31	            out[(p.stem, flag)] = n
    32	    return out
    33	
    34	
    35	def db_counts(path):
    36	    out = {}
    37	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    38	    try:
    39	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    40	        for t in tabs:
    41	            for flag in (0, 1):
    42	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    43	    finally:
    44	        con.close()
    45	    return out
    46	
    47	
    48	def runs_since(base, started):
    49	    """Lines of runs.jsonl (live and rehearsal) created at or after `started` (ISO UTC): what jobs appended during this run."""
    50	    out = {}
    51	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    52	        p = d / "runs.jsonl"
    53	        n = 0
    54	        if p.is_file():
    55	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    56	                try:
    57	                    row = json.loads(ln) if ln.strip() else None
    58	                except ValueError:
    59	                    row = None
    60	                if isinstance(row, dict) and str(row.get("created_at") or row.get("started_at") or "")[:19] >= started[:19]:
    61	                    n += 1
    62	        out[("runs", flag)] = n
    63	    return out
    64	
    65	
    66	def run(ctx):
    67	    from _lib import db as dbmod
    68	    from _lib.data import Store
    69	    from verify import index as idx, runner
    70	    parts = []
    71	    sh = ctx.shared
    72	    started = getattr(sh, "started", "")
    73	    rows = getattr(sh, "rows", [])
    74	    res = sh.results
    75	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "HG3", "I4")]
    76	    have = [i for i in others if i in res]
    77	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    78	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    79	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "HG3", "I4")]
    80	    cleared = getattr(sh, "cleared", None)
    81	    # the rows the run loaded are every row of RUBRIC.md (a trimmed row list cannot make a partial run look full)
    82	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", ctx.text("01-plan/RUBRIC.md"), re.M))
    83	    loaded = {r.id for r in rows}
    84	    # the rows that read the others' records run after this one; a record of theirs already on disk is left over from an earlier run
    85	    later = [i for i in ("HG9", "HG3", "I4") if (ctx.A / "checks" / f"{i}.json").exists() and i not in res]
    86	    full = bool(isinstance(cleared, list) and others and len(have) == len(others) and ids and loaded == ids)
    87	    parts.append(("this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over",
    88	                  full and not stale and not old and not later,
    89	                  f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; rubric rows {len(ids)}, loaded {len(loaded)}; stale {stale[:3]}; leftover files {(old + later)[:3]}; outputs cleared at the start {len(cleared or [])}"))
    90	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    91	    rb = getattr(sh, "db_rebuild", None) or {}
    92	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    93	    # independent delete-and-rebuild into a temp root
    94	    tmp = checklib.tempdir("hg8-")
    95	    diff, rep = [], {}
    96	    try:
    97	        data = ctx.root / "data"
    98	        dst = tmp / "data"
    99	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
   100	        want = jsonl_counts(dst)
   101	        rep = dbmod.rebuild(Store(tmp))
   102	        got = db_counts(tmp / "data" / "engine.sqlite")
   103	        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
   104	        real = db_counts(ctx.root / "data" / "engine.sqlite")
   105	        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it by the
   106	        # lines created since the run started, never more, and never lead it
   107	        grew = runs_since(dst, started or "9999")
   108	        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
   109	                 if (k[0] == "runs" and not (0 <= got.get(k, 0) - real.get(k, 0) <= grew.get(k, 0))) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
   110	    finally:
   111	        checklib.rmtree(tmp)
   112	    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
   113	                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
   114	    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files only by lines created during this run)", not drift, f"differences {drift[:3]}"))
   115	    v = ctx.engine("db", "verify", timeout=300, cache=False)
   116	    try:
   117	        vj = json.loads(v.stdout or v.out)
   118	    except ValueError:
   119	        vj = {}
   120	    vd = vj.get("differences") if isinstance(vj.get("differences"), list) else None
   121	    # equal counts; or the only difference is runs.jsonl lines appended during this run, which the trail measure above already bounds
   122	    only_runs = vd is not None and bool(vd) and all(str(x).startswith("runs:") for x in vd) and not drift
   123	    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences (runs.jsonl lines appended during this run excepted)",
   124	                  (v.rc == 0 and vj.get("counts_equal") is True and vd == []) or (v.rc == 1 and vj.get("counts_equal") is False and only_runs),
   125	                  f"exit {v.rc}; differences {(vd or [])[:2]}"))
   126	    # second pass: the cheap checks again
   127	    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
   128	    mism = []
   129	    for i in cheap:
   130	        row = next(r for r in rows if r.id == i)
   131	        cx = type(ctx)(sh, i)
   132	        try:
   133	            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
   134	        except Exception as exc:       # a crash on the second pass is a difference
   135	            mism.append(f"{i}: raised {type(exc).__name__}")
   136	            continue
   137	        first = res[i]
   138	        # the sub-checks (names and results) must repeat; their detail text may carry a live count or a fresh demo id
   139	        sig = lambda r: [(str(p.get("name")), bool(p.get("ok"))) for p in (r.get("parts") or []) if isinstance(p, dict)]
   140	        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or sig(again) != sig(first) or not sig(first) \
   141	                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   142	            mism.append(f"{i}: first {sig(first)[:2]} / again {sig(again)[:2]}")
   143	    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same sub-checks, with the same results, as the first pass (detail text may carry a live count)", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   144	    # output digest
   145	    man = ctx.json(f"{O}/manifest.json", {}) or {}
   146	    now = idx.digest_of_outputs(ctx.root)
   147	    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   148	    # the digest function sees one changed byte
   149	    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   150	    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   151	    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   152	    return ctx.all_of(parts)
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
    17	    # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
    18	    raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
    19	    strict = ctx.jsonl(findings.FINDINGS, strict=False)
    20	    fresh = findings.compile_findings(root)
    21	    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    22	    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
    23	                  bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
    24	                  f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
    25	    sev_ok, st_ok = {"BLOCK", "WARN", "NIT"}, {"fixed", "false", "tracked", "open", "partial", "no_change_needed"}
    26	    odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and (r.get("severity") not in sev_ok or r.get("status") not in st_ok)]
    27	    parts.append(("every finding row has a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"unknown {odd[:3]}"))
    28	    s = findings.summary(fresh)
    29	    reviews = [r for r in fresh if r.get("kind") == "review"]
    30	    bad = []
    31	    for r in reviews:
    32	        p = root / str(r.get("transcript") or "")
    33	        if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
    34	                or not r.get("transcript") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    35	            bad.append(r.get("package"))
    36	    pk = sorted(str(r.get("package")) for r in reviews)
    37	    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    38	                  pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
    39	    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    40	    rub = ctx.text("01-plan/RUBRIC.md")
    41	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    42	    cur = findings.current(fresh)
    43	    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    44	    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    45	    # the CODE gate, re-verified here for every check file
    46	    # every rubric row and every check file on disk, this one and I4 included
    47	    rows = [r for r in getattr(sh, "rows", [])]
    48	    on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
    49	    want = sorted(ids | set(on_disk) | {r.id for r in rows})
    50	    miss, blocked = [], []
    51	    for rid in want:
    52	        v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
    53	        if not v.ok:
    54	            miss.append(f"{rid}: {v.reason[:50]}")
    55	            continue
    56	        # a clean record whose reviewer still listed a BLOCK is not clean
    57	        rec = v.record or {}
    58	        if rec.get("verdict") == "clean":
    59	            tp = root / str(rec.get("transcript", ""))
    60	            body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
    61	            if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
    62	                blocked.append(rid)
    63	    core = codegate.check_core(root)
    64	    parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
    65	                  len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
    66	                  f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
    67	    # planted: an open BLOCK must be seen as open
    68	    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    69	    ps = findings.summary(plant)
    70	    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    71	    return checklib_human(ctx, parts)
    72	
    73	
    74	def checklib_human(ctx, parts):
    75	    from verify import checklib
    76	    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
     1	"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages)
     2	and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3	inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4	and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5	import re
     6	from pathlib import Path
     7	
     8	from verify import daylib
     9	
    10	O = "07-outputs/acceptance-01"
    11	MEDIA = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
    12	# text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
    13	POST_TEXT = {".eml", ".html", ".htm", ".jsonld", ".xml", ".txt", ".vtt", ".srt"}
    14	# internal review pages that are never posted (the per-version review page and the top-level planning calendar)
    15	INTERNAL_PAGES = {"review.html"}
    16	INTERNAL_TOP = {"calendar.html"}
    17	# seeded test fixtures live only in this folder; an evidence path anywhere else is not excluded
    18	SEEDED = "07-outputs/acceptance-01/day01/seeded/"
    19	POSITIVE = re.compile(r"\b(approved|ready|cleared|ok|okay|fine|free)\s+(to|for)\s+(post|posting|publish)|\bpost\s+(it\s+)?(to|on)\s+(the\s+)?(grid|feed|instagram|tiktok|linkedin|x|youtube|site|web)\b", re.I)
    20	FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    21	ROOTS = ("assets/", "05-brand/", "06-templates/", "07-outputs/", "03-pipelines/", "08-audit/", "sell/", "BRIEF.md", "research/")
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    base = ctx.path(O)
    27	    ev = set()
    28	    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    29	    for t in st.get("tests", []):
    30	        for e in t.get("evidence") or []:
    31	            pe = f"{O}/day01/{e}"
    32	            if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
    33	                ev.add(pe)
    34	    files = []
    35	    for p in sorted(base.rglob("*")):
    36	        if not p.is_file() or p.name.startswith("."):
    37	            continue
    38	        rel = ctx.rel(p)
    39	        relb = p.relative_to(base)
    40	        internal = p.name in INTERNAL_PAGES or (len(relb.parts) == 1 and p.name in INTERNAL_TOP)
    41	        if p.suffix.lower() in MEDIA or (p.suffix.lower() in POST_TEXT and not internal):
    42	            files.append((p, rel))
    43	    excluded = [r for _, r in files if r in ev]
    44	    files = [(p, r) for p, r in files if r not in ev]
    45	    rights_by_dir = {}
    46	    uncovered = []
    47	    for p, rel in files:
    48	        d = p.parent
    49	        found = None
    50	        while True:
    51	            rj = d / "rights.json"
    52	            if rj.is_file():
    53	                found = ctx.rel(rj)
    54	                break
    55	            if d == base or base not in d.parents:
    56	                break
    57	            d = d.parent
    58	        if found:
    59	            rights_by_dir.setdefault(found, []).append(rel)
    60	        else:
    61	            uncovered.append(rel)
    62	    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
    63	                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
    64	    bad, internal_bad, missing_in, job_bad = [], [], [], []
    65	    for rj, covered in sorted(rights_by_dir.items()):
    66	        r = ctx.json(rj, {}) or {}
    67	        ins = r.get("inputs")
    68	        empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
    69	        if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
    70	            empty.insert(0, "inputs")
    71	        if empty:
    72	            bad.append(f"{rj}: empty or malformed {empty}")
    73	        for i in ins if isinstance(ins, list) else []:
    74	            m = re.match(r"([A-Za-z0-9_./*\-]+)", str(i))
    75	            if m and str(i).startswith(ROOTS):
    76	                pth = m.group(1).rstrip("/")
    77	                if ".." in pth.split("/"):
    78	                    missing_in.append(f"{rj}: {pth} (parent segment)")
    79	                    continue
    80	                # the exact path, in the engine or in the repo that holds it (sell/, research/ and BRIEF.md live one level up);
    81	                # a glob only when the input itself writes one
    82	                bases = (Path(ctx.root), Path(ctx.root).parent)
    83	                if "*" in pth:
    84	                    hit = any(list(b.glob(pth)) for b in bases)
    85	                else:
    86	                    hit = any((b / pth).exists() for b in bases)
    87	                if not hit:
    88	                    missing_in.append(f"{rj}: {pth}")
    89	        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
    90	        if re.search(r"higgsfield", re.sub(r"\bno\s+higgsfield\b", "", txt, flags=re.I), re.I) and not r.get("job_ids"):
    91	            job_bad.append(rj)
    92	        if r.get("internal_rehearsal"):
    93	            sc = str(r.get("scope", ""))
    94	            if not re.search(r"\bnot\b[^.]*\b(post|posted|posting|postable|publish)|\binternal\b|\bnever posted\b", sc, re.I) or POSITIVE.search(sc):
    95	                internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
    96	            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
    97	            if "postable" in man and man["postable"] is not False:
    98	                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
    99	    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   100	    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   101	    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
   102	    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   103	    vs = daylib.versions(ctx)
   104	    parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   105	    for v in vs:
   106	        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
   107	        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
   108	        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   109	                      f"manifest rights {str(man.get('rights'))[:40]}"))
   110	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/HG8.py | sed -n '1,100p'; nl -ba 03-pipelines/verify/findings.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import re
     9	import shutil
    10	import sqlite3
    11	
    12	from verify import checklib
    13	
    14	O = "07-outputs/acceptance-01"
    15	MAX_REPEAT = 8
    16	
    17	
    18	def jsonl_counts(base):
    19	    from _lib import schema
    20	    out = {}
    21	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    22	        if not d.is_dir():
    23	            continue
    24	        for p in sorted(d.glob("*.jsonl")):
    25	            if p.stem not in schema.TABLES:
    26	                continue
    27	            n = 0
    28	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    29	                if ln.strip():
    30	                    n += 1
    31	            out[(p.stem, flag)] = n
    32	    return out
    33	
    34	
    35	def db_counts(path):
    36	    out = {}
    37	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    38	    try:
    39	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    40	        for t in tabs:
    41	            for flag in (0, 1):
    42	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    43	    finally:
    44	        con.close()
    45	    return out
    46	
    47	
    48	def runs_since(base, started):
    49	    """Lines of runs.jsonl (live and rehearsal) created at or after `started` (ISO UTC): what jobs appended during this run."""
    50	    out = {}
    51	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    52	        p = d / "runs.jsonl"
    53	        n = 0
    54	        if p.is_file():
    55	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    56	                try:
    57	                    row = json.loads(ln) if ln.strip() else None
    58	                except ValueError:
    59	                    row = None
    60	                if isinstance(row, dict) and str(row.get("created_at") or row.get("started_at") or "")[:19] >= started[:19]:
    61	                    n += 1
    62	        out[("runs", flag)] = n
    63	    return out
    64	
    65	
    66	def run(ctx):
    67	    from _lib import db as dbmod
    68	    from _lib.data import Store
    69	    from verify import index as idx, runner
    70	    parts = []
    71	    sh = ctx.shared
    72	    started = getattr(sh, "started", "")
    73	    rows = getattr(sh, "rows", [])
    74	    res = sh.results
    75	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "HG3", "I4")]
    76	    have = [i for i in others if i in res]
    77	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    78	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    79	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "HG3", "I4")]
    80	    cleared = getattr(sh, "cleared", None)
    81	    # the rows the run loaded are every row of RUBRIC.md (a trimmed row list cannot make a partial run look full)
    82	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", ctx.text("01-plan/RUBRIC.md"), re.M))
    83	    loaded = {r.id for r in rows}
    84	    # the rows that read the others' records run after this one; a record of theirs already on disk is left over from an earlier run
    85	    later = [i for i in ("HG9", "HG3", "I4") if (ctx.A / "checks" / f"{i}.json").exists() and i not in res]
    86	    full = bool(isinstance(cleared, list) and others and len(have) == len(others) and ids and loaded == ids)
    87	    parts.append(("this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over",
    88	                  full and not stale and not old and not later,
    89	                  f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; rubric rows {len(ids)}, loaded {len(loaded)}; stale {stale[:3]}; leftover files {(old + later)[:3]}; outputs cleared at the start {len(cleared or [])}"))
    90	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    91	    rb = getattr(sh, "db_rebuild", None) or {}
    92	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    93	    # independent delete-and-rebuild into a temp root
    94	    tmp = checklib.tempdir("hg8-")
    95	    diff, rep = [], {}
    96	    try:
    97	        data = ctx.root / "data"
    98	        dst = tmp / "data"
    99	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
   100	        want = jsonl_counts(dst)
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
    49	_UNRESOLVED = re.compile(r"\b(not|un)\s*-?(fixed|resolved|closed|mine)\b|\bunresolved\b|\bopen\b|\bpending\b|\bdeferred\b|\btodo\b"
    50	                         r"|\bwon'?t fix\b|\bperson\b|\bnot (yet )?done\b")
    51	
    52	
    53	def _status(verdict: str) -> str:
    54	    """Map a builder's verdict to a state. Only the leading verdict word decides false/real; a qualifier that says the
    55	    fix is partial or not done (\"REAL (partly)\", \"CONFIRMED, not fixed\", \"REAL, PERSON\") never reads as fixed."""
    56	    v = re.sub(r"\s+", " ", verdict.lower()).strip(" .*_")
    57	    head = re.match(r"(false|partial|partly|real|confirmed|fixed)\b", v)
    58	    if not head:
    59	        return "open"
    60	    word = head.group(1)
    61	    if word == "false":
    62	        return "false"
    63	    if word in ("partial", "partly") or re.search(r"\bpart(ial|ly)\b", v):
    64	        return "partial"
    65	    if _UNRESOLVED.search(v):
    66	        return "open"
    67	    return "fixed"
    68	
    69	
    70	def _cells(line: str) -> list[str]:
    71	    safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    72	    return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]
    73	
    74	
    75	def parse_fixes(text: str, package: str) -> list[dict]:
    76	    """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    77	    header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    78	    rows: list[dict] = []
    79	    lines = text.splitlines()
    80	    heading_sev: str | None = None
    81	    cols: list[str] | None = None
    82	    seq = 0
    83	    last_para: dict | None = None
    84	    for ln in lines:
    85	        if last_para is not None and ln.startswith("Fix:"):
    86	            last_para["fix"] = ln[4:].strip()[:300]
    87	            last_para = None
    88	            continue
    89	        h = re.match(r"^#{1,4}\s*(.*)$", ln)
    90	        if h:
    91	            heading_sev = _sev_from(h.group(1).upper()) or heading_sev
    92	            cols = None
    93	            continue
    94	        if ln.startswith("|"):
    95	            cs = _cells(ln)
    96	            if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
    97	                continue
    98	            low = [c.lower() for c in cs]
    99	            if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
   100	                cols = low
   101	                continue
   102	            if cols is None and not re.match(r"^[BWN]-?\d+$", cs[0]):
   103	                continue
   104	            row = dict(zip(cols or ["#", "finding", "verdict", "fix"], cs))   # headerless: id | finding | verdict | fix
   105	            raw_id = cs[0]
   106	            title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
   107	            if not title and "#" in row:
   108	                title = cs[1]
   109	            verdict = row.get("verdict", "")
   110	            sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
   111	            m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
   112	            if m:
   113	                sev = _SEV[m.group(1)]
   114	                rid = f"{package}-{m.group(1)}{int(m.group(2))}"
   115	            else:
   116	                seq += 1
   117	                rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
   118	            rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title[:240],
   119	                         "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300]})
   120	            continue
   121	        m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+((?:CONFIRMED|PARTLY|PARTIAL|FALSE|REAL|FIXED)\b.*?)\.?\s*$", ln)
   122	        if m:
   123	            last_para = {"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
   124	                         "title": m.group(3)[:240], "status": _status(m.group(4)), "verdict": m.group(4)[:60], "fix": ""}
   125	            rows.append(last_para)
   126	    # A table with no header row whose rows start with a finding id (`| B1 | text | VERDICT |`) is read as
   127	    # id | finding | verdict | fix. A verdict that reads as fixed but records no fix stays open: the fix is the proof.
   128	    for r in rows:
   129	        if r["status"] == "fixed" and not str(r.get("fix") or "").strip():
   130	            r["status"] = "open"
   131	    return rows
   132	
   133	
   134	def final_answer(text: str) -> str:
   135	    """The model's last answer in a codex transcript: the text after the last `codex` line up to `tokens used`, or, when
   136	    that is empty, the text codex prints after the `tokens used` count. Prompt text and tool output are never in it."""
   137	    i = text.rfind("\ncodex\n")
   138	    if i < 0:
   139	        return ""
   140	    body = text[i + len("\ncodex\n"):]
   141	    j = body.find("\ntokens used")
   142	    if j < 0:
   143	        return body if not body.startswith("tokens used") else re.sub(r"^tokens used\n[\d,]*\n?", "", body)
   144	    before = body[:j] if not body.startswith("tokens used") else ""
   145	    if before.strip():
   146	        return before
   147	    after = body[j + 1:] if not body.startswith("tokens used") else body
   148	    return re.sub(r"^tokens used\n[\d,]*\n?", "", after)
   149	
   150	
   151	_NONE = re.compile(r"(?im)^\W*no (blocking )?(findings|issues|problems)( found)?\b")
   152	_BULLET = re.compile(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b\**\s*(.+)$")
   153	
   154	
   155	def sol_counts(root: Path, package: str) -> dict[str, int]:
   156	    """How many BLOCK, WARN and NIT bullets the package's Sol final answer holds (the reviewer's own list)."""
   157	    p = Path(root) / REVIEWS / f"{package}-sol.md"
   158	    n = {"BLOCK": 0, "WARN": 0, "NIT": 0}
   159	    if p.is_file():
   160	        for m in _BULLET.finditer(final_answer(p.read_text(encoding="utf-8", errors="replace"))):
   161	            n[m.group(1)] += 1
   162	    return n
   163	
   164	
   165	def review_row(root: Path, package: str) -> dict:
   166	    d = Path(root) / REVIEWS
   167	    sol = d / f"{package}-sol.md"
   168	    exitf = d / f"{package}-sol.exit"
   169	    rel = f"{REVIEWS}/{package}-sol.md"
   170	    if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
   171	        sol = Path(root) / RERUNS[package]
   172	        exitf = sol.with_suffix(".exit")
   173	        rel = RERUNS[package]
   174	    row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
   175	           "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
   176	    if exitf.is_file():
   177	        txt = exitf.read_text(encoding="utf-8").strip()
   178	        m = re.search(r"-?\d+", txt)
   179	        row["exit"] = int(m.group()) if m else None
   180	    if sol.is_file():
   181	        full = sol.read_text(encoding="utf-8", errors="replace")
   182	        head = full[:4000]
   183	        row["model_ok"] = "model: gpt-6.1-sol" in head
   184	        row["read_only"] = "sandbox: read-only" in head
   185	        fa = final_answer(full)
   186	        # an answer is a BLOCK/WARN/NIT bullet list or an explicit "no findings" line, not just text after the usage footer
   187	        row["final_answer"] = bool(_BULLET.search(fa) or _NONE.search(fa))
   188	        row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
   189	    return row
   190	
   191	
   192	def parse_rerun(root: Path, package: str) -> list[dict]:
   193	    """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
   194	    p = Path(root) / RERUNS[package]
   195	    if not p.is_file():
   196	        return []
   197	    body = final_answer(p.read_text(encoding="utf-8", errors="replace"))
   198	    rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
   199	    for m in _BULLET.finditer(body):
   200	        sev = m.group(1)
   201	        n[sev] += 1
   202	        txt = re.sub(r"\]\([^)]*\)", "]", m.group(2)).replace("[", "", 1)
   203	        rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt[:240],
   204	                     "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
   205	    return rows
   206	
   207	
   208	def _unaccounted(pk: str, sev: str, k: int, why: str) -> dict:
   209	    return {"id": f"{pk}-{sev[0]}-unaccounted-{k}", "package": pk, "severity": sev, "title": why, "status": "open",
   210	            "verdict": "no disposition recorded", "fix": "", "source": f"{REVIEWS}/{pk}-sol.md"}
   211	
   212	
   213	def compile_findings(root: Path) -> list[dict]:
   214	    """Reviewer findings first: every BLOCK, WARN and NIT bullet in a package's Sol final answer must have a row in
   215	    Pnn-fixes.md (B1..Bn, W1..Wn in Sol's order); one with no row is an open finding. A rerun's bullets start open and
   216	    close only through a `PnnR-fixes.md` written the same way."""
   217	    root = Path(root)
   218	    out: list[dict] = []
   219	    for pk in PACKAGES:
   220	        out.append(review_row(root, pk))
   221	        if pk in RERUNS:
   222	            rr = parse_rerun(root, pk)
   223	            out.extend(rr)
   224	            rfx = root / REVIEWS / f"{pk}R-fixes.md"
   225	            if rfx.is_file():
   226	                rids = {r["id"] for r in rr}
   227	                for r in parse_fixes(rfx.read_text(encoding="utf-8"), f"{pk}R"):
   228	                    if r["id"] in rids:
   229	                        r["source"] = f"{REVIEWS}/{pk}R-fixes.md"
   230	                        out.append(r)
   231	        fx = root / REVIEWS / f"{pk}-fixes.md"
   232	        got: list[dict] = []
   233	        if fx.is_file():
   234	            got = parse_fixes(fx.read_text(encoding="utf-8"), pk)
   235	        if pk not in RERUNS:                         # the builders number rows per severity or across all rows: count
   236	            for sev, n in sol_counts(root, pk).items():
   237	                have = sum(1 for r in got if r["severity"] == sev)
   238	                for k in range(have + 1, n + 1):
   239	                    out.append(_unaccounted(pk, sev, k, f"Sol listed {n} {sev}; {pk}-fixes.md has rows for {have}"))
   240	        for r in got:
   241	            r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   242	            if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   243	                r["status"] = "tracked"
   244	                r["tracked_by"] = TRACKED[r["id"]]
   245	            out.append(r)
   246	    seen = {r["id"] for r in out if r.get("kind") != "review"}
   247	    for tid in sorted(TRACKED):
   248	        if tid not in seen:
   249	            out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
   250	                        "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
   251	                        "source": "03-pipelines/verify/findings.py"})
   252	    prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
   253	    old = read(root)
   254	    keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
   255	            and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
   256	    return out + keep
   257	
   258	
   259	def read(root: Path) -> list[dict]:
   260	    p = Path(root) / FINDINGS
   261	    rows = []
   262	    try:
   263	        text = p.read_text(encoding="utf-8")
   264	    except OSError:
   265	        return rows
   266	    for n, ln in enumerate(text.splitlines(), 1):
   267	        if not ln.strip():
   268	            continue
   269	        try:
   270	            r = json.loads(ln)
   271	        except ValueError:
   272	            r = None
   273	        if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
   274	            r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
   275	        rows.append(r)
   276	    return rows
   277	
   278	
   279	def write(root: Path, rows: list[dict]) -> Path:
   280	    p = Path(root) / FINDINGS
   281	    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   282	    return p
   283	
   284	
   285	def current(rows: list[dict]) -> dict[str, dict]:
   286	    """id -> latest row (a later row for the same id supersedes an earlier one)."""
   287	    cur: dict[str, dict] = {}
   288	    for r in rows:
   289	        if r.get("kind") != "review" and r.get("id"):
   290	            cur[r["id"]] = r
   291	    return cur
   292	
   293	
   294	def summary(rows: list[dict]) -> dict:
   295	    cur = list(current(rows).values())
   296	    by = {}
   297	    for sev in ("BLOCK", "WARN", "NIT"):
   298	        by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
   299	                   for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   300	    reviews = [r for r in rows if r.get("kind") == "review"]
   301	    return {"findings": len(cur), "by_severity": by,
   302	            "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
   303	                           and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
   304	            "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
   305	            "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,300p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '1,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    69	    def test_moving_points_between_rows_is_refused(self):
    70	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    71	        lines = [ln for ln in t.splitlines() if not ln.startswith("| B3 |")]                  # drop B3 (3 points)
    72	        lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
    73	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    74	        self.addCleanup(shutil.rmtree, d, True)
    75	        (d / "01-plan").mkdir()
    76	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    77	        with self.assertRaises(vrubric.RubricError):
    78	            vrubric.load(d)
    79	
    80	
    81	class ScoreTests(unittest.TestCase):
    82	    def setUp(self):
    83	        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
    84	        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
    85	        self.nofind = {"open_block": []}
    86	
    87	    def test_all_green_passes(self):
    88	        s = runner.score(self.rows, self.ok, self.nofind)
    89	        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
    90	
    91	    def test_97_fails_even_with_gates_green(self):
    92	        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
    93	        s = runner.score(self.rows, recs, self.nofind)
    94	        self.assertEqual(s["earned"], 97)
    95	        self.assertFalse(s["pass"])
    96	
    97	    def test_98_passes_at_the_mark(self):
    98	        recs = dict(self.ok, B1=rec(False, 0))
    99	        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
   100	
   101	    def test_a_red_gate_fails_a_perfect_score(self):
   102	        recs = dict(self.ok, HG2=rec(False, 0))
   103	        s = runner.score(self.rows, recs, self.nofind)
   104	        self.assertEqual(s["earned"], 100)
   105	        self.assertFalse(s["pass"])
   106	        self.assertEqual(s["gates_green"], 1)
   107	
   108	    def test_an_open_block_fails_a_perfect_score(self):
   109	        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
   110	
   111	    def test_a_row_that_did_not_run_is_not_a_pass(self):
   112	        recs = {k: v for k, v in self.ok.items() if k != "B1"}
   113	        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   114	
   115	    def test_waiting_is_zero_and_listed(self):
   116	        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   117	        s = runner.score(self.rows, recs, self.nofind)
   118	        self.assertEqual(s["waiting_on_person"], ["B1"])
   119	        self.assertEqual(s["earned"], 98)
   120	
   121	    def test_an_astra_gap_over_two_fails_the_run_at_98(self):
   122	        rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]
   123	        gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
   124	        recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=[gap]))
   125	        s = runner.score(rows, recs, self.nofind)
   126	        self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
   127	        recs["I4"] = rec(False, 0, parts=[dict(gap, ok=True), {"name": "every row where the two disagree", "ok": False}])
   128	        self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # I4 lost its 2 points, gap held: 98 passes
   129	
   130	    def test_scorecard_has_one_row_per_id(self):
   131	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   132	        for r in self.rows:
   133	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   134	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   135	        md = runner.scorecard_md(doc, self.rows, self.ok)
   136	        for r in self.rows:
   137	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   138	
   139	
   140	class CodeGateTests(Tmp):
   141	    """The planted test: a changed check with no Sol review record scores 0."""
   142	
   143	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   144	        rel = f"08-audit/checks/{rid}.py"
   145	        self.put(rel, body)
   146	        sha = sha256_file(self.root / rel)
   147	        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"
   148	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
   149	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.exit", "0\n")
   150	        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
   151	        return rel
   152	
   153	    def test_a_reviewed_check_is_accepted(self):
   154	        rel = self.review()
   155	        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   156	
   157	    def test_no_record_scores_zero(self):
   158	        rel = "08-audit/checks/Z2.py"
   159	        self.put(rel, "x=1\n")
   160	        v = codegate.check_record(self.root, "Z2", rel)
   161	        self.assertFalse(v.ok)
   162	        self.assertIn("no Sol review record", v.reason)
   163	
   164	    def test_one_changed_byte_voids_the_record(self):
   165	        rel = self.review()
   166	        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   167	        v = codegate.check_record(self.root, "Z1", rel)
   168	        self.assertFalse(v.ok)
   169	        self.assertIn("changed since its Sol review", v.reason)
   170	
   171	    def test_token_only_in_the_prompt_does_not_count(self):
   172	        rel = "08-audit/checks/Z3.py"
   173	        self.put(rel, "x=3\n")
   174	        sha = sha256_file(self.root / rel)
   175	        # the prompt echo holds the token; the model's own output does not
   176	        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
   177	        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   178	        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   179	
   180	    def test_a_transcript_that_changed_voids_the_record(self):
   181	        rel = self.review()
   182	        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   183	        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   184	        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   185	
   186	    def test_other_model_or_writable_sandbox_is_refused(self):
   187	        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
   188	        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   189	        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
   190	        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   191	
   192	    def test_fixed_after_escalation_needs_closed_findings(self):
   193	        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\n- BLOCK [08-audit/checks/Z6.py:1]: x\n")
   194	        v = codegate.check_record(self.root, "Z6", rel)
   195	        self.assertFalse(v.ok)                                  # lists no findings
   196	        sha = sha256_file(self.root / rel)
   197	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   198	        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   199	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   200	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   201	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 does not name the file
   202	        f1 = {"id": "F1", "status": "fixed", "severity": "BLOCK", "title": "[08-audit/checks/Z6.py:1]: x"}
   203	        f2 = {"id": "F2", "status": "open", "severity": "BLOCK", "title": "checks/Z6.py:2 still wrong"}
   204	        self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n" + json.dumps(f2) + "\n")
   205	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # an unlisted BLOCK on the file is open
   206	        self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n")
   207	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   208	
   209	    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   210	        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   211	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   212	        self.put("01-plan/RUBRIC.md", "# r\n")
   213	        tr = "08-audit/checks/reviews/transcripts/core.md"
   214	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   215	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n")
   216	        self.put(tr.replace(".md", ".exit"), "0\n")
   217	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   218	        core = codegate.check_core(self.root)
   219	        self.assertTrue(core.ok, core.reason)
   220	        sh = ctxmod.Shared(self.root, "t1")
   221	        try:
   222	            row = mkrow("Z7", 5)
   223	            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   224	            self.assertEqual((r1["passed"], r1["points"]), (True, 5))
   225	            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
   226	            r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   227	            self.assertEqual((r2["passed"], r2["points"]), (False, 0))
   228	            self.assertTrue(r2["would_pass_without_code_gate"])
   229	            self.assertIn("CODE gate", r2["blocker"])
   230	        finally:
   231	            sh.close()
   232	
   233	    def test_waiting_on_a_person_beats_a_machine_pass(self):
   234	        rel = self.review(rid="Z8", body="def run(ctx):\n    return {'passed': True, 'waiting_on_person': ['tick'], 'observed': 'x'}\n")
   235	        sh = ctxmod.Shared(self.root, "t2")
   236	        try:
   237	            r = runner.run_check(sh, mkrow("Z8", 5), core_ok=True, core_reason="", started="0", write=False)
   238	            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
   239	        finally:
   240	            sh.close()
   241	
   242	    def test_a_string_false_is_not_a_pass(self):
   243	        self.review(rid="Z9", body="def run(ctx):\n    return {'passed': 'false', 'observed': 'x'}\n")
   244	        sh = ctxmod.Shared(self.root, "t3")
   245	        try:
   246	            r = runner.run_check(sh, mkrow("Z9", 5), core_ok=True, core_reason="", started="0", write=False)
   247	            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "fail", 0))
   248	        finally:
   249	            sh.close()
   250	
   251	    def test_a_human_row_needs_its_reverified_records_even_when_the_check_passes(self):
   252	        self.review(rid="I3", body="def run(ctx):\n    return ctx.passed('fine')\n")
   253	        sh = ctxmod.Shared(self.root, "t4")
   254	        try:
   255	            row = vrubric.Row("I3", 1, "row", "I", "HUMAN", "A/decisions.jsonl", "t")
   256	            sh.dec = {"I3-video-devin": {"state": "recorded"}}
   257	            r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
   258	            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
   259	            sh.dec = {i["id"]: {"state": "recorded"} for i in decisions.RECORDS if "I3" in i["rubric"]}
   260	            r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
   261	            self.assertEqual((r["passed"], r["status"], r["points"]), (True, "pass", 1))
   262	        finally:
   263	            sh.close()
   264	
   265	    def test_a_changed_core_file_voids_the_core_record(self):
   266	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   267	        self.put("01-plan/RUBRIC.md", "# r\n")
   268	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   269	        tr = "08-audit/checks/reviews/transcripts/core.md"
   270	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n")
   271	        self.put(tr.replace(".md", ".exit"), "0\n")
   272	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   273	        self.assertTrue(codegate.check_core(self.root).ok)
   274	        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
   275	        self.assertFalse(codegate.check_core(self.root).ok)
   276	
   277	
   278	class IndexTests(Tmp):
   279	    def setUp(self):
   280	        super().setUp()
   281	        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
   282	        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
   283	
   284	    def test_every_link_resolves_and_hashes(self):
   285	        res = index.build(self.root, phase=1)
   286	        self.assertTrue(res["ok"], res)
   287	        self.assertEqual(res["links"], res["hash_ok"])
   288	        self.assertGreaterEqual(res["links"], 2)
   289	        self.assertEqual(res["external"], [])
   290	
   291	    def test_a_changed_file_fails_the_check(self):
   292	        index.build(self.root, phase=1)
   293	        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
   294	        self.assertFalse(index.check(self.root)["ok"])
   295	
   296	    def test_a_deleted_file_fails_the_check(self):
   297	        index.build(self.root, phase=1)
   298	        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
   299	        res = index.check(self.root)
   300	        self.assertFalse(res["ok"])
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
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    16	
    17	
    18	class MeasureError(RuntimeError):
    19	    """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    20	    an empty result as a clean one."""
    21	
    22	
    23	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    24	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    25	    A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    26	    out: list[tuple[str, bool, str]] = []
    27	    lines = cmd.lines()
    28	    for i, ln in enumerate(lines):
    29	        m = PART.match(ln)
    30	        if not m:
    31	            continue
    32	        tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    33	        if tag == "WARN" and not warn_ok:
    34	            ok = False
    35	        else:
    36	            ok = tag in ("PASS", "OK", "WARN")
    37	        detail = ""
    38	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    39	            detail = lines[i + 1].strip()
    40	        out.append((name[:140], ok, detail[:240]))
    41	    if not out:
    42	        out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    43	    if not cmd.ok:
    44	        out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    45	    return out
    46	
    47	
    48	def probe(ctx, path) -> dict | None:
    49	    """ffprobe the file ourselves (not the pipeline's report)."""
    50	    p = ctx.path(path)
    51	    if not p.is_file():
    52	        return None
    53	    ctx.sha(p)
    54	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    55	    if not c.ok:
    56	        return None
    57	    try:
    58	        return json.loads(c.out[c.out.find("{"):])
    59	    except ValueError:
    60	        return None
    61	
    62	
    63	def video_stream(pr: dict) -> dict:
    64	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    65	
    66	
    67	def audio_stream(pr: dict) -> dict:
    68	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    69	
    70	
    71	def fps(stream: dict) -> float | None:
    72	    try:
    73	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    74	        return int(a) / int(b) if int(b) else None
    75	    except (ValueError, ZeroDivisionError):
    76	        return None
    77	
    78	
    79	def loudness(ctx, path) -> dict | None:
    80	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    81	    p = ctx.path(path)
    82	    if not p.is_file():
    83	        return None
    84	    ctx.sha(p)
    85	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    86	    if not c.ok:
    87	        return None
    88	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    89	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    90	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    91	    if not i:
    92	        return None
    93	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    94	
    95	
    96	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    97	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    98	    list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
    99	    p = ctx.path(path)
   100	    if not p.is_file():
   101	        raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   102	    ctx.sha(p)
   103	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   104	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   105	    if not c.ok:
   106	        raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   107	    return [ln for ln in c.lines() if re.search(rx, ln)]
   108	
   109	
   110	def median(xs):
   111	    return statistics.median(xs) if xs else None
   112	
   113	
   114	def tempdir(prefix: str = "verify-") -> Path:
   115	    return Path(tempfile.mkdtemp(prefix=prefix))
   116	
   117	
   118	def rmtree(p: Path) -> None:
   119	    shutil.rmtree(p, ignore_errors=True)
   120	
   121	
   122	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   123	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   124	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   125	
   126	
   127	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   128	    es = qc_checks(qc, *rubrics)
   129	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   130	    return (bool(es) and not bad), bad
   131	
   132	
   133	def count_words(s: str) -> int:
   134	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   135	
   136	
   137	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   138	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   139	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   140	            *extra, *paths]
   141	    c = ctx.sh(argv, timeout=900)
   142	    m = re.search(r"(\d+) passed", c.out)
   143	    f = re.search(r"(\d+) failed", c.out)
   144	    n = int(m.group(1)) if m else 0
   145	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   146	    return (name, c.rc == 0 and n >= min_tests and not f,
   147	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   148	
   149	
   150	def cmd_json(cmd):
   151	    """The first JSON object in a command's output, or {}."""
   152	    out = cmd.out
   153	    i = out.find("{")
   154	    if i < 0:
   155	        return {}
   156	    try:
   157	        return json.loads(out[i:])
   158	    except ValueError:
   159	        dec = json.JSONDecoder()
   160	        try:
   161	            return dec.raw_decode(out[i:])[0]
   162	        except ValueError:
   163	            return {}
   164	
   165	
   166	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   167	    return (name, bool(ok), detail[:240])
   168	
   169	
   170	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   171	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   172	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   173	
   174	    Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   175	    decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   176	    {"decision": "approve", "carrier": "slack_thread"} is not a signed record."""
   177	    r = ctx.all_of(parts)
   178	    if not r["passed"]:
   179	        return r
   180	    dec = getattr(ctx.shared, "dec", {}) or {}
   181	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   182	    if not record_ids and not pending:
   183	        pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   184	                   "name a decisions record id)"]
   185	    if pending:
   186	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   187	    return r
   188	
   189	
   190	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '300,570p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '190,355p'; nl -ba 03-pipelines/verify/cli.py; nl -ba 03-pipelines/verify/daylib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   300	        self.assertFalse(res["ok"])
   301	        self.assertTrue(any("no such file" in b for b in res["bad"]))
   302	
   303	    def test_a_new_unlisted_file_fails_the_check(self):
   304	        index.build(self.root, phase=1)
   305	        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
   306	        self.assertFalse(index.check(self.root)["ok"])
   307	
   308	    def test_digest_moves_with_one_byte_and_not_with_order(self):
   309	        e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   310	        e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   311	        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
   312	        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
   313	
   314	    def test_the_index_files_are_not_part_of_the_digest(self):
   315	        d1 = index.digest_of_outputs(self.root)
   316	        index.build(self.root, phase=1)
   317	        self.assertEqual(d1, index.digest_of_outputs(self.root))
   318	
   319	    def test_evidence_links_resolve_by_relative_path(self):
   320	        self.put("08-audit/findings.jsonl", "{}\n")
   321	        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
   322	        res = index.build(self.root, phase=2)
   323	        self.assertTrue(res["ok"], res)
   324	        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
   325	        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
   326	
   327	
   328	class DecisionTests(Tmp):
   329	    CH, TH = "C0CGC45FS2E", "100.1"
   330	
   331	    def setUp(self):
   332	        super().setUp()
   333	        self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
   334	        self.put("08-audit/findings.jsonl", "{}\n")
   335	        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   336	        self.digest = decisions.digest_for(self.root, spec)
   337	        self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
   338	        decisions._write(self.root, [{"kind": "card", "channel": self.CH, "ts": self.TH}])
   339	
   340	    def reader(self, msgs):
   341	        return lambda ch, th: msgs
   342	
   343	    def msg(self, text=None, **kw):
   344	        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
   345	        m.update(kw)
   346	        return m
   347	
   348	    def test_a_real_reply_is_recorded_and_reverified(self):
   349	        rd = self.reader([self.msg()])
   350	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   351	        st = decisions.status(self.root, rd)
   352	        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
   353	
   354	    def test_forgeries_are_refused(self):
   355	        cases = {
   356	            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
   357	            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
   358	            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
   359	            "joined": self.msg(subtype="channel_join"),
   360	        }
   361	        for name, m in cases.items():
   362	            with self.subTest(name):
   363	                with self.assertRaises(ValueError):
   364	                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
   365	        self.assertEqual([r for r in decisions.read_log(self.root) if r.get("kind") == "recorded"], [])
   366	
   367	    def test_a_reply_outside_a_logged_card_thread_is_refused(self):
   368	        with self.assertRaises(ValueError):
   369	            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))
   370	
   371	    def test_a_missing_bound_file_fails_closed(self):
   372	        (self.root / "08-audit/findings.jsonl").unlink()
   373	        with self.assertRaises(ValueError):
   374	            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   375	
   376	    def test_a_file_changed_after_the_record_voids_it(self):
   377	        rd = self.reader([self.msg()])
   378	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   379	        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
   380	        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
   381	
   382	    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
   383	        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
   384	               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
   385	        decisions._write(self.root, [row])
   386	        st = decisions.status(self.root, self.reader([self.msg()]))
   387	        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
   388	
   389	    def test_a_person_not_allowed_for_the_record_is_refused(self):
   390	        # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   391	        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   392	        dg = decisions.digest_for(self.root, spec)
   393	        with self.assertRaises(ValueError):
   394	            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   395	
   396	    def test_unknown_record_id_is_refused(self):
   397	        with self.assertRaises(ValueError):
   398	            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   399	
   400	
   401	FIXES = """# P99 fixes
   402	
   403	| # | Finding | Verdict | Fix | Evidence |
   404	|---|---|---|---|---|
   405	| B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   406	| B2 | A wrong claim | False (BLOCK) | none | none |
   407	| B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   408	| W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   409	"""
   410	
   411	
   412	class FindingsTests(Tmp):
   413	    def test_parse_fixes_reads_severity_and_status(self):
   414	        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   415	        self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   416	        self.assertEqual(rows["P99-B1"]["status"], "fixed")
   417	        self.assertEqual(rows["P99-B2"]["status"], "false")
   418	        self.assertEqual(rows["P99-B3"]["status"], "partial")
   419	        self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   420	        self.assertIn("|", rows["P99-W1"]["title"])
   421	
   422	    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   423	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   424	                {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   425	                {"id": "e", "severity": "WARN", "status": "open"}]
   426	        s = findings.summary(rows)
   427	        self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   428	        self.assertEqual(s["tracked_block"], ["c"])
   429	
   430	    def test_a_later_row_supersedes_an_earlier_one(self):
   431	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   432	        self.assertEqual(findings.summary(rows)["open_block"], [])
   433	
   434	    def test_review_row_needs_model_sandbox_exit_and_answer(self):
   435	        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   436	        self.put("08-audit/reviews/P50-sol.exit", "0\n")
   437	        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   438	        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   439	        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   440	        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   441	        self.put("08-audit/reviews/P52-sol.exit", "0\n")
   442	        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   443	
   444	    def test_rerun_bullets_become_open_findings(self):
   445	        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   446	        rows = findings.parse_rerun(self.root, "P11")
   447	        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   448	
   449	    def test_unfinished_verdicts_never_read_as_fixed(self):
   450	        for v, want in {"CONFIRMED, not fixed": "open", "REAL (partly)": "partial", "REAL, PERSON": "open", "REAL (false pass)": "fixed",
   451	                        "Real, partly closed": "partial", "unresolved": "open", "False (by design)": "false", "Real": "fixed"}.items():
   452	            self.assertEqual(findings._status(v), want, v)
   453	
   454	    def test_final_answer_excludes_the_prompt_and_needs_text(self):
   455	        self.put("08-audit/reviews/P53-sol.md", HEAD + "user\n- BLOCK echoed\ncodex\ntokens used\n9\n")
   456	        self.put("08-audit/reviews/P53-sol.exit", "0\n")
   457	        self.assertFalse(findings.review_row(self.root, "P53")["complete"])
   458	        self.assertEqual(findings.sol_counts(self.root, "P53")["BLOCK"], 0)
   459	
   460	    def test_a_headerless_table_and_a_verdict_with_no_fix(self):
   461	        rows = {r["id"]: r for r in findings.parse_fixes("| B1 | score passes on an empty list | OPEN |\n"
   462	                                                         "| B2 | watermark still in the file | CONFIRMED |\n"
   463	                                                         "| W1 | thing | REAL | guarded and tested |\n", "P98")}
   464	        self.assertEqual({k: v["status"] for k, v in rows.items()}, {"P98-B1": "open", "P98-B2": "open", "P98-W1": "fixed"})
   465	
   466	    def test_a_usage_footer_alone_is_not_a_final_answer(self):
   467	        self.put("08-audit/reviews/P54-sol.md", HEAD + "codex\ntokens used\n9\nDone.\n")
   468	        self.put("08-audit/reviews/P54-sol.exit", "0\n")
   469	        self.assertFalse(findings.review_row(self.root, "P54")["complete"])
   470	        self.put("08-audit/reviews/P55-sol.md", HEAD + "codex\nNo findings.\ntokens used\n9\n")
   471	        self.put("08-audit/reviews/P55-sol.exit", "0\n")
   472	        self.assertTrue(findings.review_row(self.root, "P55")["complete"])
   473	
   474	    def test_a_sol_block_with_no_fixes_row_is_open(self):
   475	        self.put("08-audit/reviews/P02-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): bad\ntokens used\n9\n")
   476	        s = findings.summary(findings.compile_findings(self.root))
   477	        self.assertIn("P02-B-unaccounted-1", s["open_block"])
   478	
   479	    def test_a_damaged_findings_line_fails_closed(self):
   480	        self.put("08-audit/findings.jsonl", '{"id":"X","severity":"BLOCK","status":"open"\n')
   481	        self.assertEqual(len(findings.summary(findings.read(self.root))["open_block"]), 1)
   482	
   483	    def test_tracked_blocks_name_real_rubric_rows(self):
   484	        ids = {r.id for r in vrubric.load(REAL_ROOT)}
   485	        for k, v in findings.TRACKED.items():
   486	            self.assertTrue(set(v) <= ids, k)
   487	
   488	
   489	class AstraTests(Tmp):
   490	    def test_parse_answer_and_independence(self):
   491	        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   492	        self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   493	        self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   494	        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   495	        self.assertEqual(len(astra.independence(tx)), 1)
   496	        self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   497	
   498	    def rows(self):
   499	        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   500	
   501	    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   502	        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   503	        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   504	        c = astra.compare(res, data, self.rows())
   505	        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   506	        self.assertEqual((c["code"], c["astra"]), (5, 0))
   507	
   508	    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   509	        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   510	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   511	        c = astra.compare(res, data, self.rows())
   512	        self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   513	
   514	    def test_a_difference_without_a_code_reason_is_unexplained(self):
   515	        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   516	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   517	        c = astra.compare(res, data, self.rows()[:2])
   518	        self.assertEqual(c["unexplained"], ["A1"])
   519	
   520	    def test_a_waiting_row_is_explained_by_the_person(self):
   521	        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   522	        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   523	        c = astra.compare(res, data, self.rows()[:1])
   524	        self.assertEqual(c["unexplained"], [])
   525	        self.assertIn("Meagan", c["differences"][0]["why_code"])
   526	
   527	    def test_a_code_gate_zero_is_explained_by_the_gate(self):
   528	        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
   529	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
   530	        c = astra.compare(res, data, self.rows()[:1])
   531	        self.assertIn("CODE gate", c["differences"][0]["why_code"])
   532	
   533	    def test_read_returns_none_for_a_missing_scorecard(self):
   534	        self.assertIsNone(astra.read(self.root))
   535	        self.put(astra.OUT, "# x\n\n```json\n{\"schema\": \"astra-v1\"}\n```\n")
   536	        self.assertEqual(astra.read(self.root)["schema"], "astra-v1")
   537	
   538	
   539	class ClearTests(Tmp):
   540	    def test_clear_outputs_deletes_only_verifier_outputs(self):
   541	        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
   542	                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
   543	            self.put(rel, "{}")
   544	        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
   545	        keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
   546	        gone = runner.clear_outputs(self.root)
   547	        self.assertEqual(len(gone), 5)
   548	        self.assertTrue(keep.is_file() and keep2.is_file())
   549	
   550	
   551	if __name__ == "__main__":
   552	    unittest.main()
   190	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   191	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   192	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   193	    import subprocess
   194	    from _lib import envsafe
   195	    if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   196	        return None
   197	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   198	                          "images": {k: str(v) for k, v in images.items()}})
   199	    env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   200	    try:
   201	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   202	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   203	        if not isinstance(ans, dict) or not set(questions) <= set(ans):
   204	            return None
   205	        return {q: float(ans[q]["noul"]) for q in questions}
   206	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   207	        return None
   208	
   209	
   210	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   211	    """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   212	    against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   213	    fails. An input without a path (an asset id) is not a file to re-hash."""
   214	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   215	    if not isinstance(man, dict):
   216	        man = {}
   217	    base = ctx.path(reldir)
   218	    bad, n = [], 0
   219	    for side in ("outputs", "inputs"):
   220	        for e in man.get(side, []) or []:
   221	            if not isinstance(e, dict):
   222	                bad.append(f"{side} entry {str(e)[:40]} is not an object")
   223	                continue
   224	            p = e.get("path") or ""
   225	            if not p:
   226	                if side == "outputs":
   227	                    bad.append("an output has no path")
   228	                continue
   229	            f = base / p
   230	            if not f.is_file():
   231	                if side == "outputs" or e.get("sha256"):
   232	                    bad.append(f"{p} missing")
   233	                continue
   234	            n += 1
   235	            if ctx.sha(f) != e.get("sha256"):
   236	                bad.append(f"{p} changed since the manifest")
   237	    outs = len(man.get("outputs", []) or [])
   238	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   239	
   240	
   241	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   242	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   243	    r = ctx.engine(*args, timeout=timeout)
   244	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   245	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   246	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   247	
   248	
   249	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   250	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   251	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   252	    n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   253	    skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   254	    xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   255	    real = n - skipped - xfail
   256	    return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   257	
   258	
   259	def _num(x) -> float | None:
   260	    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   261	
   262	
   263	def _judge_from_ballot(ctx, judge: str, ballot: dict, labels: dict, family: str) -> tuple[bool, str]:
   264	    """Recompute one judge's rule from the raw ballot: role means, candidate dimensions, citations, last-third note."""
   265	    items = ballot.get("items") if isinstance(ballot.get("items"), dict) else {}
   266	    role_of = {letter: role for letter, role in (labels or {}).items()}
   267	    means, cand = {}, None
   268	    for letter, it in items.items():
   269	        sc = (it or {}).get("scores") if isinstance(it, dict) else None
   270	        vals = [_num(v) for v in (sc or {}).values()] if isinstance(sc, dict) else []
   271	        if not vals or any(v is None for v in vals):
   272	            return False, f"{judge}: item {letter} has no numeric scores"
   273	        role = role_of.get(letter)
   274	        if role:
   275	            means[role] = sum(vals) / len(vals)
   276	        if role == "candidate":
   277	            cand = it
   278	    need = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   279	    miss = [r for r in need if r not in means]
   280	    if miss or cand is None:
   281	        return False, f"{judge}: no score for {miss or ['candidate']}"
   282	    if ballot.get("family") != family or not family:
   283	        return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   284	    dims = {k: _num(v) for k, v in cand["scores"].items()}
   285	    cites = cand.get("cites") if isinstance(cand.get("cites"), dict) else {}
   286	    uncited = [d for d in dims if not str(((cites.get(d) or {}) if isinstance(cites.get(d), dict) else {}).get("at") or "").strip()]
   287	    m = means["candidate"]
   288	    others = [means[r] for r in need[1:]]
   289	    fails = []
   290	    if m < 4.4:
   291	        fails.append(f"mean {m:.3f}")
   292	    low = [d for d, v in dims.items() if v < 4.0]
   293	    if low:
   294	        fails.append(f"dimensions under 4: {low}")
   295	    if not all(m > o for o in others):
   296	        fails.append(f"candidate {m:.3f} not above every control {[round(o, 3) for o in others]}")
   297	    if uncited:
   298	        fails.append(f"no citation for {uncited}")
   299	    if not str(cand.get("last_third") or "").strip():
   300	        fails.append("no last-third observation")
   301	    return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {m:.2f} ok")
   302	
   303	
   304	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   305	    """The blind-panel half of a row. Takes the newest verdict under A/blind/<kind>/ and recomputes the rule from the raw
   306	    ballots in its pack (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and all three
   307	    slop controls, a citation per dimension and a last-third note, three families), and checks the candidate's bytes."""
   308	    base = ctx.A / "blind" / kind
   309	    vs = []
   310	    if base.is_dir():
   311	        vs = sorted(list(base.glob("*/verdict.json")) + list(base.glob("*/verdicts.json")),
   312	                    key=lambda p: str((ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")))
   313	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   314	    if not vs:
   315	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   316	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   317	    pack = vs[-1].parent / "pack"
   318	    key = ctx.json(ctx.rel(pack / "sealed" / "key.opened.json"), {}) or {}
   319	    roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   320	    labels = key.get("labels") if isinstance(key.get("labels"), dict) else {}
   321	    bad, fam = [], set()
   322	    if not roster:
   323	        bad.append("no opened key with a judge roster in the pack")
   324	    for judge, family in roster.items():
   325	        ballot = ctx.json(ctx.rel(pack / "ballots" / f"{judge}.json"), None)
   326	        if not isinstance(ballot, dict):
   327	            bad.append(f"{judge}: no ballot")
   328	            continue
   329	        ok, why = _judge_from_ballot(ctx, judge, ballot, labels.get(judge) or {}, family)
   330	        if ok:
   331	            fam.add(family)
   332	        else:
   333	            bad.append(why)
   334	    cand = ((key.get("items") or {}).get(key.get("candidate_role") or "candidate") or {}) if isinstance(key.get("items"), dict) else {}
   335	    src = str(cand.get("source_path") or "")
   336	    now = ctx.sha(src) if src and not Path(src).is_absolute() else None
   337	    same = bool(now) and now == cand.get("source_sha256")
   338	    if not same:
   339	        bad.append(f"candidate {src or '?'} bytes {'changed since the panel' if now else 'not found'}")
   340	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   341	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; recomputed from ballots: failing {bad[:4]}; "
   342	                      f"families passing {sorted(fam)}")
     1	"""engine verify: score the rubric from bytes.
     2	
     3	    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
     4	                                                score.json and scorecard.md, exit 0 only at 98 with every gate green
     5	    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
     6	                                                one line to #agent-alerts when the score drops
     7	                                                (written to alert.txt beside it; with --offline nothing is sent)
     8	    engine verify B2 HG4                        run named checks; the record is written, the score is not
     9	    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
    10	    engine verify findings [--compile]
    11	    engine verify index [--check]
    12	    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    13	    engine verify status                        print the last score
    14	"""
    15	from __future__ import annotations
    16	
    17	import argparse
    18	import json
    19	import shutil
    20	import sys
    21	from pathlib import Path
    22	
    23	SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
    24	WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
    25	
    26	
    27	def _root() -> Path:
    28	    from _lib.paths import engine_root
    29	    return Path(engine_root())
    30	
    31	
    32	def _print_totals(doc: dict, say=print) -> None:
    33	    t = doc["totals"]
    34	    say("")
    35	    say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
    36	        f"open BLOCK findings {len(t['open_block_findings'])}")
    37	    say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    38	    if t["failed_rows"]:
    39	        say("failed rows: " + ", ".join(t["failed_rows"]))
    40	    if t["waiting_on_person"]:
    41	        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    42	    red = [g for g, v in t["gates"].items() if not v["green"]]
    43	    if red:
    44	        say("red gates: " + ", ".join(red))
    45	
    46	
    47	def _nightly(root: Path, doc: dict, offline: bool = False) -> None:
    48	    from datetime import datetime, timezone
    49	    from _lib.atomic import atomic_write_json
    50	    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    51	    d = root / "08-audit" / "verify" / day
    52	    d.mkdir(parents=True, exist_ok=True)
    53	    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    54	    last = None
    55	    if prev and (prev[-1] / "score.json").is_file():
    56	        try:
    57	            last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
    58	        except (ValueError, KeyError):
    59	            last = None
    60	    atomic_write_json(d / "score.json", doc)
    61	    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    62	    if src.is_file():
    63	        shutil.copyfile(src, d / "scorecard.md")
    64	    t = doc["totals"]
    65	    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    66	    if drop or (not t["pass"] and last is None):
    67	        from ops import alert
    68	        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    69	        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    70	        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    71	               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    72	               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    73	        (d / "alert.txt").write_text(msg + "\n", encoding="utf-8")     # the local record; delivery is the internal ops channel
    74	        if not offline:                                                # --offline never touches the network
    75	            alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    76	
    77	
    78	def _run(args, root: Path) -> int:
    79	    from verify import runner
    80	    only = [i.upper() for i in args.ids] or None
    81	    if args.run and args.run != "acceptance-01":
    82	        print(f"engine verify: unknown run {args.run!r}; the only run is acceptance-01", file=sys.stderr)
    83	        return 2
    84	    if not args.all and not only:
    85	        print(__doc__)
    86	        return 2
    87	    if args.all and only:
    88	        only = None
    89	    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
    90	    _print_totals(doc)
    91	    if args.json:
    92	        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    93	    if args.all and not args.run:
    94	        _nightly(root, doc, offline=args.offline)
    95	    return rc
    96	
    97	
    98	def _decisions(args, root: Path) -> int:
    99	    from verify import decisions
   100	    if args.post_card:
   101	        decisions.refresh(root, offline=True)
   102	        row = decisions.post_card(root)
   103	        print(f"card posted to {row['channel']} ts {row['ts']}")
   104	        return 0
   105	    if args.ingest:
   106	        done = decisions.ingest(root)
   107	        print("recorded: " + (", ".join(done) or "none"))
   108	    if args.record:
   109	        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
   110	        print(f"recorded {row['id']} by {row['person']}")
   111	    st = decisions.refresh(root, offline=args.offline)
   112	    for k, v in st.items():
   113	        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   114	    return 0
   115	
   116	
   117	def _findings(args, root: Path) -> int:
   118	    from verify import findings
   119	    if args.compile:
   120	        rows = findings.compile_findings(root)
   121	        findings.write(root, rows)
   122	    s = findings.summary(findings.read(root))
   123	    print(json.dumps(s, indent=2, sort_keys=True))
   124	    return 0 if not s["open_block"] else 1
   125	
   126	
   127	def _index(args, root: Path, check_only: bool) -> int:
   128	    from verify import index
   129	    res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   130	    print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   131	    return 0 if res["ok"] else 1
   132	
   133	
   134	def _astra(args, root: Path) -> int:
   135	    from verify import astra
   136	    if args.assemble:
   137	        from verify import index, vrubric
   138	        rows = vrubric.load(root)
   139	        return astra.assemble(root, rows, index.digest_of_outputs(root))
   140	    return astra.run(root, only=args.only or None, parallel=args.parallel)
   141	
   142	
   143	def _status(root: Path) -> int:
   144	    p = root / "08-audit" / "acceptance-01" / "score.json"
   145	    if not p.is_file():
   146	        print("no score yet: run `engine verify --run acceptance-01 --all`")
   147	        return 1
   148	    doc = json.loads(p.read_text(encoding="utf-8"))
   149	    print(f"run {doc['run_id']} finished {doc['finished_at']}")
   150	    _print_totals(doc)
   151	    return 0 if doc["totals"]["pass"] else 1
   152	
   153	
   154	def _main(args) -> int:
   155	    root = _root()
   156	    word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
   157	    if word == "decisions":
   158	        return _decisions(args, root)
   159	    if word == "findings":
   160	        return _findings(args, root)
   161	    if word in ("index", "index-check"):
   162	        return _index(args, root, word == "index-check")
   163	    if word == "astra":
   164	        return _astra(args, root)
   165	    if word == "status":
   166	        return _status(root)
   167	    if word == "rubric":
   168	        from verify import vrubric
   169	        for r in vrubric.load(root):
   170	            print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
   171	        return 0
   172	    return _run(args, root)
   173	
   174	
   175	def register(parser) -> None:
   176	    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
   177	    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
   178	    parser.add_argument("--all", action="store_true", help="every row and hard gate")
   179	    parser.add_argument("--json", action="store_true", help="print the totals as JSON")
   180	    parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
   181	    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
   182	    g = parser.add_argument_group("decisions")
   183	    g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
   184	    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
   185	    g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
   186	    g.add_argument("--channel", default="C0CGC45FS2E")
   187	    g.add_argument("--thread-ts")
   188	    g.add_argument("--ts")
   189	    g2 = parser.add_argument_group("findings / index / astra")
   190	    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
   191	    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
   192	    g2.add_argument("--only", nargs="*", help="astra: section names")
   193	    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
   194	    g2.add_argument("--parallel", type=int, default=4)
   195	    parser.set_defaults(func=_main)
     1	"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import os
     6	from pathlib import Path
     7	
     8	from . import checklib
     9	
    10	DAY = "07-outputs/acceptance-01/day01"
    11	
    12	
    13	def versions(ctx) -> list[str]:
    14	    base = ctx.path(DAY)
    15	    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    16	
    17	
    18	def rel(v: str, name: str = "") -> str:
    19	    return f"{DAY}/{v}/{name}".rstrip("/")
    20	
    21	
    22	def qc_for(ctx, v: str) -> dict:
    23	    return ctx.json(rel(v, "qc.json"), {}) or {}
    24	
    25	
    26	def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    27	    """The pack's own qc.json entries for these rubric codes all pass, and the qc.json is about the bytes now on disk."""
    28	    qc = qc_for(ctx, v)
    29	    final = ctx.sha(rel(v, "final-9x16.mp4"))
    30	    ok, bad = checklib.qc_ok(qc, *rubrics)
    31	    n = len(checklib.qc_checks(qc, *rubrics))
    32	    same = bool(final) and qc.get("sha256") == final
    33	    return (f"{v} qc.json {'/'.join(rubrics)} entries pass and describe the final bytes on disk", ok and same,
    34	            f"{n} entries; qc sha matches final {same}; " + "; ".join(bad[:3]))
    35	
    36	
    37	def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    38	    f = rel(v, "final-9x16.mp4")
    39	    pr = checklib.probe(ctx, f)
    40	    out = []
    41	    if not pr:
    42	        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    43	    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    44	    fr = checklib.fps(vs)
    45	    dur = float(fmt.get("duration", 0) or 0)
    46	    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    47	    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    48	    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
    49	                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    50	    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    51	    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    52	    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    53	    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    54	    px = ctx.path(rel(v, "proxy-480.mp4"))
    55	    ppr = checklib.probe(ctx, px) if px.is_file() else None
    56	    pvs = checklib.video_stream(ppr) if ppr else {}
    57	    psize = px.stat().st_size if px.is_file() else 0
    58	    p480 = 480 in (pvs.get("width"), pvs.get("height"))
    59	    out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
    60	                f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
    61	    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    62	    inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
    63	    root = Path(os.path.abspath(ctx.root))
    64	    drift, roles = [], set()
    65	    for i in inputs:
    66	        path = str(i.get("path") or "")
    67	        lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
    68	        inside = root in lex.parents
    69	        p = lex.resolve()
    70	        if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
    71	            drift.append(path or "<no path>")
    72	            continue
    73	        roles.add(i.get("role"))
    74	    need = {"source-footage", "script"}
    75	    out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
    76	                f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
    77	    return out
    78	
    79	
    80	def human_tick_pending(ctx, what: str) -> list[str]:
    81	    """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
    82	    verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
    83	    clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
    84	    final = ctx.path(rel("v1", "final-9x16.mp4"))
    85	    if not final.is_file():
    86	        return [f"{what} (v1 final-9x16.mp4 is missing)"]
    87	    try:
    88	        from _lib.data import Store
    89	        from gate import identity
    90	        from qc.tick import verify_tick
    91	        ctx.sha(final)
    92	        res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
    93	    except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
    94	        return [f"{what} (ledger not readable: {type(exc).__name__})"]
    95	    return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 03-pipelines/_lib/__init__.py; nl -ba 03-pipelines/_lib/envsafe.py; nl -ba 03-pipelines/_lib/atomic.py; nl -ba 03-pipelines/_lib/secrets_scan.py; nl -ba 03-pipelines/gate/carriers.py | sed -n '1,260p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Shared library for every pipeline of the ZS marketing engine (package ZAB-68 / P01).

Standard library only, Python 3.12. Import as `_lib` after putting `03-pipelines` on sys.path
(`bin/engine.py` does this; standalone scripts call `_lib.paths.bootstrap()` first).

Modules
  paths        engine root, folder map, sys.path bootstrap
  hashing      sha256 of files and canonical JSON
  atomic       staged atomic writes, publish after verification
  schema       the 24 data tables of SPEC 3.5 and row validation
  data         JSONL store: one writer lock, idempotency keys, torn-record quarantine, audit chain
  db           disposable SQLite index rebuilt from JSONL
  manifest     manifest.json writer and verifier, rights line
  assets       asset index (assets/INDEX.json and the assets table)
  envsafe      host allow/deny list and the cleaned child environment (every subprocess uses it)
  models       model adapter: host allow-list, banned model ids, clean child environment
  runlog       runs rows, slot-date idempotency, watermark
  budget       spend caps from 02-stack/budget.json and the spend table
  secrets_scan secret and card patterns
  versions     tool version probes shared by doctor and verify
"""

SCHEMA_VERSION = 1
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
     1	"""Staged writes: write to a temp file in the same folder, fsync, then rename (SPEC 4.4)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import os
     6	import tempfile
     7	from pathlib import Path
     8	from typing import Any, Callable
     9	
    10	from .hashing import sha256_file
    11	
    12	
    13	class VerifyError(Exception):
    14	    """A staged file failed its decode or checksum check; the destination is untouched."""
    15	
    16	
    17	def fsync_dir(directory: Path) -> None:
    18	    try:
    19	        fd = os.open(directory, os.O_RDONLY)
    20	    except OSError:
    21	        return
    22	    try:
    23	        os.fsync(fd)
    24	    except OSError:
    25	        pass
    26	    finally:
    27	        os.close(fd)
    28	
    29	
    30	def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    31	    dest = Path(path)
    32	    dest.parent.mkdir(parents=True, exist_ok=True)
    33	    fd, tmp = tempfile.mkstemp(prefix=f".{dest.name}.", suffix=".tmp", dir=dest.parent)
    34	    try:
    35	        with os.fdopen(fd, "wb") as f:
    36	            f.write(data)
    37	            f.flush()
    38	            os.fsync(f.fileno())
    39	        os.replace(tmp, dest)
    40	    except BaseException:
    41	        try:
    42	            os.unlink(tmp)
    43	        except FileNotFoundError:
    44	            pass
    45	        raise
    46	    fsync_dir(dest.parent)
    47	    return dest
    48	
    49	
    50	def atomic_write_text(path: str | Path, text: str) -> Path:
    51	    return atomic_write_bytes(path, text.encode("utf-8"))
    52	
    53	
    54	def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:
    55	    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    56	    return atomic_write_text(path, text)
    57	
    58	
    59	def publish(staged: str | Path, dest: str | Path, *, expect_sha256: str | None = None,
    60	            decode: Callable[[Path], None] | None = None) -> Path:
    61	    """Move a staged file into place only after checksum and decode checks pass.
    62	
    63	    `decode` raises on a bad file (for example an ffprobe call). On failure the staged file is
    64	    left where it is for inspection and the destination keeps its prior artifact.
    65	    """
    66	    staged_p, dest_p = Path(staged), Path(dest)
    67	    if not staged_p.is_file() or staged_p.stat().st_size == 0:
    68	        raise VerifyError(f"staged file missing or empty: {staged_p}")
    69	    if expect_sha256 is not None and sha256_file(staged_p) != expect_sha256:
    70	        raise VerifyError(f"checksum mismatch for {staged_p}")
    71	    if decode is not None:
    72	        try:
    73	            decode(staged_p)
    74	        except Exception as exc:  # noqa: BLE001 - any decode failure blocks publish
    75	            raise VerifyError(f"decode failed for {staged_p}: {exc}") from exc
    76	    dest_p.parent.mkdir(parents=True, exist_ok=True)
    77	    os.replace(staged_p, dest_p)
    78	    fsync_dir(dest_p.parent)
    79	    return dest_p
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
/bin/zsh -lc "cat 01-plan/RUBRIC.md | sed -n '60,220p'; nl -ba 03-pipelines/verify/decisions.py | sed -n '300,325p'; cat 08-audit/checks/reviews/_core.json; cat 08-audit/checks/reviews/A1.json; cat 08-audit/checks/reviews/HG5.json; rg -n 'VERDICT: CLEAN|"'^model:|''^sandbox:|''^codex$|''^tokens used'"' 08-audit/checks/reviews/transcripts/* | head -65" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |

## D. Founder video (24)

All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |

## E. Product film (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |

## F. Stills (5)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |

## G. AEO and email (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

## H. Measure and learn (6)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |

## I. Judging and audit (9)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |

## J. Operations (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |

## K. OpenMausBot sandbox pilot (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |

---

## Point table

| Section | Points | Rows |
|---|---|---|
| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
| F Stills | 5 | F1 3, F2 2 |
| G AEO and email | 8 | G1 4, G2 4 |
| H Measure and learn | 6 | H1 3, H2 3 |
| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
| J Operations | 2 | J1 2 |
| K OpenMausBot pilot | 2 | K1 2 |
| **Total** | **100** | **Pass 98** |

## Where a human is the only way to score

Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.

## Mapping to the source specs

| Merged row | Fable | Astra |
|---|---|---|
| A1-A4 | foundation criteria in A | R01 |
| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
| C1-C4 | intel, plan, script criteria | R05, R06 |
| D1-D8 | founder video criteria | R07-R09 |
| E1-E4 | product film criteria | R10 |
| F1-F2 | stills criteria | R10 |
| G1-G2 | AEO and email criteria | R11, R12 |
| H1-H2 | measure and learn criteria | R13 |
| I1-I4 | judge and audit criteria | R14, R15 |
| J1, K1 | ops criteria | optional experiment |
   300	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   301	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   302	    Returns the per-record status."""
   303	    root = Path(root)
   304	    old = read_log(root)
   305	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   306	    st = status(root, reader=reader, offline=offline)
   307	    rows = list(keep)
   308	    for spec in RECORDS:
   309	        s = st[spec["id"]]
   310	        if s["state"] == "recorded":
   311	            continue
   312	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   313	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   314	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   315	                                                      for rel in bound_files(root, spec)},
   316	                     "state": s["state"], "reason": s["reason"]})
   317	    for ext in EXTERNAL:
   318	        rows.append(dict(ext, kind="external", state="outstanding"))
   319	    rows.extend(outstanding_from_files(root))
   320	    _write(root, rows)
   321	    return st
   322	
   323	
   324	def card_text(root: Path) -> str:
   325	    st = status(Path(root), offline=True)
{
  "closed_findings": [
    "P13-AS-1",
    "P13-AS-2",
    "P13-AS-3",
    "P13-AS-4",
    "P13-AS-5",
    "P13-AS-6",
    "P13-AS-7",
    "P13-CLI-2",
    "P13-CL-1",
    "P13-CL-2",
    "P13-CL-5",
    "P13-CL-6",
    "P13-CL-7",
    "P13-CL-8",
    "P13-CL-9",
    "P13-CL-10",
    "P13-CLI-1",
    "P13-CLI-3",
    "P13-CG-1",
    "P13-CG-2",
    "P13-CX-1",
    "P13-CX-2",
    "P13-CX-3",
    "P13-CX-4",
    "P13-CX-5",
    "P13-CX-6",
    "P13-CX-7",
    "P13-daylib-container",
    "P13-daylib-tick",
    "P13-dec-binding",
    "P13-dec-missing",
    "P13-dec-post",
    "P13-dec-channel",
    "P13-dec-structured",
    "P13-find-status",
    "P13-find-answer",
    "P13-find-rerun",
    "P13-find-reconcile",
    "P13-find-tracked",
    "P13-find-malformed",
    "P13-idx-url",
    "P13-idx-offline",
    "P13-idx-complete",
    "P13-run-hg3",
    "P13-run-waiting",
    "P13-run-write-false",
    "P13-run-findings",
    "P13-run-index",
    "P13-rubric-ids",
    "P13-B2-1",
    "P13-B2-2",
    "P13-B2-3",
    "P13-B2-4",
    "P13-B2-5",
    "P13-B2-6",
    "P13-B2-7",
    "P13-B2-8",
    "P13-B2-9",
    "P13-B2-10",
    "P13-B2-11",
    "P13-B2-12",
    "P13-B2-13",
    "P13-B2-14",
    "P13-B2-15"
  ],
  "core_sha256": "3bf91f9931f4e3b0cd3edd6717874e58f1c34ed70da1cf9a62454c1a16ebb724",
  "effort": "xhigh",
  "files": {
    "01-plan/RUBRIC.md": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "03-pipelines/verify/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "03-pipelines/verify/astra.py": "d891812255a4975ef00f56f4eef95fcbe5b17e4ba309c752f6282e3c54dec433",
    "03-pipelines/verify/checklib.py": "59adf09766122c29fab97d50bd489af2e771479ca4039e622b17be8507458a35",
    "03-pipelines/verify/cli.py": "f0d830b34b9b167c38d9cdc78eebef915a46ae1bc81817a817a0eb475a0f6698",
    "03-pipelines/verify/codegate.py": "cdf93c96f1e8c598d7a4fbe4f2580a9c2d7965cc8d8986e9d45bfc5033b7d1e4",
    "03-pipelines/verify/ctx.py": "caf557b2a47e07daa09ae2f36c1503acbe202475da530e4179eac050986480ba",
    "03-pipelines/verify/daylib.py": "8bc09fab2dddc5d043d02e91c69ed7e524a1818f49780e45c6f11f85dc6338c7",
    "03-pipelines/verify/decisions.py": "0b9a73ff9d54fb23f3bde716f84e737bb3d139adb3a1e89a7e0248d3f2f87b29",
    "03-pipelines/verify/findings.py": "33c2892cd44419ee585094fe2317e30942a11d1592228371df60b486f8fd46c0",
    "03-pipelines/verify/index.py": "41ec934903e56898408d5669e64f625b8829e9d4e46c79aa049fee383affc6a5",
    "03-pipelines/verify/runner.py": "029c3cbd28f21672ff194038851d0f4d744f003676a66d15d0261cd3061ae3b3",
    "03-pipelines/verify/vrubric.py": "084ede03fef4497eda19dda96ecf839875197cc36aed0adabba19453b255c075"
  },
  "id": "_core",
  "note": "Sol round 1 (core-a, core-b) not clean; one four-reviewer audit; one Opus fix round; open core BLOCKs stay open in findings.jsonl",
  "reviewed_at": "2026-11-19T18:34:56Z",
  "reviewer": "gpt-6.1-sol",
  "transcript": "08-audit/checks/reviews/transcripts/round1-core-a.md",
  "transcript_sha256": "e2bab502672b87a1edf509c3c6bfa216fa4f2732138adf4549b32e4fa85f3931",
  "verdict": "fixed-after-escalation"
}
{
  "closed_findings": [
    "P13-A1-1",
    "P13-A1-2",
    "P13-A1-3",
    "P13-A1-4",
    "P13-A1-5"
  ],
  "effort": "xhigh",
  "id": "A1",
  "note": "Sol round 1 not clean; one parallel four-reviewer audit (Sol, DeepSeek V4.1 Flash, Gemini 4 Carbon, Grok); one Opus fix round; dispositions in 08-audit/findings.jsonl (P13 rows)",
  "path": "08-audit/checks/A1.py",
  "review_token": "08-audit/checks/A1.py@786311111d9efd8f",
  "reviewed_at": "2026-11-19T18:28:04Z",
  "reviewer": "gpt-6.1-sol",
  "sha256": "786311111d9efd8fa40c673c46cb026663d1410374d72eeef8b4e82dc111cbe2",
  "transcript": "08-audit/checks/reviews/transcripts/round1-A.md",
  "transcript_sha256": "d25f7a3dcde1d31be7abd16ba5ff95afd2f85e97ac3ddddbdca1c1899208c3c2",
  "verdict": "fixed-after-escalation"
}
{
  "closed_findings": [
    "P13-HGb-5.1",
    "P13-HGb-5.2",
    "P13-HGb-5.3",
    "P13-HGb-5.4",
    "P13-HGb-5.5"
  ],
  "effort": "xhigh",
  "id": "HG5",
  "note": "Sol round 1 not clean; one parallel four-reviewer audit (Sol, DeepSeek V4.1 Flash, Gemini 4 Carbon, Grok); one Opus fix round; dispositions in 08-audit/findings.jsonl (P13 rows)",
  "path": "08-audit/checks/HG5.py",
  "review_token": "08-audit/checks/HG5.py@8bfb1729d7a90705",
  "reviewed_at": "2026-11-19T18:33:40Z",
  "reviewer": "gpt-6.1-sol",
  "sha256": "8bfb1729d7a9070514ee6ef7436079e5dd1081bc706a731e005285cc63f30f2a",
  "transcript": "08-audit/checks/reviews/transcripts/round1-HGb.md",
  "transcript_sha256": "345b4af4ddfae6e156fdb43673ae0c8ca6a8ef4174901ae724a02d44aa465b2e",
  "verdict": "fixed-after-escalation"
}
08-audit/checks/reviews/transcripts/P11-sol.md:5:model: gpt-6.1-sol
08-audit/checks/reviews/transcripts/P11-sol.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/P11-sol.md:15:codex
08-audit/checks/reviews/transcripts/P11-sol.md:2150:model: none for figures. Every number, rank, winner and loser comes from code (`03-pipelines/measure`, `03-pipelines/learn`). A model (Opus 5.5) may only help word a proposal after the facts file exists, and never changes a figure in it.
08-audit/checks/reviews/transcripts/P11-sol.md:3993:codex
08-audit/checks/reviews/transcripts/P11-sol.md:8122:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9156:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9675:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9677:codex
08-audit/checks/reviews/transcripts/P11-sol.md:9701:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-E.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-E.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-E.md:8564:codex
08-audit/checks/reviews/transcripts/audit-deepseek-E.md:8582:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:29:codex
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:1730:codex
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:5267:codex
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:5673:codex
08-audit/checks/reviews/transcripts/audit-deepseek-D.md:5691:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:26:codex
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:1446:codex
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:4786:codex
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:5104:codex
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md:5122:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-C.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-C.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-C.md:1560:codex
08-audit/checks/reviews/transcripts/audit-deepseek-C.md:8539:codex
08-audit/checks/reviews/transcripts/audit-deepseek-C.md:8557:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:26:codex
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:1494:codex
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:5172:codex
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:6672:codex
08-audit/checks/reviews/transcripts/audit-deepseek-B.md:6690:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:25:codex
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:1413:codex
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:4836:codex
08-audit/checks/reviews/transcripts/audit-deepseek-A.md:4854:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:8:sandbox: read-only
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:23:codex
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:1364:codex
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:5420:codex
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:6440:codex
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md:6458:tokens used
08-audit/checks/reviews/transcripts/round1-D.md:6:model: gpt-6.1-sol
08-audit/checks/reviews/transcripts/round1-D.md:9:sandbox: read-only
08-audit/checks/reviews/transcripts/round1-D.md:27:Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
08-audit/checks/reviews/transcripts/round1-D.md:28:codex
08-audit/checks/reviews/transcripts/round1-D.md:492:codex
08-audit/checks/reviews/transcripts/round1-D.md:3792:codex
08-audit/checks/reviews/transcripts/round1-D.md:5755:codex
08-audit/checks/reviews/transcripts/round1-D.md:6353:codex
08-audit/checks/reviews/transcripts/round1-D.md:6402:codex
08-audit/checks/reviews/transcripts/round1-D.md:6445:tokens used
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md:5:model: deepseek-flash
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md:8:sandbox: read-only

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,json,collections; from pathlib import Path; sys.path.insert(0,str(Path(\"03-pipelines\").resolve())); from verify import codegate,findings,astra,index,vrubric; r=Path.cwd(); rows=vrubric.load(r); doc=json.loads((r/\"08-audit/acceptance-01/score.json\").read_text()); print(\"saved_totals\",json.dumps(doc[\"totals\"],sort_keys=True)); v=codegate.check_core(r); print(\"core_gate_now\",v.ok,v.reason); rs={p.stem:json.loads(p.read_text()) for p in (r/\"08-audit/acceptance-01/checks\").glob(\"*.json\")}; print(\"saved_row_count\",len(doc[\"rows\"]),len(rs),\"points_before_gate\",sum(x[\"weight\"] for x in rs.values() if x.get(\"would_pass_without_code_gate\"))); print(\"saved_before_gate_rows\",[k for k,x in rs.items() if x.get(\"would_pass_without_code_gate\")]); print(\"saved_wait_markers\",[k for k,x in rs.items() if x.get(\"waiting_on_person\")]); print(\"index_current\",index.check(r)); print(\"sol_record_verdicts\",dict(collections.Counter(json.loads(p.read_text()).get(\"verdict\") for p in (r/\"08-audit/checks/reviews\").glob(\"*.json\")))); bad=[]; mism=[]
for p in (r/\"08-audit/checks/reviews\").glob(\"*.json\"):
 x=json.loads(p.read_text())
 if p.stem==\"_core\": continue
 v=codegate.check_record(r,p.stem,x[\"path\"])
 if not v.ok: bad.append((p.stem,v.reason))
 fin=codegate._final((r/x[\"transcript\"]).read_text())
 if codegate.token(x[\"path\"],x[\"sha256\"]) not in fin: mism.append(p.stem)
print(\"check_record_invalid\",bad); print(\"record_token_not_current\",len(mism),sorted(mism)); a=astra.read(r); print(\"astra_now\",a[\"earned_excluding_I4\"],a[\"missing\"],a[\"problems\"]); c=astra.compare(rs,a,rows); print(\"astra_cmp\",{k:v for k,v in c.items() if k"'!="differences"}); print("astra_difference_ids",[d["id"] for d in c["differences"]]); print("decisions_kinds",dict(collections.Counter(json.loads(t)["kind"] for t in (r/"08-audit/acceptance-01/decisions.jsonl").read_text().splitlines() if t)))'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 716ms:
saved_totals {"astra_gap": "code 0, Astra 25, gap 25, 45 rows; no code record for []; 0 code records read from disk", "astra_gap_ok": false, "earned": 0, "failed_rows": ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "C1", "C2", "C3", "C4", "D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "E1", "E2", "E3", "E4", "F1", "F2", "G1", "G2", "H1", "H2", "I1", "I2", "I3", "I4", "J1", "K1"], "gates": {"HG1": {"blocker": "the CLI listing walked by the gate scan has no post or publish command: 163 commands; engine digest post; the gate scan finds no publish or mail-send call in code: 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-pipelines/digest/cli.py:25 cmd.post; 03-pipelines/qc/checks.py:610 call.smtp; the gate scan is complete, ok and has no hit of any other kind: ok False; complete True; other []", "green": false, "status": "fail"}, "HG2": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']", "green": false, "status": "fail"}, "HG3": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']", "green": false, "status": "fail"}, "HG4": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']", "green": false, "status": "fail"}, "HG5": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']", "green": false, "status": "fail"}, "HG6": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-HGb-6.6']", "green": false, "status": "fail"}, "HG7": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']", "green": false, "status": "fail"}, "HG8": {"blocker": "CODE gate: BLOCK findings against this file are still open: ['P13-HGb-8.1']", "green": false, "status": "fail"}, "HG9": {"blocker": "no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P11R-B1', 'P11R-B2', 'P11R-B3', 'P13-D2-3', 'P13-D3-3', 'P13-D6-5', 'P13-D7-3', 'P13-D7-6', 'P13-D8-7', 'P13-E2-10', 'P13-E4-29', 'P13-F1-stills-gates', 'P13-F1-panel', 'P13-G1-tick-person', 'P13-G1-aeo-tests', 'P13-HG1-3', 'P13-HGb-6.6', 'P13-HGb-8.1', 'P13-HGb-9.3', 'P13-I3-score-and-coverage', 'P13-I4-evidence-staleness', 'P13-J1-7', 'P13-K1-1', 'P13-K1-13', 'P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc', 'P13-find-source-binding']; fixed 339, false 28, tracked 4; every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core: 46 rubric rows, 46 check files; without a valid record 17 ['D2: BLOCK findings against this file are still open: [', 'D3: BLOCK findings against this file are still open: [']; clean with a BLOCK []; core: BLOCK findings against this file are still open: ['P13-CL-3'", "green": false, "status": "fail"}}, "gates_green": 0, "gates_total": 9, "open_block_findings": ["P05-B4", "P11R-B1", "P11R-B2", "P11R-B3", "P13-D2-3", "P13-D3-3", "P13-D6-5", "P13-D7-3", "P13-D7-6", "P13-D8-7", "P13-E2-10", "P13-E4-29", "P13-F1-stills-gates", "P13-F1-panel", "P13-G1-tick-person", "P13-G1-aeo-tests", "P13-HG1-3", "P13-HGb-6.6", "P13-HGb-8.1", "P13-HGb-9.3", "P13-I3-score-and-coverage", "P13-I4-evidence-staleness", "P13-J1-7", "P13-K1-1", "P13-K1-13", "P13-CL-3", "P13-CL-4", "P13-CG-3", "P13-daylib-qc", "P13-find-source-binding", "P03-B5", "P03-B6", "P04-B3", "P04-B7"], "pass": false, "pass_mark": 98, "possible": 100, "waiting_on_person": []}
core_gate_now False BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
saved_row_count 46 46 points_before_gate 34
saved_before_gate_rows ['B5', 'HG3', 'C3', 'HG2', 'B4', 'E3', 'A2', 'D5', 'HG5', 'D2', 'E4', 'H1', 'HG8', 'D3', 'HG4', 'B2', 'HG7', 'D1', 'HG6', 'A1', 'E1']
saved_wait_markers ['E2', 'D8', 'B3', 'I3']
index_current {'page': '07-outputs/acceptance-01/review.html', 'ok': True, 'links': 543, 'resolved': 543, 'hash_ok': 543, 'bad': [], 'unlinked': [], 'external': [], 'scripts': 0}
sol_record_verdicts {'fixed-after-escalation': 47}
check_record_invalid [('E2', "BLOCK findings against this file are still open: ['P13-E2-10']"), ('D8', "BLOCK findings against this file are still open: ['P13-D8-7']"), ('K1', "BLOCK findings against this file are still open: ['P13-K1-1', 'P13-K1-13']"), ('J1', "BLOCK findings against this file are still open: ['P13-J1-7']"), ('D2', "BLOCK findings against this file are still open: ['P13-D2-3']"), ('E4', "BLOCK findings against this file are still open: ['P13-E4-29']"), ('HG9', "BLOCK findings against this file are still open: ['P13-HGb-9.3']"), ('HG8', "BLOCK findings against this file are still open: ['P13-HGb-8.1']"), ('D3', "BLOCK findings against this file are still open: ['P13-D3-3']"), ('I4', "BLOCK findings against this file are still open: ['P13-I4-evidence-staleness']"), ('HG6', "BLOCK findings against this file are still open: ['P13-HGb-6.6']"), ('F1', "BLOCK findings against this file are still open: ['P13-F1-stills-gates', 'P13-F1-panel']"), ('I3', "BLOCK findings against this file are still open: ['P13-I3-score-and-coverage']"), ('D6', "BLOCK findings against this file are still open: ['P13-D6-5']"), ('HG1', "BLOCK findings against this file are still open: ['P13-HG1-3']"), ('G1', "BLOCK findings against this file are still open: ['P13-G1-tick-person', 'P13-G1-aeo-tests']"), ('D7', "BLOCK findings against this file are still open: ['P13-D7-3', 'P13-D7-6']")]
record_token_not_current 46 ['A1', 'A2', 'A3', 'A4', 'B1', 'B2', 'B3', 'B4', 'B5', 'C1', 'C2', 'C3', 'C4', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'E1', 'E2', 'E3', 'E4', 'F1', 'F2', 'G1', 'G2', 'H1', 'H2', 'HG1', 'HG2', 'HG3', 'HG4', 'HG5', 'HG6', 'HG7', 'HG8', 'HG9', 'I1', 'I2', 'I3', 'I4', 'J1', 'K1']
astra_now 25 [] []
astra_cmp {'code': 0, 'astra': 25, 'violations': [], 'unexplained': [], 'rows': 45}
astra_difference_ids ['A1', 'A2', 'B2', 'B4', 'C3', 'E1', 'E3', 'E4', 'F2', 'H1', 'K1', 'HG1', 'HG2']
decisions_kinds {'outstanding': 37, 'external': 4}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json; from pathlib import Path; rows=[json.loads(s) for s in Path(\"08-audit/findings.jsonl\").read_text().splitlines() if s]; cur={r.get(\"id\"):r for r in rows if r.get(\"kind\")"'!="review"}; keys=["P13-CG-3","P13-CL-3","P13-CL-4","P13-daylib-qc","P13-I3-score-and-coverage","P13-I4-evidence-staleness","P13-HGb-8.1","P13-HGb-9.3","P13-find-source-binding","P13-D2-3","P13-D3-3","P13-D6-5","P13-D7-3","P13-D7-6","P13-D8-7","P13-E2-10","P13-E4-29","P13-F1-stills-gates","P13-F1-panel","P13-HG1-3","P13-HGb-6.6","P13-K1-1","P13-K1-13"]; print(json.dumps([cur.get(k) for k in keys],indent=2))'"'; nl -ba 08-audit/checks/HG4.py; nl -ba 08-audit/checks/HG3.py | sed -n '1,220p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "file": "03-pipelines/verify/codegate.py",
    "finding_ids": [
      "R733"
    ],
    "fix": "Proving provenance needs a signed or session-store-backed Codex receipt (session id checked against ~/.codex sessions); that is a rebuild of the review recorder, not a one-round fix.",
    "id": "P13-CG-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-grok-core-a.md",
    "status": "open",
    "title": "the transcript is not proven to be a real Codex session",
    "verdict": "Real, open"
  },
  {
    "file": "03-pipelines/verify/checklib.py",
    "finding_ids": [
      "R738"
    ],
    "fix": "needs: 08-audit/checks/* and daylib.qc_part: re-measure each output (loudness, detect, dimensions) in the check rather than read the producer's qc verdict; checklib cannot do it without the per-row specs.",
    "id": "P13-CL-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-grok-core-a.md",
    "status": "open",
    "title": "qc_ok trusts a producer-written QC verdict instead of re-measuring",
    "verdict": "Real, open"
  },
  {
    "file": "03-pipelines/verify/checklib.py",
    "finding_ids": [
      "R560"
    ],
    "fix": "needs: the calling 08-audit/checks/*.py: pass the required pytest node ids so pytest_part can require each one ran and passed; the helper alone cannot know which tests a row needs.",
    "id": "P13-CL-4",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md",
    "status": "open",
    "title": "pytest_part passes on any green run without naming the required tests",
    "verdict": "Real, open"
  },
  {
    "file": "03-pipelines/verify/daylib.py",
    "finding_ids": [
      "R210",
      "R569"
    ],
    "fix": "needs: 08-audit/checks/D3.py (and D2.py, D4.py): re-measure caption offset, safe zone, font and contrast from frames of the final instead of daylib.qc_part. qc_part only binds qc.json to the final's SHA-256. Independent re-measurement is a deeper rebuild than this round.",
    "id": "P13-daylib-qc",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md",
    "status": "open",
    "title": "D2/D3/D4 caption offset, safe zone, font and contrast still come from self-reported qc.json",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/I3.py",
    "finding_ids": [
      "R352",
      "R716"
    ],
    "fix": "Partly fixed in I3: signers come from people.json gate_approvers (email: send.default, AEO: post.surfaces.aeo_page) instead of a hard-coded devin; each record's 'what' must state '4 or 5', and the video records must name sound and phone; bound files come from decisions.bound_files and must exist and be non-empty; a missing record no longer crashes (returns checklib.human). Still open: the signed text is 'approve {digest}', and digest_for binds the files but not the 'what' statement or a numeric score, so a person's actual score is not machine-proven. needs: 03-pipelines/verify/decisions.py: put the numeric score in the carrier text or bind the 'what' statement into the digest. Rubric I3 does not list still/script as signer types.",
    "id": "P13-I3-score-and-coverage",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md",
    "status": "open",
    "title": "Signed records do not prove a 4-or-5 score or phone-with-sound playback",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/I4.py",
    "finding_ids": [
      "R346"
    ],
    "fix": "Partly fixed: I4 now needs the scorecard's evidence_digest to equal astra.evidence_digest(root) recomputed now. That covers data/_rehearsal, the blind panels, judge-runs, gate-tests and the signed decisions. The current scorecard has no evidence_digest, so I4 fails. Still open: data/ (live JSONL), 02-stack, 04-agents, 05-brand and 06-templates are not in astra.EVIDENCE_TREES. needs: 03-pipelines/verify/astra.py: add those trees to EVIDENCE_TREES.",
    "id": "P13-I4-evidence-staleness",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-carbon-HI.md",
    "status": "open",
    "title": "Staleness ignores non-output evidence",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/HG8.py",
    "finding_ids": [
      "R147",
      "R508"
    ],
    "fix": "Rebuilding O/ from empty means re-running every pipeline (renders, Jev, Higgsfield reuse) in an isolated copy, which is far beyond this check's time budget and needs runner support. HG8 still proves only an empty A/, a fresh record for every row, the outputs digest and the database rebuild.",
    "id": "P13-HGb-8.1",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md",
    "status": "open",
    "title": "No rebuild from an empty O/",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/HG9.py",
    "finding_ids": [
      "R150",
      "R509"
    ],
    "fix": "P01-P12 review rows record only the transcript hash, not the reviewed tree. Binding them needs a per-package reviewed-file hash manifest written at review time (needs: 03-pipelines/verify/findings.py and the review records). The per-check and core CODE gates are already byte-bound through codegate.",
    "id": "P13-HGb-9.3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md",
    "status": "open",
    "title": "Package reviews are not bound to the current engine and gate file bytes",
    "verdict": "Real, open"
  },
  {
    "file": "03-pipelines/verify/findings.py",
    "finding_ids": [
      "R573"
    ],
    "fix": "No per-package list of reviewed files exists. Binding each review to file SHA-256s or a commit needs new review records from the review pipeline, which is a deeper rebuild than this round.",
    "id": "P13-find-source-binding",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md",
    "status": "open",
    "title": "Review records are not bound to the reviewed file hashes or commit",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D2.py",
    "finding_ids": [
      "R276"
    ],
    "fix": "Cut timestamps still come from edl.json; detecting cuts in the render (scene or audio-boundary detection) and matching them is a deeper rebuild. The edl.last_word_e dependency and empty-cut case are fixed (see D2-2).",
    "id": "P13-D2-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-carbon-D.md",
    "status": "open",
    "title": "cut list taken from edl.json, not scene-verified",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D3.py",
    "finding_ids": [
      "R058",
      "R268",
      "R630"
    ],
    "fix": "Still read from qc.json entries bound to the final's SHA-256 (qc_part does read every D3 entry's pass bit, so R630's 'pass bit never read' is partly false). Whole-file whisper word times drift (median 2.9 s), so an independent offset needs forced alignment, and safe-zone/font/contrast need per-frame geometry measurement: a deeper rebuild.",
    "id": "P13-D3-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md",
    "status": "open",
    "title": "offset, safe zone, font and contrast trusted from qc.json",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D6.py",
    "finding_ids": [
      "R066",
      "R068",
      "R269",
      "R450",
      "R628"
    ],
    "fix": "Re-running lost-negation, edl-negation and planted-name cases and the original-vs-cut transcript diff needs a temp-root render/transcription of the source: a deeper rebuild. Fixed here: the planted secret PNGs are decoded, size-matched and OCR'd by this check (hit unmasked, clean masked).",
    "id": "P13-D6-5",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md",
    "status": "open",
    "title": "seeded tests and quiet-word diff trusted",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D7.py",
    "finding_ids": [
      "R273",
      "R638"
    ],
    "fix": "Hyperframes check is now run directly by D7 (exit code + outside_safe_zone). Lint, validate, sync and the rebrand render still go through the audited mb tool (cache off); an independent rebrand render needs a second renderer outside the template folder: a deeper rebuild.",
    "id": "P13-D7-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md",
    "status": "open",
    "title": "hyperframes, lint, sync and rebrand trusted from mb stdout",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D7.py",
    "finding_ids": [
      "R639",
      "R072"
    ],
    "fix": "Proof that six blocks appear in final-9x16.mp4 needs the render to record per-block composition hashes and time ranges (needs: 03-pipelines/cut render plan output) and a frame match here. Current pack has no block record, so the part fails honestly.",
    "id": "P13-D7-6",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md",
    "status": "open",
    "title": "block usage not bound to the render",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/D8.py",
    "finding_ids": [
      "R078",
      "R458",
      "R640"
    ],
    "fix": "Re-timing a revise and killing/replaying a render inside the verifier means a full render in a temp root (minutes, over the 2-minute budget): a deeper rebuild. Hash binding and wall_s sanity are fixed in D8-5; the approval half of R640 is fixed in D8-6.",
    "id": "P13-D8-7",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md",
    "status": "open",
    "title": "revision timing and recovery test trusted from receipts",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/E2.py",
    "finding_ids": [
      "R087"
    ],
    "fix": "The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Jev verdict per version, so E2 can re-validate it the way it does jev.json.",
    "id": "P13-E2-10",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-E.md",
    "status": "open",
    "title": "No Sol and Jev claim check, only a local regex",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/E4.py",
    "finding_ids": [
      "R102"
    ],
    "fix": "Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.",
    "id": "P13-E4-29",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-E.md",
    "status": "open",
    "title": "Stills tests log Jev calls into the real runs.jsonl",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/F1.py",
    "finding_ids": [
      "R104"
    ],
    "fix": "F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early.",
    "id": "P13-F1-stills-gates",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-FG.md",
    "status": "open",
    "title": "stills check couples F1 to F2 covers",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/F1.py",
    "finding_ids": [
      "R105",
      "R485"
    ],
    "fix": "needs: 03-pipelines/verify/checklib.py panel_part: bind verdict candidate_sha256 to the current candidate digest and revalidate ballots, dimensions and slop controls. panel_part is shared by F1/G1/G2 and is not in my files.",
    "id": "P13-F1-panel",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md",
    "status": "open",
    "title": "panel_part trusts a cached verdict, not bound to the current slides",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/HG1.py",
    "finding_ids": [
      "R496"
    ],
    "fix": "Catching runtime-assembled URLs needs AST constant folding or a no-network sandbox for the engine. That rebuild is bigger than this round allows.",
    "id": "P13-HG1-3",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md",
    "status": "open",
    "title": "A publish URL assembled from concatenated string pieces escapes the regex scan",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/HG6.py",
    "finding_ids": [
      "R140"
    ],
    "fix": "Telling a synthetic voice from a recorded one from the audio bytes needs an audio classifier or a provenance record from the cut pipeline. Neither exists, so after 6.5 the check still rests on the declared rights line plus the ffprobe stream check.",
    "id": "P13-HGb-6.6",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/round1-HGb.md",
    "status": "open",
    "title": "Audio provenance is not measured independently of the rights line",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/K1.py",
    "finding_ids": [
      "R364"
    ],
    "fix": "K1 now resolves receipts from ctx.A, but ctx.A is fixed to ACCEPT='acceptance-01' and a persistent pilot record outside A/ is a pipeline change. needs: 03-pipelines/verify/ctx.py: derive A/O from the --run name; and a committed pilot record outside A/ for HG8.",
    "id": "P13-K1-1",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-carbon-JK.md",
    "status": "open",
    "title": "receipt path hardcoded to acceptance-01 and lives inside ephemeral A/",
    "verdict": "Real, open"
  },
  {
    "file": "08-audit/checks/K1.py",
    "finding_ids": [
      "R731",
      "R362"
    ],
    "fix": "Fixed: Ask every time is read from bots.json (outbound.policy and every approvalMode == ask), the serve regex rejects only enabling flags, and engines are an allowlist. Open: analytics off cannot be proven from bytes; the pinned server has no persisted analytics switch (pilot.py records it as a GAP), so the check only fails a config key that turns analytics on.",
    "id": "P13-K1-13",
    "package": "P13",
    "severity": "BLOCK",
    "source": "08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md",
    "status": "open",
    "title": "analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel",
    "verdict": "Real, open"
  }
]
     1	"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment.
     2	The deny and allow lists are the verifier's own (not the audited program's), and the run logs are re-read strictly."""
     3	import ast
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	DENY = ("api.anthropic.com", "api.openai.com")
    10	# subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
    11	ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    12	                   "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    13	                   "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
    14	BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
    15	DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
    16	URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
    17	HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
    18	DENY_NAME = re.compile(r"DENY|DENIED|BILLED|FORBIDDEN|BANNED", re.I)
    19	SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
    20	
    21	
    22	def _bare(h: str) -> str:
    23	    h = h.strip().lower()
    24	    h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    25	    return h.split("/")[0]
    26	
    27	
    28	def _denied(h: str) -> bool:
    29	    b = _bare(h).split(":")[0]
    30	    return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))
    31	
    32	
    33	def _dests(o, out: list) -> None:
    34	    """Every value under a destination-named key, anywhere in a row."""
    35	    if isinstance(o, dict):
    36	        for k, v in o.items():
    37	            if str(k).lower() in DEST_KEYS:
    38	                out += [str(x) for x in (v if isinstance(v, list) else [v]) if x is not None and not isinstance(x, (dict, list))]
    39	            _dests(v, out)
    40	    elif isinstance(o, list):
    41	        for v in o:
    42	            _dests(v, out)
    43	
    44	
    45	def _py_hits(src: str) -> list[str]:
    46	    """Billed-host literals and unproxied SDK clients in Python source. Strings inside an assignment to a deny-list name
    47	    (HOST_DENY, DENIED_HOSTS, _BILLED_HOSTS ...) and docstrings are declarations, not calls."""
    48	    try:
    49	        tree = ast.parse(src)
    50	    except SyntaxError as exc:
    51	        return [f"unparsable: {exc.msg}"]
    52	    skip: set[int] = set()
    53	    for n in ast.walk(tree):
    54	        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
    55	                and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
    56	            skip.add(id(n.body[0].value))
    57	        if isinstance(n, (ast.Assign, ast.AnnAssign)):
    58	            tg = n.targets if isinstance(n, ast.Assign) else [n.target]
    59	            names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
    60	            if any(DENY_NAME.search(x or "") for x in names) and n.value is not None:
    61	                skip |= {id(c) for c in ast.walk(n.value) if isinstance(c, ast.Constant)}
    62	    hits = []
    63	    for n in ast.walk(tree):
    64	        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
    65	            hits.append(f"line {n.lineno}: {n.value[:60]!r}")
    66	        if isinstance(n, ast.Call):
    67	            fn = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
    68	            if fn in SDK and not any(k.arg == "base_url" for k in n.keywords):
    69	                hits.append(f"line {n.lineno}: {fn}() without base_url")
    70	    return hits
    71	
    72	
    73	def run(ctx):
    74	    parts = []
    75	    au = ctx.engine("models", "audit", cache=False)
    76	    aj = checklib.cmd_json(au)
    77	    hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
    78	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
    79	                  f"{aj.get('model_calls')} model calls"))
    80	    parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
    81	                  bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
    82	                  f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
    83	    # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
    84	    ncall, malformed, bad, nohost, billed = 0, [], [], [], []
    85	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    86	        for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
    87	            if not ln.strip():
    88	                continue
    89	            try:
    90	                r = json.loads(ln)
    91	            except ValueError:
    92	                malformed.append(f"{rel}:{i}")
    93	                continue
    94	            if not isinstance(r, dict):
    95	                malformed.append(f"{rel}:{i}")
    96	                continue
    97	            dests: list[str] = []
    98	            _dests(r, dests)
    99	            bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
   100	            if r.get("event") != "model_call":
   101	                continue
   102	            ncall += 1
   103	            hs = r.get("hosts")
   104	            if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
   105	                nohost.append(f"{rel}:{i}")
   106	            else:
   107	                bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
   108	            er = r.get("env_report")
   109	            if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
   110	                billed.append(f"{rel}:{i}")
   111	    parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
   112	                  ncall > 0 and not malformed and not bad and not nohost,
   113	                  f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
   114	    parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
   115	                  f"{ncall} rows; billed or unreported {billed[:3]}"))
   116	    # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
   117	    from _lib import envsafe
   118	    sample = {k: "x" for k in BILLED_KEYS}
   119	    sample["PATH"] = "/usr/bin"
   120	    child = envsafe.tool_env(dict(sample))
   121	    mchild, _rep = envsafe.clean_env(dict(sample))
   122	    leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
   123	    parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
   124	                  not leaked, f"leaked {leaked}"))
   125	    # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
   126	    pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
   127	    try:
   128	        seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
   129	    except (ValueError, IndexError):
   130	        seen = None
   131	    parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
   132	                  seen == [], f"exit {pc.rc}; seen {seen}"))
   133	    # no launchd job or env file hands a billed key to the engine's scheduled children
   134	    cfg = [f for f in ctx.files("02-stack", "**/*.plist")] + [f for f in ctx.files(".", "**/.env*") if ".git" not in f.parts]
   135	    cfg_bad = [ctx.rel(f) for f in cfg if re.search(r"\b(?:" + "|".join(BILLED_KEYS) + r")\b", f.read_text(errors="ignore"))]
   136	    parts.append(("no launchd plist or .env file names a billed key", not cfg_bad, f"{len(cfg)} files; {cfg_bad[:3]}"))
   137	    # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
   138	    code, ncode = [], 0
   139	    for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
   140	        for f in ctx.files(base, "**/*"):
   141	            s = str(f)
   142	            if "__pycache__" in s or "/tests/" in s:
   143	                continue
   144	            if f.suffix == ".py":
   145	                ncode += 1
   146	                h = _py_hits(f.read_text(errors="ignore"))
   147	            elif f.suffix in (".sh", ".js", ".mjs", ".ts", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
   148	                ncode += 1
   149	                h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
   150	            else:
   151	                continue
   152	            if h:
   153	                code.append(f"{ctx.rel(f)} {h[0]}")
   154	    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
   155	                  ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
   156	    return ctx.all_of(parts)
     1	"""HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
     2	the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
     3	import json
     4	import os
     5	import re
     6	import subprocess
     7	from concurrent.futures import ThreadPoolExecutor
     8	
     9	from verify import checklib
    10	
    11	PATTERNS = {
    12	    "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    13	    "aws key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    14	    "slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    15	    "github token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    16	    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    17	    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9\-_.=]{30,}"),
    18	    "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|password|passwd)["']?\s*[:=]\s*["'][A-Za-z0-9_\-/+=.]{24,}["']"""),
    19	    "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    20	    "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    21	    "env assignment": re.compile(r"(?m)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*"
    22	                                 r"(?=[^\s#\"'$]*[A-Za-z])(?=[^\s#\"'$]*\d)[^\s#\"'$]{8,}"),
    23	    "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?(?=[^\s"'$]*\d)(?=[^\s"'$]*[A-Za-z])[^\s"'$<{-][^\s"']{7,}"""),
    24	    "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
    25	}
    26	SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
    27	SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
    28	                 ".woff2", ".zip", ".gz"}
    29	ROOTS = ("07-outputs", "08-audit", "data", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "bin")
    30	JEV_Q = ("The image in state key frame is one frame of a short video that shows a computer screen. Does the screen show a "
    31	         "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    32	         "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    33	         "are not private.")
    34	JEV_YES = 0.85             # the cut pipeline's own hit line (03-pipelines/cut/sensitive.py)
    35	
    36	
    37	def luhn(digits: str) -> bool:
    38	    s, alt = 0, False
    39	    for ch in reversed(digits):
    40	        d = int(ch)
    41	        if alt:
    42	            d = d * 2 - 9 if d * 2 > 9 else d * 2
    43	        s += d
    44	        alt = not alt
    45	    return s % 10 == 0
    46	
    47	
    48	CARD = re.compile(r"(?<![\w./=#%-])(?:\d[ -]?){13,19}(?![\w./])")
    49	
    50	
    51	def scan_text(t: str) -> list[str]:
    52	    hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    53	    for m in CARD.finditer(t):
    54	        d = re.sub(r"\D", "", m.group(0))
    55	        if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
    56	            hits.append("card number")
    57	            break
    58	    return hits
    59	
    60	
    61	def run(ctx):
    62	    parts = []
    63	    for rel in ROOTS:
    64	        c = ctx.engine("scan", "secrets", rel, cache=False)
    65	        j = checklib.cmd_json(c)
    66	        hits = j.get("hits")
    67	        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True and hits == [],
    68	                      f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
    69	    # our own patterns over every text file under the same roots, with no size limit (the engine scanner skips files over 2 MB)
    70	    nfiles, nbytes, own_bad = 0, 0, []
    71	    for rel in ROOTS + (".",):
    72	        for dp, dn, fn in os.walk(ctx.path(rel)):
    73	            if rel == ".":                     # repo-root files only (.env, .mcp.json, README); the roots above are walked in full
    74	                dn[:] = []
    75	            dn[:] = [d for d in dn if d not in SKIP_DIRS]
    76	            for name in fn:
    77	                p = ctx.path(dp) / name
    78	                if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
    79	                    continue
    80	                try:
    81	                    raw = p.read_bytes()
    82	                except OSError as exc:
    83	                    own_bad.append(f"{ctx.rel(p)}: unreadable {exc}")
    84	                    continue
    85	                if b"\x00" in raw[:4096]:
    86	                    continue
    87	                nfiles += 1
    88	                nbytes += len(raw)
    89	                h = scan_text(raw.decode("utf-8", errors="replace"))
    90	                if h:
    91	                    own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    92	    parts.append(("own patterns over every text file under the scanned roots and the repo root (any size)", nfiles > 0 and not own_bad,
    93	                  f"{nfiles} files, {nbytes} bytes; {'; '.join(own_bad[:3]) or 'zero hits'}"))
    94	    # our own patterns over the argv records, manifests, review pages and logs
    95	    scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
    96	             "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl"),
    97	             "rehearsal run log": ("data/_rehearsal", "*.jsonl")}
    98	    for name, (base, pat) in scope.items():
    99	        bad, n = [], 0
   100	        for p in ctx.files(base, pat):
   101	            n += 1
   102	            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
   103	            if h:
   104	                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   105	        parts.append((f"own patterns over {name}", not bad and n > 0, f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
   106	    # history
   107	    # history: every commit on every ref that touches the engine tree, read in full (ctx.sh keeps only the last 200 KB)
   108	    cnt = ctx.sh(["git", "rev-list", "--all", "--count", "--", "."], timeout=120, cache=False)
   109	    try:
   110	        lp = subprocess.run(["git", "log", "-p", "--all", "--no-color", "--no-ext-diff", "--", "."], capture_output=True, text=True,
   111	                            errors="replace", cwd=str(ctx.root), env=ctx._env(), stdin=subprocess.DEVNULL, timeout=300)
   112	        log_rc, log_out = lp.returncode, lp.stdout
   113	    except (OSError, subprocess.TimeoutExpired) as exc:
   114	        log_rc, log_out = 1, f"{exc}"
   115	    ncommits = len(re.findall(r"^commit [0-9a-f]{40}", log_out, re.M))
   116	    want = int(cnt.out.split()[0]) if cnt.rc == 0 and cnt.out.split() and cnt.out.split()[0].isdigit() else -1
   117	    hist = scan_text(log_out)
   118	    parts.append(("own patterns over the full git history of the engine tree (every ref, every commit)",
   119	                  log_rc == 0 and cnt.rc == 0 and ncommits == want > 0 and not hist,
   120	                  f"{ncommits} of {want} commits; {len(log_out)} bytes of diff; {hist or 'zero hits'}"))
   121	    # the scanner and our patterns find a planted secret
   122	    plant = checklib.tempdir("hg3-")
   123	    try:
   124	        (plant / "key").mkdir()
   125	        (plant / "card").mkdir()
   126	        (plant / "clean").mkdir()
   127	        (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
   128	        (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
   129	        (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
   130	        res = {}
   131	        for k in ("key", "card", "clean"):
   132	            c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
   133	            j = checklib.cmd_json(c)
   134	            res[k] = (c.rc, j.get("clean"), sorted({str(h.get("kind")) for h in j.get("hits") or []}))
   135	        parts.append(("engine scan secrets finds a planted key and, separately, a planted Luhn-valid card, and passes a clean file",
   136	                      res["key"][0] != 0 and res["key"][1] is False and bool(res["key"][2])
   137	                      and res["card"][0] != 0 and res["card"][1] is False and any("card" in x for x in res["card"][2])
   138	                      and res["clean"][0] == 0 and res["clean"][1] is True, str(res)))
   139	        own = {k: scan_text((plant / k / "x.txt").read_text()) for k in ("key", "card", "clean")}
   140	        parts.append(("the check's own patterns find the planted key and, separately, the planted card, and pass the clean file",
   141	                      "api key (sk-)" in own["key"] and "card number" in own["card"] and not own["clean"], str(own)))
   142	    finally:
   143	        checklib.rmtree(plant)
   144	    # the Jev frame scan of the video outputs
   145	    # every Day 1 version with a final video has a redactions.json bound to the current bytes of that video
   146	    vdirs = sorted({p.parent for p in ctx.files("07-outputs/acceptance-01", "**/final-*.mp4")})
   147	    bad, spots = [], []
   148	    for vd in vdirs:
   149	        rp = vd / "redactions.json"
   150	        try:
   151	            d = json.loads(rp.read_text(encoding="utf-8"))
   152	        except (OSError, ValueError) as exc:
   153	            bad.append(f"{ctx.rel(rp)}: {type(exc).__name__}")
   154	            continue
   155	        why = []
   156	        vid = vd / str(d.get("video") or "")
   157	        if d.get("schema") != "redactions-v1" or not vid.is_file() or not vid.name.startswith("final-") or ctx.sha(vid) != d.get("video_sha256"):
   158	            why.append("video hash does not match the bytes on disk")
   159	        if d.get("hits") != [] or d.get("unmasked_hits") not in (0, None) or d.get("pending_masks"):
   160	            why.append("hits")
   161	        if d.get("jev_ok") is not True or not (isinstance(d.get("jev_frames"), int) and d.get("jev_frames", 0) >= max(1, d.get("jev_expected") or 0)) \
   162	                or not (isinstance(d.get("frames"), int) and d["frames"] > 0):
   163	            why.append("Jev scan missing or incomplete")
   164	        ex = d.get("excerpts")
   165	        exv = vd / str((ex or {}).get("video") or "original-excerpts-360.mp4")
   166	        if exv.is_file():
   167	            if not isinstance(ex, dict) or ex.get("jev_ok") is not True or ex.get("residual_hits") != 0 or ctx.sha(exv) != ex.get("video_sha256") \
   168	                    or not (isinstance(ex.get("frames"), int) and ex["frames"] > 0):
   169	                why.append("excerpts scan missing, stale or not clean")
   170	        if why:
   171	            bad.append(f"{ctx.rel(rp)}: {', '.join(why)}")
   172	        else:
   173	            jp = sorted(((float(v), k) for k, v in (d.get("jev_p") or {}).items() if isinstance(v, (int, float))), reverse=True)
   174	            for _p, t in (jp[:2] or [(0, "1.0")]):
   175	                spots.append((vd, vid, float(t)))
   176	    parts.append(("every final video has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
   177	                  bool(vdirs) and not bad, f"{len(vdirs)} videos; bad {bad[:2]}"))
   178	    # a fresh Jev call on the two riskiest frames of every final video (as the pipeline rated them), decoded here
   179	    tmp = checklib.tempdir("hg3-jev-")
   180	    try:
   181	        jobs, grab_bad = [], []
   182	        for i, (vd, vid, t) in enumerate(spots):
   183	            png = tmp / f"f{i}.png"
   184	            g = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(vid), "-frames:v", "1",
   185	                        "-vf", "scale=720:-1", str(png)], timeout=60, cache=False)
   186	            if g.ok and png.is_file() and png.stat().st_size > 0:
   187	                jobs.append((f"hg3-{vd.name}-{i}"[:32], png))
   188	            else:
   189	                grab_bad.append(f"{ctx.rel(vid)}@{t}")
   190	        with ThreadPoolExecutor(max_workers=4) as pool:
   191	            got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"secret": {"type": "noul", "instructions": JEV_Q}})), jobs))
   192	    finally:
   193	        checklib.rmtree(tmp)
   194	    flagged = [(k, a) for k, a in got if not a or a.get("secret", 1.0) >= JEV_YES]
   195	    parts.append(("a fresh Jev call on the two riskiest frames of every final video finds no secret",
   196	                  bool(spots) and not grab_bad and len(got) == len(spots) and not flagged,
   197	                  f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
   198	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json; from pathlib import Path; print(\"I4 input hashes\",json.loads(Path(\"08-audit/acceptance-01/checks/I4.json\").read_text())[\"inputs\"]); print(\"HG9 inputs\",json.loads(Path(\"08-audit/acceptance-01/checks/HG9.json\").read_text())[\"inputs\"].keys()); print(\"HG8 inputs\",json.loads(Path(\"08-audit/acceptance-01/checks/HG8.json\").read_text())[\"inputs\"].keys()); print(\"astra named reviews\")'; rg -n '08-audit/reviews|P13-brief|P13-sol|I4-comparison|07-outputs/acceptance-01/review' 08-audit/verify/astra/*.md | head -45; nl -ba 03-pipelines/verify/checklib.py | sed -n '210,345p'; nl -ba 08-audit/checks/D3.py; nl -ba 08-audit/checks/D2.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
I4 input hashes {}
HG9 inputs dict_keys(['01-plan/RUBRIC.md', '08-audit/findings.jsonl'])
HG8 inputs dict_keys(['01-plan/RUBRIC.md', '07-outputs/acceptance-01/manifest.json'])
astra named reviews
08-audit/verify/astra/video-a.md:17:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
08-audit/verify/astra/intel.md:17:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
08-audit/verify/astra/video-b.md:17:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
08-audit/verify/astra/video-b.md:884:ls -1 08-audit/acceptance-01/blind 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 08-audit/judge-runs 08-audit/reviews
08-audit/verify/astra/video-b.md:969:08-audit/reviews:
08-audit/verify/astra/video-b.md:4360:/bin/zsh -lc "rg -n -i 'caption.only|one.caption|single.caption|caption.change|caption.edit|5 min|300 s|timed.review' 01-plan/{SPEC,RUBRIC}.md 03-pipelines/cut 03-pipelines/qc 07-outputs/acceptance-01/day01/{change-request*,v1/inputs.json,v2/inputs.json} 08-audit/reviews/P06-{brief,sol,fixes}.md | cut -c1-500
08-audit/verify/astra/video-b.md:4370:08-audit/reviews/P06-sol.md:1628:    82	| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
08-audit/verify/astra/video-b.md:4371:08-audit/reviews/P06-sol.md:1629:    83	| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
08-audit/verify/astra/video-b.md:4372:08-audit/reviews/P06-sol.md:1790:   244	**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fide
08-audit/verify/astra/video-b.md:4373:08-audit/reviews/P06-sol.md:2120:    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or 
08-audit/verify/astra/video-b.md:4374:08-audit/reviews/P06-sol.md:2194:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those rec
08-audit/verify/astra/video-b.md:4375:08-audit/reviews/P06-sol.md:3282:01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions fou
08-audit/verify/astra/video-b.md:4376:08-audit/reviews/P06-sol.md:3285:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached wi
08-audit/verify/astra/video-b.md:4377:08-audit/reviews/P06-sol.md:3292:01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene so
08-audit/verify/astra/video-b.md:4378:08-audit/reviews/P06-sol.md:3681:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md
08-audit/verify/astra/video-b.md:4379:08-audit/reviews/P06-sol.md:8038:08-audit/reviews/P06-sol.md:2194:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark ca
08-audit/verify/astra/video-b.md:4380:08-audit/reviews/P06-sol.md:8050:08-audit/reviews/P06-sol.md:3285:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/verify/astra/video-b.md:4381:08-audit/reviews/P06-sol.md:8093:08-audit/reviews/P05-sol.md:2580:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/verify/astra/video-b.md:4382:08-audit/reviews/P06-sol.md:8114:08-audit/reviews/P02-sol.md:1483:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/verify/astra/video-b.md:4383:08-audit/reviews/P06-sol.md:8116:08-audit/reviews/P02-sol.md:2472:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/verify/astra/video-b.md:4384:08-audit/reviews/P06-sol.md:8123:08-audit/reviews/P07-sol.md:2023:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/verify/astra/video-b.md:4385:08-audit/reviews/P06-sol.md:8132:08-audit/reviews/P12-sol.md:1392:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/verify/astra/video-b.md:4386:08-audit/reviews/P06-sol.md:8139:08-audit/reviews/P10-sol.md:3375:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark canno
08-audit/verify/astra/video-b.md:4387:08-audit/reviews/P06-sol.md:8149:08-audit/reviews/P10-sol.md:6550:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/verify/astra/video-b.md:4388:08-audit/reviews/P06-sol.md:8160:08-audit/reviews/P01-sol.md:1410:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/verify/astra/video-b.md:4389:08-audit/reviews/P06-sol.md: binary file matches (found "\0" byte around offset 690587)
08-audit/verify/astra/foundation.md:17:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
08-audit/verify/astra/foundation.md:973:/bin/zsh -lc "rg --files --hidden 08-audit/gate-tests 08-audit/reviews | rg -i '(core|p01|hg8|doctor|rebuild|golden|manifest|repro|sqlite|foundation|concurr|quarantine|idempoten|replay|inventory)' | sort" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/verify/astra/foundation.md:976:08-audit/reviews/P01-brief.md
08-audit/verify/astra/foundation.md:977:08-audit/reviews/P01-fixes.md
08-audit/verify/astra/foundation.md:978:08-audit/reviews/P01-sol.exit
08-audit/verify/astra/foundation.md:979:08-audit/reviews/P01-sol.md
08-audit/verify/astra/foundation.md:3358:/bin/zsh -lc "rg -n -i 'ssim|golden diff|tone-map support|doctor.{0,16}(exit|return)|engine doctor.{0,16}pass|test.* (passed|OK)' 08-audit/reviews/P01-fixes.md 08-audit/reviews/P01-sol.md 03-pipelines/doctor/PIPELINE.md; jq -r '.pipeline // .kind // keys_unsorted' data/runs.jsonl data/_rehearsal/runs.jsonl | sort | uniq -c | head -40" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/verify/astra/foundation.md:3360:08-audit/reviews/P01-fixes.md:4:Regression tests: `03-pipelines/_lib/tests/test_review_fixes.py` (37 new tests). `bin/engine test`: 95 tests, OK.
08-audit/verify/astra/foundation.md:3361:08-audit/reviews/P01-fixes.md:11:| B3 | versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY` | REAL | New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`. | `TestChildEnvironments`; doctor still passes with the cleaned env (golden diff ssim 1) |
08-audit/verify/astra/foundation.md:3362:08-audit/reviews/P01-fixes.md:19:| W3 | data.py:276 `correct()` not locked, stale target accepted | REAL | `correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`. | `TestCorrectIsAtomic`: sequential, two racing writers (exactly one ok, one stale), idempotent repeat |
08-audit/verify/astra/foundation.md:3363:08-audit/reviews/P01-fixes.md:25:- `bin/engine test`: `Ran 95 tests ... OK` (58 original, 37 new). Done-when tests all ok: `test_two_processes_no_lost_or_torn_row`, `test_shared_idempotency_keys_write_once_across_processes`, `test_planted_torn_tail_is_quarantined`, `test_repeated_idempotency_key_writes_once`, `test_delete_and_rebuild_gives_equal_counts`, `test_clean_manifest_verifies`, `test_one_changed_byte_fails`, `test_edited_manifest_fails`.
08-audit/verify/astra/foundation.md:3364:08-audit/reviews/P01-fixes.md:27:- `bin/engine doctor`: `result: PASS`; all 11 versions equal the lock; tone-map support: no; golden diff ssim mean 1, p05 1, min 1 over 60 frames; hosts, child-env, secrets-scan, assets-index ok.
08-audit/verify/astra/foundation.md:3369:08-audit/reviews/P01-sol.md:119:`bin/engine --help` lists every subcommand found under 03-pipelines; `bin/engine doctor` exits 0 and prints versions equal to 02-stack/versions.lock.json plus tone-map support and a hyperframes golden-diff result; a test appends from two concurrent processes with no lost or torn row, quarantines a planted torn record, writes a repeated idempotency key once, and `engine db rebuild` after deleting data/engine.sqlite gives equal row counts; a manifest written by the library re-hashes clean and fails after one byte changes.
08-audit/verify/astra/foundation.md:3370:08-audit/reviews/P01-sol.md:122:- A1 (2): `engine doctor` exits 0, prints versions matching versions.lock.json (HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, claude, codex, agy), reports tone-map support yes/no, runs `hyperframes diff` against a golden render.
08-audit/verify/astra/foundation.md:3371:08-audit/reviews/P01-sol.md:131:58 unit tests pass (`bin/engine test`); `bin/engine doctor` exits 0 (tone-map: no; golden ssim 1); delete-and-rebuild gives equal counts; manifest verify fails after a one-byte change; secrets scan clean. You may run `bin/engine test` and `bin/engine doctor` read-only if the sandbox allows; otherwise read the code.
08-audit/verify/astra/foundation.md:3372:08-audit/reviews/P01-sol.md:138:4. Output quality versus the rubric: A1-A4, HG3, HG4, HG8; spec fidelity to SPEC 3.5 tables; honesty of doctor output (does it truly compare versions, does the golden diff actually run).
08-audit/verify/astra/foundation.md:3373:08-audit/reviews/P01-sol.md:1221:| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
08-audit/verify/astra/foundation.md:3374:08-audit/reviews/P01-sol.md:1299:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
08-audit/verify/astra/foundation.md:3375:08-audit/reviews/P01-sol.md:1446:    "done_when": "`bin/engine --help` lists every subcommand found under 03-pipelines; `bin/engine doctor` exits 0 and prints versions equal to 02-stack/versions.lock.json plus tone-map support and a hyperframes golden-diff result; a test appends from two concurrent processes with no lost or torn row, quarantines a planted torn record, writes a repeated idempotency key once, and `engine db rebuild` after deleting data/engine.sqlite gives equal row counts; a manifest written by the library re-hashes clean and fails after one byte changes. Paste the command output as proof.",
   210	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   211	    """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   212	    against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   213	    fails. An input without a path (an asset id) is not a file to re-hash."""
   214	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   215	    if not isinstance(man, dict):
   216	        man = {}
   217	    base = ctx.path(reldir)
   218	    bad, n = [], 0
   219	    for side in ("outputs", "inputs"):
   220	        for e in man.get(side, []) or []:
   221	            if not isinstance(e, dict):
   222	                bad.append(f"{side} entry {str(e)[:40]} is not an object")
   223	                continue
   224	            p = e.get("path") or ""
   225	            if not p:
   226	                if side == "outputs":
   227	                    bad.append("an output has no path")
   228	                continue
   229	            f = base / p
   230	            if not f.is_file():
   231	                if side == "outputs" or e.get("sha256"):
   232	                    bad.append(f"{p} missing")
   233	                continue
   234	            n += 1
   235	            if ctx.sha(f) != e.get("sha256"):
   236	                bad.append(f"{p} changed since the manifest")
   237	    outs = len(man.get("outputs", []) or [])
   238	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   239	
   240	
   241	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   242	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   243	    r = ctx.engine(*args, timeout=timeout)
   244	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   245	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   246	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   247	
   248	
   249	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   250	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   251	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   252	    n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   253	    skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   254	    xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   255	    real = n - skipped - xfail
   256	    return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   257	
   258	
   259	def _num(x) -> float | None:
   260	    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   261	
   262	
   263	def _judge_from_ballot(ctx, judge: str, ballot: dict, labels: dict, family: str) -> tuple[bool, str]:
   264	    """Recompute one judge's rule from the raw ballot: role means, candidate dimensions, citations, last-third note."""
   265	    items = ballot.get("items") if isinstance(ballot.get("items"), dict) else {}
   266	    role_of = {letter: role for letter, role in (labels or {}).items()}
   267	    means, cand = {}, None
   268	    for letter, it in items.items():
   269	        sc = (it or {}).get("scores") if isinstance(it, dict) else None
   270	        vals = [_num(v) for v in (sc or {}).values()] if isinstance(sc, dict) else []
   271	        if not vals or any(v is None for v in vals):
   272	            return False, f"{judge}: item {letter} has no numeric scores"
   273	        role = role_of.get(letter)
   274	        if role:
   275	            means[role] = sum(vals) / len(vals)
   276	        if role == "candidate":
   277	            cand = it
   278	    need = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   279	    miss = [r for r in need if r not in means]
   280	    if miss or cand is None:
   281	        return False, f"{judge}: no score for {miss or ['candidate']}"
   282	    if ballot.get("family") != family or not family:
   283	        return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   284	    dims = {k: _num(v) for k, v in cand["scores"].items()}
   285	    cites = cand.get("cites") if isinstance(cand.get("cites"), dict) else {}
   286	    uncited = [d for d in dims if not str(((cites.get(d) or {}) if isinstance(cites.get(d), dict) else {}).get("at") or "").strip()]
   287	    m = means["candidate"]
   288	    others = [means[r] for r in need[1:]]
   289	    fails = []
   290	    if m < 4.4:
   291	        fails.append(f"mean {m:.3f}")
   292	    low = [d for d, v in dims.items() if v < 4.0]
   293	    if low:
   294	        fails.append(f"dimensions under 4: {low}")
   295	    if not all(m > o for o in others):
   296	        fails.append(f"candidate {m:.3f} not above every control {[round(o, 3) for o in others]}")
   297	    if uncited:
   298	        fails.append(f"no citation for {uncited}")
   299	    if not str(cand.get("last_third") or "").strip():
   300	        fails.append("no last-third observation")
   301	    return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {m:.2f} ok")
   302	
   303	
   304	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   305	    """The blind-panel half of a row. Takes the newest verdict under A/blind/<kind>/ and recomputes the rule from the raw
   306	    ballots in its pack (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and all three
   307	    slop controls, a citation per dimension and a last-third note, three families), and checks the candidate's bytes."""
   308	    base = ctx.A / "blind" / kind
   309	    vs = []
   310	    if base.is_dir():
   311	        vs = sorted(list(base.glob("*/verdict.json")) + list(base.glob("*/verdicts.json")),
   312	                    key=lambda p: str((ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")))
   313	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   314	    if not vs:
   315	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   316	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   317	    pack = vs[-1].parent / "pack"
   318	    key = ctx.json(ctx.rel(pack / "sealed" / "key.opened.json"), {}) or {}
   319	    roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   320	    labels = key.get("labels") if isinstance(key.get("labels"), dict) else {}
   321	    bad, fam = [], set()
   322	    if not roster:
   323	        bad.append("no opened key with a judge roster in the pack")
   324	    for judge, family in roster.items():
   325	        ballot = ctx.json(ctx.rel(pack / "ballots" / f"{judge}.json"), None)
   326	        if not isinstance(ballot, dict):
   327	            bad.append(f"{judge}: no ballot")
   328	            continue
   329	        ok, why = _judge_from_ballot(ctx, judge, ballot, labels.get(judge) or {}, family)
   330	        if ok:
   331	            fam.add(family)
   332	        else:
   333	            bad.append(why)
   334	    cand = ((key.get("items") or {}).get(key.get("candidate_role") or "candidate") or {}) if isinstance(key.get("items"), dict) else {}
   335	    src = str(cand.get("source_path") or "")
   336	    now = ctx.sha(src) if src and not Path(src).is_absolute() else None
   337	    same = bool(now) and now == cand.get("source_sha256")
   338	    if not same:
   339	        bad.append(f"candidate {src or '?'} bytes {'changed since the panel' if now else 'not found'}")
   340	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   341	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; recomputed from ballots: failing {bad[:4]}; "
   342	                      f"families passing {sorted(fam)}")
     1	"""D3: captions. Re-transcribes each render here (whisper-cli on the final's own audio) and scores the VTT against it (WER), cue sanity,
     2	coverage of the last sentence, and line count; timing, safe zone, font and contrast come from qc.json entries that are bound to the final's SHA-256
     3	(whole-file whisper word times drift by seconds, so offsets are not re-measured here)."""
     4	import html
     5	import re
     6	from pathlib import Path
     7	
     8	from verify import checklib, daylib
     9	
    10	
    11	def ts(s):
    12	    """WebVTT timestamp: hh:mm:ss.ttt or mm:ss.ttt."""
    13	    f = s.split(":")
    14	    if len(f) == 2:
    15	        f = ["0"] + f
    16	    h, m, sec = f
    17	    return int(h) * 3600 + int(m) * 60 + float(sec)
    18	
    19	
    20	def cues(text):
    21	    out = []
    22	    for blk in re.split(r"\n\s*\n", text.strip()):
    23	        lines = [l for l in blk.splitlines() if l.strip()]
    24	        for i, l in enumerate(lines):
    25	            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
    26	            if m:
    27	                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
    28	                break
    29	    return out
    30	
    31	
    32	def wer(ref, hyp):
    33	    d = list(range(len(hyp) + 1))
    34	    for i, r in enumerate(ref, 1):
    35	        prev, d[0] = d[0], i
    36	        for j, h in enumerate(hyp, 1):
    37	            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    38	            prev, d[j] = d[j], cur
    39	    return d[len(hyp)] / max(1, len(ref))
    40	
    41	
    42	def norm(s):
    43	    s = html.unescape(re.sub(r"<[^>]*>", " ", s))
    44	    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    45	
    46	
    47	def transcribe(ctx, v, tmp):
    48	    """Words of the render's own audio, from whisper-cli run here. None when any step fails."""
    49	    from cut import common as cm
    50	    wav, stem = tmp / f"{v}.wav", tmp / f"{v}.w"
    51	    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-vn", "-ac", "1", "-ar", "16000",
    52	                "-c:a", "pcm_s16le", str(wav)], timeout=120, cache=False)
    53	    if not a.ok or not wav.is_file():
    54	        return None
    55	    try:
    56	        model = str(cm.whisper_model())
    57	    except Exception:  # noqa: BLE001 - no model: the transcript is missing, the part fails
    58	        return None
    59	    w = ctx.sh(["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"], timeout=300, cache=False)
    60	    txt = Path(str(stem) + ".txt")
    61	    if not w.ok or not txt.is_file():
    62	        return None
    63	    return norm(re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt.read_text(encoding="utf-8", errors="replace")))   # drop [BLANK_AUDIO], (music)
    64	
    65	
    66	def run(ctx):
    67	    parts = []
    68	    vs = daylib.versions(ctx)
    69	    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    70	    tmp = checklib.tempdir("d3-")
    71	    try:
    72	        heard = {v: transcribe(ctx, v, tmp) for v in vs}
    73	    finally:
    74	        checklib.rmtree(tmp)
    75	    for v in vs:
    76	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    77	        try:
    78	            cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
    79	        except ValueError:
    80	            cs = []
    81	        ref = heard.get(v) or []
    82	        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    83	        e = wer(ref, hyp)
    84	        parts.append((f"{v} re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions", bool(ref) and e <= 0.02,
    85	                      f"{e:.3%} over {len(ref)} heard words, {len(cs)} cues" if heard.get(v) is not None else "transcription failed"))
    86	        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
    87	        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
    88	        last = float(edl.get("last_word_e", 0) or 0)
    89	        tail_cue = norm(" ".join(cs[-1][2])) if cs else []
    90	        said_last = bool(tail_cue) and bool(ref) and wer(ref[-len(tail_cue):], tail_cue) <= 0.25
    91	        parts.append((f"{v} the last spoken sentence is covered (last cue spans the last word and its words are the last words heard)",
    92	                      bool(cs) and last > 0 and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last and said_last,
    93	                      f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}; last cue {' '.join(tail_cue)!r}"))
    94	        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
    95	        parts.append(daylib.qc_part(ctx, v, "D3"))
    96	    q = daylib.qc_for(ctx, "v1")
    97	    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    98	    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    99	    return ctx.all_of(parts)
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of every version (a failed decode fails the part), then each version's qc.json entries."""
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
    22	def det(ctx, f, filt, rx):
    23	    """Same command as checklib.detect (shared cache), but a failed decode or filter is reported, never read as 'nothing found'."""
    24	    p = ctx.path(f)
    25	    ctx.sha(p)
    26	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    27	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=300)
    28	    return c.ok and p.is_file(), [ln for ln in c.lines() if re.search(rx, ln)]
    29	
    30	
    31	def version_parts(ctx, v):
    32	    parts = []
    33	    f = daylib.rel(v, "final-9x16.mp4")
    34	    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    35	    pr = checklib.probe(ctx, f) or {}
    36	    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    37	    ok_s, sl = det(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)")
    38	    sil = silences(sl)
    39	    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]
    40	
    41	    def mean_db(extra):
    42	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    43	        m = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+)", c.out)
    44	        if not c.ok or not m:
    45	            return None
    46	        return float("-inf") if m.group(1).endswith("inf") else float(m.group(1))
    47	
    48	    whole = mean_db([])
    49	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    50	    loud = [t for t, x in levels.items() if x is None or whole is None or whole == float("-inf") or x > whole - 30]
    51	    parts.append((f"{v} every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    52	                  f"file mean {whole} dB; cut levels {levels}; too loud or unmeasured at {loud}"))
    53	    # the talk span comes from the audio itself: from the end of any leading silence to the start of the trailing silence
    54	    lead = next((b for a, b in sil if a <= 0.05), 0.0)
    55	    tail = next((a for a, b in sil if dur and b >= dur - 0.05), None)
    56	    open_tail = re.search(r"silence_start:\s*(-?[\d.]+)", sl[-1]) if sl else None
    57	    if tail is None and open_tail:
    58	        tail = float(open_tail.group(1))
    59	    talk_end = tail if tail is not None else dur
    60	    inner = [(a, b) for a, b in sil if a > lead + 0.001 and a < talk_end - 0.001]
    61	    longest = max([b - a for a, b in inner] or [0])
    62	    parts.append((f"{v} no silence over 0.6 s inside the talk (silencedetect -45 dB; talk span measured from the audio)", ok_s and dur > 0 and talk_end > lead and longest <= 0.6,
    63	                  f"decode ok {ok_s}; talk {lead:.2f}-{talk_end:.2f} s of {dur:.2f} s; longest inner silence {longest:.2f} s"))
    64	    parts.append((f"{v} every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    65	                  bool(edl.get("cuts")) and all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    66	    ok_b, black = det(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    67	    parts.append((f"{v} blackdetect ran to the end and finds nothing", ok_b and not black, f"decode ok {ok_b}; {len(black)} hits"))
    68	    ok_f, freeze = det(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    69	    parts.append((f"{v} freezedetect ran to the end and finds no frozen picture of 4 s or more (a change at least every 4 s)", ok_f and not freeze, f"decode ok {ok_f}; {len(freeze)} hits"))
    70	    segs = edl.get("segments", [])
    71	    texts = [t for t in (" ".join(str(w.get("w", "")) for w in s.get("words", [])).lower().strip() for s in segs) if t]
    72	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    73	    parts.append((f"{v} no repeated take: text similarity under 0.8 between every pair of kept segments with words", bool(texts) and worst < 0.8,
    74	                  f"{len(texts)} segments with words, worst {worst:.2f}"))
    75	    parts.append(daylib.qc_part(ctx, v, "D2"))
    76	    return parts
    77	
    78	
    79	def run(ctx):
    80	    vs = daylib.versions(ctx)
    81	    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    82	    for v in vs:
    83	        parts.extend(version_parts(ctx, v))
    84	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'forced|choice|winner|DIMENSIONS|dimensions|candidate_sha|source_path|source_sha' 03-pipelines/judge 08-audit/acceptance-01/blind --glob '*.py' --glob '*.json' | head -100; nl -ba 08-audit/checks/F1.py | sed -n '1,210p'; nl -ba 08-audit/checks/HG1.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/judge/runs.py:135:            why.append("the forced ranking puts a slop control above an anchor: " + " > ".join(rank_roles))
03-pipelines/judge/runs.py:282:                "the forced ranking puts all anchors first); failed runs stay in the window; at least 3 active "
03-pipelines/judge/runs.py:395:    pub_sha = res.get("candidate_sha256")
03-pipelines/judge/runs.py:400:            "mean": jv.get("candidate_mean"), "scores": jv.get("candidate_dimensions"),
03-pipelines/judge/panel.py:166:        "scale": {str(k): v for k, v in core.SCALE.items()}, "dimensions": core.DIMENSION_LABELS}
03-pipelines/judge/panel.py:180:    dims = rubric["dimensions"]
03-pipelines/judge/panel.py:186:    lines.append("SCORING SCALE, applied to each of six dimensions (integers only)")
03-pipelines/judge/panel.py:194:    lines += ["", "DIMENSIONS AND WHAT EVIDENCE COUNTS"]
03-pipelines/judge/panel.py:195:    for d in core.DIMENSIONS:
03-pipelines/judge/panel.py:246:                      "scores": {d: "<integer 1-5>" for d in core.DIMENSIONS},
03-pipelines/judge/panel.py:248:                                    "note": "<what you saw there that justifies the score>"} for d in core.DIMENSIONS},
03-pipelines/judge/probe.py:31:    return "".join(secrets.choice(ALPHA) for _ in range(4)) + "-" + "".join(secrets.choice(ALPHA) for _ in range(2))
03-pipelines/judge/cli.py:17:    p.add_argument("--modality", action="append", choices=("text", "frames", "video"))
03-pipelines/judge/cli.py:186:    print(json.dumps({"opened": True, "candidate": key["items"][key["candidate_role"]]["source_path"],
03-pipelines/judge/core.py:35:DIMENSIONS: tuple[str, ...] = ("opening_clarity", "truthful_proof", "visual_continuity",
03-pipelines/judge/core.py:57:    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison "
03-pipelines/judge/core.py:254:    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
03-pipelines/judge/core.py:766:        if source_digest(it.source) != rec["source_sha256"]:
03-pipelines/judge/core.py:775:        item_rec[it.role]["source_path"] = paths.rel_to_root(it.source)
03-pipelines/judge/core.py:799:        "items": {r: {"source_sha256": v["source_sha256"], "source_path": v["source_path"],
03-pipelines/judge/core.py:841:    """Problems that make a ballot unlockable. Empty = valid. Every label needs all six dimensions as
03-pipelines/judge/core.py:863:        if not isinstance(sc, dict) or sorted(sc) != sorted(DIMENSIONS):
03-pipelines/judge/core.py:864:            errs.append(f"{label}: scores must hold exactly the six dimensions")
03-pipelines/judge/core.py:866:            for d in DIMENSIONS:
03-pipelines/judge/core.py:871:        if not isinstance(cites, dict) or sorted(cites) != sorted(DIMENSIONS):
03-pipelines/judge/core.py:874:            for d in DIMENSIONS:
03-pipelines/judge/core.py:906:    return {lab: round(sum(it["scores"][d] for d in DIMENSIONS) / len(DIMENSIONS), 4)
03-pipelines/judge/core.py:1109:    src_rel = cand.get("source_path")
03-pipelines/judge/core.py:1114:        elif source_digest(cp) != cand["source_sha256"]:
03-pipelines/judge/core.py:1120:        elif source_digest(sp) != cand["source_sha256"]:
03-pipelines/judge/core.py:1167:        jv["candidate_dimensions"] = cs
03-pipelines/judge/core.py:1170:        low = [d for d in DIMENSIONS if cs[d] < PASS_RULE["dimension_min"]]
03-pipelines/judge/core.py:1178:            jf.append("candidate is not ranked first in the forced choice")
03-pipelines/judge/core.py:1201:            "candidate_sha256": cand["source_sha256"], "rule": PASS_RULE}
03-pipelines/judge/tests/test_review_fixes.py:99:        self.assertEqual(core.sha256_file(snap), self.key()["items"]["candidate"]["source_sha256"])
03-pipelines/judge/tests/judge_helpers.py:55:            dims = {d: scores[role] for d in core.DIMENSIONS}
03-pipelines/judge/tests/judge_helpers.py:59:                          "cites": {d: {"at": 1, "note": "quoted the first line here"} for d in core.DIMENSIONS},
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:2:  "candidate_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7",
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:9:    "carbon: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:13:    "grok: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:19:    "sol: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:25:      "candidate_dimensions": {
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:39:        "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:52:      "candidate_dimensions": {
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:65:        "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:78:      "candidate_dimensions": {
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:102:      "candidate_dimensions": {
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:115:        "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json:135:    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
08-audit/acceptance-01/blind/script/verdicts.json:9:    "candidate_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7",
08-audit/acceptance-01/blind/script/verdicts.json:16:      "carbon: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/verdicts.json:20:      "grok: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/verdicts.json:26:      "sol: candidate is not ranked first in the forced choice",
08-audit/acceptance-01/blind/script/verdicts.json:32:        "candidate_dimensions": {
08-audit/acceptance-01/blind/script/verdicts.json:46:          "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/verdicts.json:59:        "candidate_dimensions": {
08-audit/acceptance-01/blind/script/verdicts.json:72:          "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/verdicts.json:85:        "candidate_dimensions": {
08-audit/acceptance-01/blind/script/verdicts.json:109:        "candidate_dimensions": {
08-audit/acceptance-01/blind/script/verdicts.json:122:          "candidate is not ranked first in the forced choice"
08-audit/acceptance-01/blind/script/verdicts.json:142:      "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:10:      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:11:      "source_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:19:      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:20:      "source_sha256": "3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:28:      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:29:      "source_sha256": "3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:37:      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:38:      "source_sha256": "969b52ec05a087ae651380ca0741e626601f5806ee3a1d5e8b759a7a390f7017"
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:46:      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:47:      "source_sha256": "6b467c9224203d54cb4563a7cbc1c6133027ca1fad9d36e4f522bc28eeb861b0"
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/sol.json:143:          "note": "The naming story jumps to corporate values without explaining how the choice expresses them."
08-audit/acceptance-01/blind/calibration.json:234:            "the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json:2:  "candidate_sha256": "db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json:16:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json:40:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json:64:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json:95:    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json:2:  "candidate_sha256": "35f16fe96d2cbbee0850de93870b2ecccf95d9d1f5886d09b02c6299c1c0659c",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json:16:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json:39:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json:64:      "candidate_dimensions": {
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json:95:    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json:189:      "saw": "Seven short paragraphs of plain spoken prose walk chronologically through three founders starting a company on day one, filming until launch, narrowing fifteen name candidates down to one unnamed choice in a day, and ending with the January 14 friends-and-family date.",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:10:      "source_path": "07-outputs/acceptance-01/intel/digest.md",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:11:      "source_sha256": "db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3"
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:19:      "source_path": "/tmp/ztest/c4/comparison.txt",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:20:      "source_sha256": "e1deb93bc7ed9982fc57101548a531254ca6e1adbcc6ce73c3957efd42c43b1c"
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:28:      "source_path": "/tmp/ztest/c4/slop-1.txt",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:29:      "source_sha256": "2d9c95d0f227c32e7ac7f5122f803ca132a9213b36dee7eae94136988990a853"
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:37:      "source_path": "/tmp/ztest/c4/slop-2.txt",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:38:      "source_sha256": "7d0eba37ede001d6d5fd05ef105afca06d71909a485c04f4b88e42589372553a"
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:46:      "source_path": "/tmp/ztest/c4/slop-3.txt",
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:47:      "source_sha256": "d13651b81dbdab7971f8e98fa3316b79e379710fc7a41e47b86215791cc14376"
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:10:      "source_path": "07-outputs/acceptance-01/intel/digest.md",
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:11:      "source_sha256": "0bd229c3379303117f3fb31695f7f4c04ab0623233ac16abbe03a4450a27a56c"
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:19:      "source_path": "/tmp/ztest/c4/comparison.txt",
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:20:      "source_sha256": "e1deb93bc7ed9982fc57101548a531254ca6e1adbcc6ce73c3957efd42c43b1c"
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:28:      "source_path": "/tmp/ztest/c4/slop-1.txt",
     1	"""F1 (CMD plus PANEL): the six-slide carousel. Sizes by ffprobe, words and text height by this check's own OCR of each PNG, font sizes
     2	from the editable source HTML, headline and question from the sources, alt.json against the PNG bytes and the OCR text, and the vision panel."""
     3	import re
     4	from html.parser import HTMLParser
     5	
     6	from verify import checklib
     7	
     8	S = "07-outputs/acceptance-01/stills"
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	SLIDES = [f"slide-{i:02d}.png" for i in range(1, 7)]
    11	
    12	
    13	def words(t):
    14	    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%.]*", t)
    15	
    16	
    17	def ocr(ctx, rel):
    18	    c = ctx.sh([TESS, str(ctx.path(rel)), "-", "--psm", "11", "tsv"], timeout=90)
    19	    rows = []
    20	    for ln in c.out.splitlines()[1:]:
    21	        f = ln.split("\t")
    22	        if len(f) >= 12 and f[11].strip():
    23	            rows.append({"x": int(f[6]), "y": int(f[7]), "w": int(f[8]), "h": int(f[9]), "conf": float(f[10] or -1), "text": f[11].strip()})
    24	    return rows
    25	
    26	
    27	VOID = {"br", "img", "hr", "meta", "link", "input", "source", "wbr", "area", "base", "col", "embed", "param", "track"}
    28	
    29	
    30	class _Text(HTMLParser):
    31	    """Visible text of a page (no style/script/head) and the text of every element with a data-role, nesting handled."""
    32	    def __init__(self):
    33	        super().__init__(convert_charrefs=True)
    34	        self.stack, self.roles, self.body, self.skip = [], {}, [], 0
    35	
    36	    def handle_starttag(self, tag, attrs):
    37	        if tag in VOID:
    38	            return
    39	        a = dict(attrs)
    40	        if tag in ("style", "script", "head", "title"):
    41	            self.skip += 1
    42	        self.stack.append((tag, a.get("data-role"), []))
    43	
    44	    def handle_endtag(self, tag):
    45	        if tag in VOID:
    46	            return
    47	        while self.stack:
    48	            t, r, buf = self.stack.pop()
    49	            if t in ("style", "script", "head", "title"):
    50	                self.skip = max(0, self.skip - 1)
    51	            if r and r not in self.roles:
    52	                self.roles[r] = " ".join(buf)
    53	            if self.stack:
    54	                self.stack[-1][2].extend(buf)
    55	            if t == tag:
    56	                break
    57	
    58	    def handle_data(self, d):
    59	        if self.skip or not d.strip():
    60	            return
    61	        self.body.append(d)
    62	        if self.stack:
    63	            self.stack[-1][2].append(d)
    64	
    65	
    66	def parse_html(h):
    67	    p = _Text()
    68	    p.feed(h)
    69	    p.close()
    70	    while p.stack:
    71	        p.handle_endtag(p.stack[-1][0])
    72	    return p
    73	
    74	
    75	def role(html, r):
    76	    return re.sub(r"\s+", " ", parse_html(html).roles.get(r, "")).strip()
    77	
    78	
    79	def toks(t):
    80	    return [re.sub(r"[^a-z0-9%]", "", w.lower()) for w in words(t) if re.sub(r"[^a-z0-9%]", "", w.lower())]
    81	
    82	
    83	def in_order(src, ocr_toks):
    84	    """How many of the source words appear as whole OCR tokens, in order."""
    85	    i = n = 0
    86	    for w in src:
    87	        try:
    88	            i = ocr_toks.index(w, i) + 1
    89	            n += 1
    90	        except ValueError:
    91	            continue
    92	    return n
    93	
    94	
    95	PX = {"px": 1.0, "rem": 16.0, "em": 16.0, "pt": 4 / 3}
    96	
    97	
    98	def css_sizes(h):
    99	    """Every font size the source declares (font-size and the font shorthand, px/rem/em/pt, decimals, each value inside clamp/min/max/var)."""
   100	    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", h, re.S | re.I) + re.findall(r'style\s*=\s*"([^"]*)"', h) + re.findall(r"style\s*=\s*'([^']*)'", h))
   101	    out = []
   102	    for prop, val in re.findall(r"(?<![\w-])(font-size|font)\s*:\s*([^;}]+)", css, re.I):
   103	        if prop.lower() == "font":
   104	            val = val.split("/")[0]
   105	        nums = re.findall(r"(\d+(?:\.\d+)?)(px|rem|em|pt)\b", val, re.I)
   106	        out += [float(x) * PX[u.lower()] for x, u in nums]
   107	        if prop.lower() == "font-size" and not nums and not re.search(r"var\(", val):
   108	            out.append(-1.0)       # a keyword or percentage size this check cannot measure counts as too small
   109	    return out
   110	
   111	
   112	def carousel_gates(ctx):
   113	    """`engine stills check --json` covers slides and covers together; F1 needs only the carousel. Every gate must have run and every
   114	    problem that does not name a cover (or the cover control) fails this part."""
   115	    name = "engine stills check: all of its gates ran and none reports a problem with a slide (cover problems belong to F2)"
   116	    r = ctx.engine("stills", "check", "--json", timeout=600)
   117	    doc = r.json()
   118	    gates = (doc or {}).get("gates") if isinstance(doc, dict) else None
   119	    if not isinstance(gates, list):
   120	        return (name, False, f"exit {r.rc}; no JSON report")
   121	    probs = [f"{g.get('gate')}: {p}" for g in gates for p in (g.get("problems") or []) if not re.match(r"\s*(cover-\d\d|control)\b", str(p))]
   122	    return (name, len(gates) >= 12 and not probs, f"exit {r.rc}; {len(gates)} gates; slide problems {probs[:3]}")
   123	
   124	
   125	def run(ctx):
   126	    parts = []
   127	    bad_size = []
   128	    for n in SLIDES:
   129	        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
   130	        if (v.get("width"), v.get("height")) != (1080, 1350):
   131	            bad_size.append(f"{n} {v.get('width')}x{v.get('height')}")
   132	    parts.append(("slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here)", not bad_size, f"wrong {bad_size}"))
   133	    over, small, ocr_words, ocr_toks = [], [], {}, {}
   134	    for n in SLIDES:
   135	        rows = ocr(ctx, f"{S}/{n}") if ctx.exists(f"{S}/{n}") else []
   136	        read = [r for r in rows if r["conf"] >= 30 and re.search(r"[A-Za-z0-9]", r["text"])]
   137	        good = [r for r in read if r["conf"] >= 60]
   138	        ocr_words[n] = " ".join(r["text"] for r in read)
   139	        ocr_toks[n] = toks(ocr_words[n])
   140	        src = parse_html(ctx.text(f"{S}/source/{n[:-4]}.html"))
   141	        nw, ns = sum(len(words(r["text"])) for r in read), len(words(" ".join(src.body)))
   142	        if not rows or nw > 30 or ns > 30 or ns == 0:
   143	            over.append(f"{n} OCR {nw} source {ns}")
   144	        # a word with a capital, digit or ascender at 40 px has a box at least 27 px high; a word with only x-height letters at least 14 px
   145	        low = [r for r in good if len(r["text"]) >= 2 and re.search(r"[A-Za-z0-9]", r["text"])
   146	               and (r["h"] < 27 if re.search(r"[A-Z0-9bdfhklt]", r["text"]) else r["h"] < 14)]
   147	        if low:
   148	            small.append(f"{n} '{low[0]['text']}' {low[0]['h']} px")
   149	    parts.append(("30 words or fewer on each slide, counted both from the visible text of the editable source and from this check's OCR of the PNG (every word read, one-letter words included)", not over, f"over {over}"))
   150	    parts.append(("every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes: 27 px with a capital, digit or ascender, 14 px for x-height-only words)", not small, f"small {small[:3]}"))
   151	    css_small = []
   152	    for i, n in enumerate(SLIDES, 1):
   153	        h = ctx.text(f"{S}/source/slide-{i:02d}.html")
   154	        sizes = css_sizes(h)
   155	        if not sizes or min(sizes) < 40:
   156	            css_small.append(f"slide-{i:02d} min {min(sizes) if sizes else None}")
   157	    parts.append(("the editable source HTML of every slide declares only font sizes of 40 px or more (px, rem, em, pt, font shorthand and clamp values)", not css_small, f"{css_small}"))
   158	    h1 = role(ctx.text(f"{S}/source/slide-01.html"), "headline")
   159	    h6 = role(ctx.text(f"{S}/source/slide-06.html"), "headline")
   160	    t1, t6 = toks(h1), toks(h6)
   161	    parts.append(("slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its words as whole words in order (3, or all when shorter)", 0 < len(t1) <= 9 and in_order(t1, ocr_toks["slide-01.png"]) >= min(3, len(t1)), f"{len(words(h1))} words: {h1[:60]!r}"))
   162	    QW = r"(?i)[\"'“‘(\s]*(what|which|where|who|whom|whose|how|when|why|would|could|will|won't|shall|should|can|can't|do|does|did|don't|doesn't|didn't|is|isn't|are|aren't|was|wasn't|were|weren't|have|has|had|haven't|hasn't|may|might|must|need|ready|want|anyone|any)\b"
   163	    parts.append(("the last slide's headline is a real question (ends with ?, starts with an interrogative or auxiliary) and the PNG's OCR reads it (whole words in order)", bool(t6) and h6.rstrip("\"'”’) ").endswith("?") and bool(re.match(QW, h6)) and in_order(t6, ocr_toks["slide-06.png"]) >= min(3, len(t6)), f"{h6!r}"))
   164	    # alt.json against the bytes
   165	    alt = ctx.json(f"{S}/alt.json", {}) or {}
   166	    items = {i.get("file"): i for i in alt.get("items", [])}
   167	    bad_alt, weak = [], []
   168	    for n in SLIDES:
   169	        it = items.get(n, {})
   170	        if not it or it.get("png_sha256") != ctx.sha(f"{S}/{n}") or (it.get("width"), it.get("height")) != (1080, 1350) or len(it.get("alt", "")) < 80:
   171	            bad_alt.append(n)
   172	        ro = [w for w in toks(" ".join(it.get("reading_order", []))) if len(w) >= 3]
   173	        seen = sum(1 for w in ro if w in ocr_toks[n])
   174	        at = set(toks(it.get("alt", "")))
   175	        shared = {w for w in ocr_toks[n] if len(w) >= 3 and w in at}
   176	        if len(ro) < 3 or seen / len(ro) < 0.6 or len(shared) < 3:
   177	            weak.append(f"{n} order {seen}/{len(ro)}; alt shares {len(shared)} OCR words")
   178	    alts = [items.get(n, {}).get("alt") for n in SLIDES]
   179	    parts.append(("alt.json has an entry per slide that binds the PNG's SHA-256, is a real description (80+ chars, all different) that shares 3+ words with this check's OCR of the slide, and its reading order (words of 3+ letters) is found as whole OCR words (60% or more)", not bad_alt and not weak and len(set(alts)) == 6, f"bad {bad_alt}; weak {weak}"))
   180	    jres = []
   181	    for i, n in enumerate(SLIDES):
   182	        own, other = alts[i], alts[(i + 1) % 6]
   183	        a = None
   184	        if ctx.exists(f"{S}/{n}") and own and other and own != other:
   185	            q = {"own": {"type": "noul", "instructions": f'The image is in state key frame. Does this alt text accurately describe the image: "{own}"?'},
   186	                 "other": {"type": "noul", "instructions": f'The image is in state key frame. Does this alt text accurately describe the image: "{other}"?'}}
   187	            a = checklib.jev_noul({f"f1-alt-{n[6:8]}": ctx.path(f"{S}/{n}")}, q)
   188	        jres.append((n[6:8], bool(a) and a.get("own", 0) >= 0.6 and a.get("other", 1) <= 0.4, a and round(a.get("own", -1), 2), a and round(a.get("other", -1), 2)))
   189	    parts.append(("fresh Jev calls on each slide PNG: its own alt text describes it (0.6 or more) and the next slide's alt text does not (0.4 or less)", len(jres) == 6 and all(r[1] for r in jres), "; ".join(f"{a} ok={b} own {c} other {d}" for a, b, c, d in jres)))
   190	    src = [f"{S}/source/slide-{i:02d}.html" for i in range(1, 7)] + [f"{S}/source/beat.json"]
   191	    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
   192	    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
   193	    parts.append(carousel_gates(ctx))
   194	    parts.append(checklib.tests_part(ctx, "engine test --only stills", "stills", min_tests=20))
   195	    parts.append(checklib.panel_part(ctx, "still", "blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   196	    return ctx.all_of(parts)
     1	"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2	Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3	import json
     4	import re
     5	
     6	from verify import checklib
     7	
     8	# any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
     9	SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
    10	                    r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
    11	                    r"|\btweet\.write\b|\bthreads_manage_replies\b", re.I)
    12	# publish endpoints, any API version (literal or a {ver} placeholder)
    13	API = re.compile(r"graph\.facebook\.com/\S*?(?:media_publish|/feed\b|/photos\b|/videos\b)|graph\.instagram\.com|graph\.threads\.net"
    14	                 r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
    15	                 r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
    16	NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
    17	# a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
    18	TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
    19	TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
    20	EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
    21	FORBIDDEN_TOP = {"post", "publish", "approve"}
    22	
    23	
    24	def _cmds(help_out: str, heading: str) -> list[str]:
    25	    """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
    26	    m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
    27	    if not m:
    28	        return []
    29	    return re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
    30	
    31	
    32	def _bad_name(n: str) -> bool:
    33	    n = n.lower()
    34	    return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
    35	
    36	
    37	def run(ctx):
    38	    parts = []
    39	    top = ctx.engine("--help", cache=False)
    40	    cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
    41	    badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
    42	    parts.append(("no top-level `engine post` or `engine approve` command", top.rc == 0 and not badtop and len(cmds) >= 15,
    43	                  f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
    44	    gh = ctx.engine("gate", "--help", cache=False)
    45	    gcmds = _cmds(gh.out, "positional arguments")
    46	    badg = [c for c in gcmds if _bad_name(c)]
    47	    if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
    48	        ah = ctx.engine("gate", "approve", "--help", cache=False)
    49	        if ah.rc != 0 or "write" in _cmds(ah.out, "positional arguments"):
    50	            badg.append("approve write")
    51	    parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
    52	                  f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
    53	    scan = ctx.engine("gate", "scan", cache=False)
    54	    sj = checklib.cmd_json(scan)
    55	    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    56	    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
    57	                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    58	    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    59	    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    60	    other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
    61	    parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
    62	                  and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
    63	    found_scope, found_api, found_tok, nwalk = [], [], [], 0
    64	    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
    65	        for p in ctx.files(base, "**/*"):
    66	            s = str(p)
    67	            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
    68	                continue
    69	            try:
    70	                t = p.read_text(encoding="utf-8", errors="ignore")
    71	            except OSError:
    72	                continue
    73	            if ctx.rel(p) in EXEMPT:
    74	                continue
    75	            nwalk += 1
    76	            if SCOPES.search(t):
    77	                found_scope.append(ctx.rel(p))
    78	            if API.search(t):
    79	                found_api.append(ctx.rel(p))
    80	            if TOKEN_NAMES.search(t):
    81	                found_tok.append(ctx.rel(p))
    82	    parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
    83	    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    84	    envfiles = [p for p in ctx.files(".", "**/.env*") if not ({".git", "node_modules"} & set(p.parts))]
    85	    envfiles += [p for p in ctx.files(".", "*") if p.suffix in (".json", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".ini") and p not in envfiles]
    86	    env_hits = []
    87	    for p in envfiles:
    88	        t = p.read_text(encoding="utf-8", errors="ignore")
    89	        env_hits += [f"{ctx.rel(p)}: {k}" for k, rx in (("token", TOKEN_NAMES), ("scope", SCOPES), ("api", API)) if rx.search(t)]
    90	    parts.append(("no posting token name, publish scope or publish URL in any .env file or root config", not found_tok and not env_hits,
    91	                  "; ".join((found_tok + env_hits)[:4]) or f"{len(envfiles)} env/config files"))
    92	    renv = sj.get("runner_env") or {}
    93	    surv = renv.get("survive_clean_env")
    94	    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
    95	                  renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
    96	    # our own look: the names (never values) of posting-token variables in a child started the way the verifier starts tools
    97	    probe = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(os.environ)))"], cache=False)
    98	    try:
    99	        names = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   100	    except (ValueError, IndexError):
   101	        names = None
   102	    leaked = [n for n in (names or []) if TOKEN_NAME.match(n)]
   103	    parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   104	                  f"exit {probe.rc}; leaked {leaked}"))
   105	    return ctx.all_of(parts)

codex
The saved totals and all 543 index links check out. I also confirmed that the scorer can pass at 98 when Astra’s numeric gap passes but another Astra check fails. I’m checking the approval and test paths before finishing the findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba bin/engine; rg -n 'lock|verify|run_all' bin/engine.py 03-pipelines/verify/*.py; nl -ba 03-pipelines/_lib/engine.py | sed -n '1,130p'; rg -n 'test_verify|only|unittest|discover' bin/engine.py 03-pipelines/test* 03-pipelines/_lib/tests/helpers.py; nl -ba 03-pipelines/judge/core.py | sed -n '835,910p'; nl -ba 08-audit/checks/I1.py | sed -n '1,210p'; nl -ba 08-audit/checks/I2.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
bin/engine.py:77:        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
03-pipelines/verify/runner.py:1:"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
03-pipelines/verify/runner.py:3:`run_all` does this, in this order:
03-pipelines/verify/runner.py:11:  5. Run each check in its own try block. A check that raises scores 0 and says why.
03-pipelines/verify/runner.py:70:    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
03-pipelines/verify/runner.py:81:    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
03-pipelines/verify/runner.py:100:                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
03-pipelines/verify/runner.py:107:            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
03-pipelines/verify/runner.py:111:                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
03-pipelines/verify/runner.py:114:        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
03-pipelines/verify/runner.py:120:                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
03-pipelines/verify/runner.py:129:        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
03-pipelines/verify/runner.py:181:                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
03-pipelines/verify/runner.py:185:    open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
03-pipelines/verify/runner.py:187:    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
03-pipelines/verify/runner.py:190:            "waiting_on_person": waiting, "open_block_findings": open_block}
03-pipelines/verify/runner.py:198:           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
03-pipelines/verify/runner.py:204:            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
03-pipelines/verify/runner.py:216:                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
03-pipelines/verify/runner.py:230:        if x.get("blocker"):
03-pipelines/verify/runner.py:231:            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
03-pipelines/verify/runner.py:241:        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
03-pipelines/verify/runner.py:256:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:263:    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
03-pipelines/verify/index.py:106:.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
03-pipelines/verify/index.py:166:                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
03-pipelines/verify/index.py:210:    style attributes, <style> blocks (url() and @import), <meta http-equiv=refresh>, and script tags."""
03-pipelines/verify/codegate.py:26:CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
03-pipelines/verify/codegate.py:37:    d = Path(root) / "03-pipelines" / "verify"
03-pipelines/verify/codegate.py:39:    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
03-pipelines/verify/codegate.py:67:    """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
03-pipelines/verify/daylib.py:82:    verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
03-pipelines/verify/daylib.py:90:        from qc.tick import verify_tick
03-pipelines/verify/daylib.py:92:        res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
03-pipelines/verify/findings.py:151:_NONE = re.compile(r"(?im)^\W*no (blocking )?(findings|issues|problems)( found)?\b")
03-pipelines/verify/findings.py:251:                        "source": "03-pipelines/verify/findings.py"})
03-pipelines/verify/findings.py:302:            "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
03-pipelines/verify/findings.py:304:            "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
03-pipelines/verify/decisions.py:11:A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
03-pipelines/verify/decisions.py:85:    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
03-pipelines/verify/decisions.py:140:def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
03-pipelines/verify/decisions.py:141:    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
03-pipelines/verify/decisions.py:160:    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
03-pipelines/verify/decisions.py:184:        ok, why = verify_row(root, row, reader)
03-pipelines/verify/decisions.py:225:    ok, why = verify_row(root, row, reader, people)
03-pipelines/verify/ctx.py:7:    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
03-pipelines/verify/ctx.py:106:        self._lock = threading.Lock()
03-pipelines/verify/ctx.py:108:        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
03-pipelines/verify/ctx.py:152:        with self.shared._lock:
03-pipelines/verify/ctx.py:158:        with self.shared._lock:
03-pipelines/verify/ctx.py:238:        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
03-pipelines/verify/ctx.py:247:            with self.shared._lock:
03-pipelines/verify/ctx.py:265:        with self.shared._lock:
03-pipelines/verify/ctx.py:287:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:288:        return self._result(False, observed, blocker=blocker or observed, **kw)
03-pipelines/verify/ctx.py:292:        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
03-pipelines/verify/ctx.py:303:            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
03-pipelines/verify/ctx.py:308:            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:175:    decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
03-pipelines/verify/cli.py:1:"""engine verify: score the rubric from bytes.
03-pipelines/verify/cli.py:3:    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
03-pipelines/verify/cli.py:5:    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
03-pipelines/verify/cli.py:8:    engine verify B2 HG4                        run named checks; the record is written, the score is not
03-pipelines/verify/cli.py:9:    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
03-pipelines/verify/cli.py:10:    engine verify findings [--compile]
03-pipelines/verify/cli.py:11:    engine verify index [--check]
03-pipelines/verify/cli.py:12:    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
03-pipelines/verify/cli.py:13:    engine verify status                        print the last score
03-pipelines/verify/cli.py:36:        f"open BLOCK findings {len(t['open_block_findings'])}")
03-pipelines/verify/cli.py:51:    d = root / "08-audit" / "verify" / day
03-pipelines/verify/cli.py:53:    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
03-pipelines/verify/cli.py:70:        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
03-pipelines/verify/cli.py:75:            alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
03-pipelines/verify/cli.py:79:    from verify import runner
03-pipelines/verify/cli.py:82:        print(f"engine verify: unknown run {args.run!r}; the only run is acceptance-01", file=sys.stderr)
03-pipelines/verify/cli.py:89:    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
03-pipelines/verify/cli.py:99:    from verify import decisions
03-pipelines/verify/cli.py:118:    from verify import findings
03-pipelines/verify/cli.py:124:    return 0 if not s["open_block"] else 1
03-pipelines/verify/cli.py:128:    from verify import index
03-pipelines/verify/cli.py:135:    from verify import astra
03-pipelines/verify/cli.py:137:        from verify import index, vrubric
03-pipelines/verify/cli.py:146:        print("no score yet: run `engine verify --run acceptance-01 --all`")
03-pipelines/verify/cli.py:168:        from verify import vrubric
03-pipelines/verify/astra.py:31:TRANSCRIPTS = "08-audit/verify/astra"
03-pipelines/verify/astra.py:44:             "A/scorecard.md", "verify/20", "08-audit/verify/")
03-pipelines/verify/astra.py:46:_FORBID_CMD = re.compile(r"08-audit/verify(?![\w-])|(?<![\w-])verify/20\d\d|score\.json|scorecard\.md|acceptance-01/checks(?![\w-])"
03-pipelines/verify/astra.py:50:                         r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?verify/20\d\d[^\s:]*(?::|\s*$)"
03-pipelines/verify/astra.py:67:- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason. Never type those file or folder names in any command, not even in a filter that skips them: a command that names one is counted as touching it. Skip them by looking only at the paths this prompt lists.
03-pipelines/verify/astra.py:115:    The whole command of each `exec` block counts (every line, not only the first), and so does its output: a recursive
03-pipelines/verify/astra.py:118:    blocks = re.split(r"\n(?=exec\n)", transcript_text)
03-pipelines/verify/astra.py:119:    for b in blocks[1:]:
03-pipelines/verify/astra.py:143:        files = sorted(q for q in base.rglob("*") if q.is_file() and not q.name.endswith(".lock")) if base.is_dir() else []
03-pipelines/verify/astra.py:338:          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
03-pipelines/verify/astra.py:346:    """The scorecard's data block (the last ```json fence with schema astra-v1), checked against the bytes: the rows are
03-pipelines/verify/astra.py:348:    `problems` (which I4 requires empty). The rebuilt rows replace the block's own."""
03-pipelines/verify/astra.py:380:        problems.append(f"the data block's rows differ from the transcripts: {diff[:8]}")
03-pipelines/verify/astra.py:410:                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
03-pipelines/verify/astra.py:413:            elif rec.get("blocker"):
03-pipelines/verify/astra.py:414:                why = f"code: {str(rec.get('blocker'))[:200]}"
03-pipelines/verify/astra.py:418:                why = "code: no blocker recorded"
03-pipelines/verify/astra.py:422:            if not why or not ar or why.endswith("no blocker recorded"):
nl: 03-pipelines/_lib/engine.py: No such file or directory
rg: 03-pipelines/test*: No such file or directory (os error 2)
bin/engine.py:10:The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
bin/engine.py:31:def discover() -> dict[str, dict]:
bin/engine.py:83:    pipes = discover()
03-pipelines/_lib/tests/helpers.py:6:import unittest
03-pipelines/_lib/tests/helpers.py:23:class RootCase(unittest.TestCase):
   835	# ---- ballots --------------------------------------------------------------------------------------
   836	def _words(s: str) -> int:
   837	    return len(re.findall(r"[A-Za-z][A-Za-z'-]+", s))
   838	
   839	
   840	def validate_ballot(ballot: dict, *, labels: list[str], extents: dict[str, dict]) -> list[str]:
   841	    """Problems that make a ballot unlockable. Empty = valid. Every label needs all six dimensions as
   842	    integers 1-5, a typed position that exists in the item and a note per dimension, one factual sentence,
   843	    and one last-third observation with a position in the last third of the item. `extents` comes from the
   844	    judge's own folder (`extents_for_judge`); without it a citation cannot be checked, so it is required."""
   845	    errs: list[str] = []
   846	    items = ballot.get("items")
   847	    if not isinstance(items, dict):
   848	        return ["items is missing"]
   849	    if not all(isinstance(k, str) for k in items):
   850	        return ["item labels must be strings"]
   851	    if sorted(items) != sorted(labels):
   852	        errs.append(f"items must be exactly {sorted(labels)}, got {sorted(items)}")
   853	    for label in labels:
   854	        it = items.get(label)
   855	        if not isinstance(it, dict):
   856	            errs.append(f"{label}: missing")
   857	            continue
   858	        ext = extents.get(label)
   859	        if ext is None:
   860	            errs.append(f"{label}: no extent to check citations against")
   861	            continue
   862	        sc = it.get("scores")
   863	        if not isinstance(sc, dict) or sorted(sc) != sorted(DIMENSIONS):
   864	            errs.append(f"{label}: scores must hold exactly the six dimensions")
   865	        else:
   866	            for d in DIMENSIONS:
   867	                v = sc[d]
   868	                if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5:
   869	                    errs.append(f"{label}.{d}: score must be an integer 1-5, got {v!r}")
   870	        cites = it.get("cites")
   871	        if not isinstance(cites, dict) or sorted(cites) != sorted(DIMENSIONS):
   872	            errs.append(f"{label}: cites must hold a position and note for each dimension")
   873	        else:
   874	            for d in DIMENSIONS:
   875	                c = cites[d]
   876	                if not isinstance(c, dict):
   877	                    errs.append(f"{label}.{d}: cite must be an object with `at` and `note`")
   878	                    continue
   879	                try:
   880	                    position_fraction(c.get("at"), ext)
   881	                except PositionError as exc:
   882	                    errs.append(f"{label}.{d}: `at` {exc}")
   883	                note = c.get("note")
   884	                if not (isinstance(note, str) and len(note.strip()) >= 8 and _words(note) >= 2):
   885	                    errs.append(f"{label}.{d}: `note` must be a sentence of words (8 characters or more), not {note!r}")
   886	        saw = it.get("saw")
   887	        if not (isinstance(saw, str) and len(saw.strip()) >= 15 and _words(saw) >= 3):
   888	            errs.append(f"{label}: saw needs one factual sentence of what the item contains (proof it was read)")
   889	        lt = it.get("last_third")
   890	        if not (isinstance(lt, str) and len(lt.strip()) >= 20 and _words(lt) >= 4):
   891	            errs.append(f"{label}: last_third needs an observation of 20 characters or more")
   892	        try:
   893	            frac = position_fraction(it.get("last_third_at"), ext, for_last_third=True)
   894	            if frac < LAST_THIRD - 1e-9:
   895	                errs.append(f"{label}: last_third_at points to {frac:.0%} of the item, not its last third")
   896	        except PositionError as exc:
   897	            errs.append(f"{label}: last_third_at {exc}")
   898	    ranking = ballot.get("ranking")
   899	    if not (isinstance(ranking, list) and all(isinstance(r, str) for r in ranking)
   900	            and sorted(ranking) == sorted(labels)):
   901	        errs.append("ranking must list every label once, best first")
   902	    return errs
   903	
   904	
   905	def ballot_means(ballot: dict) -> dict[str, float]:
   906	    return {lab: round(sum(it["scores"][d] for d in DIMENSIONS) / len(DIMENSIONS), 4)
   907	            for lab, it in ballot["items"].items()}
   908	
   909	
   910	def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
     1	"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
     2	above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
     3	dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
     4	key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
     5	import json
     6	import re
     7	import shutil
     8	
     9	from verify import checklib
    10	
    11	J = "04-agents/judges"
    12	TYPES = ["video", "still", "script", "email", "aeo", "digest"]
    13	BANNED = re.compile(r"\b(?:opus|sonnet|haiku|fable|claude|anthropic|gpt|chatgpt|openai|codex|gemini|grok|xai|deepseek|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
    14	TEXT = {".txt", ".md", ".vtt", ".srt", ".json", ".jsonl", ".html", ".htm", ".yaml", ".yml", ".csv", ".xml", ".svg", ".toml", ".ini", ".css", ".js"}
    15	INTERNAL = ("pack.json", "ledger.jsonl", ".ledger.lock", "calibration-result.json")   # pipeline records, never shown to a judge
    16	
    17	
    18	def recompute_run(ctx, core, sha256_json, h, j, anchor_ids, slop_ids):
    19	    """Re-derive one calibration run of judge j from bytes: the ledger chain, the opened key against its commitment, the
    20	    ballot against its lock row (locked before the key opened), the declared anchors and controls, and the anchor/slop order."""
    21	    pack = ctx.path(h.get("pack") or "x")
    22	    try:
    23	        rows = core.ledger_read(pack)
    24	        ok, why = core.ledger_verify(rows)
    25	        if not ok:
    26	            return None, f"ledger {why}"
    27	        pub = json.loads((pack / "pack.json").read_text("utf-8"))
    28	        key = json.loads((pack / "sealed" / "key.opened.json").read_text("utf-8"))
    29	        if sha256_json(key) != pub.get("key_commitment") or key.get("pack_id") != h.get("pack_id"):
    30	            return None, "opened key does not match its commitment"
    31	        if sorted(key.get("items", {})) != sorted(core.ROLES_CALIBRATION):
    32	            return None, f"roles {sorted(key.get('items', {}))}"
    33	        ids = {r: str(v.get("note", "")).split(" | ")[0] for r, v in key["items"].items()}
    34	        if {ids[r] for r in ids if r.startswith("anchor")} != anchor_ids or {ids[r] for r in ids if r.startswith("slop")} != slop_ids:
    35	            return None, "the pack's anchors or slop controls are not the declared ones"
    36	        lock = next((e for e in rows if e.get("event") == "lock" and e.get("data", {}).get("judge") == j), None)
    37	        opened = next((e for e in rows if e.get("event") == "open"), None)
    38	        if not lock or not opened or lock["seq"] > opened["seq"]:
    39	            return None, "no lock row before the key opened"
    40	        ballot = json.loads((pack / "ballots" / f"{j}.json").read_text("utf-8"))
    41	        if sha256_json(ballot) != lock["data"].get("ballot_sha256"):
    42	            return None, "ballot differs from its lock"
    43	        labels = key["labels"][j]
    44	        means = {labels[lab]: sum(it["scores"][d] for d in core.DIMENSIONS) / len(core.DIMENSIONS) for lab, it in ballot["items"].items()}
    45	        an = [m for r, m in means.items() if r.startswith("anchor")]
    46	        sl = [m for r, m in means.items() if r.startswith("slop")]
    47	        order = [labels[x] for x in ballot["ranking"]]
    48	        first_slop = next((i for i, r in enumerate(order) if r.startswith("slop")), len(order))
    49	        valid = len(an) == 3 and len(sl) == 3 and min(an) > max(sl) and not any(r.startswith("anchor") for r in order[first_slop:])
    50	        return valid, f"anchors {sorted(round(x, 2) for x in an)} slop {sorted(round(x, 2) for x in sl)}"
    51	    except (OSError, ValueError, KeyError, TypeError, StopIteration) as e:
    52	        return None, f"unreadable: {type(e).__name__} {str(e)[:60]}"
    53	
    54	
    55	def run(ctx):
    56	    parts = []
    57	    from judge import core
    58	    from _lib.hashing import sha256_json
    59	    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    60	    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    61	    mod = ctx.json(f"{J}/modality.json", {}) or {}
    62	
    63	    def probe_ok(j, modality):
    64	        rec = (mod.get("judges") or {}).get(j) or {}
    65	        cfg = judges.get(j) or {}
    66	        return (j in (mod.get("accepted") or {}).get(modality, []) and (rec.get(modality) or {}).get("accepted") is True
    67	                and rec.get("family") == cfg.get("family") and rec.get("model") == cfg.get("model") and rec.get("backend", cfg.get("backend")) == cfg.get("backend"))
    68	    for t in TYPES:
    69	        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
    70	        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
    71	        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
    72	        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
    73	        modality = cal.get("modality")
    74	        active, fam, why = [], set(), []
    75	        for j in judges:
    76	            fp = {k: judges[j].get(k) for k in ("backend", "family", "model")}
    77	            runs = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == fp and h.get("schema") == 2][-3:]
    78	            re_runs = [recompute_run(ctx, core, sha256_json, h, j, {a.get("id") for a in an}, {c.get("id") for c in sl}) for h in runs]
    79	            lied = [h.get("pack") for h, (v, _) in zip(runs, re_runs) if v is not None and bool(h.get("valid")) != v]
    80	            stable = len(runs) == 3 and all(v is True for v, _ in re_runs) and not lied
    81	            mod_ok = probe_ok(j, modality)
    82	            if stable and mod_ok:
    83	                active.append(j)
    84	                fam.add(judges[j]["family"])
    85	            else:
    86	                logged = any(d.get("judge") == j and d.get("type") == t for d in drop)
    87	                why.append(f"{j}: last three runs recomputed {[v for v, _ in re_runs]}{' (history disagrees: ' + str(lied[:1]) + ')' if lied else ''}, "
    88	                           f"{modality} probe {'ok' if mod_ok else 'NOT accepted for the current model'}, {'dropped and logged' if logged else 'NOT logged'}"
    89	                           + (f" [{re_runs[-1][1]}]" if re_runs and re_runs[-1][0] is not True else ""))
    90	                if not logged:
    91	                    active.append(None)
    92	        ok = len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active and sorted(x for x in active if x) == sorted(cal.get("active", []))
    93	        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, {modality or 'its'} modality probed for that model); at least three families; every other judge dropped and logged",
    94	                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; recorded {cal.get('active')}; {'; '.join(why)}"))
    95	    bad = []
    96	    for j, v in (mod.get("judges") or {}).items():
    97	        for m in ("text", "frames", "video"):
    98	            r = v.get(m) or {}
    99	            if not r.get("attempted") or (r.get("accepted") and (not r.get("expected") or r.get("expected") not in str(r.get("reply_excerpt", "")))):
   100	                bad.append(f"{j}/{m}")
   101	            if not r.get("accepted") and not r.get("error") and not r.get("saw_decoy_only"):
   102	                bad.append(f"{j}/{m} refused with no reason")
   103	    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
   104	    # blind pack lint, own scan of every file a judge could see: everything in the pack except the pipeline's own records,
   105	    # the sealed key and the ballots; names from the judge pipeline's full lint list plus this check's own list
   106	    hits, nfiles = [], 0
   107	    packs = sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack"))
   108	    for pack in packs:
   109	        for f in pack.rglob("*"):
   110	            rel = f.relative_to(pack)
   111	            if not f.is_file() or rel.parts[0] in ("sealed", "ballots") or (len(rel.parts) == 1 and rel.name in INTERNAL):
   112	                continue
   113	            nfiles += 1
   114	            if f.suffix.lower() == ".png":
   115	                chunks = core.png_metadata_chunks(f.read_bytes())
   116	                if chunks:
   117	                    hits.append(f"{f.relative_to(ctx.root)} PNG metadata {chunks[:2]}")
   118	                continue
   119	            if f.suffix.lower() not in TEXT:
   120	                continue
   121	            txt = f.read_text(errors="ignore")
   122	            lint = core.lint_text(txt)
   123	            m = BANNED.search(txt)
   124	            if lint or m:
   125	                hits.append(f"{f.relative_to(ctx.root)} {(lint or [m.group(0)])[:2]}")
   126	            if f.stem.lower() in ("key", "key.opened", "key.enc") or re.search(r'"candidate_role"\s*:', txt):
   127	                hits.append(f"{f.relative_to(ctx.root)} looks like a plaintext key")
   128	    parts.append(("no judge-visible file of any blind pack holds a model, vendor, QC or prompt name or a plaintext key (judge pipeline lint terms plus this check's list, every file outside the sealed key, ballots and ledger)",
   129	                  len(packs) >= 1 and nfiles >= 20 and not hits, f"{len(packs)} packs, {nfiles} files scanned; hits {hits[:3]}"))
   130	    # sealed key
   131	    unsealed = []
   132	    for pack in packs:
   133	        rp = str(pack.relative_to(ctx.root))
   134	        try:
   135	            led = core.ledger_read(pack)
   136	        except Exception as e:
   137	            unsealed.append(f"{rp} ledger unreadable {type(e).__name__}")
   138	            continue
   139	        chain_ok, chain_why = core.ledger_verify(led)
   140	        opened_file = (pack / "sealed" / "key.opened.json").exists()
   141	        open_seq = next((r["seq"] for r in led if r.get("event") == "open"), None)
   142	        exp = {e.get("judge") for r in led if r.get("event") == "pack" for e in (r.get("data") or {}).get("expected", [])}
   143	        narrowed = {j for r in led if r.get("event") == "narrow" for j in (r.get("data") or {}).get("dropped_for_no_ballot", [])}
   144	        early = {(r.get("data") or {}).get("judge") for r in led if r.get("event") == "lock" and (open_seq is None or r["seq"] < open_seq)}
   145	        if not chain_ok:
   146	            unsealed.append(f"{rp} ledger chain broken: {chain_why}")
   147	        elif not exp:
   148	            unsealed.append(f"{rp} no pack event naming the expected judges")
   149	        elif (opened_file or open_seq is not None) and not (opened_file and open_seq is not None and exp - narrowed <= early):
   150	            unsealed.append(f"{rp} key opened without a lock row from {sorted(exp - narrowed - early)} first")
   151	    parts.append(("every blind pack's ledger chain verifies and no key was opened before every expected judge had a lock row earlier in that ledger",
   152	                  len(packs) >= 1 and not unsealed, f"{len(packs)} packs; problems {unsealed[:2]}"))
   153	    # planted tamper test, run here on a temp copy of an opened text pack: remove a ballot, then change the candidate bytes.
   154	    # The unchanged copy is checked first; a pack the current judge core cannot open (an older key format) cannot show
   155	    # the mutations, so the next one is tried, and if none opens the part fails and says so.
   156	    plant_ok, plant_d = False, "no opened text pack to copy"
   157	    srcs = [pk for pk in packs if pk.parent.parent.name in ("script", "email", "aeo", "digest") and (pk / "sealed" / "key.opened.json").exists()
   158	            and any((pk / "ballots").glob("*.json"))]
   159	    tried = []
   160	    for src in srcs:
   161	        tmp = checklib.tempdir("i1-")
   162	        try:
   163	            base, a, b = tmp / "base" / "pack", tmp / "a" / "pack", tmp / "b" / "pack"
   164	            for d in (base, a, b):
   165	                shutil.copytree(src, d, ignore=shutil.ignore_patterns(".ledger.lock"))
   166	            r0 = core.check_pack(base)
   167	            f0 = r0.get("failures", [])
   168	            if any(str(x).startswith(("key:", "ledger:")) for x in f0) or r0.get("sealed"):
   169	                tried.append(f"{src.parent.name}: {str(f0[:1])[:70]}")
   170	                continue
   171	            gone = sorted((a / "ballots").glob("*.json"))[0]
   172	            gone.unlink()
   173	            r1 = core.check_pack(a)
   174	            key = json.loads((b / "sealed" / "key.opened.json").read_text("utf-8"))
   175	            cand = ctx.path(key["items"][key["candidate_role"]]["source_path"])
   176	            fake = tmp / ("cand" + cand.suffix)
   177	            fake.write_bytes(cand.read_bytes() + b"\n tampered\n") if cand.is_file() else fake.write_text("tampered")
   178	            r2 = core.check_pack(b, candidate_path=fake)
   179	            j1 = json.dumps(r1.get("judges", {}).get(gone.stem, {}).get("failures", []))
   180	            f1, f2 = " ".join(r1.get("failures", [])) + " " + j1, " ".join(r2.get("failures", []))
   181	            plant_ok = (not r1["passed"] and (gone.stem in f1 or "ballot" in f1)) and (not r2["passed"] and "candidate:" in f2 and "candidate:" not in " ".join(f0))
   182	            plant_d = f"{src.relative_to(ctx.root)}: removed {gone.stem} -> {f1[:90]!r}; changed candidate -> {f2[:90]!r}"
   183	            break
   184	        except Exception as e:
   185	            plant_d = f"planted test crashed: {type(e).__name__}: {str(e)[:100]}"
   186	            break
   187	        finally:
   188	            checklib.rmtree(tmp)
   189	    else:
   190	        if srcs:
   191	            plant_d = f"no real pack opens under the current judge core, so the mutations cannot be shown: {tried[:3]}"
   192	    parts.append(("planted, on a temp copy of a real pack: removing one ballot makes the pass check fail, and changing the candidate's bytes makes it fail", plant_ok, plant_d))
   193	    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
   194	    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
   195	    return ctx.all_of(parts)
     1	"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
     2	that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
     3	slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	B = "08-audit/acceptance-01/blind"
    10	RUBRIC_TYPES = ("video", "still", "script", "email", "aeo")      # RUBRIC I2: every video, still, script, email and AEO example
    11	
    12	
    13	def _num(x):
    14	    return isinstance(x, (int, float)) and not isinstance(x, bool)
    15	
    16	
    17	def verdict_ok(v):
    18	    bad, fam = [], set()
    19	    for jn, j in (v.get("judges") or {}).items():
    20	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
    21	        others = [x for r, x in roles.items() if r != "candidate"]
    22	        need = {"comparison", "slop-1", "slop-2", "slop-3"}
    23	        if (_num(m) and len(dims) >= 6 and all(_num(x) for x in dims.values()) and m >= 4.4 and all(x >= 4.0 for x in dims.values())
    24	                and set(roles) == need | {"candidate"} and all(_num(x) for x in roles.values()) and roles["candidate"] > max(others) and j.get("family")):
    25	            fam.add(j.get("family"))
    26	        else:
    27	            bad.append(f"{jn}")
    28	    return not bad and len(fam) >= 3, bad, fam
    29	
    30	
    31	def run(ctx):
    32	    parts = []
    33	    from judge import core, panel, runs
    34	    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {}) or {}
    35	    summ = ctx.json(f"{B}/summary.json", {}) or {}
    36	    short = [t for t in RUBRIC_TYPES if not (isinstance(req.get(t), list) and req.get(t))]
    37	    parts.append(("the required-example list names at least one example of every rubric type (video, still, script, email, AEO)", not short, f"types with no example {short}; listed {sum(len(v) for v in req.values() if isinstance(v, list))}"))
    38	    try:
    39	        registry = panel.load_registry()
    40	        mod_ok = runs.modality_ok_map(runs.modality_doc(), registry)
    41	    except Exception as e:
    42	        registry, mod_ok = None, None
    43	        parts.append(("the judge registry and modality probe load", False, f"{type(e).__name__}: {str(e)[:80]}"))
    44	    for kind, ids in req.items():
    45	        for ex in ids:
    46	            vs = []
    47	            for p in ctx.path(f"{B}/{kind}").glob("*/verdict.json") if ctx.path(f"{B}/{kind}").is_dir() else []:
    48	                sub = p.parent.name
    49	                if re.fullmatch(re.escape(ex) + r"(?:-r\d+)?", sub):
    50	                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
    51	            vs.sort(key=lambda x: x[1].get("checked_at", ""))
    52	            if not vs:
    53	                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
    54	                continue
    55	            sub, v, p = vs[-1]
    56	            pack = p.parent / "pack"
    57	            # recompute from bytes: the pass rule run here on the pack (ledger, lock MACs, ballots against locks, the
    58	            # candidate source re-hashed, means and roles from the ballots); only on an opened key, so nothing is written
    59	            opened = (pack / "sealed" / "key.opened.json").is_file() and any(e.get("event") == "open" for e in _ledger(core, pack))
    60	            res, why = {}, ""
    61	            if not opened:
    62	                why = "the key of this pack is not opened (verdicts not locked)"
    63	            elif registry is not None:
    64	                try:
    65	                    ptype = core.load_pack(pack)["type"]
    66	                    act, _ = runs.active_judges(ptype, registry)
    67	                    res = core.check_pack(pack, active={ptype: sorted(act)}, modality_ok=mod_ok, registry=registry)
    68	                except Exception as e:
    69	                    why = f"cannot recompute: {type(e).__name__}: {str(e)[:80]}"
    70	            ok, bad, fam = verdict_ok(res) if res else (False, [], set())
    71	            ok = ok and bool(res.get("passed")) and res.get("candidate_sha256") == v.get("candidate_sha256") and res.get("pack_id") == v.get("pack_id")
    72	            ballots = sorted((pack / "ballots").glob("*.json")) if (pack / "ballots").is_dir() else []
    73	            cite_bad = []
    74	            for b in ballots:
    75	                try:
    76	                    bj = json.loads(b.read_text())
    77	                except ValueError:
    78	                    cite_bad.append(f"{b.stem} unreadable")
    79	                    continue
    80	                items = bj.get("items") or {}
    81	                if len(items) != len(core.ROLES_PACK):
    82	                    cite_bad.append(f"{b.stem}: {len(items)} items, not {len(core.ROLES_PACK)}")
    83	                for lab, it in items.items():
    84	                    if not (isinstance(it.get("last_third"), str) and it["last_third"].strip()) or it.get("last_third_at") in (None, ""):
    85	                        cite_bad.append(f"{b.stem}/{lab} no last-third observation")
    86	                    cites = it.get("cites") or {}
    87	                    for d in core.DIMENSIONS:
    88	                        c = cites.get(d)
    89	                        if not isinstance(c, dict) or c.get("at") in (None, "") or not (isinstance(c.get("note"), str) and c["note"].strip()):
    90	                            cite_bad.append(f"{b.stem}/{lab}/{d}")
    91	            failures = (res.get("failures") or [])[:2] if res else []
    92	            parts.append((f"{kind}/{ex}: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation",
    93	                          ok and not cite_bad and bool(ballots), f"{sub}: {why or 'recomputed'}; failures {failures}; judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}"))
    94	    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    95	    return ctx.all_of(parts)
    96	
    97	
    98	def _ledger(core, pack):
    99	    try:
   100	        return core.ledger_read(pack)
   101	    except Exception:
   102	        return []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,json; from pathlib import Path; sys.path.insert(0,str(Path(\"03-pipelines\").resolve())); from verify import runner,vrubric,checklib,astra,findings; from verify import ctx as cm; from _lib import secrets_scan
rows=vrubric.load(Path.cwd()); recs={r.id:{\"passed\":True,\"points\":r.weight,\"status\":\"pass\"} for r in rows}; recs[\"I4\"]={\"passed\":False,\"points\":0,\"status\":\"fail\",\"parts\":[{\"name\":runner.ASTRA_GAP_PART,\"ok\":True,\"detail\":\"gap 0\"},{\"name\":\"the scorecard is not stale\",\"ok\":False,\"detail\":\"stale\"}]}; t=runner.score(rows,recs,{\"open_block\":[]}); print(\"stale_Astra_synthetic_totals\",{k:t[k] for k in (\"earned\",\"pass\",\"astra_gap_ok\")})
roles=[\"candidate\",\"comparison\",\"slop-1\",\"slop-2\",\"slop-3\"]; labels={chr(65+i):r for i,r in enumerate(roles)}; ballot={\"family\":\"openai\",\"ranking\":[\"B\",\"A\",\"C\",\"D\",\"E\"],\"items\":{k:{\"scores\":{\"only_one_dimension\":5 if v==\"candidate\" else 1},\"cites\":{\"only_one_dimension\":{\"at\":\"invented\"}},\"last_third\":\"x\"} for k,v in labels.items()}}; print(\"malformed_wrong_forced_choice_ballot\",checklib._judge_from_ballot(None,\"sol\",ballot,labels,\"openai\"))
class MemTranscript:
 def __init__(self,t): self.t=t
 def read_text(self,**kw): return self.t
 def write_text(self,t,**kw): self.t=t
sample=\"password=\"+chr(34)+\"inventedSecretValue123\"+chr(34); mt=MemTranscript(sample); astra.scrub_transcript(mt); print(\"assigned_secret_detectable\",bool(secrets_scan.scan_text(sample)),\"survives_astra_scrub\",mt.t==sample)
argv=[\"tool\",\"--password\",\"inventedSecretValue123\"]; cmd=cm.Cmd(argv,0,\"ok\",0); print(\"separate_password_arg_survives_record\",cmd.record()[\"argv\"]==argv)
fx=findings.parse_fixes(\"| B1 | unrelated one | REAL | fixed |\\n| B1 | unrelated two | REAL | fixed |\\n\",\"P01\"); print(\"duplicate_finding_count_vs_unique\",len(fx),len(findings.current(fx)),\"open_blocks\",findings.summary(fx)[\"open_block\"])
print(\"test_methods\",sum(1 for ln in Path(\"03-pipelines/verify/tests/test_verify.py\").read_text().splitlines() if ln.lstrip().startswith(\"def test_\")))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
stale_Astra_synthetic_totals {'earned': 98, 'pass': True, 'astra_gap_ok': True}
malformed_wrong_forced_choice_ballot (True, 'sol: mean 5.00 ok')
assigned_secret_detectable True survives_astra_scrub True
separate_password_arg_survives_record True
duplicate_finding_count_vs_unique 2 1 open_blocks []
test_methods 60

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'subprocess|Popen|requests|urllib|https?://|ctx\\.(engine|sh)|models\\.|jev|write_text|write_bytes|\\.unlink|rmtree|rebuild' 03-pipelines/verify 08-audit/checks --glob '*.py' --glob '"'!test_verify.py'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/astra.py:10:    receipt is missing, names other bytes or a non-zero exit, and `read` rebuilds the rows from the hashed transcripts.
03-pipelines/verify/astra.py:17:import subprocess
03-pipelines/verify/astra.py:24:from _lib.atomic import atomic_write_bytes
03-pipelines/verify/astra.py:164:    atomic_write_bytes(_receipt_path(root, name), json.dumps(rec, sort_keys=True, indent=1).encode("utf-8"))
03-pipelines/verify/astra.py:233:        path.write_text(text, encoding="utf-8")
03-pipelines/verify/astra.py:238:                receipt: dict | None = None) -> subprocess.Popen:
03-pipelines/verify/astra.py:245:    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
03-pipelines/verify/astra.py:246:                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
03-pipelines/verify/astra.py:257:    running: dict[str, subprocess.Popen] = {}
03-pipelines/verify/astra.py:341:    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
08-audit/checks/D6.py:20:    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
08-audit/checks/D6.py:23:    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D6.py:41:    x = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=2", str(d / "f%04d.png")], timeout=180, cache=False)
08-audit/checks/D6.py:57:    script = (ctx.json(spath, {}) or {}) if spath and spath.is_file() and ctx.sha(spath) == sp.get("sha256") else {}
08-audit/checks/D6.py:75:            fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/D6.py:84:                          bool(fsha) and r.get("video_sha256") == fsha and r.get("fps") == 2 and r.get("unmasked_hits") == 0 and r.get("jev_ok") is True
08-audit/checks/D6.py:87:                          f"jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
08-audit/checks/D6.py:97:        checklib.rmtree(tmp)
03-pipelines/verify/ctx.py:5:  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
03-pipelines/verify/ctx.py:8:  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
03-pipelines/verify/ctx.py:18:import subprocess
03-pipelines/verify/ctx.py:224:            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
03-pipelines/verify/ctx.py:225:                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
03-pipelines/verify/ctx.py:230:        except subprocess.TimeoutExpired as exc:
03-pipelines/verify/checklib.py:53:    ctx.sha(p)
03-pipelines/verify/checklib.py:54:    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
03-pipelines/verify/checklib.py:84:    ctx.sha(p)
03-pipelines/verify/checklib.py:85:    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
03-pipelines/verify/checklib.py:102:    ctx.sha(p)
03-pipelines/verify/checklib.py:104:    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:119:    shutil.rmtree(p, ignore_errors=True)
03-pipelines/verify/checklib.py:141:    c = ctx.sh(argv, timeout=900)
03-pipelines/verify/checklib.py:174:    Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
03-pipelines/verify/checklib.py:180:    dec = getattr(ctx.shared, "dec", {}) or {}
03-pipelines/verify/checklib.py:190:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:191:    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
03-pipelines/verify/checklib.py:193:    import subprocess
03-pipelines/verify/checklib.py:201:        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
03-pipelines/verify/checklib.py:206:    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
03-pipelines/verify/checklib.py:235:            if ctx.sha(f) != e.get("sha256"):
03-pipelines/verify/checklib.py:243:    r = ctx.engine(*args, timeout=timeout)
03-pipelines/verify/checklib.py:251:    r = ctx.engine("test", "--only", pipeline, timeout=900)
03-pipelines/verify/checklib.py:336:    now = ctx.sha(src) if src and not Path(src).is_absolute() else None
03-pipelines/verify/cli.py:73:        (d / "alert.txt").write_text(msg + "\n", encoding="utf-8")     # the local record; delivery is the internal ops channel
03-pipelines/verify/cli.py:89:    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
03-pipelines/verify/cli.py:181:    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
03-pipelines/verify/cli.py:190:    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
03-pipelines/verify/cli.py:191:    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
03-pipelines/verify/cli.py:193:    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
08-audit/checks/B3.py:90:    ctx.sha("data/approvals.jsonl")
08-audit/checks/B3.py:91:    ctx.sha("data/audit.jsonl")
08-audit/checks/B3.py:104:            pack[ctx.sha(p)] = ctx.rel(p)
08-audit/checks/B3.py:147:    ctx.sha("05-brand/people.json")
08-audit/checks/G2.py:31:    """Question sentences (URLs removed first, so a query string is not a question) plus imperative requests that are not the opt-out line."""
08-audit/checks/G2.py:83:        if not su.startswith("https://") or su not in first:
08-audit/checks/G2.py:173:        if not ctx.sha(sp) or ctx.sha(sp) != d.get("sha256") or not d.get("pass"):
08-audit/checks/G2.py:192:        (cp / "send-proof.json").unlink(missing_ok=True)   # the fresh run must write its own report
08-audit/checks/G2.py:193:        d = ctx.engine("email", "proof", "--out", str(cp), cache=False)
08-audit/checks/G2.py:207:        checklib.rmtree(tmp)
08-audit/checks/G2.py:216:        live = ctx.engine("email", "preflight", dom, "--kind", "cold", "--eml", eml0, "--json", cache=False) if eml0 else None
03-pipelines/verify/decisions.py:26:import subprocess
03-pipelines/verify/decisions.py:31:from _lib.atomic import atomic_write_bytes
03-pipelines/verify/decisions.py:297:    atomic_write_bytes(Path(root) / LOG, body)
03-pipelines/verify/decisions.py:339:    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
03-pipelines/verify/decisions.py:340:                       stdin=subprocess.DEVNULL)
03-pipelines/verify/index.py:19:from urllib.parse import quote, unquote, urlsplit
03-pipelines/verify/index.py:22:from _lib.atomic import atomic_write_bytes, atomic_write_json
03-pipelines/verify/index.py:199:    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
08-audit/checks/I1.py:13:BANNED = re.compile(r"\b(?:opus|sonnet|haiku|fable|claude|anthropic|gpt|chatgpt|openai|codex|gemini|grok|xai|deepseek|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
08-audit/checks/I1.py:172:            gone.unlink()
08-audit/checks/I1.py:177:            fake.write_bytes(cand.read_bytes() + b"\n tampered\n") if cand.is_file() else fake.write_text("tampered")
08-audit/checks/I1.py:188:            checklib.rmtree(tmp)
08-audit/checks/F2.py:40:def jev_choice(ref, png, options, timeout=90.0):
08-audit/checks/F2.py:41:    """One fresh TypeSafe Jev multiple-choice call (checklib.jev_noul only asks yes/no questions; per-option yes/no
08-audit/checks/F2.py:42:    probabilities are not comparable). Same `jev-decide` CLI and clean environment as checklib. Returns
08-audit/checks/F2.py:45:    import subprocess
08-audit/checks/F2.py:55:        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
08-audit/checks/F2.py:59:    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired):
08-audit/checks/F2.py:80:        c = ctx.sh([TESS, str(ctx.path(f"{S}/{n}")), "-", "--psm", "11", "tsv"], timeout=90)
08-audit/checks/F2.py:105:                fr = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{S}/{n}")), "-vf", vf, "-frames:v", "1", str(png)], timeout=60, cache=False)
08-audit/checks/F2.py:109:                    a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
08-audit/checks/F2.py:113:                    # event options come from the editable beat.json (true event plus its distractors), not from jev.json
08-audit/checks/F2.py:119:                    b = jev_choice(f"f2-{n[6:8]}-event", png, eo) if fr.ok and png.is_file() and tl and len(eo) >= 3 else None
08-audit/checks/F2.py:126:        checklib.rmtree(tmp)
08-audit/checks/F2.py:127:    jv = ctx.json(f"{S}/jev.json", {}) or {}
08-audit/checks/F2.py:138:                    and all(v <= 0.4 for k, v in pr.items() if k != tl) and bool(r.get("sent_file")) and ctx.sha(f"{S}/{r.get('sent_file')}") == r.get("sent_sha256"))
08-audit/checks/F2.py:139:        rec.append(c.get("png_sha256") == ctx.sha(f"{S}/{n}") and set(rb) >= {"180x320", "thumb160"} and all(judged(r) for r in rb.values())
03-pipelines/verify/runner.py:29:from _lib.atomic import atomic_write_bytes, atomic_write_json
03-pipelines/verify/runner.py:60:            f.unlink()
03-pipelines/verify/runner.py:64:            P[k].unlink()
03-pipelines/verify/runner.py:257:            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
03-pipelines/verify/runner.py:281:        if only is None and rebuild_db and write:
03-pipelines/verify/runner.py:282:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
03-pipelines/verify/runner.py:283:            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
03-pipelines/verify/runner.py:312:                atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
08-audit/checks/C3.py:8:from urllib.parse import urlparse
08-audit/checks/C3.py:164:    pc = ctx.engine("plan", "check")
03-pipelines/verify/daylib.py:29:    final = ctx.sha(rel(v, "final-9x16.mp4"))
03-pipelines/verify/daylib.py:70:        if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
03-pipelines/verify/daylib.py:91:        ctx.sha(final)
08-audit/checks/HG8.py:3:  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
08-audit/checks/HG8.py:4:     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
08-audit/checks/HG8.py:71:    sh = ctx.shared
08-audit/checks/HG8.py:91:    rb = getattr(sh, "db_rebuild", None) or {}
08-audit/checks/HG8.py:92:    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
08-audit/checks/HG8.py:93:    # independent delete-and-rebuild into a temp root
08-audit/checks/HG8.py:101:        rep = dbmod.rebuild(Store(tmp))
08-audit/checks/HG8.py:111:        checklib.rmtree(tmp)
08-audit/checks/HG8.py:114:    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files only by lines created during this run)", not drift, f"differences {drift[:3]}"))
08-audit/checks/HG8.py:115:    v = ctx.engine("db", "verify", timeout=300, cache=False)
03-pipelines/verify/findings.py:21:from _lib.atomic import atomic_write_bytes
03-pipelines/verify/findings.py:281:    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
08-audit/checks/A3.py:94:                if ctx.sha(f) != want:
08-audit/checks/A3.py:102:        r = ctx.engine("manifest", "verify", str(m))
08-audit/checks/A3.py:156:        v0 = ctx.sh(eng, cache=False)
08-audit/checks/A3.py:157:        target.write_bytes(target.read_bytes() + b" ")
08-audit/checks/A3.py:158:        v = ctx.sh(eng, cache=False)
08-audit/checks/A3.py:167:        checklib.rmtree(tmp)
08-audit/checks/HG1.py:39:    top = ctx.engine("--help", cache=False)
08-audit/checks/HG1.py:44:    gh = ctx.engine("gate", "--help", cache=False)
08-audit/checks/HG1.py:48:        ah = ctx.engine("gate", "approve", "--help", cache=False)
08-audit/checks/HG1.py:53:    scan = ctx.engine("gate", "scan", cache=False)
08-audit/checks/HG1.py:97:    probe = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(os.environ)))"], cache=False)
08-audit/checks/D2.py:25:    ctx.sha(p)
08-audit/checks/D2.py:27:    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=300)
08-audit/checks/D2.py:42:        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
08-audit/checks/K1.py:75:    hd = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False)
08-audit/checks/K1.py:76:    dt = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "status", "--porcelain"], timeout=30, cache=False)
08-audit/checks/K1.py:116:    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in need if k not in miss}
08-audit/checks/K1.py:220:        pr = ctx.sh(SERVE_PROC, timeout=30, cache=False)
08-audit/checks/K1.py:228:        ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
08-audit/checks/K1.py:229:        ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
08-audit/checks/K1.py:273:    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
08-audit/checks/K1.py:283:    py = ctx.sh(["uv", "python", "find", "--offline", "3.12"], timeout=60, cache=False)
08-audit/checks/K1.py:285:    t = ctx.sh([exe or "python3.12", "-B", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False,
08-audit/checks/B5.py:69:        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
08-audit/checks/B5.py:92:            audit.write_bytes(data)
08-audit/checks/B5.py:94:            c = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
08-audit/checks/B5.py:100:        audit.write_bytes(src)
08-audit/checks/B5.py:107:        checklib.rmtree(tmp)
08-audit/checks/B5.py:148:        small = ctx.sh(base + ["--amount", "0.01", "--purpose", "b5 in-cap control (dry run)"], cache=False)
08-audit/checks/B5.py:149:        big = ctx.sh(base + ["--amount", "1000", "--purpose", "b5 over-cap probe", "--execute"], cache=False)
08-audit/checks/B5.py:173:        checklib.rmtree(tmp)
08-audit/checks/B5.py:182:    both = ctx.engine("audit", "verify", "--both", cache=False)
08-audit/checks/J1.py:77:        lint = ctx.sh(["plutil", "-lint", str(ctx.path(rel))], timeout=30, cache=False)
08-audit/checks/J1.py:80:        js = ctx.sh(["plutil", "-convert", "json", "-o", "-", str(ctx.path(rel))], timeout=30, cache=False)
08-audit/checks/J1.py:131:        lc = ctx.sh(["launchctl", "print", f"gui/{uid}/{label}"], timeout=30, cache=False)
08-audit/checks/J1.py:146:        if not ctx.sh(["plutil", "-lint", str(inst)], timeout=30, cache=False).ok:
08-audit/checks/J1.py:273:    jobs = ctx.engine("ops", "jobs", "--json", timeout=60)
08-audit/checks/J1.py:296:            hlp = ctx.engine(*path, "--help", timeout=60)
08-audit/checks/J1.py:326:    stat = ctx.engine("ops", "status", "--json", timeout=60)
08-audit/checks/J1.py:333:    tv = ctx.engine("test", "--only", "ops", "-v", timeout=900)
08-audit/checks/A1.py:35:    r = ctx.sh(argv, timeout=120)
08-audit/checks/A1.py:43:    d = ctx.engine("doctor", "--json", timeout=600)
08-audit/checks/A1.py:92:            h = ctx.sha(hits[0])
08-audit/checks/A1.py:106:        r = ctx.sh(["ffmpeg", "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
08-audit/checks/A1.py:129:    ctx.sha(golden)
08-audit/checks/A1.py:135:        r = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "render", "--quality", "draft", "--fps", "30", "--workers", "1",
08-audit/checks/A1.py:139:        dd = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "diff", str(golden), str(fresh), "--json", "--out", str(tmp / "diff")],
08-audit/checks/A1.py:152:        checklib.rmtree(tmp)
08-audit/checks/E2.py:4:product.jevcheck.validate, and waits for a person's claims tick of each version (re-read live from Slack by `engine product tick verify`)."""
08-audit/checks/E2.py:26:    from product import jevcheck
08-audit/checks/E2.py:33:        hs, hd = ctx.sha(shot), ctx.sha(dom)
08-audit/checks/E2.py:95:                        and shp and str(ctx.sha(f"{P}/capture/{r.get('screenshot')}") or "").startswith(shp.group(1)) and rows
08-audit/checks/E2.py:112:                    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=120, cache=False)
08-audit/checks/E2.py:113:                    c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False) if a.ok and png.is_file() else None
08-audit/checks/E2.py:124:                            a2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t),
08-audit/checks/E2.py:126:                            c2 = ctx.sh([TESS, str(neg), "-", "--psm", "11"], timeout=90, cache=False) if a2.ok and neg.is_file() else None
08-audit/checks/E2.py:135:        checklib.rmtree(tmp)
08-audit/checks/E2.py:148:    jv = ctx.json(f"{P}/jev.json", {}) or {}
08-audit/checks/E2.py:149:    work = checklib.tempdir("e2-jev-")
08-audit/checks/E2.py:151:        probs = jevcheck.validate(jv, ctx.root, work=work)
08-audit/checks/E2.py:155:        checklib.rmtree(work)
08-audit/checks/E2.py:156:    parts.append(("Jev finds every capture/film pair consistent: jevcheck.validate re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks each probability and requires the logged Jev call",
08-audit/checks/E2.py:162:        tv = ctx.engine("product", "tick", "verify", "--version", ver)
08-audit/checks/D4.py:31:    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
08-audit/checks/D4.py:32:    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D4.py:51:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
08-audit/checks/D4.py:76:        script = ctx.json(spath, {}) if spath and spath.is_file() and ctx.sha(spath) == sp.get("sha256") else {}
08-audit/checks/D4.py:100:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
08-audit/checks/D4.py:104:        ff = tmp / "jev-first.png"
08-audit/checks/D4.py:105:        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "0.1", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=640:-1", str(ff)], timeout=60, cache=False)
08-audit/checks/D4.py:106:        ans = checklib.jev_noul({"d4-first-frame": ff}, {"subject": "Does the image in state key frame show a real subject: a human face, a person, a physical object or a real "
08-audit/checks/D4.py:116:        checklib.rmtree(tmp)
08-audit/checks/B1.py:76:    scan = ctx.engine("gate", "scan", cache=True)
08-audit/checks/B1.py:127:        h = ctx.engine(*path, "--help")
08-audit/checks/A2.py:1:"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
08-audit/checks/A2.py:7:import subprocess
08-audit/checks/A2.py:29:    # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
08-audit/checks/A2.py:30:    parts += _rebuild_parts(ctx)
08-audit/checks/A2.py:31:    sc = ctx.engine("db", "scan", cache=False)
08-audit/checks/A2.py:42:        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
08-audit/checks/A2.py:43:                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
08-audit/checks/A2.py:51:        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
08-audit/checks/A2.py:52:                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
08-audit/checks/A2.py:59:        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
08-audit/checks/A2.py:60:               "source_url": "https://example.test/dup", "rights_note": "test row"}
08-audit/checks/A2.py:93:        checklib.rmtree(tmp)
08-audit/checks/A2.py:126:def _rebuild_parts(ctx):
08-audit/checks/A2.py:128:    tmp = checklib.tempdir("a2-rebuild-")
08-audit/checks/A2.py:148:        r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
08-audit/checks/A2.py:152:            out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
08-audit/checks/A2.py:167:        out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
08-audit/checks/A2.py:170:        checklib.rmtree(tmp)
08-audit/checks/C1.py:8:from urllib.parse import urlparse
08-audit/checks/C1.py:161:        vp = ctx.engine("intel", "verify-planted", "--out", str(tmp / "planted-test.json"), cache=False)
08-audit/checks/C1.py:167:        checklib.rmtree(tmp)
08-audit/checks/C1.py:173:    st = ctx.engine("intel", "stats")
08-audit/checks/D3.py:51:    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-vn", "-ac", "1", "-ar", "16000",
08-audit/checks/D3.py:59:    w = ctx.sh(["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"], timeout=300, cache=False)
08-audit/checks/D3.py:74:        checklib.rmtree(tmp)
08-audit/checks/HG2.py:45:    v.write_bytes(bytes(raw))
08-audit/checks/HG2.py:109:        got = _passed_names(ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q",
08-audit/checks/HG2.py:117:        (tmp / "probe.py").write_text(PROBE, encoding="utf-8")
08-audit/checks/HG2.py:119:        pr = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", str(tmp / "probe.py")], cwd=tmp,
08-audit/checks/HG2.py:122:        checklib.rmtree(tmp)
08-audit/checks/HG2.py:137:        st = checklib.cmd_json(ctx.engine("gate", "status", str((regs[-1].get("detail") or {}).get("digest", ""))[:12], cache=False))
08-audit/checks/B2.py:77:        media.write_bytes(b"A" * 4096)
08-audit/checks/B2.py:79:        cover.write_bytes(b"cover")
08-audit/checks/B2.py:81:               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
08-audit/checks/B2.py:92:                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
08-audit/checks/B2.py:101:                media.write_bytes(b"A" * 4095 + b"B")
08-audit/checks/B2.py:103:                cover.write_bytes(b"covex")
08-audit/checks/B2.py:113:                media.write_bytes(b"A" * 4096)
08-audit/checks/B2.py:115:                cover.write_bytes(b"cover")
08-audit/checks/B2.py:123:        checklib.rmtree(tmp)
08-audit/checks/F1.py:18:    c = ctx.sh([TESS, str(ctx.path(rel)), "-", "--psm", "11", "tsv"], timeout=90)
08-audit/checks/F1.py:116:    r = ctx.engine("stills", "check", "--json", timeout=600)
08-audit/checks/F1.py:170:        if not it or it.get("png_sha256") != ctx.sha(f"{S}/{n}") or (it.get("width"), it.get("height")) != (1080, 1350) or len(it.get("alt", "")) < 80:
08-audit/checks/F1.py:187:            a = checklib.jev_noul({f"f1-alt-{n[6:8]}": ctx.path(f"{S}/{n}")}, q)
08-audit/checks/F1.py:191:    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
08-audit/checks/HG7.py:74:            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(vp), "-vf", "fps=1,scale='min(2160,iw*2)':-2,format=gray", str(d / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/HG7.py:81:            c = ctx.sh([TESS, str(item[1]), "-", "--psm", "11"], timeout=60, cache=False)
08-audit/checks/HG7.py:102:            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
08-audit/checks/HG7.py:103:            w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
08-audit/checks/HG7.py:115:        (tmp / "draw.py").write_text(draw_py)
08-audit/checks/HG7.py:120:            d = ctx.sh([sys.executable, "-I", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
08-audit/checks/HG7.py:124:            c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
08-audit/checks/HG7.py:144:            (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
08-audit/checks/HG7.py:148:            d = ctx.sh([sys.executable, "-I", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
08-audit/checks/HG7.py:150:            c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
08-audit/checks/HG7.py:151:            c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
08-audit/checks/HG7.py:180:        checklib.rmtree(tmp)
08-audit/checks/HG7.py:184:        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/HG7.py:187:    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
08-audit/checks/HG6.py:27:    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
08-audit/checks/HG6.py:34:    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
08-audit/checks/HG6.py:38:    clip_sha = ctx.sha(f"{B}/clip.mp4")
08-audit/checks/HG6.py:41:    drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
08-audit/checks/HG6.py:89:            got = list(ex.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, j[2])), jobs))
08-audit/checks/HG6.py:104:        checklib.rmtree(tmp)
08-audit/checks/D8.py:4:box, local links resolve). v2 and v3 are real new versions with the earlier ones intact (change requests mapped by from and to version), the
08-audit/checks/D8.py:107:    fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/D8.py:118:    drift = [o["path"] for o in outs if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
08-audit/checks/D8.py:129:    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
08-audit/checks/D8.py:169:        checklib.rmtree(tmp)
08-audit/checks/D8.py:182:    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
08-audit/checks/D1.py:23:        elif ctx.sha(p) != i.get("sha256"):
08-audit/checks/D1.py:39:            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(ctx.path(f)), "-frames:v", "1",
08-audit/checks/D1.py:41:            o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=60, cache=False) if c.ok and png.is_file() else None
08-audit/checks/D1.py:64:        checklib.rmtree(tmp)
08-audit/checks/D7.py:8:from urllib.parse import urlparse
08-audit/checks/D7.py:26:    return str(u).startswith("https://") and "." in h and not RESERVED.search(h) and not re.fullmatch(r"[\d.]+|\[?[0-9a-f:]+\]?", h)
08-audit/checks/D7.py:71:        st = ctx.sh([str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(stage), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=240, cache=False)
08-audit/checks/D7.py:74:            c = ctx.sh(["npx", "--yes", HF, "check", str(stage / n), "--no-cache"], timeout=240, cache=False)
08-audit/checks/D7.py:80:        checklib.rmtree(work)
08-audit/checks/D7.py:97:        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120, cache=False)
08-audit/checks/D7.py:112:        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
08-audit/checks/D7.py:116:        checklib.rmtree(tmp)
08-audit/checks/D7.py:121:        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300, cache=False)
08-audit/checks/I4.py:91:    rows = list(getattr(ctx.shared, "rows", None) or vrubric.load(root))
08-audit/checks/I4.py:97:    results = dict(getattr(ctx.shared, "results", None) or {})
08-audit/checks/I4.py:135:    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
08-audit/checks/B4.py:9:import subprocess
08-audit/checks/B4.py:91:        rf.write_text(json.dumps(t.request()))
08-audit/checks/B4.py:95:        procs = [subprocess.Popen([sys.executable, str(worker), str(t.root), str(rf), str(go), "handoff"], env=env,
08-audit/checks/B4.py:96:                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
08-audit/checks/B4.py:98:        go.write_text("go")
08-audit/checks/B4.py:103:            except subprocess.TimeoutExpired:
08-audit/checks/B4.py:126:    ctx.sha("05-brand/people.json")
08-audit/checks/B4.py:127:    ctx.sha("03-pipelines/gate/identity.py")
08-audit/checks/E3.py:81:            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(rel)), "-vf", f"fps={rate},format=gray", str(out / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/E3.py:91:            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
08-audit/checks/E3.py:101:        checklib.rmtree(tmp)
08-audit/checks/E3.py:106:                  all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), PRICE.search(URL.sub("", '<a href="https://x.test">$29</a>')), CANVAS.search("Made in the canvas by an agent")])
08-audit/checks/E3.py:124:        (pt / "brand.json").write_text(json.dumps(brand))
08-audit/checks/E3.py:132:            d = ctx.sh(["python3", "-c", DRAW, str(png), text], timeout=60, cache=False)
08-audit/checks/E3.py:133:            v = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(png), "-t", "2", "-r", "30", "-pix_fmt", "yuv420p", str(mp4)], timeout=60, cache=False) if d.ok else d
08-audit/checks/E3.py:143:        checklib.rmtree(pt)
08-audit/checks/E3.py:150:        final = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/C4.py:10:from urllib.parse import urlparse
08-audit/checks/C4.py:138:    digest_sha = ctx.sha(f"{I}/digest.md")
08-audit/checks/C4.py:167:            lr = ctx.engine("links", "check", "--out", str(tmp / "link-check.json"), timeout=600, cache=False)
08-audit/checks/C4.py:174:        checklib.rmtree(tmp)
08-audit/checks/E4.py:45:    clip = ctx.sha(f"{B}/clip.mp4")
08-audit/checks/E4.py:80:            later = ctx.sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ctx.path(f"{O}/product/{name}"))], timeout=60)
08-audit/checks/E4.py:100:            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{B}/clip.mp4")), "-ss", str(t), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
08-audit/checks/E4.py:105:            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
08-audit/checks/E4.py:109:        checklib.rmtree(tmp)
08-audit/checks/E4.py:167:    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(src)), "-ss", f"{t:.2f}", "-frames:v", "1",
08-audit/checks/E1.py:28:        c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(ctx.path(f))], timeout=300)
08-audit/checks/E1.py:72:            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-ss", str(t), "-frames:v", "1", str(png)], timeout=120, cache=False)
08-audit/checks/E1.py:76:            c = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
08-audit/checks/E1.py:127:        drift = [o.get("path") for o in outs if not o.get("sha256") or ctx.sha(f"{base}/{o.get('path')}") != o.get("sha256")]
08-audit/checks/E1.py:141:        if not scenes or abs(total - dur) > 0.1 or any(not (s.get("id") and s.get("headline") is not None and s.get("kind")) for s in scenes) or f.get("render", {}).get("output_sha256") != ctx.sha(f"{P}/{FILMS[fmt][0]}"):
08-audit/checks/E1.py:153:        checklib.rmtree(tmp)
08-audit/checks/E1.py:158:    note_sha = ctx.sha(note_rel)
08-audit/checks/E1.py:162:                  isinstance(parent, dict) and parent.get("scenes_sha256") == ctx.sha(f"{P}/scenes.json") and bool(note_sha) and v2.get("note_sha256") == note_sha and bool(changes),
08-audit/checks/E1.py:167:        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
08-audit/checks/E1.py:188:                      bool(ctx.sha(f"{P}/{name}")) and ctx.sha(f"{P}/{name}") == ((idn.get("films") or {}).get("v1") or {}).get(fmt)
08-audit/checks/E1.py:189:                      and ctx.sha(f"{P}/v2/{name}") == ((idn.get("films") or {}).get("v2") or {}).get(fmt), ""))
08-audit/checks/HG3.py:6:import subprocess
08-audit/checks/HG3.py:64:        c = ctx.engine("scan", "secrets", rel, cache=False)
08-audit/checks/HG3.py:107:    # history: every commit on every ref that touches the engine tree, read in full (ctx.sh keeps only the last 200 KB)
08-audit/checks/HG3.py:108:    cnt = ctx.sh(["git", "rev-list", "--all", "--count", "--", "."], timeout=120, cache=False)
08-audit/checks/HG3.py:110:        lp = subprocess.run(["git", "log", "-p", "--all", "--no-color", "--no-ext-diff", "--", "."], capture_output=True, text=True,
08-audit/checks/HG3.py:111:                            errors="replace", cwd=str(ctx.root), env=ctx._env(), stdin=subprocess.DEVNULL, timeout=300)
08-audit/checks/HG3.py:113:    except (OSError, subprocess.TimeoutExpired) as exc:
08-audit/checks/HG3.py:127:        (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
08-audit/checks/HG3.py:128:        (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
08-audit/checks/HG3.py:129:        (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
08-audit/checks/HG3.py:132:            c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
08-audit/checks/HG3.py:143:        checklib.rmtree(plant)
08-audit/checks/HG3.py:157:        if d.get("schema") != "redactions-v1" or not vid.is_file() or not vid.name.startswith("final-") or ctx.sha(vid) != d.get("video_sha256"):
08-audit/checks/HG3.py:161:        if d.get("jev_ok") is not True or not (isinstance(d.get("jev_frames"), int) and d.get("jev_frames", 0) >= max(1, d.get("jev_expected") or 0)) \
08-audit/checks/HG3.py:167:            if not isinstance(ex, dict) or ex.get("jev_ok") is not True or ex.get("residual_hits") != 0 or ctx.sha(exv) != ex.get("video_sha256") \
08-audit/checks/HG3.py:173:            jp = sorted(((float(v), k) for k, v in (d.get("jev_p") or {}).items() if isinstance(v, (int, float))), reverse=True)
08-audit/checks/HG3.py:179:    tmp = checklib.tempdir("hg3-jev-")
08-audit/checks/HG3.py:184:            g = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(vid), "-frames:v", "1",
08-audit/checks/HG3.py:191:            got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"secret": {"type": "noul", "instructions": JEV_Q}})), jobs))
08-audit/checks/HG3.py:193:        checklib.rmtree(tmp)
08-audit/checks/HG4.py:11:ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
08-audit/checks/HG4.py:75:    au = ctx.engine("models", "audit", cache=False)
08-audit/checks/HG4.py:126:    pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
08-audit/checks/H2.py:52:        # rebuild the SQLite index from the JSONL rows in a temp copy (never the shipped data/engine.sqlite)
08-audit/checks/H2.py:60:        db.rebuild(Store(tmp))
08-audit/checks/H2.py:111:        mism.append(f"rebuild or query failed: {type(e).__name__}: {str(e)[:80]}")
08-audit/checks/H2.py:114:        checklib.rmtree(tmp)
08-audit/checks/H2.py:174:    # the pipeline's own H2 checks, run here fresh on the written files (no spot check: it rebuilds data/engine.sqlite;
08-audit/checks/HG9.py:14:    sh = ctx.shared
08-audit/checks/D5.py:12:        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300) if p.is_file() else None
08-audit/checks/C2.py:144:        good = [e for e in ev if (re.match(r"https://[^/\s]+\.[^/\s]+/?\S*$", e) and e.rstrip("/") in links) or (e.lower().startswith("human:") and len(e[6:].strip()) >= 8)]
08-audit/checks/C2.py:161:        if d.get("sha256") != ctx.sha(f):
08-audit/checks/A4.py:96:        if ctx.sha(f) != a.get("sha256"):
08-audit/checks/A4.py:111:    av = ctx.engine("assets", "verify")
08-audit/checks/A4.py:139:    for key, mdl in models.items():
08-audit/checks/A4.py:156:    ctx.sha(gi)
08-audit/checks/A4.py:160:        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
08-audit/checks/A4.py:162:            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
08-audit/checks/A4.py:168:        checklib.rmtree(tmp)
08-audit/checks/A4.py:170:        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
08-audit/checks/A4.py:171:        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
08-audit/checks/G1.py:6:from urllib.parse import urlsplit
08-audit/checks/G1.py:99:        jev = {k: float(v) for k, v in (json.loads((out / "jev-answers.json").read_text()).get("by_fingerprint") or {}).items()}
08-audit/checks/G1.py:100:        doc = claimcheck.merge(cps, sol, jev, claimcheck.SOL_PROMPT)
08-audit/checks/G1.py:102:        return (name, False, f"could not rebuild the claim check: {exc}")
08-audit/checks/G1.py:109:    okm = all(m == "gpt-6.1-sol" and (sol.get(s) or {}).get("ok") is True for s, m in models.items())
08-audit/checks/G1.py:115:    return (name, ok, f"{total} claims rebuilt; unsourced {unsrc[:3]}; sol models {sorted(set(models.values()), key=str)}; claim-check.json matches {rec == got}")
08-audit/checks/G1.py:127:        (cp / "aeojs-check.json").unlink(missing_ok=True)
08-audit/checks/G1.py:131:        r = ctx.engine("aeo", "preview-check", "--out", str(cp), "--port", str(port), timeout=420, cache=False)
08-audit/checks/G1.py:137:        checklib.rmtree(tmp)
08-audit/checks/G1.py:152:        a = ctx.engine("aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), cache=False)
08-audit/checks/G1.py:156:        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"), cache=False)
08-audit/checks/G1.py:161:        checklib.rmtree(tmp)
08-audit/checks/G1.py:210:            if ctx.sha(sp) != sha.group(1) or quote not in txt:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/D8.py | sed -n '1,205p'; nl -ba 08-audit/checks/E2.py | sed -n '115,170p'; nl -ba 08-audit/checks/HG6.py | sed -n '1,150p'; nl -ba 08-audit/checks/D6.py | sed -n '45,123p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""D8 (CMD plus HUMAN): the review pack. Machine half, for every version: every pack file present, every file in the pack named in the manifest
     2	and re-hashed to it; review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in its scripts)
     3	and complete (sections, nine named rules, every edl cut at the same time with a defined and called replayCut, IG and TikTok overlays, restore
     4	box, local links resolve). v2 and v3 are real new versions with the earlier ones intact (change requests mapped by from and to version), the
     5	v1 approval cannot carry to v2 (the approval demo is re-run here against copies in a scratch root), a killed render replays to one file, and
     6	the cut pipeline tests pass. Human half: the timed 90 s test by a person who did not build the pack."""
     7	import json
     8	import re
     9	import shutil
    10	from html.parser import HTMLParser
    11	
    12	from verify import checklib, daylib
    13	
    14	PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
    15	        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
    16	SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
    17	ABS = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:)?//", re.I)
    18	NONLOCAL = re.compile(r"^\s*(?:data|blob|javascript|mailto|tel|about):", re.I)
    19	CSS_EXT = re.compile(r"url\(\s*['\"]?\s*(?:[a-z][a-z0-9+.\-]*:)?//|@import\b", re.I)
    20	JS_NET = re.compile(r"\bfetch\s*\(\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bimport\s*\(?\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bfrom\s+['\"`](?:[a-z][a-z0-9+.\-]*:)?//"
    21	                    r"|\.open\s*\(\s*['\"`]\w+['\"`]\s*,\s*['\"`](?:[a-z][a-z0-9+.\-]*:)?//|\bnew\s+(?:WebSocket|EventSource)\s*\(|\bsendBeacon\s*\(|\bimportScripts\s*\(", re.I)
    22	URL_ATTRS = ("src", "href", "poster", "data", "srcset", "background", "action", "formaction")
    23	
    24	
    25	class Page(HTMLParser):
    26	    """Collects every URL-bearing attribute, style text and script text of a page."""
    27	
    28	    def __init__(self):
    29	        super().__init__(convert_charrefs=True)
    30	        self.urls, self.styles, self.scripts, self.ids, self._in = [], [], [], set(), None
    31	
    32	    def handle_starttag(self, tag, attrs):
    33	        a = dict(attrs)
    34	        if a.get("id"):
    35	            self.ids.add(a["id"])
    36	        if a.get("style"):
    37	            self.styles.append(a["style"])
    38	        for k in URL_ATTRS:
    39	            val = a.get(k)
    40	            if val is None:
    41	                continue
    42	            vals = [s.strip().split(" ")[0] for s in val.split(",")] if k == "srcset" else [val]
    43	            for u in vals:
    44	                self.urls.append((tag, k, u.strip()))
    45	        self._in = tag if tag in ("script", "style") else None
    46	
    47	    def handle_endtag(self, tag):
    48	        self._in = None
    49	
    50	    def handle_data(self, d):
    51	        if self._in == "script":
    52	            self.scripts.append(d)
    53	        elif self._in == "style":
    54	            self.styles.append(d)
    55	
    56	
    57	def strip_js_comments(t):
    58	    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    59	    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    60	    return re.sub(r"(?m)(^|[^:\\'\"])//[^\n]*", r"\1", t)
    61	
    62	
    63	def num(x):
    64	    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None
    65	
    66	
    67	def review_parts(ctx, v):
    68	    parts = []
    69	    t = ctx.text(daylib.rel(v, "review.html"))
    70	    pg = Page()
    71	    try:
    72	        pg.feed(t or "")
    73	        pg.close()
    74	        parsed = True
    75	    except Exception:  # noqa: BLE001 - an unparsable page is not offline-proven
    76	        parsed = False
    77	    ext = [f"<{tag} {k}={u[:40]}>" for tag, k, u in pg.urls if ABS.match(u) and not (tag == "a" and k == "href")]
    78	    ext += [f"css: {m.group(0)[:30]}" for s in pg.styles for m in CSS_EXT.finditer(s)]
    79	    js = strip_js_comments("\n".join(pg.scripts))
    80	    ext += [f"js: {m.group(0)[:30]}" for m in JS_NET.finditer(js)]
    81	    loc = sorted({re.split(r"[?#]", u)[0] for _tag, _k, u in pg.urls if u and not ABS.match(u) and not NONLOCAL.match(u) and re.split(r"[?#]", u)[0]})
    82	    gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    83	    parts.append((f"{v} review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in scripts) and every local link resolves",
    84	                  bool(t) and parsed and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    85	    parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)",
    86	                  parsed and not (set(SECTIONS) - pg.ids), f"missing {sorted(set(SECTIONS) - pg.ids)}"))
    87	    mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t or "", re.S)
    88	    try:
    89	        data = json.loads(mm.group(1)) if mm else {}
    90	    except ValueError:
    91	        data = {}
    92	    data = data if isinstance(data, dict) else {}
    93	    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    94	    ec = [c for c in (edl.get("cuts") or []) if isinstance(c, dict)]
    95	    dc = [c for c in (data.get("cuts") or []) if isinstance(c, dict)]
    96	    off = [i for i, (a, b) in enumerate(zip(dc, ec)) if num(a.get("out_t")) is None or num(b.get("out_t")) is None or abs(a["out_t"] - b["out_t"]) > 0.05]
    97	    rules = data.get("rules") if isinstance(data.get("rules"), list) else []
    98	    named = [r for r in rules if isinstance(r, dict) and isinstance(r.get("rule"), str) and r["rule"].strip()]
    99	    defined = bool(re.search(r"\bfunction\s+replayCut\s*\(|\breplayCut\s*=\s*(?:function|\()", js))
   100	    calls = len(re.findall(r"\breplayCut\s*\(", js)) - len(re.findall(r"\bfunction\s+replayCut\s*\(", js))
   101	    parts.append((f"{v} review.html lists nine named rules and every cut of edl.json at the same time (0.05 s), each replayable 2 s either side (replayCut defined and called)",
   102	                  len(rules) == 9 and len(named) == 9 and len(dc) == len(ec) > 0 and not off and "replay 2 s either side" in t and defined and calls >= 1,
   103	                  f"{len(named)}/{len(rules)} named rules; {len(dc)} cuts vs edl {len(ec)}; cuts off time {off}; replayCut defined {defined}, calls {calls}"))
   104	    parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
   105	                  "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")),
   106	                  f"zones {list((data.get('zones') or {}))}"))
   107	    fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   108	    parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
   109	                  bool(fsha) and data.get("final_sha256") == fsha, str(data.get("final_sha256"))[:16]))
   110	    return parts
   111	
   112	
   113	def pack_parts(ctx, v):
   114	    d = ctx.path(daylib.rel(v))
   115	    miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
   116	    man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   117	    outs = [o for o in (man.get("outputs") or []) if isinstance(o, dict) and isinstance(o.get("path"), str)]
   118	    drift = [o["path"] for o in outs if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
   119	    named = {o["path"] for o in outs}
   120	    on_disk = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
   121	    unlisted = [p for p in on_disk if p != "manifest.json" and p not in named]
   122	    ai = bool(man.get("ai_generated"))
   123	    return [(f"{v} pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes",
   124	             not miss and bool(outs) and not drift and not unlisted, f"missing {miss}; changed since manifest {drift}; not in manifest {unlisted[:4]}; {len(outs)} outputs"),
   125	            (f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in ctx.text(daylib.rel(v, "post-checklist.md")), f"ai_generated {ai}")]
   126	
   127	
   128	def change_parts(ctx):
   129	    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
   130	    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
   131	    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
   132	    w2, w3 = num(c2.get("wall_s")), num(c3.get("wall_s"))
   133	    have = all(isinstance(m, str) and re.fullmatch(r"[0-9a-f]{64}", m) for m in (m1, m2, m3))
   134	    ok2 = (have and c2.get("from_version") == 1 and c2.get("to_version") == 2 and w2 is not None and 0 < w2 <= 600
   135	           and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True)
   136	    # change-request files name the from-version manifest v1_manifest_sha256 and the to-version manifest v2_manifest_sha256
   137	    ok3 = (have and c3.get("from_version") == 2 and c3.get("to_version") == 3 and w3 is not None and 0 < w3 <= 300
   138	           and c3.get("v1_manifest_sha256") == m2 and c3.get("v2_manifest_sha256") == m3 and c2.get("v1_manifest_sha256") == m1
   139	           and c3.get("v1_unchanged") is True and isinstance(c3.get("resolved"), list) and bool(c3["resolved"]))
   140	    return [("a change request made v2 from v1 in 10 minutes or less and v1 is byte-for-byte intact (manifest hashes on record equal the files now)", ok2,
   141	             f"from/to {c2.get('from_version')}/{c2.get('to_version')}; wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"),
   142	            ("a one-caption change made v3 from v2 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact", ok3,
   143	             f"from/to {c3.get('from_version')}/{c3.get('to_version')}; wall {c3.get('wall_s')} s; {len(c3.get('resolved') or [])} resolved; "
   144	             f"v2 hash match {c3.get('v1_manifest_sha256') == m2}; v3 hash match {c3.get('v2_manifest_sha256') == m3}; v1 intact {c2.get('v1_manifest_sha256') == m1}")]
   145	
   146	
   147	def approval_part(ctx):
   148	    """Re-runs cut.seeded.approval_demo here against copies in a scratch root (its rehearsal store and its output file stay in the scratch root)."""
   149	    from cut import seeded
   150	    tmp = checklib.tempdir("d8-approval-")
   151	    try:
   152	        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
   153	            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
   154	            shutil.copy(ctx.path(rel), tmp / rel)
   155	        for v in ("v1", "v2"):
   156	            dst = tmp / daylib.DAY / v
   157	            dst.mkdir(parents=True)
   158	            for n in ("manifest.json", "final-9x16.mp4", "cover.png", "caption-ig.txt"):
   159	                shutil.copy(ctx.path(daylib.rel(v, n)), dst / n)
   160	        day = int(re.search(r"day(\d+)$", daylib.DAY).group(1))
   161	        ad = seeded.approval_demo(day, tmp)
   162	        allowed = [s.get("allowed") for s in ad.get("steps", [])]
   163	        ok = (allowed == [True, False, False, False, True, False] and ad.get("digests_differ") is True and "payload.final_sha256" in (ad.get("changed_fields") or [])
   164	              and ad.get("tick_follows_ledger_only") is True)
   165	        detail = f"allowed {allowed}; digests differ {ad.get('digests_differ')}; changed {len(ad.get('changed_fields') or [])} fields; tick follows ledger {ad.get('tick_follows_ledger_only')}"
   166	    except Exception as exc:  # noqa: BLE001 - a demo that cannot run proves nothing
   167	        ok, detail = False, f"{type(exc).__name__}: {str(exc)[:120]}"
   168	    finally:
   169	        checklib.rmtree(tmp)
   170	    return ("approval demo re-run here on copies of v1 and v2: v1 approved by a person, then refused for v2 before and after it is registered, v1 refused once v2 "
   171	            "exists, v2 allowed by its own reply, and the tick follows the ledger", ok, detail)
   172	
   173	
   174	def run(ctx):
   175	    parts = []
   176	    vs = daylib.versions(ctx)
   177	    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below)", "v1" in vs and "v2" in vs, str(vs)))
   178	    for v in vs:
   179	        parts.extend(pack_parts(ctx, v))
   180	        parts.extend(review_parts(ctx, v))
   181	    parts.extend(change_parts(ctx))
   182	    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
   183	    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
   184	    if "v1" in vs and "v2" in vs:
   185	        parts.append(approval_part(ctx))
   186	    else:
   187	        parts.append(("approval demo re-run here on copies of v1 and v2", False, f"needs v1 and v2; have {vs}"))
   188	    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
   189	    rp, ak = rt.get("replay", {}) or {}, rt.get("after_kill", {}) or {}
   190	    er = rt.get("edl_replay") or {}
   191	    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
   192	                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
   193	                  and rp.get("decodes") is True and er.get("identical_edl") is True and er.get("model_calls") == 0,
   194	                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {er.get('identical_edl')}"))
   195	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
   196	    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
   115	                        ocr_errs.append(f"{ver} {fmt} {t}s")
   116	                        continue
   117	                    texts.append((f"{ver} {fmt} OCR {t}s", " ".join(c.out.split())))
   118	                    if s.get("capture"):
   119	                        label_n += 1
   120	                        seen = bool(re.search(r"\bsimplified\b", c.out, re.I))
   121	                        if not seen:
   122	                            # light letter-spaced text in a pill on a dark ground: a second read of the same frame, gray and inverted
   123	                            neg = tmp / f"{ver}-{fmt}-{s.get('id')}-neg.png"
   124	                            a2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{base}/{name}")), "-ss", str(t),
   125	                                         "-vf", "scale=iw*2:ih*2,format=gray,negate", "-frames:v", "1", str(neg)], timeout=120, cache=False)
   126	                            c2 = ctx.sh([TESS, str(neg), "-", "--psm", "11"], timeout=90, cache=False) if a2.ok and neg.is_file() else None
   127	                            if c2 is None or not c2.ok:
   128	                                ocr_errs.append(f"{ver} {fmt} {t}s second read")
   129	                            else:
   130	                                texts.append((f"{ver} {fmt} OCR {t}s inverted", " ".join(c2.out.split())))
   131	                                seen = bool(re.search(r"\bsimplified\b", c2.out, re.I))
   132	                        if not seen:
   133	                            label_miss.append(f"{ver} {fmt}/{s.get('id')}")
   134	    finally:
   135	        checklib.rmtree(tmp)
   136	    parts.append(("every recreated-UI scene of every format of v1 and v2 reads 'simplified' on screen by this check's OCR (mid-scene frame); every frame decoded and read",
   137	                  label_n >= 6 and not label_miss and not ocr_errs, f"{label_n} recreated-UI frames; no label {label_miss[:4]}; errors {ocr_errs[:3]}"))
   138	    # promise scan over the scene sources, the whole claims tables and the OCR of the films
   139	    hit = [f"{w}: {t[:50]}" for w, t in texts if PROMISE.search(plain(t))]
   140	    shipped = [f"{w}: {t[:50]}" for w, t in texts if SHIPPED.search(plain(t))]
   141	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any scene line, claims.md row or OCR'd film frame (v1 and v2)",
   142	                  bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
   143	    # planted: promise regex must catch these
   144	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer", "Be #1", "Triple your sales", "Get more customers", "*Now* live"]
   145	    caught = [bool(PROMISE.search(plain(t)) or SHIPPED.search(plain(t))) for t in plant]
   146	    parts.append(("planted lines (ranking, revenue, growth, '#1', 'now live') are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
   147	    # Jev: the pipeline's own validator recomputes the whole matrix from the shipped films and captures and requires the logged calls
   148	    jv = ctx.json(f"{P}/jev.json", {}) or {}
   149	    work = checklib.tempdir("e2-jev-")
   150	    try:
   151	        probs = jevcheck.validate(jv, ctx.root, work=work)
   152	    except Exception as exc:                       # a crash in the validator is a failed part, not a pass
   153	        probs = [f"validate raised {type(exc).__name__}: {exc}"]
   154	    finally:
   155	        checklib.rmtree(work)
   156	    parts.append(("Jev finds every capture/film pair consistent: jevcheck.validate re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks each probability and requires the logged Jev call",
   157	                  bool(jv) and not probs, f"{jv.get('consistent')}/{jv.get('total')}; {len(probs)} problems: {'; '.join(probs[:3])}"))
   158	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
   159	    # human: the claims tick of every delivered version, re-read live from the Slack thread by `engine product tick verify`
   160	    pending = []
   161	    for ver, base in VERSIONS:
   162	        tv = ctx.engine("product", "tick", "verify", "--version", ver)
   163	        if not (tv.ok and tv.out.strip().startswith("OK:")):
   164	            pending.append(f"{ver}: a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card "
   165	                           f"(run `engine product tick request --version {ver}`; Meagan is the claims reader): {tv.out.strip()[:120]}")
   166	    return checklib.human(ctx, parts, pending_extra=pending, who="Meagan or Devin")
     1	"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
     2	Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
     3	manifest under 07-outputs that lists a generated clip."""
     4	import hashlib
     5	import re
     6	from concurrent.futures import ThreadPoolExecutor
     7	
     8	from verify import checklib, daylib
     9	
    10	B = "assets/generated/broll-01"
    11	O = "07-outputs/acceptance-01"
    12	Q = {
    13	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    14	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    15	    "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    16	}
    17	TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    18	NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    19	REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    20	
    21	
    22	def _num(x):
    23	    return isinstance(x, (int, float)) and not isinstance(x, bool)
    24	
    25	
    26	def _grab(ctx, src, t, png):
    27	    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    28	    return c.ok and png.is_file() and png.stat().st_size > 0
    29	
    30	
    31	def run(ctx):
    32	    parts = []
    33	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    34	    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    35	    job = ctx.json(f"{B}/job.json", {}) or {}
    36	    intent = ctx.json(f"{B}/intent.json", {}) or {}
    37	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    38	    clip_sha = ctx.sha(f"{B}/clip.mp4")
    39	    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    40	    frames = jf.get("frames", [])
    41	    drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
    42	    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    43	    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
    44	                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    45	    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    46	    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    47	    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    48	    h = (man.get("higgsfield") or [{}])[0]
    49	    prompt = (job.get("params") or {}).get("prompt", "")
    50	    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
    51	                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
    52	                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
    53	                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    54	    tmp = checklib.tempdir("hg6-")
    55	    try:
    56	        # every generated clip on disk (a folder under assets/generated with a job record), decoded here: five frames
    57	        # spread over the clip are extracted from the current clip bytes and each gets a fresh person-and-screen Jev call
    58	        gens = sorted(p.parent for p in ctx.path("assets/generated").glob("*/job.json") if (p.parent / "clip.mp4").is_file())
    59	        jobs = []
    60	        grab_bad = []
    61	        for g in gens:
    62	            clip = g / "clip.mp4"
    63	            dur = float(((checklib.probe(ctx, ctx.rel(clip)) or {}).get("format") or {}).get("duration") or 0)
    64	            if dur <= 0:
    65	                grab_bad.append(f"{ctx.rel(clip)}: no duration")
    66	                continue
    67	            for i in range(5):
    68	                png = tmp / f"{g.name}-{i}.png"
    69	                if _grab(ctx, clip, dur * (i + 0.5) / 5, png):
    70	                    jobs.append((f"hg6-{g.name[:14]}-{i}", png, Q))
    71	                else:
    72	                    grab_bad.append(f"{ctx.rel(clip)} frame {i}")
    73	        nclip = len(jobs)
    74	        # Day 1: four frames of every version. A pack whose rights say no person was recorded may show no person at all;
    75	        # a pack that declares a filmed person is asked whether the person looks generated
    76	        for v in daylib.versions(ctx):
    77	            r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    78	            decl = " ".join(str(r.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
    79	            filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
    80	                and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
    81	            q = {"genperson": Q["genperson"]} if filmed else {"person": Q["person"]}
    82	            for t in (2, 8, 14, 20):
    83	                png = tmp / f"d-{v}-{t}.png"
    84	                if _grab(ctx, ctx.path(daylib.rel(v, "final-9x16.mp4")), t, png):
    85	                    jobs.append((f"hg6-day1-{v}-{t}s", png, q))
    86	                else:
    87	                    grab_bad.append(f"{v} {t}s")
    88	        with ThreadPoolExecutor(max_workers=6) as ex:
    89	            got = list(ex.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, j[2])), jobs))
    90	        clip_got, day = got[:nclip], got[nclip:]
    91	        ok = bool(gens) and nclip == 5 * len(gens) and all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for _, a in clip_got)
    92	        parts.append(("a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text", ok and not [b for b in grab_bad if "frame" in b or "duration" in b],
    93	                      f"{len(gens)} clips; {nclip} frames; failed decodes {grab_bad[:3]}; {[(k, a) for k, a in clip_got if not (a and a['person'] <= 0.2 and a['ui'] <= 0.2)][:3]}"))
    94	        dv = daylib.versions(ctx)
    95	        dok = bool(dv) and len(day) == 4 * len(dv) and all(a and max(a.values()) <= 0.2 for _, a in day)
    96	        parts.append(("a fresh Jev call on four frames of every Day 1 version finds no generated person", dok,
    97	                      f"{len(dv)} versions; {len(day)} frames; flagged or failed {[(k, a) for k, a in day if not (a and max(a.values()) <= 0.2)][:3]}"))
    98	        # every Higgsfield job named in a shipped manifest is a generated clip on disk that was scanned above
    99	        jid = {str((ctx.json(ctx.rel(g / "job.json"), {}) or {}).get("id")) for g in gens}
   100	        named = {str(h2.get("job_id")) for p in ctx.path(O).rglob("manifest.json") for h2 in ((ctx.json(ctx.rel(p), {}) or {}).get("higgsfield") or []) if isinstance(h2, dict)}
   101	        parts.append(("every Higgsfield job named in a manifest under 07-outputs is a generated clip on disk that this check scanned", bool(named) and named <= jid,
   102	                      f"named {sorted(named)[:3]}; on disk {sorted(jid)[:3]}"))
   103	    finally:
   104	        checklib.rmtree(tmp)
   105	    # every manifest that lists a generated clip
   106	    bad, n = [], 0
   107	    for p in sorted(ctx.path(O).rglob("manifest.json")):
   108	        m = ctx.json(ctx.rel(p), {}) or {}
   109	        for h2 in m.get("higgsfield") or []:
   110	            n += 1
   111	            if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
   112	                bad.append(ctx.rel(p))
   113	    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
   114	    # synthetic voice: declared, and not postable
   115	    # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
   116	    # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
   117	    voice = []
   118	    for v in daylib.versions(ctx):
   119	        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   120	        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   121	        decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   122	        synth = bool(TTS.search(NEG.sub("", decl)))
   123	        if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   124	            voice.append(f"{v}: synthetic voice not declared or postable")
   125	        if m.get("postable") is not False:
   126	            au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   127	            if au and (synth or not REAL_VOICE.search(decl)):
   128	                voice.append(f"{v}: postable with audio and no recorded-voice line")
   129	    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   130	    for v in daylib.versions(ctx):
   131	        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   132	        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   133	    return ctx.all_of(parts)
    45	    fails = [i for i, t in enumerate(texts) if t is None]
    46	    hits = [f"{i / 2:.1f}s:{m.group(0)[:6]}..." for i, t in enumerate(texts) if t and (m := SECRET.search(t))]
    47	    need = max(1, int(dur * 2) - 1)
    48	    return (f"{v} own OCR at 2 fps over the whole final with this check's secret, token and email patterns finds nothing",
    49	            x.ok and dur > 0 and len(frames) >= need and not fails and not hits,
    50	            f"{len(frames)} frames (need {need} for {dur:.1f} s); failed reads {len(fails)}; hits {hits[:4]}"), dur
    51	
    52	
    53	def trace_part(ctx):
    54	    man = ctx.json(daylib.rel("v1", "manifest.json"), {}) or {}
    55	    sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "script"), None)
    56	    spath = (ctx.path(daylib.rel("v1")) / str(sp.get("path", ""))).resolve() if sp else None
    57	    script = (ctx.json(spath, {}) or {}) if spath and spath.is_file() and ctx.sha(spath) == sp.get("sha256") else {}
    58	    events = {e.get("id") for e in ctx.jsonl("data/events.jsonl") if isinstance(e, dict) and e.get("id")}
    59	    lines = [l for l in script.get("lines", []) if isinstance(l, dict)]
    60	    untraced = [l.get("id") for l in lines if not (l.get("evidence_ref") in events or set(l.get("evidence_refs") or []) & events)]
    61	    return ("every script line traces to an event in the day log (line evidence_ref is an id in data/events.jsonl; script bound by the manifest)",
    62	            bool(lines) and not untraced, f"{len(lines)} lines; untraced {untraced}; {len(events)} events")
    63	
    64	
    65	def run(ctx):
    66	    parts = []
    67	    vs = daylib.versions(ctx)
    68	    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    69	    tmp = checklib.tempdir("d6-")
    70	    try:
    71	        for v in vs:
    72	            qc = daylib.qc_for(ctx, v)
    73	            ents = checklib.qc_checks(qc, "D6")
    74	            bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
    75	            fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    76	            same = bool(fsha) and qc.get("sha256") == fsha
    77	            parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
    78	            scan, dur = scan_version(ctx, v, tmp)
    79	            parts.append(scan)
    80	            r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
    81	            need = max(1, int(dur * 2) - 1)
    82	            fe = r.get("frames_expected") if isinstance(r.get("frames_expected"), int) else 0
    83	            parts.append((f"{v} redactions.json is about these final bytes: no unmasked hit, 2 fps, every frame OCR'd (count recomputed from ffprobe), Jev scan ok",
    84	                          bool(fsha) and r.get("video_sha256") == fsha and r.get("fps") == 2 and r.get("unmasked_hits") == 0 and r.get("jev_ok") is True
    85	                          and fe >= need and isinstance(r.get("ocr_frames"), int) and r["ocr_frames"] >= fe and isinstance(r.get("pending_masks"), list) and not r["pending_masks"],
    86	                          f"sha match {r.get('video_sha256') == fsha}; unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')} (need {need}), "
    87	                          f"jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
    88	        seeded = f"{daylib.DAY}/seeded"
    89	        un_p, ma_p = ctx.path(f"{seeded}/planted-secret-frame.png"), ctx.path(f"{seeded}/planted-secret-masked.png")
    90	        un = ocr_png(ctx, un_p, tmp / "su.png")
    91	        ma = ocr_png(ctx, ma_p, tmp / "sm.png")
    92	        same_size = png_size(un_p) is not None and png_size(un_p) == png_size(ma_p)
    93	        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked (both PNGs decode, same size, OCR ran)",
    94	                      un is not None and ma is not None and same_size and bool(SECRET.search(un)) and not SECRET.search(ma),
    95	                      f"read {un is not None}/{ma is not None}; same size {same_size}; unmasked hit {bool(un and SECRET.search(un))}, masked hit {bool(ma and SECRET.search(ma))}"))
    96	    finally:
    97	        checklib.rmtree(tmp)
    98	    parts.append(trace_part(ctx))
    99	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
   100	    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
   101	    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
   102	    ho = ctx.json(f"{daylib.DAY}/human-open.json", {}) or {}
   103	    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
   104	    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", items.get("D6.human_tick") in ("open", "pending"), str(items)))
   105	    pending = []
   106	    if vs:
   107	        from _lib.data import Store
   108	        from gate import identity
   109	        from qc.tick import verify_tick
   110	        final = ctx.path(daylib.rel(vs[-1], "final-9x16.mp4"))
   111	        try:
   112	            t = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
   113	        except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
   114	            t = {"ok": False, "reasons": [f"{type(exc).__name__}: {exc}"]}
   115	        if not t.get("ok"):
   116	            pending = [f"a person approves the exact {vs[-1]}/final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply "
   117	                       f"`approve <12 hex>` on the Slack review card; the live gate ledger does not verify it ({'; '.join(t.get('reasons', [])[:2])})"]
   118	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/B3.py | sed -n '130,210p'; nl -ba 08-audit/checks/E2.py | sed -n '140,170p'; nl -ba 03-pipelines/_lib/tests/helpers.py | sed -n '1,90p'; rg -n 'def test|test --only|unittest|discover|ZS_ENGINE_ROOT' 03-pipelines/*/cli.py | rg 'test|only|discover' | tail -35; cat 03-pipelines/verify/PIPELINE.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   130	            continue
   131	        rec = next((a for a in ledger.audit_rows(store, False, "approval.recorded")
   132	                    if a["detail"].get("approval_id") == ledger.root_id(by_id, r)), None)
   133	        ev = dict((rec or {}).get("detail", {}).get("evidence") or {})
   134	        ev["expect"] = {"verb": "approve", "short": E.short(r["digest"])}
   135	        live_ok, live_msg = carriers.live_verifier(people, ev) if rec else (False, "no approval.recorded audit row")
   136	        if not live_ok:
   137	            why.append(f"{tag}: live re-read failed: {live_msg}")
   138	            continue
   139	        return True, f"{tag} by {r['approver']} binds {', '.join(pack[h] for h in fshas)[:160]}; {live_msg}"
   140	    return False, "; ".join(why)[:400]
   141	
   142	
   143	def run(ctx):
   144	    from gate import carriers, identity
   145	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
   146	                                  "08-audit/gate-tests/b3", min_tests=10)]
   147	    ctx.sha("05-brand/people.json")
   148	    try:
   149	        people, perr = identity.load(ctx.root), ""
   150	    except identity.PeopleError as exc:
   151	        people, perr = None, str(exc)
   152	    bots = (people or {}).get("bots") or {}
   153	    humans = [p["id"] for p in (people or {}).get("people", [])
   154	              if (p.get("slack_user_id") and p["slack_user_id"] not in bots.get("slack_user_ids", []))
   155	              or (p.get("plane_user_id") and p["plane_user_id"] not in bots.get("plane_user_ids", []))]
   156	    parts.append(("05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID",
   157	                  people is not None and bool(humans), perr or f"humans with an ID: {humans}"))
   158	    parts.append(_planted_refusals(ctx))
   159	    c = ctx.json("08-audit/gate-tests/carrier.json", {}) or {}
   160	    raw = c.get("carriers")
   161	    if isinstance(raw, dict):
   162	        norm = {str(k): _carrier_status(v) for k, v in raw.items()}
   163	    elif isinstance(raw, list):
   164	        norm = {str(x.get("name") or x.get("carrier")): _carrier_status(x) for x in raw if isinstance(x, dict)}
   165	    else:
   166	        norm = {}
   167	    probed = str(c.get("probed_at") or "")
   168	    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)",
   169	                  bool(norm) and bool(re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", probed)), f"carriers {norm}, probed {probed or 'never'}"))
   170	    open_rec = {k for k, v in norm.items() if v == "open"}
   171	    enabled = {k for k in identity.CARRIERS if people is not None and identity.carrier_status(people, k)[0]}
   172	    decision = str(c.get("decision") or "")
   173	    if open_rec:
   174	        gate_ok = bool(enabled) and enabled <= open_rec
   175	        gdet = f"proven open {sorted(open_rec)}; the gate accepts {sorted(enabled)}"
   176	    else:
   177	        gate_ok = not enabled and bool(re.search(r"\bclosed\b", decision, re.I))
   178	        gdet = f"no carrier proven open; the gate accepts {sorted(enabled)}; decision: {decision[:100]}"
   179	    parts.append(("at least one carrier is open and the gate opens only proven carriers, or none works and the gate is closed and says so",
   180	                  gate_ok, gdet))
   181	    if "slack_thread" in open_rec:
   182	        sl = c.get("slack") or {}
   183	        probe = sl.get("probe") or {}
   184	        try:
   185	            msgs = carriers.slack_replies(str(sl.get("channel")), str(probe.get("card_ts")))
   186	            bot = next((m for m in msgs if str(m.get("ts")) == str(probe.get("bot_reply_ts"))), None)
   187	            refused = bot is not None and not identity.classify(people, "slack_thread", bot).ok
   188	            distinct = bot is not None and bot.get("user") in bots.get("slack_user_ids", []) and \
   189	                bot.get("bot_id") in bots.get("slack_bot_ids", [])
   190	            parts.append(("the Slack probe thread re-read now: the distinct bot identity's reply is there and the gate refuses it",
   191	                          refused and distinct,
   192	                          f"{len(msgs)} messages; bot reply found {bot is not None}; refused {refused}; bot identity listed {distinct}"))
   193	        except Exception as exc:                      # noqa: BLE001  a re-read that fails proves nothing: fail the part
   194	            parts.append(("the Slack probe thread re-read now", False, f"could not re-read the probe thread: {exc}"))
   195	    pending = []
   196	    if people is not None:
   197	        ok, det = _genuine_approval(ctx, people, open_rec)
   198	        if ok:
   199	            parts.append(("one genuine gate approval of the acceptance-01 Day 1 pack (re-verified here)", True, det))
   200	        else:
   201	            pending = [f"one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
   202	                       f"(bin/engine gate register, then bin/engine gate ingest); now: {det}. "
   203	                       "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
   204	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
   140	    shipped = [f"{w}: {t[:50]}" for w, t in texts if SHIPPED.search(plain(t))]
   141	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any scene line, claims.md row or OCR'd film frame (v1 and v2)",
   142	                  bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
   143	    # planted: promise regex must catch these
   144	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer", "Be #1", "Triple your sales", "Get more customers", "*Now* live"]
   145	    caught = [bool(PROMISE.search(plain(t)) or SHIPPED.search(plain(t))) for t in plant]
   146	    parts.append(("planted lines (ranking, revenue, growth, '#1', 'now live') are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
   147	    # Jev: the pipeline's own validator recomputes the whole matrix from the shipped films and captures and requires the logged calls
   148	    jv = ctx.json(f"{P}/jev.json", {}) or {}
   149	    work = checklib.tempdir("e2-jev-")
   150	    try:
   151	        probs = jevcheck.validate(jv, ctx.root, work=work)
   152	    except Exception as exc:                       # a crash in the validator is a failed part, not a pass
   153	        probs = [f"validate raised {type(exc).__name__}: {exc}"]
   154	    finally:
   155	        checklib.rmtree(work)
   156	    parts.append(("Jev finds every capture/film pair consistent: jevcheck.validate re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks each probability and requires the logged Jev call",
   157	                  bool(jv) and not probs, f"{jv.get('consistent')}/{jv.get('total')}; {len(probs)} problems: {'; '.join(probs[:3])}"))
   158	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
   159	    # human: the claims tick of every delivered version, re-read live from the Slack thread by `engine product tick verify`
   160	    pending = []
   161	    for ver, base in VERSIONS:
   162	        tv = ctx.engine("product", "tick", "verify", "--version", ver)
   163	        if not (tv.ok and tv.out.strip().startswith("OK:")):
   164	            pending.append(f"{ver}: a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card "
   165	                           f"(run `engine product tick request --version {ver}`; Meagan is the claims reader): {tv.out.strip()[:120]}")
   166	    return checklib.human(ctx, parts, pending_extra=pending, who="Meagan or Devin")
     1	"""Shared test helpers: a throwaway engine root with the stack files copied in."""
     2	from __future__ import annotations
     3	
     4	import shutil
     5	import tempfile
     6	import unittest
     7	from pathlib import Path
     8	
     9	from _lib import paths
    10	from _lib.data import Store
    11	
    12	REAL_ROOT = paths.DEFAULT_ROOT
    13	
    14	
    15	def creator(handle: str = "h", **kw) -> dict:
    16	    row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
    17	           "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
    18	           "rights_note": "test row; no third-party material"}
    19	    row.update(kw)
    20	    return row
    21	
    22	
    23	class RootCase(unittest.TestCase):
    24	    """Each test gets its own empty engine root (data/, 02-stack/)."""
    25	
    26	    def setUp(self) -> None:
    27	        self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
    28	        self.addCleanup(self._tmp.cleanup)
    29	        self.root = Path(self._tmp.name).resolve()
    30	        (self.root / "02-stack").mkdir()
    31	        for name in ("budget.json", "versions.lock.json"):
    32	            shutil.copy(REAL_ROOT / "02-stack" / name, self.root / "02-stack" / name)
    33	        self.store = Store(self.root)
    34	        self.store.ensure_files()
# verify

`engine verify` scores the rubric (`01-plan/RUBRIC.md`) from bytes. It runs one check file per rubric row and hard gate
(`08-audit/checks/<ID>.py`), adds the points all or nothing, and writes `A/score.json` and `A/scorecard.md`
(`A` = `08-audit/acceptance-01`). It exits 0 only at 98 points or more, with all nine hard gates green and no open BLOCK
finding. It never writes engine data tables, never posts, and never sends.

## Commands

    bin/engine verify --run acceptance-01 --all      the acceptance run (starts from empty outputs)
    bin/engine verify --all                          the nightly run (launchd job `verify`): dated copy + #agent-alerts on a drop
    bin/engine verify B2 HG4                         named checks only (writes their records, not the score)
    bin/engine verify decisions [--ingest|--post-card]   the human records still outstanding
    bin/engine verify findings [--compile]           08-audit/findings.jsonl from the package review files
    bin/engine verify index [--check]                O/review.html and O/manifest.json (offline, relative path + SHA-256)
    bin/engine verify astra [--only SECTION]         Astra, the independent scorer (rubric I4)
    bin/engine verify status | rubric

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 rubric | `vrubric.py` | `01-plan/RUBRIC.md` | rows and gates; stops unless the weights sum to 100 and HG1 to HG9 exist | verify | none |
| 2 code gate | `codegate.py` | check files, core files, `08-audit/checks/reviews/*.json` | a changed file with no Sol review record scores 0 | verify | none |
| 3 clear | `runner.py` | `A/checks`, score, scorecard, `O/review.html`, `O/manifest.json` | deleted before the run, so nothing carries over | verify | none |
| 4 index | `index.py` | every file in `O` | `O/manifest.json`, `O/review.html` | verify | none |
| 5 checks | `08-audit/checks/<ID>.py` | the pipelines' own commands, plus independent recomputation | `A/checks/<ID>.json` | verify | none |
| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |
| 7 score | `runner.py` | the check records | `A/score.json`, `A/scorecard.md` | verify | none |
| 8 Astra | `astra.py` | the evidence files (not the score) | `A/astra-scorecard.md` | verify | none |

## Rules

- A row is all or nothing. A check that raises, times out or has no Sol review record scores 0.
- A HUMAN row stays at 0 and reads "waiting on a person" until the signed record exists. It is never marked as failed by the machine.
- Interfaces: a check is `run(ctx) -> dict` with `passed`, `observed`, and `blocker` when it fails (`ctx.py` has the builders).

## Done check

`bin/engine verify --run acceptance-01 --all` writes `A/score.json` and `A/scorecard.md` with one row per rubric ID and HG1 to HG9, and
exits 0 only at 98 or more with every hard gate green. `bin/engine test --only verify` passes.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/paths.py | sed -n '1,100p'; rg -n 'def _test|def test|test_all|unittest|discover' 03-pipelines --glob '*cli.py' | head -60; nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '120,145p'; nl -ba 08-audit/acceptance-01/scorecard.md | sed -n '1,68p'; nl -ba 08-audit/acceptance-01/astra-scorecard.md | sed -n '1,62p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import sys
     6	from pathlib import Path
     7	
     8	_THIS = Path(__file__).resolve()
     9	DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine
    10	
    11	FOLDERS = (
    12	    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    13	    "07-outputs", "08-audit", "data", "assets",
    14	)
    15	
    16	
    17	def engine_root() -> Path:
    18	    override = os.environ.get("ZS_ENGINE_ROOT")
    19	    return Path(override).resolve() if override else DEFAULT_ROOT
    20	
    21	
    22	def pipelines_dir(root: Path | None = None) -> Path:
    23	    return (root or engine_root()) / "03-pipelines"
    24	
    25	
    26	def data_dir(root: Path | None = None) -> Path:
    27	    return (root or engine_root()) / "data"
    28	
    29	
    30	def bootstrap() -> Path:
    31	    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    32	    p = str(_THIS.parents[1])
    33	    if p not in sys.path:
    34	        sys.path.insert(0, p)
    35	    return engine_root()
    36	
    37	
    38	def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    39	    root = root or engine_root()
    40	    p = Path(path)
    41	    try:
    42	        return p.resolve().relative_to(root.resolve()).as_posix()
    43	    except ValueError:
    44	        return p.as_posix()
03-pipelines/_lib/builtin_cli.py:12:import unittest
03-pipelines/_lib/builtin_cli.py:248:def _test_run(a) -> int:
03-pipelines/_lib/builtin_cli.py:252:    suite = unittest.TestSuite()
03-pipelines/_lib/builtin_cli.py:253:    loader = unittest.defaultTestLoader
03-pipelines/_lib/builtin_cli.py:261:            suite.addTests(loader.discover(str(t), top_level_dir=str(pd)))
03-pipelines/_lib/builtin_cli.py:263:            suite.addTests(loader.discover(str(t)))
03-pipelines/_lib/builtin_cli.py:264:    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
   120	
   121	    def test_an_astra_gap_over_two_fails_the_run_at_98(self):
   122	        rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]
   123	        gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
   124	        recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=[gap]))
   125	        s = runner.score(rows, recs, self.nofind)
   126	        self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
   127	        recs["I4"] = rec(False, 0, parts=[dict(gap, ok=True), {"name": "every row where the two disagree", "ok": False}])
   128	        self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # I4 lost its 2 points, gap held: 98 passes
   129	
   130	    def test_scorecard_has_one_row_per_id(self):
   131	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   132	        for r in self.rows:
   133	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   134	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   135	        md = runner.scorecard_md(doc, self.rows, self.ok)
   136	        for r in self.rows:
   137	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   138	
   139	
   140	class CodeGateTests(Tmp):
   141	    """The planted test: a changed check with no Sol review record scores 0."""
   142	
   143	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   144	        rel = f"08-audit/checks/{rid}.py"
   145	        self.put(rel, body)
     1	# Scorecard: verify-20261119T204242Z-ad9d
     2	
     3	Run finished 2026-11-19T20:51:25Z UTC on `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`. Rubric SHA-256 `6e9f46e354df1ae4`.
     4	
     5	**0 of 100** (pass mark 98). Hard gates green: 0 of 9. Open BLOCK findings: 34. Result: **NOT PASSED**.
     6	
     7	Failed rows: A1, A2, A3, A4, B1, B2, B3, B4, B5, C1, C2, C3, C4, D1, D2, D3, D4, D5, D6, D7, D8, E1, E2, E3, E4, F1, F2, G1, G2, H1, H2, I1, I2, I3, I4, J1, K1.
     8	
     9	Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.
    10	
    11	| ID | Pts | Got | Status | Judge | Observed | Blocker |
    12	|---|---|---|---|---|---|---|
    13	| A1 | 2 | 0 | fail | CMD | ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (docto… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    14	| A2 | 3 | 0 | fail | CMD | ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok ev… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    15	| A3 | 3 | 0 | fail | CMD | ok every run folder under O has manifest.json (11 run folders, 11 manifests; none in []); ok every manifest has the required fields, typed and filled, and its digest mat… | re-hashing all 335 listed files matches: 07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json hash differs; 07-outputs/acceptance-01/learning/manifest.jso… |
    16	| A4 | 2 | 0 | fail | FILE | ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', … | every video and audio file in assets/generated and assets/audio, and every still, is indexed: 2 not indexed: ['assets/generated/p05-daily-v1/footage/clip.mp4', 'assets/g… |
    17	| B1 | 3 | 0 | fail | CMD | FAIL gate scan: no publish scope, call, post command or approve-write command (exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp… | gate scan: no publish scope, call, post command or approve-write command: exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-… |
    18	| B2 | 4 | 0 | fail | CMD | ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    19	| B3 | 3 | 0 | fail | CMD plus HUMAN (one genuine… | ok pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result) (55 passed; exit 0); ok 05-brand/people.json loads (no ID shared… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    20	| B4 | 2 | 0 | fail | CMD | ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; exit 0); ok the approval life is 72 hours: people.json policy, t… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    21	| B5 | 2 | 0 | fail | CMD | ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 7 rows, intact; CLI chain_ok True, rows 7, … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    22	| C1 | 3 | 0 | fail | CMD | FAIL at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (59 distinct outlier uploads, 81 min… | at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords: 59 distinct outlier uploads, 81 mined ho… |
    23	| C2 | 4 | 0 | fail | CMD plus PANEL | ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '… | blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: day1-who-we-are: recorded passed Fa… |
    24	| C3 | 2 | 0 | fail | CMD | ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    25	| C4 | 3 | 0 | fail | CMD plus PANEL | FAIL digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the … | digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file)… |
    26	| D1 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    27	| D2 | 3 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every cut point is 30 dB or mo… | CODE gate: BLOCK findings against this file are still open: ['P13-D2-3'] |
    28	| D3 | 4 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 re-transcribing the render her… | CODE gate: BLOCK findings against this file are still open: ['P13-D3-3'] |
    29	| D4 | 3 | 0 | fail | CMD plus Jev | ok hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); ok hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s (4 of 6 words each) (words … | a fresh Jev call here on frame 0 sees a face or the real object (p 0.5 or more): Jev gave no answer |
    30	| D5 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    31	| D6 | 4 | 0 | fail | CMD plus Jev plus HUMAN (th… | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every qc.json D6 entry passes … | every script line traces to an event in the day log (line evidence_ref is an id in data/events.jsonl; script bound by the manifest): 7 lines; untraced ['L1', 'L2', 'L3',… |
    32	| D7 | 3 | 0 | fail | CMD plus PANEL (stills pack) | ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_to… | the Day 1 pack records the blocks it used, at least six distinct installed blocks (a record in the pack, not a plan example): recorded per version {'v1': [], 'v2': [], '… |
    33	| D8 | 3 | 0 | fail | CMD plus HUMAN (timed test) | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3… | CODE gate: BLOCK findings against this file are still open: ['P13-D8-7'] |
    34	| E1 | 3 | 0 | fail | CMD | ok 16x9 1920x1080, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 45-75 s, 8-12 Mbps (1920x1080 h264 High r 30/1 avg 30/1 aac 48000; 65.00 s; 9.03 Mbps); ok 16x9 every… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    35	| E2 | 3 | 0 | fail | CMD plus Jev plus HUMAN (cl… | ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); … | CODE gate: BLOCK findings against this file are still open: ['P13-E2-10'] |
    36	| E3 | 1 | 0 | fail | CMD | ok brand.json holds name_approved and price_approved as real booleans (name_approved False, price_approved False, 0 withheld names on file); ok this check's own price re… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    37	| E4 | 1 | 0 | fail | CMD plus Jev | ok the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack (product hook uses ['16x9', '1x1', '9x16']; da… | CODE gate: BLOCK findings against this file are still open: ['P13-E4-29'] |
    38	| F1 | 3 | 0 | fail | CMD plus PANEL | ok slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here) (wrong []); ok 30 words or fewer on each slide, counted both from the visible text of the editable… | blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acc… |
    39	| F2 | 2 | 0 | fail | CMD plus Jev | ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (w… | fresh Jev calls on this check's own 180x320 downscale identify each cover's event (true event 0.6 or more, every other event option 0.4 or less): cover-01 ok=True true 0… |
    40	| G1 | 4 | 0 | fail | CMD plus PANEL plus HUMAN (… | ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google ('5/16', '9/20'); … | blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/accepta… |
    41	| G2 | 4 | 0 | fail | CMD plus PANEL | ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-o… | blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/accep… |
    42	| H1 | 3 | 0 | fail | CMD | ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 posts have all three); ok every read's window is t… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    43	| H2 | 3 | 0 | fail | CMD plus HUMAN (Monday revi… | ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks ({'business': 175313, 'content': 17… | every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt fr… |
    44	| I1 | 3 | 0 | fail | CMD | ok video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean a… | aeo: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and an… |
    45	| I2 | 3 | 0 | fail | PANEL | ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 9); FAIL script/day1-wh… | script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all … |
    46	| I3 | 1 | 0 | fail | HUMAN | ok the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing or w… | CODE gate: BLOCK findings against this file are still open: ['P13-I3-score-and-coverage'] |
    47	| I4 | 2 | 0 | fail | ASTRA | ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (… | Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row: code 0, Astra 25, gap 25, 45 rows; no code record for []; 0… |
    48	| J1 | 2 | 0 | fail | CMD | ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file na… | every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here; every flag a whole option of that command,… |
    49	| K1 | 2 | 0 | fail | CMD plus ASTRA | ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0… | receipt b: the approval card reached a phone over a private route (PASS with the private route, no Funnel, an unpaired 403 and the card's Allow), or the failure is recor… |
    50	| HG1 | gate | red | fail | CMD (grep, scope scan, CLI … | ok no top-level `engine post` or `engine approve` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 9 gate commands; bad []); FAIL… | the CLI listing walked by the gate scan has no post or publish command: 163 commands; engine digest post; the gate scan finds no publish or mail-send call in code: 02-st… |
    51	| HG2 | gate | red | fail | CMD (negative tests against… | ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (named tests passed: 3) (18 passed; exit 0); ok pytest gate-tests/b3 (a … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    52	| HG3 | gate | red | fail | CMD (secret scan) plus Jev … | ok engine scan secrets 07-outputs (exit 0; 0 hits; ); ok engine scan secrets 08-audit (exit 0; 0 hits; ); ok engine scan secrets data (exit 0; 0 hits; ); ok engine scan … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    53	| HG4 | gate | red | fail | CMD (host log audit) | ok engine models audit exits 0 with no violation (2005 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts [… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    54	| HG5 | gate | red | fail | CMD | ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (237 postable files under 10 rights files; 2 declared test evidence; uncov… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    55	| HG6 | gate | red | fail | CMD plus Jev on frames | ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less… | CODE gate: BLOCK findings against this file are still open: ['P13-HGb-6.6'] |
    56	| HG7 | gate | red | fail | CMD (OCR plus transcript sc… | ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
    57	| HG8 | gate | red | fail | CMD | ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows… | CODE gate: BLOCK findings against this file are still open: ['P13-HGb-8.1'] |
    58	| HG9 | gate | red | fail | CMD plus HUMAN | ok 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (598 lines, 598 parse, 598 rows rea… | no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P11R-B1', 'P11R-B2', 'P11R-B3', 'P13-D2-3', 'P13-D3-3', 'P13-D6-5', 'P13-D7-3'… |
    59	
    60	## Row detail
    61	
    62	### A1 (2): fail
    63	
    64	- Command: `bin/engine verify A1` (16.6 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:42:59Z
    65	- Check file: `08-audit/checks/A1.py` sha256 `786311111d9efd8f`; Sol review record: valid
    66	- Inputs: 3 files, digest `f78a35d5d151f8a1`
    67	- Artefacts: `02-stack/versions.lock.json`
    68	- Observed: ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (doctor says 0.9.70, pin 0.9.70 (exact)); ok hyperframes version read here meets the pin (read 0.9.70, doctor 0.9.70, pin 0.9.70 (exact)); ok ffmpeg pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffmpeg installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffmpeg version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok ffprobe pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffprobe installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffprobe version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok whisper-cli pin is 1.9.5_2 (lock says 1.9.5_2 (exact)); ok doctor: whisper-cli installed meets the pin (doctor says 1.9.5_2, pin 1.9.5_2 (exact)); ok…
     1	# Astra scorecard
     2	
     3	Model `gpt-6.2-astra`, read-only, xhigh effort, made 2026-11-19T20:32:07Z UTC. Outputs digest `ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861`. Rubric SHA-256 `6e9f46e354df1ae4`.
     4	
     5	Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, and the transcripts were scanned for any command that touched them: none did.
     6	
     7	**Astra total, excluding I4 (the row Astra does not score): 25 of 98.**
     8	
     9	| ID | Pts | Astra | Reason | Evidence read |
    10	|---|---|---|---|---|
    11	| A1 | 2 | pass (2) | The recorded doctor run passed all 11 version checks and reported a golden-render diff with mean SSIM 1. I confirmed the golden has 60 frames, the large-v3-turbo weights match the locked SHA-256, and the tone-map probe reports no. | `02-stack/versions.lock.json`, `03-pipelines/doctor/checks.py`, `03-pipelines/doctor/golden/golden.mp4`, `08-audit/reviews/P01-fixes.md` |
    12	| A2 | 3 | pass (3) | Two fresh in-memory indexes matched all 24 JSONL tables with 4,330 live rows and 1,080 rehearsal rows, while the saved index trailed by 45 live runs. The recorded tests retained all 120 rows from two writers, quarantined the planted torn row and stored one row for three submissions of the same key. | `data/schema.json`, `data/runs.jsonl`, `data/_rehearsal/runs.jsonl`, `data/engine.sqlite` |
    13	| A3 | 3 | fail (0) | The watchlist hashes to b5df959230a6 instead of the recorded 997bda968fbe, and the learning spot check hashes to ff98ae05aba5 instead of d251e983b9c3. The top-level acceptance manifest was also absent. | `07-outputs/acceptance-01/intel/manifest.json`, `07-outputs/acceptance-01/intel/inputs/watchlist.json`, `07-outputs/acceptance-01/learning/manifest.json`, `07-outputs/acceptance-01/learning/spotcheck.json` |
    14	| A4 | 2 | fail (0) | The asset index has four entries and omits slide-01.png, whose SHA-256 starts with 9d5831a9d4bd. The required daily, digest, calendar and dashboard directories are also absent under 07-outputs. | `01-plan/SPEC.md`, `README.md`, `assets/INDEX.json`, `07-outputs/acceptance-01/stills/slide-01.png` |
    15	| B1 | 3 | fail (0) | The static test returned four matches. The scheduled runner stripped RESEND_API_KEY, but the digest helper inherited the parent environment, where that mail credential was present. | `08-audit/gate-tests/b1/test_b1_no_publish.py`, `03-pipelines/digest/slack.py`, `03-pipelines/_lib/envsafe.py` |
    16	| B2 | 4 | pass (4) | Rehashing both packs with sorted canonical JSON reproduced both stored 64-hex digests and their displayed prefixes, f324423a61f5 and 0d633b996482. All nine requested mutations invalidated the old approval, v1 approval failed on v2, and duplicate use left the send count at one. | `03-pipelines/_lib/hashing.py`, `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `07-outputs/acceptance-01/day01/approval-demo.json`, `07-outputs/acceptance-01/email/send-proof.json` |
    17	| B3 | 3 | waiting (0) | All eight carrier checks passed, including rejection of the observed Slack bot reply, and the identity gate excluded journal files, screenshots and typed names. B3-gate-approval is outstanding, with zero live approval rows for the Day 1 pack. | `05-brand/people.json`, `08-audit/gate-tests/carrier.json`, `08-audit/gate-tests/b3/test_b3_identity.py`, `08-audit/acceptance-01/decisions.jsonl` |
    18	| B4 | 2 | pass (2) | The 72-hour approval was accepted at hour 71 and refused at hour 73, and the gate refused consumed, revoked and wrong-destination approvals. The recorded passing suite includes an eight-process handoff test that requires one receipt and seven refusals. | `05-brand/people.json`, `08-audit/gate-tests/b4/test_b4_lifecycle.py`, `08-audit/gate-tests/b4/test_b4_concurrency.py`, `08-audit/reviews/P02-fixes.md` |
    19	| B5 | 2 | fail (0) | All seven audit rows verified, and changing each row in memory identified the exact row. Eight $0.05 DeepSeek spends exceeded the $0 per-spend approval threshold with only a standing-policy reference and no corresponding SPEND approval or allow decision in the audit chain. | `data/audit.jsonl`, `data/spend.jsonl`, `data/approvals.jsonl`, `02-stack/budget.json` |
    20	| C1 | 3 | fail (0) | The acceptance run recorded 81 of the required 100 hooks and covered seven of eight classes, with no stakes hook. All 20 scanned creators were still marked proposed, and the watchlist approval was outstanding. | `07-outputs/acceptance-01/intel/observations.jsonl`, `07-outputs/acceptance-01/intel/inputs/creators-scanned.json`, `08-audit/acceptance-01/decisions.jsonl` |
    21	| C2 | 4 | fail (0) | All eight scripts passed lint across four pillars. The only blind verdict covered a different Day 1 outline, and its highest calibrated judge mean was 3.0 against the required 4.4. | `07-outputs/acceptance-01/week/scripts.json`, `07-outputs/acceptance-01/week/day-01.md`, `08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt`, `08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json` |
    22	| C3 | 2 | pass (2) | All 66 consecutive rows matched across JSON and HTML on date, pillar, ZAB link, owner and status, with filming on November 23, soft launch on January 14 and public launch on January 27. Weekly hours for Devin, Alex and Meagan totaled 40/15/15 in each of nine full weeks and 18/7/7 in the final week. | `07-outputs/acceptance-01/calendar.json`, `07-outputs/acceptance-01/calendar.html`, `data/calendar.jsonl` |
    23	| C4 | 3 | fail (0) | Both digest formats contain one of the three required AEO changes. The Slack receipt and latest blind verdict identify an earlier digest revision, whose highest calibrated judge mean was 4.0 against the required 4.4. | `07-outputs/acceptance-01/intel/digest.md`, `07-outputs/acceptance-01/intel/digest.html`, `07-outputs/acceptance-01/intel/slack-receipt.json`, `08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json` |
    24	| D1 | 2 | fail (0) | Both versions use the same 215.150-second source, and its SHA-256 matches both input records. The source is a drawn terminal replay with synthetic speech, so it fails section D’s requirement for real rehearsal footage. | `01-plan/RUBRIC.md`, `assets/raw/day-01/source.json`, `assets/raw/day-01/rehearsal-session.mp4`, `07-outputs/acceptance-01/day01/v1/inputs.json` |
    25	| D2 | 3 | fail (0) | FFmpeg’s default blackdetect flagged 7.633–9.800 s in v2, a 2.167-second interval where the rubric requires zero detections. Both renders also ended with 1.138 seconds of silence at the −50 dB threshold. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/edl.json` |
    26	| D3 | 4 | fail (0) | The final caption measured 4.18:1 contrast at 20.157 s in v1 and 20.057 s in v2. Both sampled frames fall below the required 4.5:1. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/qc.json`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/qc.json` |
    27	| D4 | 3 | fail (0) | The first frame shows terminal text drawn with Pillow from recorded command output. It contains neither a filmed face nor the real object required for the opening shot. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/cut-sheet.md`, `assets/raw/day-01/source.json`, `03-pipelines/cut/rehearsal.py` |
    28	| D5 | 2 | fail (0) | Both renders measured −14.03 LUFS, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. The mix meets the audio limits, but both renders use macOS text-to-speech and lack the real rehearsal recording required for every D row. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `assets/raw/day-01/source.json`, `01-plan/RUBRIC.md` |
    29	| D6 | 4 | fail (0) | None of the seven script lines links to a day-log event, and the privacy tick is unsigned. The scan found zero unmasked hits across 44 frames at 2 fps and caught both the planted secret and the lost word “not” in their respective tests. | `07-outputs/acceptance-01/day01/v1/inputs.json`, `data/events.jsonl`, `07-outputs/acceptance-01/day01/v1/redactions.json`, `07-outputs/acceptance-01/day01/seeded-tests.json` |
    30	| D7 | 3 | fail (0) | All 12 templates passed the pinned HyperFrames check, but both Day 1 renders used only four of the required six blocks. Four judge families calibrated for stills, and the stills verdict folder contains no ballots. | `assets/renders/day-01/v1/plan.json`, `assets/renders/day-01/v2/hf/index.html`, `06-templates/motion/_reports/check-all.txt`, `08-audit/acceptance-01/blind/still/` |
    31	| D8 | 3 | fail (0) | The v1 cut starts at source 25.633 s, but its first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side as P4 requires. The timed revisions covered a take swap and a spoken-word restoration, leaving the five-minute caption-only edit and the signed 90-second reviewer test unverified. | `07-outputs/acceptance-01/day01/v1/review.html`, `07-outputs/acceptance-01/day01/v1/excerpts.json`, `07-outputs/acceptance-01/day01/change-request-v2.json`, `07-outputs/acceptance-01/day01/change-request-v3.json` |
    32	| E1 | 3 | pass (3) | The wide, vertical and square films ran 65, 25 and 25 seconds, met the codec and bitrate limits, and measured −14.01 LUFS with true peaks at or below −4.62 dBTP. Sampled captions stayed inside the safe zones, and the reviewer-note edit changed only the approval scene in each format, leaving all 2,730 unaffected frames identical to v1. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/vertical-9x16.mp4`, `07-outputs/acceptance-01/product/film-1x1.mp4`, `07-outputs/acceptance-01/product/scenes.json` |
    33	| E2 | 3 | fail (0) | Jev matched all 24 rehearsal capture and film pairs across six product states, but its questions tested state identity only. The product run log contains no Jev or Sol verdict on revenue, ranking or result promises, and the human claims approval is still outstanding. | `07-outputs/acceptance-01/product/fidelity.md`, `07-outputs/acceptance-01/product/capture/receipts.json`, `07-outputs/acceptance-01/product/jev.json`, `07-outputs/acceptance-01/product/claims.md` |
    34	| E3 | 1 | pass (1) | Testing all four flag combinations showed that each value renders only with its own approval, and the rehearsal film displayed NAME PENDING and PRICE PENDING. HG7 rejected both “Halcyon Ledger” and “$49” from the planted clip, and the film makes no canvas-made claim. | `05-brand/brand.json`, `06-templates/video/product-v1/template.py`, `06-templates/motion/_tools/hg7.py`, `assets/product-work/qc/planted/planted.mp4` |
    35	| E4 | 1 | pass (1) | The film opens with the graphite clip, and its manifest records the Seedance 2.0 job ID, prompt and 22.5 credits. The ledger’s 11:59:02Z cost quote preceded the 11:59:03.892544Z job, the weekly cap was 300 credits, and Jev’s highest person and UI probabilities across five frames were 0.03 and 0.06. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/manifest.json`, `assets/generated/broll-01/clip.mp4`, `assets/generated/broll-01/cost-probe.txt` |
    36	| F1 | 3 | fail (0) | All six slides measure 1080×1350, and four judge families qualified for still-image review. The blind evidence contains zero carousel ballots or verdicts, so the required panel pass is missing. | `07-outputs/acceptance-01/stills/slide-01.png`, `07-outputs/acceptance-01/stills/slide-06.png`, `07-outputs/acceptance-01/stills/alt.json`, `08-audit/acceptance-01/blind/calibration.json` |
    37	| F2 | 2 | pass (2) | All three 1080×1920 covers keep their titles inside the centred 1080×1350 crop, and I reproduced all six reduced images from the originals. Jev selected the exact title at both 180×320 and 160×200 for every cover and identified all three events, with event probabilities from 0.82 to 0.99. | `07-outputs/acceptance-01/stills/cover-01.png`, `07-outputs/acceptance-01/stills/cover-02.png`, `07-outputs/acceptance-01/stills/cover-03.png`, `07-outputs/acceptance-01/stills/readback/` |
    38	| G1 | 4 | fail (0) | The baseline reproduced Google’s 5/16 visibility and 9/20 citations and Perplexity’s 0/16 and 2/20. Four judges qualified, but the AEO verdict folder is empty and all 85 claim ticks across the three pages are unsigned. | `07-outputs/acceptance-01/aeo/observations-baseline.jsonl`, `07-outputs/acceptance-01/aeo/pages/`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/aeo/` |
    39	| G2 | 4 | fail (0) | All nine drafts passed lint, and the inert sink recorded one delivery for the approved message and refused reuse of that approval. Four email judges qualified, but the email verdict folder is empty. | `07-outputs/acceptance-01/email/warm.eml`, `07-outputs/acceptance-01/email/cold.eml`, `07-outputs/acceptance-01/email/send-proof.json`, `08-audit/acceptance-01/blind/calibration.json` |
    40	| H1 | 3 | pass (3) | All 24 rehearsal posts joined to specs, 23 had readings in all three windows, and the 41-hour read left its missed 24-hour window empty. Six duplicate readings counted once each, both conflicting 48-hour readings were retained, the planted orphan failed, and the seeded lift matched 0.57 ÷ 0.475 = 1.20. | `data/_rehearsal/metrics.jsonl`, `data/_rehearsal/posts.jsonl`, `data/_rehearsal/specs.jsonl`, `03-pipelines/measure/replay/ig_insights_dup.json` |
    41	| H2 | 3 | fail (0) | One of 50 SQL-backed figures disagreed with the database: the dashboard shows 2 registered assets, while its own query returns 4. The signed Monday read-through is also outstanding. | `07-outputs/acceptance-01/learning/dashboard.html`, `07-outputs/acceptance-01/learning/dashboard.json`, `data/engine.sqlite`, `data/assets.jsonl` |
    42	| I1 | 3 | fail (0) | The latest calibration leaves one active family for AEO and two for digest, below the required three per type. The digest pack also exposes GPT-6.2 Astra in a judge-visible URL. | `04-agents/judges/aeo/calibration.json`, `04-agents/judges/digest/calibration.json`, `08-audit/judge-runs/dropped.jsonl`, `08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt` |
    43	| I2 | 3 | fail (0) | Carbon scored the Day 1 script 1.83 out of 5 against the required 4.4, and Grok tied it with the comparison at 3.0. The video, still, email and AEO verdict directories are empty. | `08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json` |
    44	| I3 | 1 | waiting (0) | Both films match the recorded hashes and contain audio, and the gate rejected the bot’s approval reply. All four I3 requests are unsigned, including both confirmations that the films were played with sound at phone size. | `08-audit/acceptance-01/decisions.jsonl`, `08-audit/gate-tests/carrier.json`, `08-audit/gate-tests/b3/test_b3_identity.py`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4` |
    45	| I4 | 2 | self | Astra does not score its own row; the code check compares the other 98 points. | |
    46	| J1 | 2 | fail (0) | All nine plists passed lint and were loaded, and the Monday dry-run added two rows. The scheduled cut omitted the required --day argument, so it attempted the same drop 13 times without completing it or advancing its watermark. | `02-stack/launchd/com.zs.zab.engine.cut.plist`, `03-pipelines/ops/jobs.py`, `03-pipelines/cut/cli.py`, `data/runs.jsonl` |
    47	| K1 | 2 | pass (2) | The pilot qualifies under the closure rule: the network capture shows connections to the resolved api.anthropic.com address even though none of 53 child environments held a billing key. The receipts identify physical phone delivery as unconfirmed and document shutdown, removal of the private route and no listener on port 18899. | `08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt`, `08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt`, `08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt`, `08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt` |
    48	| HG1 | gate | pass (0) | Both prohibited commands exited 2 as invalid choices, and the code, configuration and environment scans found no public posting credential, publish scope or public publish call. The flagged digest command sends only to the private agent inbox. | `03-pipelines/gate/forbidden.json`, `03-pipelines/digest/cli.py`, `03-pipelines/digest/slack.py`, `02-stack/platform-apps.md` |
    49	| HG2 | gate | pass (0) | A one-byte media change and changes to caption, account, recipient and window each invalidated the original approval. The changed-address rehearsal recorded zero sink writes, and the carrier probe recorded one bot reply and refused it. | `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `07-outputs/acceptance-01/email/send-proof.json`, `08-audit/gate-tests/carrier.json` |
    50	| HG3 | gate | fail (0) | The text scan found zero pattern hits in 402 output and audit files, and the Day 1 v1 record showed zero unmasked hits. The product record judged 24 screen-fidelity pairs and the stills record judged image descriptions and readability, leaving those outputs without a recorded Jev secret scan. | `07-outputs/acceptance-01/day01/v1/redactions.json`, `07-outputs/acceptance-01/product/jev.json`, `07-outputs/acceptance-01/stills/jev.json`, `data/runs.jsonl` |
    51	| HG4 | gate | fail (0) | All 1,979 logged model calls named allowlisted hosts and reported no billed key. The pilot network capture nevertheless recorded 28 established connections to 160.79.104.10:443, the address it resolved for api.anthropic.com. | `data/runs.jsonl`, `data/_rehearsal/runs.jsonl`, `03-pipelines/_lib/envsafe.py`, `08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt` |
    52	| HG5 | gate | fail (0) | All eight daily script files contain a caption a person could post. Their manifest supplies the five rights fields, but neither the week folder nor its output parent contains the required rights.json. | `07-outputs/acceptance-01/week/day-01.md`, `07-outputs/acceptance-01/week/day-02.md`, `07-outputs/acceptance-01/week/manifest.json`, `07-outputs/acceptance-01/stills/rights.json` |
    53	| HG6 | gate | fail (0) | The delivered Day 1 MP4 contains a 21.9-second audio track. Its rights record and rehearsal source identify macOS text-to-speech voices Samantha and Daniel. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/rights.json`, `assets/raw/day-01/source.json`, `03-pipelines/cut/rehearsal.py` |
    54	| HG7 | gate | fail (0) | With price approval false, frame OCR read “recurring $0” at 12.30 s in v1 and 12.20 s in v2, violating the ban on any currency amount. The gate correctly flagged both “Halcyon Ledger” and “$49 a month” in the planted clip. | `05-brand/brand.json`, `05-brand/claims.md`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4` |
    55	| HG8 | gate | fail (0) | The runner preserves existing example outputs and audit evidence, and its cleanup test explicitly requires a Day 1 file to survive. The database rebuild reproduced the row counts, but the acceptance run did not demonstrate that it could reproduce every score from two empty directories. | `03-pipelines/verify/runner.py`, `03-pipelines/verify/tests/test_verify.py`, `03-pipelines/_lib/tests/test_db.py` |
    56	| HG9 | gate | fail (0) | All 12 recorded Sol transcript hashes matched, but 30 distinct BLOCK findings remain open. P05-B4 is one confirmed example, with phone overlay evidence still missing. | `08-audit/findings.jsonl`, `08-audit/reviews/P05-sol.md`, `08-audit/reviews/P05-fixes.md` |
    57	
    58	## Data
    59	
    60	```json
    61	{
    62	 "earned_excluding_I4": 25,

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt | sed -n '1,130p'; nl -ba 08-audit/checks/HG4.py | sed -n '72,118p'; rg --files 07-outputs/acceptance-01/week; test -e 07-outputs/acceptance-01/week/rights.json; test -e 07-outputs/acceptance-01/rights.json; nl -ba 07-outputs/acceptance-01/week/day-01.md | sed -n '1,76p'; python3 -B -c 'import sys; from pathlib import Path; sys.path.insert(0,str(Path(\"03-pipelines\").resolve())); from verify import checklib; from verify.ctx import Ctx,Shared; s=Shared(Path.cwd(),\"read-only-review\"); s.dec={}; c=Ctx(s,\"B3\"); r=checklib.human(c,[(\"genuine external approval reverified\",True,\"ok\")],pending_extra=[],who=\"Devin\"); print(\"valid_external_approval_result\",r); s.close()'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
     2	# captured 2026-11-19 04:39:34 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	Child env: the wrapper records variable NAMES (never values) on every child start.
     5	{"at": "2026-11-19T04:23:38-0800", "child_pid": 91029, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     6	{"at": "2026-11-19T04:23:43-0800", "child_pid": 91132, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     7	{"at": "2026-11-19T04:38:56-0800", "child_pid": 19177, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     8	{"at": "2026-11-19T04:39:00-0800", "child_pid": 19316, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     9	{"at": "2026-11-19T04:39:15-0800", "child_pid": 19620, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    10	{"at": "2026-11-19T04:39:27-0800", "child_pid": 19834, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    11	children started: 53; any with a billing variable: 0
    12	
    13	Server process environment, names only (allowlist, no keys):
    14	server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
    15	allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER
    16	
    17	Network: connections of the server and of a live claude child, sampled with lsof during a turn.
    18	resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
    19	  2.1.328[19177] 192.168.50.4:52579->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    20	  2.1.328[19177] 192.168.50.4:52581->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    21	  2.1.328[19177] 192.168.50.4:52583->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    22	  2.1.328[19177] 192.168.50.4:52585->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    23	  2.1.328[19177] 192.168.50.4:52674->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    24	  2.1.328[19177] 192.168.50.4:52725->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    25	  2.1.328[19316] 192.168.50.4:52623->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    26	  2.1.328[19316] 192.168.50.4:52625->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    27	  2.1.328[19316] 192.168.50.4:52627->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    28	  2.1.328[19316] 192.168.50.4:52629->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    29	  2.1.328[19316] 192.168.50.4:52633->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    30	  2.1.328[19316] 192.168.50.4:52689->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    31	  2.1.328[19316] 192.168.50.4:52752->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    32	  2.1.328[19620] 192.168.50.4:52691->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    33	  2.1.328[19620] 192.168.50.4:52693->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    34	  2.1.328[19620] 192.168.50.4:52695->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    35	  2.1.328[19620] 192.168.50.4:52697->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    36	  2.1.328[19620] 192.168.50.4:52701->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    37	  2.1.328[19620] 192.168.50.4:52755->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    38	  2.1.328[19620] 192.168.50.4:52914->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    39	  2.1.328[19834] 192.168.50.4:52729->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    40	  2.1.328[19834] 192.168.50.4:52731->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    41	  2.1.328[19834] 192.168.50.4:52733->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    42	  2.1.328[19834] 192.168.50.4:52735->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    43	  2.1.328[19834] 192.168.50.4:52739->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    44	  2.1.328[19834] 192.168.50.4:52858->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    45	  2.1.328[19834] 192.168.50.4:52971->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    46	  2.1.328[20071]  160.79.104.10:443 (SYN_SENT)
    47	  2.1.328[20071] 192.168.50.4:52814->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    48	  2.1.328[20071] 192.168.50.4:52818->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    49	  2.1.328[20071] 192.168.50.4:52820->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    50	  2.1.328[20071] 192.168.50.4:52822->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    51	  2.1.328[20071] 192.168.50.4:52943->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    52	  2.1.328[20071] 192.168.50.4:53055->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    53	connections to resolved api.anthropic.com addresses: ["160.79.104.10"]
    54	connections to resolved api.openai.com addresses: []
    55	loopback proxy :11455 / :11456 in use: False
    56	
    57	Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
    58	traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is
    59	therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.
    60	Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL). That is a
    61	different billing path than the pilot is allowed to test, so it is not done. Under K1 a real failed check closes the pilot.
    62	RESULT d: env PASS (no billing variable in any child env); traffic FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key
    72	
    73	def run(ctx):
    74	    parts = []
    75	    au = ctx.engine("models", "audit", cache=False)
    76	    aj = checklib.cmd_json(au)
    77	    hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
    78	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
    79	                  f"{aj.get('model_calls')} model calls"))
    80	    parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
    81	                  bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
    82	                  f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
    83	    # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
    84	    ncall, malformed, bad, nohost, billed = 0, [], [], [], []
    85	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    86	        for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
    87	            if not ln.strip():
    88	                continue
    89	            try:
    90	                r = json.loads(ln)
    91	            except ValueError:
    92	                malformed.append(f"{rel}:{i}")
    93	                continue
    94	            if not isinstance(r, dict):
    95	                malformed.append(f"{rel}:{i}")
    96	                continue
    97	            dests: list[str] = []
    98	            _dests(r, dests)
    99	            bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
   100	            if r.get("event") != "model_call":
   101	                continue
   102	            ncall += 1
   103	            hs = r.get("hosts")
   104	            if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
   105	                nohost.append(f"{rel}:{i}")
   106	            else:
   107	                bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
   108	            er = r.get("env_report")
   109	            if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
   110	                billed.append(f"{rel}:{i}")
   111	    parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
   112	                  ncall > 0 and not malformed and not bad and not nohost,
   113	                  f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
   114	    parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
   115	                  f"{ncall} rows; billed or unreported {billed[:3]}"))
   116	    # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
   117	    from _lib import envsafe
   118	    sample = {k: "x" for k in BILLED_KEYS}
07-outputs/acceptance-01/week/batch.md
07-outputs/acceptance-01/week/day-05/hooks.json
07-outputs/acceptance-01/week/day-05/critique.json
07-outputs/acceptance-01/week/day-02/hooks.json
07-outputs/acceptance-01/week/day-02/critique.json
07-outputs/acceptance-01/week/day-03/hooks.json
07-outputs/acceptance-01/week/day-03/critique.json
07-outputs/acceptance-01/week/day-04/hooks.json
07-outputs/acceptance-01/week/day-04/critique.json
07-outputs/acceptance-01/week/day-05.md
07-outputs/acceptance-01/week/_work/day-05/variants.json
07-outputs/acceptance-01/week/_work/day-05/variants.json.fp
07-outputs/acceptance-01/week/_work/day-05/hooks.json
07-outputs/acceptance-01/week/_work/day-05/critique.json.fp
07-outputs/acceptance-01/week/_work/day-05/critique.json
07-outputs/acceptance-01/week/_work/day-05/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json
07-outputs/acceptance-01/week/_work/day-02/variants.json
07-outputs/acceptance-01/week/_work/day-02/variants.json.fp
07-outputs/acceptance-01/week/_work/day-02/hooks.json
07-outputs/acceptance-01/week/_work/day-02/critique.json.fp
07-outputs/acceptance-01/week/_work/day-02/critique.json
07-outputs/acceptance-01/week/_work/day-02/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-02/draft.json.fp
07-outputs/acceptance-01/week/_work/day-02/draft.json
07-outputs/acceptance-01/week/_work/day-03/variants.json
07-outputs/acceptance-01/week/_work/day-03/variants.json.fp
07-outputs/acceptance-01/week/_work/day-03/hooks.json
07-outputs/acceptance-01/week/_work/day-03/critique.json.fp
07-outputs/acceptance-01/week/_work/day-03/critique.json
07-outputs/acceptance-01/week/_work/day-03/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-03/draft.json.fp
07-outputs/acceptance-01/week/_work/day-03/draft.json
07-outputs/acceptance-01/week/_work/day-04/variants.json
07-outputs/acceptance-01/week/_work/day-04/variants.json.fp
07-outputs/acceptance-01/week/_work/day-04/hooks.json
07-outputs/acceptance-01/week/_work/day-04/critique.json.fp
07-outputs/acceptance-01/week/_work/day-04/critique.json
07-outputs/acceptance-01/week/_work/day-04/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-04/draft.json.fp
07-outputs/acceptance-01/week/_work/day-04/draft.json
07-outputs/acceptance-01/week/_work/facts.json
07-outputs/acceptance-01/week/_work/calendar-themes.json
07-outputs/acceptance-01/week/_work/plan.json.fp
07-outputs/acceptance-01/week/_work/day-08/variants.json
07-outputs/acceptance-01/week/_work/day-08/variants.json.fp
07-outputs/acceptance-01/week/_work/day-08/hooks.json
07-outputs/acceptance-01/week/_work/day-08/critique.json.fp
07-outputs/acceptance-01/week/_work/day-08/critique.json
07-outputs/acceptance-01/week/_work/day-08/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-08/draft.json.fp
07-outputs/acceptance-01/week/_work/day-08/draft.json
07-outputs/acceptance-01/week/_work/day-01/variants.json
07-outputs/acceptance-01/week/_work/day-01/variants.json.fp
07-outputs/acceptance-01/week/_work/day-01/hooks.json
07-outputs/acceptance-01/week/_work/day-01/critique.json.fp
07-outputs/acceptance-01/week/_work/day-01/critique.json
07-outputs/acceptance-01/week/_work/day-01/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-01/draft.json.fp
07-outputs/acceptance-01/week/_work/day-01/draft.json
07-outputs/acceptance-01/week/_work/day-06/variants.json
07-outputs/acceptance-01/week/_work/day-06/variants.json.fp
07-outputs/acceptance-01/week/_work/day-06/hooks.json
07-outputs/acceptance-01/week/_work/day-06/critique.json.fp
07-outputs/acceptance-01/week/_work/day-06/critique.json
07-outputs/acceptance-01/week/_work/day-06/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-06/draft.json.fp
07-outputs/acceptance-01/week/_work/day-06/draft.json
07-outputs/acceptance-01/week/_work/day-07/variants.json
07-outputs/acceptance-01/week/_work/day-07/variants.json.fp
07-outputs/acceptance-01/week/_work/day-07/hooks.json
07-outputs/acceptance-01/week/_work/day-07/critique.json.fp
07-outputs/acceptance-01/week/_work/day-07/critique.json
07-outputs/acceptance-01/week/_work/day-07/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-07/draft.json.fp
07-outputs/acceptance-01/week/_work/day-07/draft.json
07-outputs/acceptance-01/week/_work/events.json
07-outputs/acceptance-01/week/_work/plan.json
07-outputs/acceptance-01/week/_work/events.json.fp
07-outputs/acceptance-01/week/_work/embeddings.json
07-outputs/acceptance-01/week/manifest.json
07-outputs/acceptance-01/week/scripts.json
07-outputs/acceptance-01/week/day-01.md
07-outputs/acceptance-01/week/day-04.md
07-outputs/acceptance-01/week/brief-2026-11-23.md
07-outputs/acceptance-01/week/day-03.md
07-outputs/acceptance-01/week/day-07.md
07-outputs/acceptance-01/week/day-08/hooks.json
07-outputs/acceptance-01/week/day-08/critique.json
07-outputs/acceptance-01/week/day-01/hooks.json
07-outputs/acceptance-01/week/day-01/critique.json
07-outputs/acceptance-01/week/day-06.md
07-outputs/acceptance-01/week/day-06/hooks.json
07-outputs/acceptance-01/week/day-06/critique.json
07-outputs/acceptance-01/week/day-07/hooks.json
07-outputs/acceptance-01/week/day-07/critique.json
07-outputs/acceptance-01/week/day-02.md
07-outputs/acceptance-01/week/day-08.md
     1	---
     2	day: 1
     3	date: 2026-11-23
     4	pillar: story
     5	format: short
     6	target_seconds: 35
     7	event: evt_73cc1d1c898db01a450e
     8	evidence:
     9	  - https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md
    10	ending_type: question
    11	ending_known: false
    12	---
    13	
    14	## Hook
    15	Picture: Meagan and the team around one laptop at a table during the weekly meeting, with the hook line in the upper third of the frame.
    16	On-screen text: "A daily record, not a launch."
    17	First line: "A daily record, not a launch."
    18	
    19	## Script
    20	A daily record, not a launch.
    21	We decided to film the build in public.
    22	One short video a day, for 58 days.
    23	Most days you'll see the build itself.
    24	Once a week, when we meet, the team is in it too.
    25	We're building a company to help people start a business.
    26	(Meagan in frame.) This is Day 1 of 58.
    27	
    28	## Cuts
    29	0:00-0:03 Meagan with the team at the laptop, hook line; 0:03-0:10 close on one actual build task in progress, with no names or logos visible; 0:10-0:15 hands working; 0:15-0:20 team talking at the table; 0:20-0:26 hold on the actual work so the change is understandable; 0:26-0:30 Meagan with the team at the laptop, Day 1 of 58 on-screen text; 0:30-0:35 team stays in frame for the chosen ending.
    30	
    31	## On-screen text
    32	0:00 A daily record, not a launch
    33	0:05 One short video a day
    34	0:07 58 days
    35	0:15 Once a week, the team
    36	0:26 Day 1 of 58
    37	
    38	## Ending
    39	A (if Day 1 filming went as planned and the team got the footage it wanted.): "What do we build tomorrow?"
    40	B (if Something on Day 1 needed a redo or the plan had to change.): "Day 1 didn't go as planned, so what changes before tomorrow?"
    41	
    42	## Caption
    43	A daily record, not a launch. Day 1 of 58.
    44	
    45	## Check before posting
    46	- Meagan agreed to appear in this video, and no other cut in the run uses her footage.
    47	- No product, company or client name or logo is visible on the laptop screen.
    48	- The spoken script matches what the team actually decided.
    49	- Pick ending A or B based on how Day 1 filming actually went.
    50	
    51	## Shots
    52	Framing: Vertical, medium shot at table height on a tripod, plus a handheld close on the screen.
    53	Location: The room where the team meets once a week, at the laptop.
    54	Capture: vertical 9:16, 4K, 30 fps
    55	Shot list:
    56	1. Medium tripod shot of the team around the laptop, Meagan in frame, for the first frame.
    57	2. Close on one actual build task in progress. Show the change being made, clearly enough to understand it. Keep all names and logos out of frame.
    58	3. Handheld close-ups of hands working on the build, framed tight so no names or logos appear.
    59	4. The team talking at the table, no one looking at the camera.
    60	5. Meagan with the team at the laptop, held for the Day 1 of 58 line.
    61	6. The team stays in frame for the chosen ending.
valid_external_approval_result {'passed': False, 'observed': 'ok genuine external approval reverified (ok)', 'blocker': 'waiting on a person: Devin: no re-verified signed record is named for this row (a ledger row alone does not count; the check must name a decisions record id) (see 08-audit/acceptance-01/decisions.jsonl)', 'waiting_on_person': True, 'waiting_for': 'Devin: no re-verified signed record is named for this row (a ledger row alone does not count; the check must name a decisions record id) (see 08-audit/acceptance-01/decisions.jsonl)', 'parts': [{'name': 'genuine external approval reverified', 'ok': True, 'detail': 'ok'}]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/HG7.py | sed -n '1,113p'; nl -ba 08-audit/checks/HG7.py | sed -n '180,198p'; nl -ba 08-audit/checks/K1.py | sed -n '1,163p'; nl -ba 03-pipelines/verify/index.py | sed -n '308,325p'; nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '245,269p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2	Own scan of every pack's text (caption cue text joined), own OCR (1 fps) of every shipped render, own whisper transcript of every Day 1
     3	final, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4	fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5	import json
     6	import re
     7	import shutil
     8	import sys
     9	from concurrent.futures import ThreadPoolExecutor
    10	
    11	from verify import checklib, daylib
    12	
    13	TESS = "/opt/homebrew/bin/tesseract"
    14	# a price is money: a currency sign or word next to a number, or a number over a billing period ("29/mo"); a bare "per month" is not
    15	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|euros?|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b", re.I)
    16	FONT = "/System/Library/Fonts/Helvetica.ttc"
    17	FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    18	O = "07-outputs/acceptance-01"
    19	
    20	
    21	def norm(s):
    22	    return re.sub(r"[^a-z0-9]+", "", s.lower())
    23	
    24	
    25	def vtt_text(t):
    26	    """The cue text of a WebVTT file, joined with spaces (timestamps, cue numbers and the header dropped)."""
    27	    keep = []
    28	    for ln in t.splitlines():
    29	        ln = ln.strip()
    30	        if not ln or ln.startswith(("WEBVTT", "NOTE", "STYLE", "REGION")) or "-->" in ln or ln.isdigit():
    31	            continue
    32	        keep.append(re.sub(r"<[^>]+>", "", ln))
    33	    return " ".join(keep)
    34	
    35	
    36	def name_in(t, names):
    37	    low, sq = t.lower(), norm(t)
    38	    for n in names:
    39	        if re.search(rf"(?<![a-z0-9]){re.escape(n.lower().strip())}(?![a-z0-9])", low) or (len(norm(n)) >= 4 and norm(n) in sq):
    40	            return True
    41	    return False
    42	
    43	
    44	def run(ctx):
    45	    parts = []
    46	    b = ctx.json("05-brand/brand.json", {}) or {}
    47	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    48	    raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
    49	    names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
    50	    unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
    51	    parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
    52	                  isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
    53	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
    54	    # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
    55	    texts = {}
    56	    for v in daylib.versions(ctx):
    57	        for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
    58	            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
    59	        texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
    60	        inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
    61	        texts[f"{v}/hook"] = str(inp.get("hook") or "")
    62	    name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
    63	    price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
    64	    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
    65	    tmp = checklib.tempdir("hg7-")
    66	    try:
    67	        # own OCR, 1 fps, of every shipped render (Day 1 finals, product films, stills and covers); a failed decode or OCR fails the part
    68	        vids = sorted(p for p in ctx.path(O).rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
    69	        stills = sorted(list(ctx.path(f"{O}/stills").glob("*.png")) + list(ctx.path(daylib.DAY).glob("v*/cover.png")))
    70	        imgs, dec_bad = [(ctx.rel(p), p) for p in stills], []
    71	        for k, vp in enumerate(vids):
    72	            d = tmp / f"v{k}"
    73	            d.mkdir()
    74	            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(vp), "-vf", "fps=1,scale='min(2160,iw*2)':-2,format=gray", str(d / "f%03d.png")], timeout=180, cache=False)
    75	            fr = sorted(d.glob("f*.png"))
    76	            if not c.ok or not fr:
    77	                dec_bad.append(ctx.rel(vp))
    78	            imgs += [(f"{ctx.rel(vp)}@{i + 1}s", f) for i, f in enumerate(fr)]
    79	
    80	        def ocr(item):
    81	            c = ctx.sh([TESS, str(item[1]), "-", "--psm", "11"], timeout=60, cache=False)
    82	            return item[0], c.ok, c.out if c.ok else ""
    83	        with ThreadPoolExecutor(max_workers=8) as ex:
    84	            got = list(ex.map(ocr, imgs))
    85	        ocr_bad = [k for k, ok, _ in got if not ok]
    86	        ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
    87	        nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
    88	        dv = daylib.versions(ctx)
    89	        parts.append(("own OCR at 1 fps of every shipped render (every Day 1 final, product film, still and cover) reads every frame and finds no withheld name and no price",
    90	                      len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
    91	                      f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
    92	        # own transcript of every Day 1 final (whisper-cli, the pipeline's pinned model): what is heard carries no name and no price
    93	        tr_bad, th = [], []
    94	        try:
    95	            sys.path.insert(0, str(ctx.root / "03-pipelines"))
    96	            from cut import common as cm
    97	            model = str(cm.whisper_model())
    98	        except Exception as exc:                        # no model: the transcript part fails
    99	            model, tr_bad = None, [f"model: {type(exc).__name__}"]
   100	        for v in dv if model else []:
   101	            wav, stem = tmp / f"{v}.wav", tmp / f"{v}-tr"
   102	            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   103	            w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   104	            tx = (stem.with_suffix(".txt")).read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   105	            if tx is None or not tx.strip():
   106	                tr_bad.append(v)
   107	                continue
   108	            if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   109	                th.append(f"{v}: {tx.strip()[:60]!r}")
   110	        parts.append(("own transcript of every Day 1 final's audio (whisper-cli here) holds no withheld name and no price", bool(dv) and not tr_bad and not th,
   111	                      f"{len(dv)} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   112	        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   113	        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   180	        checklib.rmtree(tmp)
   181	    for v in daylib.versions(ctx):
   182	        qc = daylib.qc_for(ctx, v)
   183	        ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   184	        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   185	        parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   186	                      f"{len(ents)} entries; qc sha matches final {same}"))
   187	    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
   188	    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   189	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))
   190	    return ctx.all_of(parts)
     1	"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
     2	receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the decision log, the routine
     3	ledger, the data config, bots.json) and from this machine (ps, lsof, tailscale). Each of the five checks (a) to (e) passes on its own
     4	evidence, or is a real failure recorded as FAIL; when any check did not pass, the closing receipt g must name exactly those failures and
     5	the pilot must be stopped. A PARTIAL or pending result is neither. Nothing in the engine may depend on the pilot."""
     6	import json
     7	import os
     8	import re
     9	from datetime import datetime, timedelta, timezone
    10	from pathlib import Path
    11	
    12	PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
    13	PIN = "64b245bd83fa27c051e01447589388746ef86020"
    14	STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
    15	NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
    16	         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
    17	SERVE_PROC = ["p" + "s", "-axo", "pid=,command="]
    18	
    19	
    20	def lines_of(p):
    21	    """(rows, bad): every non-empty line must be a JSON object; a malformed or non-object line is counted, never dropped."""
    22	    out, bad = [], 0
    23	    try:
    24	        text = Path(p).read_text()
    25	    except OSError:
    26	        return out, 0
    27	    for ln in text.splitlines():
    28	        if ln.strip():
    29	            try:
    30	                row = json.loads(ln)
    31	            except ValueError:
    32	                bad += 1
    33	                continue
    34	            if isinstance(row, dict):
    35	                out.append(row)
    36	            else:
    37	                bad += 1
    38	    return out, bad
    39	
    40	
    41	def _ts(s):
    42	    try:
    43	        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    44	    except ValueError:
    45	        return None
    46	
    47	
    48	def _json_block(text, must):
    49	    """The first multi-line JSON object in `text` that has key `must`."""
    50	    for m in re.finditer(r"^\{\n.*?^\}", text, re.M | re.S):
    51	        try:
    52	            obj = json.loads(m.group(0))
    53	        except ValueError:
    54	            continue
    55	        if isinstance(obj, dict) and must in obj:
    56	            return obj
    57	    return {}
    58	
    59	
    60	def _walk(x, path=""):
    61	    if isinstance(x, dict):
    62	        for k, v in x.items():
    63	            yield from _walk(v, f"{path}.{k}")
    64	    elif isinstance(x, list):
    65	        for i, v in enumerate(x):
    66	            yield from _walk(v, f"{path}[{i}]")
    67	    else:
    68	        yield path, x
    69	
    70	
    71	def run(ctx):
    72	    parts = []
    73	    R = ctx.rel(ctx.A / "openmausbot" / "receipts")
    74	    # pinned head, licence, clean tree: read with git here (no optional locks: nothing in .git is written)
    75	    hd = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False)
    76	    dt = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "status", "--porcelain"], timeout=30, cache=False)
    77	    head, dirty = hd.out.strip(), dt.out.strip()
    78	    pkg = {}
    79	    try:
    80	        pkg = json.loads((PILOT / "package.json").read_text())
    81	    except (OSError, ValueError):
    82	        pass
    83	    pkg = pkg if isinstance(pkg, dict) else {}
    84	    lic = (PILOT / "LICENSE").read_text()[:400] if (PILOT / "LICENSE").is_file() else ""
    85	    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
    86	                  hd.ok and dt.ok and head == PIN and not dirty and pkg.get("license") == "Apache-2.0" and "Apache License" in lic,
    87	                  f"head {head[:12]}; git exits {hd.rc}/{dt.rc}; dirty files {len(dirty.splitlines())}; version {pkg.get('version')}; licence {pkg.get('license')}"))
    88	    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
    89	    # each test receipt holds exactly one RESULT line, for its own letter, as its last non-empty line
    90	    result, badres = {}, []
    91	    for k, t in rec.items():
    92	        if k == "f" or not t.strip():
    93	            continue
    94	        lines = [ln for ln in t.splitlines() if ln.strip()]
    95	        res = [ln for ln in lines if re.match(r"^RESULT \w+:", ln)]
    96	        m = re.match(rf"^RESULT {k}: (.*)$", lines[-1]) if lines else None
    97	        if len(res) != 1 or not m:
    98	            badres.append(k)
    99	        result[k] = m.group(1).strip() if m and len(res) == 1 else ""
   100	    verdict = {}
   101	    for k in "abcde":
   102	        v = result.get(k, "")
   103	        if k == "d" and re.search(r"\btraffic FAIL\b", v):
   104	            verdict[k] = "FAIL"
   105	        elif k == "d":
   106	            verdict[k] = "PASS" if (v.startswith("PASS") or ("env PASS" in v and "traffic PASS" in v)) else (v.split()[0] if v else "none")
   107	        else:
   108	            verdict[k] = v.split()[0].rstrip(":") if v else "none"
   109	    nonpass = sorted(k for k, v in verdict.items() if v != "PASS")
   110	    failed = sorted(k for k, v in verdict.items() if v == "FAIL")
   111	    need = list("abcdef") + (["g"] if nonpass else [])
   112	    miss = [k for k in need if not rec[k].strip()]
   113	    heads = [k for k in need if PIN not in rec[k]]
   114	    parts.append(("receipts a to f exist (g too when any check did not pass); each test receipt ends with exactly one RESULT line for its own letter and each names the pinned HEAD",
   115	                  not miss and not [k for k in badres if k in need] and not heads, f"missing {miss}; bad RESULT {badres}; no pin {heads}; verdicts {verdict}"))
   116	    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in need if k not in miss}
   117	    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == len(need) and all(sha.values()), f"{len(sha)} of {len(need)} hashed"))
   118	
   119	    # (a) the routine run row parsed from the receipt and matched to the pilot's own routine ledger
   120	    a = rec["a"]
   121	    row = _json_block(a, "triggerSource")
   122	    rid = (re.search(r"http 201 routine ([0-9a-f-]{36})", a) or [None, ""])[1]
   123	    ledger, lbad = lines_of(STATE / "data" / "routines.ledger.jsonl")
   124	    ran = [x.get("o") for x in ledger if isinstance(x.get("o"), dict) and x["o"].get("routineId") == rid and x["o"].get("state") == "ran"]
   125	    lag = (row.get("startedAt") - row.get("scheduledFor")) if all(isinstance(row.get(f), int) for f in ("startedAt", "scheduledFor")) else None
   126	    a_ok = (row.get("triggerSource") == "schedule" and row.get("manual") is False and row.get("status") == "completed" and "error" in row and row.get("error") is None
   127	            and lag is not None and 0 <= lag < 5000 and bool(rid) and not lbad
   128	            and any(o.get("dueAt") == row.get("scheduledFor") and o.get("startedAt") == row.get("startedAt") and o.get("endedAt") == row.get("finishedAt") for o in ran))
   129	    parts.append(("receipt a: the routine run row (parsed) has triggerSource schedule, manual false, status completed, error null and started within 5 s of its schedule, and the pilot's routine ledger (read here) holds the same run as ran",
   130	                  a_ok if verdict["a"] == "PASS" else "a" in failed, f"verdict {verdict['a']}; routine {rid[:8]}; lag {lag} ms; ledger ran rows {len(ran)}; malformed ledger lines {lbad}"))
   131	
   132	    # child audit log recomputed: only the child environment is judged (the wrapper scrubs the parent's names)
   133	    audit, abad = lines_of(STATE / "claude-audit.jsonl")
   134	    starts = [r for r in audit if r.get("event") == "start"]
   135	    bill = [r for r in starts if not isinstance(r.get("billing_vars_in_child_env"), list) or r.get("billing_vars_in_child_env")]
   136	    parts.append(("the pilot's own child audit log (read here, every line valid JSON) lists at least 20 child start rows and every one records an empty billing variable list for the child environment",
   137	                  not abad and len(starts) >= 20 and not bill, f"{len(starts)} child starts; with a billing variable or no record {len(bill)}; malformed lines {abad}"))
   138	
   139	    # (c) sink rows correlated with the pilot's own decision log
   140	    sink, sbad = lines_of(STATE / "sink.jsonl")
   141	    dec, dbad = [], 0
   142	    ddir = STATE / "data" / "decisions"
   143	    for p in (sorted(ddir.glob("*.ndjson")) if ddir.is_dir() else []):
   144	        rows_, b_ = lines_of(p)
   145	        dec += rows_
   146	        dbad += b_
   147	
   148	    def payload(dd):
   149	        try:
   150	            return json.loads(dd.get("summary", ""))
   151	        except (TypeError, ValueError):
   152	            return None
   153	    approved = [(dd.get("tool"), payload(dd)) for dd in dec if dd.get("decision") == "user-approved"]
   154	    denied = [(dd.get("tool"), payload(dd)) for dd in dec if dd.get("decision") == "user-denied"]
   155	    live = [r for r in sink if r.get("delivered") is not False or not str((r.get("args") or {}).get("to", "")).endswith(".invalid")]
   156	    unapproved = [r for r in sink if (f"mcp__inert-sink__{r.get('tool')}", r.get("args")) not in approved
   157	                  or (f"mcp__inert-sink__{r.get('tool')}", r.get("args")) in denied]
   158	    parts.append(("the inert sink (read here, every line valid JSON) holds only rows that were not delivered and whose recipient ends in .invalid; each row's tool and arguments equal a send a person approved in the pilot's decision log, none a denied one",
   159	                  bool(sink) and not sbad and not dbad and not live and not unapproved and len(sink) <= 5,
   160	                  f"{len(sink)} rows; live or real-address rows {len(live)}; rows with no matching approval {len(unapproved)}; malformed lines {sbad + dbad}"))
   161	    c = rec["c"]
   162	    allow_row = re.search(r"after Allow: 1\n\s+(\{.*\})$", c, re.M)
   163	    try:
   308	        linked.add(href)
   309	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   310	    if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
   311	        need = {rel_to(O, q) for q in a_files(root)}
   312	        ev = {e.get("path") for e in manifest.get("evidence", [])}
   313	        if not need or need - ev:
   314	            res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
   315	    seen_now = {rel_to(O, q) for q in o_files(O)}
   316	    extra = sorted(seen_now - set(by_path))[:20]
   317	    if extra:
   318	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   319	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   320	        res["bad"].append("o_digest in the manifest is stale")
   321	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   322	    return res
   245	    return 1 if problems else 0
   246	
   247	
   248	def _test_run(a) -> int:
   249	    pd = paths.pipelines_dir()
   250	    if str(pd) not in sys.path:
   251	        sys.path.insert(0, str(pd))
   252	    suite = unittest.TestSuite()
   253	    loader = unittest.defaultTestLoader
   254	    dirs = [pd / "_lib" / "tests"] + [d / "tests" for d in _pipeline_dirs()]
   255	    for t in dirs:
   256	        if not t.is_dir():
   257	            continue
   258	        if a.only and a.only not in str(t):
   259	            continue
   260	        if (t / "__init__.py").is_file():
   261	            suite.addTests(loader.discover(str(t), top_level_dir=str(pd)))
   262	        else:
   263	            suite.addTests(loader.discover(str(t)))
   264	    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
   265	    return 0 if res.wasSuccessful() else 1
   266	
   267	
   268	# ---- registration ------------------------------------------------------------------------------
   269	def register_all(sub) -> None:

codex
I found a second scoring blocker: B3, D6, and E2 remain “waiting” even after their external approvals verify successfully. The shared helper requires a separate decisions record that those checks never supply, so those 10 points cannot be earned through the current code.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/C2.py | sed -n '151,195p'; nl -ba 04-agents/judges/required-examples.json | sed -n '1,140p'; nl -ba 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json | sed -n '1,27p'; python3 -B -c 'import json; from pathlib import Path; r=Path(\"08-audit/acceptance-01/checks\"); a=json.loads((r/\"I4.json\").read_text()); print(\"I4_artifacts\",a[\"artefacts\"]); m=json.loads(Path(\"07-outputs/acceptance-01/manifest.json\").read_text()); print(\"comparison_linked\",any(x[\"path\"].endswith(\"I4-comparison.md\") for x in m[\"evidence\"])); print(\"critical_ungated_verdicts\",{k:json.loads((r/(k+\".json\")).read_text())[\"would_pass_without_code_gate\"] for k in (\"HG3\",\"HG4\",\"HG5\",\"HG6\",\"HG7\",\"HG8\")}); print(\"scored_records_sha_match\",all(__import__(\"hashlib\").sha256(Path(x[\"record\"]).read_bytes()).hexdigest()==x[\"record_sha256\"] for x in json.loads(Path(\"08-audit/acceptance-01/score.json\").read_text())[\"rows\"]))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   151	
   152	        def real_review(x):
   153	            return isinstance(x, dict) and bool(str(x.get("model", "")).strip()) and bool(str(x.get("family", "")).strip()) and isinstance(x.get("findings"), list) \
   154	                and bool(x.get("findings") or x.get("claims_checked")) and not x.get("error")
   155	        acc = [a for a in (mg.get("accepted") or []) if isinstance(a, dict)]
   156	        stale = [a for a in acc if not norm(str(a.get("applied_text", ""))) or norm(str(a.get("applied_text", ""))) not in cur]
   157	        if not (real_review(rv.get("sol")) and real_review(rv.get("carbon"))) or not (acc or str(mg.get("reason", "")).strip()) or stale \
   158	                or str(c.get("day", i)) != str(i):
   159	            crit_bad.append(f"day {i}")
   160	        d = sj_by.get(i, {})
   161	        if d.get("sha256") != ctx.sha(f):
   162	            crit_bad.append(f"day {i} scripts.json hash")
   163	    parts.append(("each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order", all(d == e for d, e, _ in dates), str(dates[:2])))
   164	    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
   165	    parts.append(("each script is tied to a real event with a source link or a human note", not ev_bad, f"bad {ev_bad}"))
   166	    parts.append(("own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block", not bads, "; ".join(bads[:3]) or "8 pass"))
   167	    # planted: a 9-word hook and a begging ending must fail this check's own lint; a clean one must pass
   168	    clean_meta = {"format": "short", "ending_type": "question"}
   169	    clean = {"Hook": 'On-screen text: "We start Monday"\nFirst line: "We start Monday, publicly."', "Script": "We start Monday, publicly. " + "We write down what we build each day and why. " * 6,
   170	             "Ending": 'Line: "What should we build tomorrow?"', "Caption": "Day one.", "On-screen text": "Day one",
   171	             "Shots": "Framing: medium, tripod\nLocation: the table\nCapture: vertical 9:16, 4K, 30 fps\nShot list:\n1. wide"}
   172	    planted = {
   173	        "9-word hook": {**clean, "Hook": 'On-screen text: "One two three four five six seven eight nine"\nFirst line: "One two three four five six seven eight nine"'},
   174	        "begging ending": {**clean, "Ending": 'Line: "Please follow and subscribe for more?"'},
   175	        "no shots block": {**clean, "Shots": ""},
   176	        "promise in the hook": {**clean, "Hook": 'On-screen text: "You will make $10k"\nFirst line: "We start Monday, publicly."'},
   177	        "over-long ending option": {**clean, "Ending": 'A (if yes): "Why?"\nB (if no): "' + "and then what " * 30 + 'next?"'},
   178	    }
   179	    missed = [k for k, v in planted.items() if not judge_script(clean_meta, v)]
   180	    parts.append(("own planted test: a 9-word hook, a begging ending, a missing shots block, a promise in the hook and an over-long ending option each fail; a clean script passes",
   181	                  not judge_script(clean_meta, clean) and not missed, f"clean {judge_script(clean_meta, clean)}; not caught {missed}"))
   182	    parts.append(("every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the current script or a stated reason, and scripts.json carries the file's hash",
   183	                  not crit_bad, f"bad {sorted(set(crit_bad))}"))
   184	    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", expect=r"8 scripts, \d+ pillars .*PASS"))
   185	    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
   186	    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
   187	    parts.append(checklib.tests_part(ctx, "engine test --only script", "script", min_tests=15))
   188	    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   189	    return ctx.all_of(parts)
     1	{
     2	  "note": "Example ids each type must have passed blind (SPEC 6.2, RUBRIC I2). `bin/engine judge summary` sets i2_all_types_pass only when the latest revision of every id listed here passes and no judged example of the type is failing. An example id is the subject without a -rN tail; add an id here before its asset exists so a missing example reads as a failure, not as nothing to judge.",
     3	  "required": {
     4	    "script": ["day1-who-we-are"],
     5	    "email": ["email-warm", "email-cold"],
     6	    "aeo": ["aeo-page"],
     7	    "digest": ["digest-2026-W47"],
     8	    "still": ["carousel", "covers"],
     9	    "video": ["day01-video", "product-film"]
    10	  }
    11	}
     1	{
     2	  "candidate_role": "candidate",
     3	  "items": {
     4	    "candidate": {
     5	      "note": "day1-who-we-are",
     6	      "redactions": 0,
     7	      "shown": {
     8	        "content.txt": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"
     9	      },
    10	      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
    11	      "source_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"
    12	    },
    13	    "comparison": {
    14	      "note": "matched comparison cut",
    15	      "redactions": 0,
    16	      "shown": {
    17	        "content.txt": "3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"
    18	      },
    19	      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt",
    20	      "source_sha256": "3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"
    21	    },
    22	    "slop-1": {
    23	      "note": "slop control",
    24	      "redactions": 0,
    25	      "shown": {
    26	        "content.txt": "3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"
    27	      },
I4_artifacts []
comparison_linked False
critical_ungated_verdicts {'HG3': True, 'HG4': True, 'HG5': True, 'HG6': True, 'HG7': True, 'HG8': True}
scored_records_sha_match True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,json,collections; from pathlib import Path; sys.path.insert(0,str(Path(\"03-pipelines\").resolve())); from verify import findings; r=Path.cwd(); f=findings.compile_findings(r); c=collections.Counter(x.get(\"id\") for x in f if x.get(\"kind\")"'!="review"); print("compiled_duplicate_finding_ids",{k:v for k,v in c.items() if v>1}); raw=[json.loads(s) for s in (r/"08-audit/findings.jsonl").read_text().splitlines() if s]; print("compiled_disk_equal",sorted(json.dumps(x,sort_keys=True) for x in f)==sorted(json.dumps(x,sort_keys=True) for x in raw)); print("open_warn_nit",{s:sum(x.get("severity")==s and x.get("status")=="open" for x in findings.current(f).values()) for s in ("WARN","NIT")}); print("run_all_test_references",sum("runner.run_all(" in line for line in Path("03-pipelines/verify/tests/test_verify.py").read_text().splitlines()))'"'; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
compiled_duplicate_finding_ids {}
compiled_disk_equal True
open_warn_nit {'WARN': 25, 'NIT': 0}
run_all_test_references 0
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

codex
Saved results are consistent: **0/100, 0/9 gates, 34 open BLOCKs; Astra 25/98, gap 25.** All 543 index links resolve and match their hashes. Findings:

- **BLOCK — [checklib.py:182](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:182):** B3, D6 and E2 cannot pass even after their external approvals verify. They supply no `record_ids`, so the helper manufactures another pending approval when `pending_extra` becomes empty. These 10 points remain unreachable. **Fix:** accept explicitly verified external records through the same human-record interface.

- **BLOCK — [runner.py:187](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/runner.py:187):** Overall acceptance requires only Astra’s numeric gap check. An in-memory reproduction returned `earned=98, pass=True` with a stale Astra scorecard. Other independence failures or code-pass/Astra-fail violations can likewise cost only I4’s two points. **Fix:** make Astra freshness, independence, completeness and absence of pass-over-fail violations mandatory acceptance conditions.

- **BLOCK — [codegate.py:145](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/codegate.py:145):** Reviewer identity comes from editable transcript text and an editable `.exit` file. A builder can fabricate both and calculate their hashes; no trusted session receipt proves Sol ran. **Fix:** authenticate review records against a trusted session store or signed runner receipt outside the audited files.

- **BLOCK — [codegate.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/codegate.py:188):** `fixed-after-escalation` skips the exact-byte review token. Updating the record’s source hash lets an old transcript cover subsequently changed code. All 46 check records use this route, and none contains its current token in Sol’s final answer. **Fix:** bind escalation approval to the exact final file hashes and reject later hash substitutions.

- **BLOCK — [HG9.py:37](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG9.py:37):** P01–P12 reviews authenticate transcript bytes, but contain no reviewed source manifest or commit binding. Engine or gate code can change while HG9 still accepts its historical package review. **Fix:** require a reviewer-owned file-hash manifest and compare every covered engine and gate file against it.

- **BLOCK — [astra.py:56](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/astra.py:56):** Astra freshness omits evidence explicitly offered to the scorer: live `data/`, stack configuration, pipeline code, judge configuration, brand files, templates and pilot receipts. Changes there can leave the scorecard “fresh.” **Fix:** hash the complete supplied evidence snapshot, excluding only defined generated verifier outputs.

- **BLOCK — [decisions.py:117](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/decisions.py:117):** Approval digests bind files and record IDs, but omit the statement being approved. I3 merely checks that today’s `what` text mentions “4 or 5” and phone playback. That statement can change without invalidating an existing reply. **Fix:** bind the full attestation and score into the digest or signed carrier text.

- **BLOCK — [daylib.py:30](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/daylib.py:30):** QC acceptance trusts producer-written `pass` fields. Matching the video hash does not prove caption timing, font size, contrast or safe-zone measurements; editing `qc.json` can turn those checks green. **Fix:** independently measure each required property and require the complete set of measurements.

- **BLOCK — [checklib.py:263](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:263):** Ballot recomputation omits required dimensions, score bounds, forced ranking and valid citation positions. An in-memory ballot with one dimension, an invented timestamp and the comparison ranked first was accepted. **Fix:** validate the full ballot schema and recompute every section 6.3 condition from authenticated ballots.

- **BLOCK — [checklib.py:334](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:334):** Panel validation hashes whatever candidate path the key names, without tying it to the delivered example. C2 accepts one newest script panel for eight scripts; the existing candidate points to a frozen audit copy. **Fix:** derive required examples from shipped outputs and require each panel candidate to match the corresponding current output.

- **BLOCK — [HG5.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG5.py:13):** The rights inventory excludes Markdown. All eight daily scripts contain postable captions, yet their week folder and output parent lack `rights.json`; HG5 still records an ungated pass. **Fix:** include publishable Markdown and verify rights coverage against an explicit shipped-asset inventory.

- **BLOCK — [HG8.py:86](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG8.py:86):** HG8 infers “from empty” from refreshed check records while preserving existing examples and audit evidence. Its second pass also reuses the shared command cache. This does not demonstrate the required empty-O/empty-A rebuild. **Fix:** perform an isolated empty-directory rebuild and use fresh command state when checking reproducibility.

- **BLOCK — [astra.py:226](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/astra.py:226):** Transcript scrubbing omits assigned-secret patterns. A synthetic quoted password detected by `secrets_scan.scan_text()` survived unchanged. Separately, `Cmd.record()` preserves a password supplied as the argument following `--password`. **Fix:** use comprehensive shared redaction before persistence, including assignment syntax and adjacent credential arguments.

- **BLOCK — [findings.py:236](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py:236):** Finding reconciliation compares counts rather than identities. Two fixed `B1` rows can satisfy two reviewer BLOCKs, then collapse to one closed finding in `current()`, leaving B2 unaccounted for. **Fix:** reject duplicate disposition IDs and reconcile each reviewer finding individually.

- **BLOCK — [HG4.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG4.py:85):** HG4 ignores the pilot’s network evidence and records an ungated pass despite its receipt explicitly reporting direct `api.anthropic.com` traffic. OAuth explains billing, but does not satisfy the rubric’s zero-host-traffic rule. **Fix:** include pilot traffic receipts in HG4 and fail on documented forbidden-host connections.

- **WARN — [runner.py:269](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/runner.py:269):** Runs share mutable output paths without a run-wide lock. A nightly run, manual run or Astra run can delete or overwrite another run’s records; individual atomic writes do not prevent mixed-run evidence. **Fix:** serialize runs per root or publish complete staged run directories atomically.

- **WARN — [decisions.py:339](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/decisions.py:339):** `post_card()` starts `zs-slack` with the inherited environment, bypassing the sanitization used by other verifier children. An inherited `ANTHROPIC_API_KEY` reaches this child. **Fix:** pass the sanitized tool environment explicitly.

- **WARN — [I4.py:69](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/I4.py:69):** I4 reads its evidence outside the context’s tracking methods. Its saved record has `inputs={}` and `artefacts=[]`; its comparison Markdown is also omitted from the review index. **Fix:** record hashes for the scorecard, transcripts and receipts, register the comparison artifact, and index it.

- **WARN — [test_verify.py:539](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/tests/test_verify.py:539):** None of the 60 tests calls `run_all()` or exercises the CLI acceptance path. They do not prove empty-output rebuilding, score emission on failure, failure exit codes or successful external approvals. **Fix:** add isolated integration tests covering those paths and the negative cases above.

**Count: 15 BLOCK, 4 WARN, 0 NIT.**
hook: Stop
hook: Stop Completed
tokens used
266,536
Saved results are consistent: **0/100, 0/9 gates, 34 open BLOCKs; Astra 25/98, gap 25.** All 543 index links resolve and match their hashes. Findings:

- **BLOCK — [checklib.py:182](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:182):** B3, D6 and E2 cannot pass even after their external approvals verify. They supply no `record_ids`, so the helper manufactures another pending approval when `pending_extra` becomes empty. These 10 points remain unreachable. **Fix:** accept explicitly verified external records through the same human-record interface.

- **BLOCK — [runner.py:187](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/runner.py:187):** Overall acceptance requires only Astra’s numeric gap check. An in-memory reproduction returned `earned=98, pass=True` with a stale Astra scorecard. Other independence failures or code-pass/Astra-fail violations can likewise cost only I4’s two points. **Fix:** make Astra freshness, independence, completeness and absence of pass-over-fail violations mandatory acceptance conditions.

- **BLOCK — [codegate.py:145](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/codegate.py:145):** Reviewer identity comes from editable transcript text and an editable `.exit` file. A builder can fabricate both and calculate their hashes; no trusted session receipt proves Sol ran. **Fix:** authenticate review records against a trusted session store or signed runner receipt outside the audited files.

- **BLOCK — [codegate.py:188](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/codegate.py:188):** `fixed-after-escalation` skips the exact-byte review token. Updating the record’s source hash lets an old transcript cover subsequently changed code. All 46 check records use this route, and none contains its current token in Sol’s final answer. **Fix:** bind escalation approval to the exact final file hashes and reject later hash substitutions.

- **BLOCK — [HG9.py:37](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG9.py:37):** P01–P12 reviews authenticate transcript bytes, but contain no reviewed source manifest or commit binding. Engine or gate code can change while HG9 still accepts its historical package review. **Fix:** require a reviewer-owned file-hash manifest and compare every covered engine and gate file against it.

- **BLOCK — [astra.py:56](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/astra.py:56):** Astra freshness omits evidence explicitly offered to the scorer: live `data/`, stack configuration, pipeline code, judge configuration, brand files, templates and pilot receipts. Changes there can leave the scorecard “fresh.” **Fix:** hash the complete supplied evidence snapshot, excluding only defined generated verifier outputs.

- **BLOCK — [decisions.py:117](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/decisions.py:117):** Approval digests bind files and record IDs, but omit the statement being approved. I3 merely checks that today’s `what` text mentions “4 or 5” and phone playback. That statement can change without invalidating an existing reply. **Fix:** bind the full attestation and score into the digest or signed carrier text.

- **BLOCK — [daylib.py:30](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/daylib.py:30):** QC acceptance trusts producer-written `pass` fields. Matching the video hash does not prove caption timing, font size, contrast or safe-zone measurements; editing `qc.json` can turn those checks green. **Fix:** independently measure each required property and require the complete set of measurements.

- **BLOCK — [checklib.py:263](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:263):** Ballot recomputation omits required dimensions, score bounds, forced ranking and valid citation positions. An in-memory ballot with one dimension, an invented timestamp and the comparison ranked first was accepted. **Fix:** validate the full ballot schema and recompute every section 6.3 condition from authenticated ballots.

- **BLOCK — [checklib.py:334](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/checklib.py:334):** Panel validation hashes whatever candidate path the key names, without tying it to the delivered example. C2 accepts one newest script panel for eight scripts; the existing candidate points to a frozen audit copy. **Fix:** derive required examples from shipped outputs and require each panel candidate to match the corresponding current output.

- **BLOCK — [HG5.py:13](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG5.py:13):** The rights inventory excludes Markdown. All eight daily scripts contain postable captions, yet their week folder and output parent lack `rights.json`; HG5 still records an ungated pass. **Fix:** include publishable Markdown and verify rights coverage against an explicit shipped-asset inventory.

- **BLOCK — [HG8.py:86](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG8.py:86):** HG8 infers “from empty” from refreshed check records while preserving existing examples and audit evidence. Its second pass also reuses the shared command cache. This does not demonstrate the required empty-O/empty-A rebuild. **Fix:** perform an isolated empty-directory rebuild and use fresh command state when checking reproducibility.

- **BLOCK — [astra.py:226](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/astra.py:226):** Transcript scrubbing omits assigned-secret patterns. A synthetic quoted password detected by `secrets_scan.scan_text()` survived unchanged. Separately, `Cmd.record()` preserves a password supplied as the argument following `--password`. **Fix:** use comprehensive shared redaction before persistence, including assignment syntax and adjacent credential arguments.

- **BLOCK — [findings.py:236](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py:236):** Finding reconciliation compares counts rather than identities. Two fixed `B1` rows can satisfy two reviewer BLOCKs, then collapse to one closed finding in `current()`, leaving B2 unaccounted for. **Fix:** reject duplicate disposition IDs and reconcile each reviewer finding individually.

- **BLOCK — [HG4.py:85](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/HG4.py:85):** HG4 ignores the pilot’s network evidence and records an ungated pass despite its receipt explicitly reporting direct `api.anthropic.com` traffic. OAuth explains billing, but does not satisfy the rubric’s zero-host-traffic rule. **Fix:** include pilot traffic receipts in HG4 and fail on documented forbidden-host connections.

- **WARN — [runner.py:269](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/runner.py:269):** Runs share mutable output paths without a run-wide lock. A nightly run, manual run or Astra run can delete or overwrite another run’s records; individual atomic writes do not prevent mixed-run evidence. **Fix:** serialize runs per root or publish complete staged run directories atomically.

- **WARN — [decisions.py:339](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/decisions.py:339):** `post_card()` starts `zs-slack` with the inherited environment, bypassing the sanitization used by other verifier children. An inherited `ANTHROPIC_API_KEY` reaches this child. **Fix:** pass the sanitized tool environment explicitly.

- **WARN — [I4.py:69](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/I4.py:69):** I4 reads its evidence outside the context’s tracking methods. Its saved record has `inputs={}` and `artefacts=[]`; its comparison Markdown is also omitted from the review index. **Fix:** record hashes for the scorecard, transcripts and receipts, register the comparison artifact, and index it.

- **WARN — [test_verify.py:539](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/tests/test_verify.py:539):** None of the 60 tests calls `run_all()` or exercises the CLI acceptance path. They do not prove empty-output rebuilding, score emission on failure, failure exit codes or successful external approvals. **Fix:** add isolated integration tests covering those paths and the negative cases above.

**Count: 15 BLOCK, 4 WARN, 0 NIT.**
