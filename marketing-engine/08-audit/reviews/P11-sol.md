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
session id: 01a1f481-3ec6-7e23-8e5c-89d2f3a9d144
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P11-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the brief, check the code it names, and return findings with file and line references.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; rg -n 'zs-agent-business|marketing-engine|ZAB-68|P11' /Users/zero-suminc./.codex/memories/MEMORY.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md; cat 08-audit/reviews/P11-brief.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'git config --get remote.origin.url; git status --short; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g SPEC.md -g RUBRIC.md -g WORKLIST.json -g package.json -g pyproject.toml -g mise.toml -g .mise.toml ..; rg --files 03-pipelines/measure 03-pipelines/learn 06-templates/dashboard 07-outputs/acceptance-01/learning; ls -la' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../canvas/connectors/package.json
../marketing-engine/01-plan/SPEC.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/01-plan/WORKLIST.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/openai/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/refero/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/design/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/langchain/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/motion/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/memory/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/docs/package.json
06-templates/dashboard/README.md
06-templates/dashboard/dashboard.template.html
07-outputs/acceptance-01/learning/replay-report.txt
07-outputs/acceptance-01/learning/spotcheck.json
07-outputs/acceptance-01/learning/monday.md
07-outputs/acceptance-01/learning/manifest.json
07-outputs/acceptance-01/learning/rights.json
07-outputs/acceptance-01/learning/human-H2.md
07-outputs/acceptance-01/learning/dashboard.json
07-outputs/acceptance-01/learning/dashboard.html
03-pipelines/measure/verify.py
07-outputs/acceptance-01/learning/checks/H2.json
07-outputs/acceptance-01/learning/checks/orphan-demo.txt
07-outputs/acceptance-01/learning/checks/H1.json
07-outputs/acceptance-01/learning/review.facts.json
03-pipelines/learn/verify.py
03-pipelines/learn/calibrate.py
03-pipelines/learn/cli.py
03-pipelines/learn/experiments.py
03-pipelines/learn/dashboard.py
03-pipelines/learn/review.py
03-pipelines/learn/join.py
03-pipelines/learn/__init__.py
03-pipelines/learn/PIPELINE.md
03-pipelines/learn/spotcheck.py
03-pipelines/learn/lift.py
03-pipelines/measure/parsers.py
03-pipelines/measure/__init__.py
03-pipelines/learn/tests/__init__.py
03-pipelines/measure/tests/__init__.py
03-pipelines/learn/tests/test_learn.py
03-pipelines/measure/replay/replay.json
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/replay/generate.py
03-pipelines/measure/replay/ig_insights_dup.json
03-pipelines/measure/windows.py
03-pipelines/measure/cli.py
03-pipelines/measure/business.py
03-pipelines/measure/replay.py
03-pipelines/measure/normalise.py
03-pipelines/measure/tests/test_measure.py
03-pipelines/measure/replay/ig_insights.json
03-pipelines/measure/replay/youtube_analytics.json
03-pipelines/measure/replay/ig_insights_recheck.json
03-pipelines/measure/replay/posts.json
03-pipelines/measure/definitions.py
03-pipelines/measure/PIPELINE.md
03-pipelines/measure/store.py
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
total 24
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 03:28 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   699 Nov 19 06:47 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 02:25 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:52 02-stack
drwxr-xr-x@ 24 zero-suminc.  staff   768 Nov 19 07:31 03-pipelines
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 03:49 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 07:31 07-outputs
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:34 08-audit
-rw-r--r--@  1 zero-suminc.  staff  4705 Nov 19 02:46 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 07:50 data

codex
I’m using the code-review and security-review skills to check correctness and the approval boundaries. The brief is read-only, so I’ll leave the code and generated evidence unchanged.
