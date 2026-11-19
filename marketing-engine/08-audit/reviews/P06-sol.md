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
session id: 01a1f42a-d2fc-7803-98c0-2efd6e1bcf7d
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P06-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the review brief, check the relevant code, and return findings in the requested format.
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
/bin/zsh -lc 'cat 08-audit/reviews/P06-brief.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
# Review brief: marketing-engine package P06 (Cut pipeline, QC and review pack)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md (section 3.4 P4 lists the review pack). Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P06). Nothing is committed; use `git status` and read files directly. You are read-only: do not run renders, whisper, torch workers or anything that spends money; read code and outputs.

## Files owned by P06 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/cut/ (run.py, sensitive.py, seeded.py, review.py, ctc_worker.py, plant_worker.py, cli.py, edl.py, ingest.py, jev.py, pack.py, render.py, takes.py, timing.py, common.py, draw_worker.py, rehearsal*.py, PIPELINE.md, tests/)
- 03-pipelines/qc/ (checks.py, runner.py, pixels.py, cli.py, PIPELINE.md, tests/)
- 06-templates/review/review.template.html
- 07-outputs/acceptance-01/day01/ (v1/, v2/ with full review pack, inputs.json, proof-shot.png, qc.json, change-request-v2.json, seeded-tests.json, recovery-test.json, approval-demo.json, human-open.json)
- assets/renders/day-01/ (work files), assets/raw/, 07-outputs/daily/
- 04-agents/roles/editor.md, 04-agents/roles/qc-inspector.md

## done_when
`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.

## Rubric criteria: D1, D2, D3, D4, D5, D6, D8, HG5 (also HG3 no secrets, HG4 no billed API)
- D1 (2): 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, 20-45 s, no watermark. proxy-480.mp4 4 MB or less. Original footage hashed and unchanged.
- D2 (3): every cut in silence; no dead air over 0.6 s; blackdetect/freezedetect empty; no repeated take (similarity under 0.8); a visible change at least every 4 s.
- D3 (4): re-transcribe render, WER 2% or less vs captions; caption offset median 80 ms / p95 200 ms; no zero/negative cue; last spoken sentence covered; at most two lines; caption box inside safe zone in every sampled frame; font 56 px+; contrast 4.5:1+.
- D4 (3): first frame shows face or real object; hook 7 words or fewer, on screen by 0.5 s until 1.5 s+; first spoken word by 0.4 s; day label present; ending a real question or stakes, never a follow request.
- D5 (2): two-pass loudnorm, -14 LUFS +/- 1, true peak -1 dBTP or lower, measured on the render.
- D6 (4): quiet-word check compares original and post-cut transcripts, every lost content word has an editor decision, seeded lost negation caught; every line traces to day log; sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and planted secret frame caught; redactions.json exists and a human ticks "I looked for anything private" (HUMAN item, must stay open; a model must not be able to write it). Rules 1-9 pass.
- D8 (3): review pack complete; review.html runs offline, replay 2 s either side of each cut, IG and TikTok overlay crops, nine rules, "restore the word at 00:12" entry; v2 in 10 minutes or less, v1 intact, v1 approval fails on v2; unfamiliar-reviewer 90 s test (HUMAN, timed record); killed render replays to one canonical file.
- HG5: rights.json on every postable file with inputs, source, licence, scope, ai_disclosure.

## Builder claims
- v1 and v2 both QC 38/38; only sensitive.human_tick needs a person. 90 s reviewer test has not been run (human item).
- Format 1080x1920 H.264 yuv420p 30 fps 21.4 s, proxy 1.64 MB; WER 0.00% (0/60 words); caption offset median 5 ms p95 25 ms; onset check median 7 ms p95 10 ms; -14.0 LUFS, TP -1.4 dBTP; sensitive scan 0 unmasked over 43 frames (8 Jev-checked, max p(secret) 0.25); negations lost 0.
- `cut seeded` printed ALL CAUGHT (noise-gate-removed "not"; planted secret found 5.5 s and 6.0 s, 7 masks, 0 unmasked on rescan, control 0 hits; planted name fails rule 6 in caption and frame, control passes).
- `cut revise --pick L3=L3-t2` made v2 in 97.7 s; v1_unchanged true; `cut approval-demo` v1 approval fails on v2 (throwaway rehearsal gate store); `cut recover` killed a render mid-job, replay left one final-9x16.mp4 (21.37 s), no partials or staging; `cut replay` identical_edl true with 0 model calls; `pipelines lint` and `scan secrets` clean; 34 unit tests pass.
- Known caveats: final mp4s about 25 MB each and `.gitignore` has `!07-outputs/**/*.mp4` (about 61 MB under day01 gets committed); captions.offset uses the same CTC aligner on both sides (only checks pipeline shift; captions.onset is the independent loudness-based check); hook.day_label OCR reads "DAY 61" for "DAY 01" and the regex was loosened to accept it (weak); ctc_worker.py needs torch/transformers via uv with cached open-weights wav2vec2 (CPU, no spend); v1 edl.removed is empty so "restore the word at 00:MM" cannot resolve; footage is rehearsal, not postable (rights.json internal_rehearsal); safe-zone phone check pending; seeded tests drove fixes (dash and secret-assign patterns, mask bridging, tight-crop OCR).
- Gate bindings for P07: gate.envelope.build, gate.core.authorize, gate.ledger; the request carries video, cover and caption files so approval binds to exact bytes.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: EDL and take picking, silencedetect clamp, cut-in-silence logic, quiet-word and negation check (can a lost negation slip through, content-word list, stemming), caption timing and CTC alignment, loudnorm two-pass, QC check math (percentiles, thresholds, off-by-one, checks that can pass vacuously or are loosened to pass such as the day-label regex), sensitive scan coverage (2 fps sampling gaps, mask bridging, OCR regexes, Jev thresholds), versioning (versions never overwrite, manifest verifies, race between concurrent revise), kill/replay atomicity (staging dir, rename), review.html offline behaviour and replay windows, seeded tests actually exercising the production code path rather than a mock.
2. Gate safety: no publish path (no post, upload, publish call or scope anywhere in cut/ or qc/); approvals bound to exact bytes (video, cover, caption hashes) and an old approval fails on a new version; the human tick (redactions.json, privacy tick) cannot be written by a model or by any pipeline code; no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env); no secrets in manifests, logs, argv records, inputs.json, review.html or the committed outputs (including the planted secret fixtures: are they safe to commit); rehearsal footage clearly marked not postable in rights.json and every shipped file; approval-demo uses a throwaway store and does not touch the real gate ledger; commit of 61 MB of mp4s via the .gitignore exception: judge if that is acceptable or should be avoided.
3. Test quality: do the 34 tests plus the seeded tests prove the done_when claims with real media and measurements, or can they pass vacuously (mocked ffmpeg, no negative cases)? Negative tests present for each QC check (WER over 2%, offset over 80 ms, LUFS off, true peak high, unmasked secret, lost negation, repeated take, dead air, caption outside safe zone, small font, low contrast, hook too long, follow-request ending, version tamper)? Could qc.json be forged and still pass verify_pack?
4. Output quality versus the rubric: D1-D6, D8, HG5 line by line; open the PNG proof-shot, qc.json, rights.json, human-open.json, seeded-tests.json, recovery-test.json, approval-demo.json, change-request-v2.json yourself; do the claims match the files; honest handling of human-open items (D6 tick, D8 90 s test, safe-zone, phone footage); is the weak day-label check recorded as a WARN item in the output; does the review pack contain every file in SPEC 3.4 P4.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

exec
/bin/zsh -lc "rg -n -i 'zs-agent-business|marketing.engine|ZAB-68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
codex
I’m using the code-review and security-review skills to check the claims against the code and saved outputs. This will stay read-only; I won’t render media or run model workers.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'rg --files 03-pipelines/cut 03-pipelines/qc 07-outputs/acceptance-01/day01 06-templates/review 04-agents/roles' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01/seeded-tests.json
07-outputs/acceptance-01/day01/approval-demo.json
04-agents/roles/motion-designer.md
04-agents/roles/email-writer.md
04-agents/roles/still-designer.md
04-agents/roles/qc-inspector.md
04-agents/roles/planner.md
04-agents/roles/mentor.md
04-agents/roles/idea-judge.md
04-agents/roles/scriptwriter.md
04-agents/roles/judge-panel.md
04-agents/roles/editor.md
04-agents/roles/story-miner.md
04-agents/roles/aeo-writer.md
04-agents/roles/intel-scout.md
04-agents/roles/inbox-router.md
04-agents/roles/gatekeeper.md
06-templates/review/review.template.html
07-outputs/acceptance-01/day01/change-request-v2.json
07-outputs/acceptance-01/day01/human-open.json
07-outputs/acceptance-01/day01/recovery-test.json
03-pipelines/cut/takes.py
03-pipelines/cut/sensitive.py
03-pipelines/cut/seeded.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/ctc_worker.py
03-pipelines/cut/common.py
03-pipelines/qc/cli.py
03-pipelines/cut/cli.py
03-pipelines/qc/__init__.py
03-pipelines/cut/timing.py
03-pipelines/cut/plant_worker.py
03-pipelines/cut/review.py
03-pipelines/cut/rehearsal.py
03-pipelines/cut/__init__.py
03-pipelines/cut/rehearsal_script.py
07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png
07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
03-pipelines/qc/runner.py
03-pipelines/qc/PIPELINE.md
03-pipelines/qc/pixels.py
03-pipelines/qc/checks.py
03-pipelines/cut/ingest.py
03-pipelines/cut/run.py
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/pack.py
03-pipelines/cut/edl.py
03-pipelines/cut/jev.py
03-pipelines/cut/render.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
03-pipelines/qc/tests/test_checks.py
03-pipelines/qc/tests/__init__.py
07-outputs/acceptance-01/day01/v1/redactions.json
07-outputs/acceptance-01/day01/v1/original-proxy-360.mp4
07-outputs/acceptance-01/day01/v1/caption-ig.txt
07-outputs/acceptance-01/day01/v1/review.html
07-outputs/acceptance-01/day01/v1/captions.vtt
07-outputs/acceptance-01/day01/v1/post-checklist.md
07-outputs/acceptance-01/day01/v1/edl.json
07-outputs/acceptance-01/day01/v1/final-9x16.mp4
07-outputs/acceptance-01/day01/v1/cut-sheet.md
07-outputs/acceptance-01/day01/v1/qc.json
07-outputs/acceptance-01/day01/v1/proxy-480.mp4
07-outputs/acceptance-01/day01/v1/proof-shot.png
07-outputs/acceptance-01/day01/v1/cover.png
07-outputs/acceptance-01/day01/v1/manifest.json
07-outputs/acceptance-01/day01/v1/rights.json
07-outputs/acceptance-01/day01/v1/inputs.json
07-outputs/acceptance-01/day01/v1/caption-tiktok.txt
07-outputs/acceptance-01/day01/v1/judge.json
07-outputs/acceptance-01/day01/v2/captions.vtt
07-outputs/acceptance-01/day01/v2/redactions.json
07-outputs/acceptance-01/day01/v2/original-proxy-360.mp4
07-outputs/acceptance-01/day01/v2/caption-ig.txt
07-outputs/acceptance-01/day01/v2/post-checklist.md
07-outputs/acceptance-01/day01/v2/review.html
07-outputs/acceptance-01/day01/v2/edl.json
07-outputs/acceptance-01/day01/v2/cut-sheet.md
07-outputs/acceptance-01/day01/v2/qc.json
07-outputs/acceptance-01/day01/v2/proxy-480.mp4
07-outputs/acceptance-01/day01/v2/proof-shot.png
07-outputs/acceptance-01/day01/v2/cover.png
07-outputs/acceptance-01/day01/v2/manifest.json
07-outputs/acceptance-01/day01/v2/rights.json
07-outputs/acceptance-01/day01/v2/inputs.json
07-outputs/acceptance-01/day01/v2/caption-tiktok.txt
07-outputs/acceptance-01/day01/v2/judge.json
07-outputs/acceptance-01/day01/v2/final-9x16.mp4

exec
/bin/zsh -lc 'pwd; git status --short; git config --get remote.origin.url; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g SPEC.md -g RUBRIC.md -g WORKLIST.json ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
git@github.com:ZeroSum-Solutions/zs-agent-business.git
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../marketing-engine/01-plan/SPEC.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/01-plan/WORKLIST.json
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
/bin/zsh -lc 'nl -ba 03-pipelines/cut/run.py; nl -ba 03-pipelines/cut/pack.py; nl -ba 03-pipelines/cut/common.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md; nl -ba 01-plan/SPEC.md; nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
     2	
     3	    produce()  one version of one day. `engine cut run` makes v1; `engine cut revise` makes v(n+1) from a change request.
     4	    replay()   rebuild a version's EDL from its stored inputs (no model call) and compare it with the stored one.
     5	
     6	Rules this module keeps:
     7	  * a version folder is never overwritten: a finished one (it has manifest.json) is refused;
     8	  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
     9	  * the model (Opus 5.5) may only choose among complete takes; a deterministic score is the fallback.
    10	"""
    11	from __future__ import annotations
    12	
    13	import hashlib
    14	import json
    15	import os
    16	import re
    17	import shutil
    18	import time
    19	from pathlib import Path
    20	
    21	from _lib import atomic, manifest as mf, models, runlog
    22	from _lib.hashing import sha256_file
    23	from _lib.paths import engine_root
    24	
    25	from . import common as cm
    26	from . import edl as edlmod
    27	from . import ingest as ing
    28	from . import pack as pk
    29	from . import render as rnd
    30	from . import review as rv
    31	from . import sensitive as sens
    32	from . import takes as tk
    33	from . import timing
    34	
    35	PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
    36	              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
    37	              "review.html", "final-9x16.mp4"]
    38	EXTRA_FILES = ["inputs.json", "proof-shot.png", "original-proxy-360.mp4"]
    39	ORIGINAL_PROXY_KBPS = 110
    40	
    41	
    42	def say(msg: str) -> None:
    43	    print(f"[cut] {msg}", flush=True)
    44	
    45	
    46	# ---- transcript and take choice ------------------------------------------------------------------
    47	def transcript(i: dict, work: Path) -> list[dict]:
    48	    cache = work.parent / "_cache" / f"transcript-{i['sha256'][:8]}.json"
    49	    if cache.exists():
    50	        return json.loads(cache.read_text())
    51	    cache.parent.mkdir(parents=True, exist_ok=True)
    52	    say("transcribing the footage (whisper large-v3-turbo, one run per utterance)")
    53	    words = timing.transcribe_timed(Path(i["wav16"]), prompt=cm.lexicon_prompt(), workdir=work,
    54	                                    progress=lambda a, b: print(f"\r[cut]   utterance {a}/{b}", end="", flush=True))
    55	    print()
    56	    atomic.atomic_write_json(cache, words)
    57	    return words
    58	
    59	
    60	def ask_opus(handle=None, rehearsal: bool = False):
    61	    def ask(prompt: str) -> str:
    62	        r = models.call_model("claude", prompt, model="claude-opus-5-5", pipeline="cut", step="pick-takes", timeout=300,
    63	                              rehearsal=rehearsal, handle=handle)
    64	        if not r.ok:
    65	            raise cm.CutError(f"model call failed: {(getattr(r, 'error', '') or '')[:120]}")
    66	        return r.text
    67	    return ask
    68	
    69	
    70	def take_choice(words: list[dict], script: dict, samples, sr: int, *, ask=None) -> tuple[list[dict], dict, dict]:
    71	    tks, chatter = tk.map_takes(words, script["lines"])
    72	    by_line: dict[str, list[dict]] = {l["id"]: [] for l in script["lines"]}
    73	    for t in tks:
    74	        lo, hi = int(t["s"] * sr), int(t["e"] * sr)
    75	        by_line[t["line"]].append(tk.candidate(t, cm.rms_db(samples, lo, hi)))
    76	    empty = [k for k, v in by_line.items() if not v]
    77	    if empty:
    78	        raise cm.CutError(f"no take found for line(s) {empty}: film them again")
    79	    picks = tk.choose(by_line, ask_model=ask)
    80	    return tks, picks, {"chatter": len(chatter), "candidates": by_line}
    81	
    82	
    83	# ---- change requests -------------------------------------------------------------------------------
    84	def parse_note(note: str) -> dict:
    85	    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
    86	    time), 'hook: <text>', 'use L3-t2' (take swap)."""
    87	    o: dict = {"restore_at": [], "picks": {}}
    88	    for m in re.finditer(r"restore[^0-9]{0,40}(\d{1,2}):(\d{2})", note, re.I):
    89	        o["restore_at"].append(int(m.group(1)) * 60 + int(m.group(2)))
    90	    for m in re.finditer(r"\buse\s+(L\d+)-(t\d+)", note, re.I):
    91	        o["picks"][m.group(1).upper()] = f"{m.group(1).upper()}-{m.group(2).lower()}"
    92	    m = re.search(r"hook\s*:\s*(.+)$", note, re.I)
    93	    if m:
    94	        o["hook"] = m.group(1).strip()
    95	    return o
    96	
    97	
    98	def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
    99	    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
   100	    out = []
   101	    rm = {round(r["src_s"], 3): r for r in base_edl["removed"]}
   102	    for t in at_s:
   103	        best = None
   104	        for c in base_edl["cuts"]:
   105	            r = rm.get(round(c["src_before"], 3))
   106	            if r is None:
   107	                continue
   108	            weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
   109	            d = abs(c["out_t"] - t) + weight
   110	            if best is None or d < best[0]:
   111	                best = (d, c, r)
   112	        if best is None:
   113	            raise cm.CutError("the cut has no removed stretch to restore")
   114	        out.append({"at": t, "src_s": best[2]["src_s"], "out_t": best[1]["out_t"], "what": best[2]["what"], "why": best[2]["why"]})
   115	    return out
   116	
   117	
   118	# ---- the run -----------------------------------------------------------------------------------------
   119	def display_question(text: str) -> str:
   120	    return re.sub(r"(\w+)(\?)$", r"*\1*\2", text)
   121	
   122	
   123	def make_original_proxy(src: Path, dst: Path) -> Path:
   124	    cm.ffmpeg(["-i", str(src), "-vf", "scale=360:640:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow", "-b:v", f"{ORIGINAL_PROXY_KBPS}k",
   125	               "-maxrate", f"{int(ORIGINAL_PROXY_KBPS * 1.5)}k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "28k",
   126	               "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=900)
   127	    return dst
   128	
   129	
   130	def done(pack_dir: Path) -> bool:
   131	    return (pack_dir / "manifest.json").exists()
   132	
   133	
   134	def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
   135	            overrides: dict | None = None, ask: bool = True, qc_run: bool = True) -> dict:
   136	    from qc import runner as qcr
   137	    root = root or engine_root()
   138	    t0 = time.monotonic()
   139	    pack_dir, work = cm.pack_dir(day, version, root), cm.work_dir(day, version, root)
   140	    if done(pack_dir):
   141	        raise cm.CutError(f"{pack_dir} is a finished version and is never overwritten. Make the next one: engine cut revise --day {cm.day_tag(day)} --note ...")
   142	    pack_dir.mkdir(parents=True, exist_ok=True)
   143	    work.mkdir(parents=True, exist_ok=True)
   144	    script = json.loads((cm.raw_dir(day, root) / "script.json").read_text())
   145	    src_doc = json.loads((cm.raw_dir(day, root) / "source.json").read_text())
   146	    internal = src_doc["kind"] == "internal_rehearsal"
   147	    with runlog.run("cut", f"day{cm.day_tag(day)}-v{version}", rehearsal=internal) as h:
   148	        say(f"day {cm.day_tag(day)} v{version}: ingest")
   149	        i = ing.ingest(day, work, root)
   150	        samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   151	        lv = timing.loudness(samples16, sr16)
   152	        words = base["transcript"] if base else transcript(i, work)
   153	        ov = dict(overrides or {})
   154	        ov.setdefault("picks", {})
   155	        tks, new_picks, cand = take_choice(words, script, samples16, sr16, ask=(ask_opus(h, internal) if (ask and not base) else None))
   156	        picks = base["picks"] if base else new_picks
   157	        pick_ids = {ln: (ov["picks"].get(ln) or picks[ln]["pick"]) for ln in [l["id"] for l in script["lines"]]}
   158	        for ln, tid in ov["picks"].items():
   159	            if tid not in {t["id"] for t in tks}:
   160	                raise cm.CutError(f"no take {tid}: the footage has {sorted(t['id'] for t in tks if t['line'] == ln)} for {ln}")
   161	            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
   162	        line_order = [l["id"] for l in script["lines"]]
   163	        restore_src = list(ov.get("restore_src", []))
   164	        edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, line_order, lv, i["duration_s"], restore=tuple(restore_src))
   165	        edl["settings"]["restore_src"] = restore_src
   166	        hook = ov.get("hook") or script["hook"]
   167	        q_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
   168	        plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_line["text"]))
   169	        inputs = {"schema": "cut-inputs-v1", "day": int(day), "version": version, "total": int(script.get("total", 66)),
   170	                  "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
   171	                  "script": script, "hook": hook, "question": q_line["text"], "ai_generated": internal,
   172	                  "transcript": words, "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"],
   173	                  "take_stats": {"chatter_utterances": cand["chatter"], "takes": len(tks)}}
   174	        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
   175	        atomic.atomic_write_json(pack_dir / "edl.json", edl)
   176	
   177	        # render (killed mid-job: staging is cleared on the next run and one canonical file is published atomically)
   178	        final = pack_dir / "final-9x16.mp4"
   179	        scan1: dict = {}
   180	
   181	        def masker(clip: Path) -> Path:
   182	            say("sensitive scan of the cut footage (OCR, patterns, Jev)")
   183	            out, s1, masks, _last = sens.mask_loop(clip, work, work / "footage-masked.mp4", handle=h)
   184	            scan1.update(s1)
   185	            scan1["pending_masks"] = masks
   186	            if masks:
   187	                say(f"masked {len(masks)} region(s)")
   188	            return out
   189	
   190	        say(f"render {edl['duration']:.2f} s (HyperFrames daily-v1)")
   191	        r = rnd.render_final(edl, plan, Path(i["video"]), Path(i["audio48"]), work, final, masker=masker)
   192	        say(f"loudness {r['loudness']['integrated_lufs']} LUFS, true peak {r['loudness']['true_peak_dbtp']} dBTP")
   193	
   194	        # the second scan runs on the shipped file
   195	        say("sensitive scan of the shipped file")
   196	        s2 = sens.scan(final, work / "scan2", handle=h)
   197	        red = sens.finish(scan1 or s2, s2, scan1.get("pending_masks", []))
   198	        atomic.atomic_write_json(pack_dir / "redactions.json", red)
   199	
   200	        # review extras
   201	        say("proxy, cover, proof shot, captions")
   202	        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
   203	        rnd.make_cover(final, pack_dir / "cover.png", 1.0)
   204	        l5 = [w for w in edl["words"] if w["line"] == "L5"]
   205	        proof_t = (l5[0]["s"] + 0.9) if l5 else edl["duration"] / 2
   206	        rnd.frame_png(final, proof_t, pack_dir / "proof-shot.png")
   207	        if not (pack_dir / "original-proxy-360.mp4").exists():
   208	            make_original_proxy(Path(i["video"]), pack_dir / "original-proxy-360.mp4")
   209	        cues = edlmod.caption_cues(edl)
   210	        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
   211	        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
   212	        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
   213	        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
   214	        rights = pk.rights_for(int(day), src_doc, f"script.json", "final-9x16.mp4")
   215	        mf.write_rights_json(pack_dir / "rights.json", rights)
   216	        atomic.atomic_write_json(pack_dir / "judge.json", pk.judge_doc(inputs, None))
   217	
   218	        # QC (measures the shipped file)
   219	        say("QC")
   220	        qc = qcr.qc_pack(pack_dir, work / "qc", root=root)
   221	        quiet = qc["quiet_words"]
   222	        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
   223	        atomic.atomic_write_text(pack_dir / "post-checklist.md",
   224	                                 pk.post_checklist(int(day), version, rights, internal, internal, qc, True))
   225	        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version)
   226	        write_manifest(pack_dir, root, i, qc, rights, internal, h, version)
   227	        h.end("ok")
   228	    wall = round(time.monotonic() - t0, 1)
   229	    atomic.atomic_write_json(work / "timing.json", {"wall_s": wall, "version": version, "note": note})
   230	    say(f"v{version} done in {wall:.0f} s: QC {'PASS' if qc['passed'] else 'FAIL'} ({qc['required_passed']}/{qc['required']})")
   231	    return {"pack": str(pack_dir), "qc": qc, "wall_s": wall}
   232	
   233	
   234	def write_manifest(pack_dir: Path, root: Path, i: dict, qc: dict, rights: dict, internal: bool, h, version: int) -> Path:
   235	    mb = mf.ManifestBuilder("cut", pack_dir, run_id=h.run_id, rights=rights, internal_rehearsal=internal)
   236	    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
   237	    for f, role in ((raw / i["file"], "source-footage"), (raw / "script.json", "script")):
   238	        # relative, not resolved: `assets/` is a symlink to shared storage and the manifest must read the same on any machine
   239	        mb._inputs.append({"path": os.path.relpath(f, pack_dir).replace(os.sep, "/"), "sha256": sha256_file(f),
   240	                           "bytes": f.stat().st_size, "role": role})
   241	    for name in PACK_FILES + EXTRA_FILES:
   242	        if name != "manifest.json" and (pack_dir / name).exists():
   243	            mb.add_output(pack_dir / name, "pack-file")
   244	    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
   245	                 {"model": "whisper-cli large-v3-turbo", "role": "transcript and QC re-transcription"},
   246	                 {"model": "jev-latest", "role": "sensitive-scan image check"}]
   247	    mb.tools = cm.tool_versions()
   248	    mb.prompt_versions = {"take-choice": "cut-takes-v1"}
   249	    mb.ai_generated = bool(internal)
   250	    mb.qc = {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
   251	             "needs_person": qc["needs_person"], "file": "qc.json", "sha256": qc["sha256"]}
   252	    mb.judge = {"status": "partial", "file": "judge.json"}
   253	    mb.extra = {"version": version, "final": "final-9x16.mp4", "postable": not internal}
   254	    return mb.write()
   255	
   256	
   257	def latest_version(day, root: Path | None = None) -> int:
   258	    d = cm.day_out_dir(day, root)
   259	    vs = [int(p.name[1:]) for p in d.glob("v[0-9]*") if (p / "manifest.json").exists()]
   260	    return max(vs) if vs else 0
   261	
   262	
   263	def run_day(day, *, root: Path | None = None, ask: bool = True) -> dict:
   264	    n = latest_version(day, root)
   265	    if n:
   266	        raise cm.CutError(f"day {cm.day_tag(day)} already has v{n}. A new version comes from a change request: engine cut revise.")
   267	    return produce(day, 1, root=root, ask=ask)
   268	
   269	
   270	def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None) -> dict:
   271	    root = root or engine_root()
   272	    n = latest_version(day, root)
   273	    if not n:
   274	        raise cm.CutError("there is no version to revise; run `engine cut run` first")
   275	    base_dir = cm.pack_dir(day, n, root)
   276	    base = json.loads((base_dir / "inputs.json").read_text())
   277	    base_edl = json.loads((base_dir / "edl.json").read_text())
   278	    ov = parse_note(note)
   279	    for p in pick or []:
   280	        ln, tid = p.split("=")
   281	        ov["picks"][ln] = tid
   282	    if hook:
   283	        ov["hook"] = hook
   284	    resolved = resolve_restore(base_edl, ov.pop("restore_at"))
   285	    ov["restore_src"] = [r["src_s"] for r in resolved] + list(base.get("overrides", {}).get("restore_src", []))
   286	    ov["restored"] = resolved
   287	    for k in ("hook",):
   288	        if k not in ov and base.get("overrides", {}).get(k):
   289	            ov[k] = base["overrides"][k]
   290	    ov["picks"] = {**base.get("overrides", {}).get("picks", {}), **ov["picks"]}
   291	    if not (resolved or ov["picks"] != base.get("overrides", {}).get("picks", {}) or "hook" in ov):
   292	        raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
   293	    out = produce(day, n + 1, root=root, base=base, note=note, overrides=ov)
   294	    new_dir = cm.pack_dir(day, n + 1, root)
   295	    atomic.atomic_write_json(cm.day_out_dir(day, root) / f"change-request-v{n + 1}.json", {
   296	        "schema": "change-request-v1", "from_version": n, "to_version": n + 1, "note": note, "resolved": resolved,
   297	        "wall_s": out["wall_s"], "limit_s": 600, "within_limit": out["wall_s"] <= 600,
   298	        "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
   299	        "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
   300	    return out
   301	
   302	
   303	def verify_pack(pack_dir: Path) -> dict:
   304	    rep = mf.verify(pack_dir / "manifest.json")
   305	    missing = [f for f in PACK_FILES if not (pack_dir / f).exists()]
   306	    return {"ok": rep.ok and not missing, "checked": rep.checked, "problems": rep.problems, "missing": missing}
   307	
   308	
   309	def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
   310	    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
   311	    root = root or engine_root()
   312	    v = version or latest_version(day, root)
   313	    pack_dir = cm.pack_dir(day, v, root)
   314	    inp = json.loads((pack_dir / "inputs.json").read_text())
   315	    stored = json.loads((pack_dir / "edl.json").read_text())
   316	    tmp = cm.work_dir(day, v, root) / "replay"
   317	    i = ing.ingest(day, tmp, root)
   318	    samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   319	    lv = timing.loudness(samples16, sr16)
   320	    tks, _ = tk.map_takes(inp["transcript"], inp["script"]["lines"])
   321	    ov = inp.get("overrides", {})
   322	    pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
   323	    edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
   324	                           restore=tuple(ov.get("restore_src", [])))
   325	    edl["settings"]["restore_src"] = list(ov.get("restore_src", []))
   326	    same = json.dumps(edl, sort_keys=True) == json.dumps(stored, sort_keys=True)
   327	    doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
   328	           "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
   329	           "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
   330	    return doc
     1	"""The review pack: the documents a person reads before approving (SPEC 3.4). Pure functions of the run's facts, so a
     2	replay writes the same bytes. Plain, short sentences."""
     3	from __future__ import annotations
     4	
     5	import json
     6	from pathlib import Path
     7	
     8	from _lib import manifest as mf
     9	
    10	from . import common as cm
    11	
    12	
    13	def ts(t: float, ms: bool = True) -> str:
    14	    m, s = divmod(max(0.0, t), 60)
    15	    return f"{int(m):02d}:{s:06.3f}" if ms else f"{int(m):02d}:{int(s):02d}"
    16	
    17	
    18	def phrases(cues: list[dict], max_words: int = 4, gap: float = 0.35) -> list[dict]:
    19	    """Group word cues into reading chunks: a sentence end, four words or a pause closes one."""
    20	    out, cur = [], []
    21	    for c in cues:
    22	        if cur and (len(cur) >= max_words or c["s"] - cur[-1]["e"] > gap or cur[-1]["w"].rstrip().endswith((".", "?", "!"))):
    23	            out.append(cur)
    24	            cur = []
    25	        cur.append(c)
    26	    if cur:
    27	        out.append(cur)
    28	    return [{"s": g[0]["s"], "e": g[-1]["e"], "text": " ".join(x["w"] for x in g)} for g in out]
    29	
    30	
    31	def vtt(cues: list[dict]) -> str:
    32	    lines = ["WEBVTT", ""]
    33	    for i, p in enumerate(phrases(cues), 1):
    34	        lines += [str(i), f"{ts(p['s'])} --> {ts(p['e'])}".replace(":0", ":0"), p["text"], ""]
    35	    return "\n".join(lines).replace("00:", "00:", 1)
    36	
    37	
    38	def vtt_time(t: float) -> str:
    39	    h, rem = divmod(t, 3600)
    40	    m, s = divmod(rem, 60)
    41	    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"
    42	
    43	
    44	def vtt_file(cues: list[dict]) -> str:
    45	    out = ["WEBVTT", ""]
    46	    for i, p in enumerate(phrases(cues), 1):
    47	        out += [str(i), f"{vtt_time(p['s'])} --> {vtt_time(p['e'])}", p["text"], ""]
    48	    return "\n".join(out)
    49	
    50	
    51	def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
    52	    rehearsal = source["kind"] == "internal_rehearsal"
    53	    if rehearsal:
    54	        return mf.rights_line(
    55	            inputs=[f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"],
    56	            source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
    57	            licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
    58	            scope="not postable: internal rehearsal, review and QC proof only",
    59	            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
    60	            internal_rehearsal=True)
    61	    return mf.rights_line(
    62	        inputs=[f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"],
    63	        source=source.get("consent_source", "team member phone footage"), licence="owned by ZeroSum Solutions; speaker consent on the ticket",
    64	        scope="our own accounts, one post per day", ai_disclosure="none")
    65	
    66	
    67	def post_checklist(day: int, version: int, rights: dict, ai_generated: bool, internal: bool, qc: dict, tick_pending: bool) -> str:
    68	    L = [f"# Post checklist: day {day:02d}, v{version}", ""]
    69	    if internal:
    70	        L += ["**Internal rehearsal. Do not post this file.** It proves the pipeline. Post only a cut made from phone footage.", ""]
    71	    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",
    72	          "1. Open `review.html`. Check the proof shot, the rights line and the captions (about a minute).",
    73	          "2. Tick \"I looked for anything private\" on `review.html`, or send the exported tick file.",
    74	          "3. Reply `approve <12 hex>` on the Slack card. The approval binds to these exact bytes; a v2 needs its own.",
    75	          "4. Post `final-9x16.mp4` by hand from the handoff folder, with the text in `caption-ig.txt` or `caption-tiktok.txt`.",
    76	          "5. Set the cover to `cover.png`. Check the caption sits inside the platform overlay (review page, overlay tab).",
    77	          "6. Reply with the post URL. Code checks that it resolves."]
    78	    if ai_generated:
    79	        L += ["7. **Turn on the AI label** on the platform (`ai_generated` is true: " + rights["ai_disclosure"] + ")."]
    80	    L += ["", "## Rights line", "", mf.rights_text(rights), "",
    81	          "## QC", "", f"{qc['required_passed']} of {qc['required']} required checks pass."]
    82	    if qc["needs_person"]:
    83	        L += ["", "Needs a person: " + ", ".join(qc["needs_person"]) + "."]
    84	    if tick_pending:
    85	        L += ["", "The privacy tick is still empty."]
    86	    return "\n".join(L) + "\n"
    87	
    88	
    89	def post_texts(script: dict, day: int, total: int, ai_generated: bool) -> tuple[str, str]:
    90	    q = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])["text"]
    91	    hook = script["hook"].replace("*", "")
    92	    ig = (f"{hook}\n\nDay {day} of {total}. Three friends, one company, one short video every day.\n\n{q}\n\n"
    93	          "#buildinpublic #startup #ai")
    94	    tt = f"{hook} Day {day} of {total}. {q} #buildinpublic #ai"
    95	    if ai_generated:
    96	        ig += "\n\n(AI label on: synthetic voice.)"
    97	        tt += " (AI label on)"
    98	    return ig + "\n", tt + "\n"
    99	
   100	
   101	def cut_sheet(day: int, version: int, script: dict, inputs: dict, edl: dict, qc: dict, quiet: dict, rights: dict, note: str | None) -> str:
   102	    L = [f"# Cut sheet: day {day:02d}, v{version}", "",
   103	         f"Script `{script['schema']}`: {script['title']}. Source `{inputs['source']['file']}` (sha256 {inputs['source']['sha256'][:12]}), "
   104	         f"{inputs['source']['duration_s']:.1f} s of footage, cut to {edl['duration']:.2f} s.", ""]
   105	    if note:
   106	        L += [f"Change request that made this version: **{note}**", ""]
   107	    L += ["## Take choice", "", "| line | script | pick | by | why |", "|---|---|---|---|---|"]
   108	    for l in script["lines"]:
   109	        p = inputs["picks"][l["id"]]
   110	        L.append(f"| {l['id']} | {l['text']} | {p['pick']} | {p['source']} | {p['reason'][:120]} |")
   111	    L += ["", f"Pick notes: {inputs['picks'].get('_note', '')}", "", "## Cuts", "",
   112	          "| # | output time | source before | source after | level before | level after | in silence |", "|---|---|---|---|---|---|---|"]
   113	    for i, c in enumerate(edl["cuts"], 1):
   114	        L.append(f"| {i} | {ts(c['out_t'])} | {ts(c['src_before'])} | {ts(c['src_after'])} | {c['level_before_db']} dB | "
   115	                 f"{c['level_after_db']} dB | {'yes' if c['in_silence'] else 'NO'} |")
   116	    L += ["", "## Removed", ""]
   117	    for r in edl["removed"]:
   118	        L.append(f"- {ts(r['src_s'])} to {ts(r['src_e'])} (source, take {r['take']}): {r['what']}. {r['why']}.")
   119	    L += ["", "## Quiet-word check", "",
   120	          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
   121	          f"{len(quiet['misheard'])} words the transcript heard differently (sound present, locked to the script spelling).", ""]
   122	    for x in quiet["misheard"]:
   123	        L.append(f"- {ts(x['s'])} caption `{x['word']}`: sound present ({x['relative_db']} dB re speech), transcript differs.")
   124	    L += ["", "## Zooms", "", "Punch-ins alternate 100% and 108% on every jump cut: " +
   125	          ", ".join(f"{ts(s['out_in'], False)} {int(s['zoom'] * 100)}%" for s in edl["segments"]) + ".", "",
   126	          "## QC", "", "| check | result | value | limit |", "|---|---|---|---|"]
   127	    for c in qc["checks"]:
   128	        L.append(f"| {c['id']} | {'pass' if c['pass'] else ('HUMAN' if c['level'] == 'human' else 'FAIL')} | {str(c['value'])[:70]} | {c['limit']} |")
   129	    L += ["", "## Rights", "", mf.rights_text(rights), "",
   130	          "## Shot list for the phone version", "", *[f"- {s}" for s in script.get("shots", [])], ""]
   131	    return "\n".join(L)
   132	
   133	
   134	def judge_doc(inputs: dict, jev_text: dict | None) -> dict:
   135	    return {"schema": "judge-v1", "status": "partial",
   136	            "panel": {"status": "not run", "why": "the blind panel (Sol, Carbon, Grok, a fresh Opus) is `engine judge run` and needs a locked key and a calibrated rubric; "
   137	                                                  "this package writes the slot and the command",
   138	                      "command": "bin/engine judge pack --asset <final-9x16.mp4> then bin/engine judge run"},
   139	            "jev": jev_text or {"status": "not run"},
   140	            "editor_model": inputs["picks"].get("_note", "")}
     1	"""Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
     2	
     3	Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
     4	reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
     5	--with pillow` child (see draw_worker.py).
     6	"""
     7	from __future__ import annotations
     8	
     9	import array
    10	import glob
    11	import json
    12	import math
    13	import os
    14	import re
    15	import shutil
    16	import subprocess
    17	import wave
    18	from pathlib import Path
    19	
    20	from _lib import envsafe
    21	from _lib.hashing import sha256_file
    22	from _lib.paths import engine_root
    23	
    24	FPS = 30
    25	W, H = 1080, 1920
    26	HF = "hyperframes@0.9.70"
    27	SR = 48000
    28	
    29	
    30	class CutError(RuntimeError):
    31	    """A pipeline step refused or failed. The message names the step and the number."""
    32	
    33	
    34	def day_tag(day: int | str) -> str:
    35	    return f"{int(day):02d}"
    36	
    37	
    38	def raw_dir(day, root: Path | None = None) -> Path:
    39	    return (root or engine_root()) / "assets" / "raw" / f"day-{day_tag(day)}"
    40	
    41	
    42	def work_dir(day, version: int, root: Path | None = None) -> Path:
    43	    return (root or engine_root()) / "assets" / "renders" / f"day-{day_tag(day)}" / f"v{version}"
    44	
    45	
    46	def pack_dir(day, version: int, root: Path | None = None) -> Path:
    47	    return (root or engine_root()) / "07-outputs" / "acceptance-01" / f"day{day_tag(day)}" / f"v{version}"
    48	
    49	
    50	def day_out_dir(day, root: Path | None = None) -> Path:
    51	    return (root or engine_root()) / "07-outputs" / "acceptance-01" / f"day{day_tag(day)}"
    52	
    53	
    54	def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
    55	    kw.setdefault("capture_output", True)
    56	    kw.setdefault("text", True)
    57	    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
    58	    if check and r.returncode != 0:
    59	        raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
    60	    return r
    61	
    62	
    63	def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
    64	    return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
    65	
    66	
    67	def probe(path: str | Path) -> dict:
    68	    r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
    69	    if r.returncode != 0:
    70	        raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
    71	    return json.loads(r.stdout)
    72	
    73	
    74	def duration(path: str | Path) -> float:
    75	    return float(probe(path)["format"]["duration"])
    76	
    77	
    78	def tool_versions() -> dict:
    79	    out = {}
    80	    for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
    81	                           ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
    82	                           ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
    83	        r = sh(argv, timeout=30)
    84	        m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
    85	        out[name] = m.group(1) if m else "not found"
    86	    real = os.path.realpath(shutil.which("whisper-cli") or "")
    87	    m = re.search(r"whisper\.cpp/([^/]+)/", real)
    88	    out["whisper-cli"] = m.group(1) if m else "not found"
    89	    out["whisper-model"] = "large-v3-turbo"
    90	    out["hyperframes"] = HF.split("@")[1]
    91	    return out
    92	
    93	
    94	# ---- whisper -------------------------------------------------------------------------------
    95	def whisper_model() -> Path:
    96	    from _lib import versions
    97	    lock = versions.load_lock()
    98	    pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
    99	    hits = sorted(glob.glob(pat))
   100	    if not hits:
   101	        raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
   102	    return Path(hits[0])
   103	
   104	
   105	def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
   106	    """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""
   107	    p = (root or engine_root()) / "05-brand" / "lexicon.txt"
   108	    terms = [t.strip() for t in p.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
   109	    out = ""
   110	    for t in terms:
   111	        if len(out) + len(t) + 2 > limit:
   112	            break
   113	        out += t + ", "
   114	    return out.rstrip(", ") + "."
   115	
   116	
   117	def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
   118	    ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
   119	    return dst
   120	
   121	
   122	def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
   123	    """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
   124	    workdir = workdir or wav.parent
   125	    stem = workdir / (wav.stem + ".whisper")
   126	    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
   127	            "-np", "-nt", "--dtw", "large.v3.turbo", "-sow", "-ml", "1"]
   128	    if prompt:
   129	        argv += ["--prompt", prompt]
   130	    r = sh(argv, timeout=1800)
   131	    js = Path(str(stem) + ".json")
   132	    if r.returncode != 0 or not js.is_file():
   133	        raise CutError(f"whisper-cli failed (exit {r.returncode}): {(r.stderr or '')[-300:]}")
   134	    return parse_whisper_json(json.loads(js.read_text(encoding="utf-8")))
   135	
   136	
   137	def parse_whisper_json(d: dict) -> list[dict]:
   138	    """One entry per word. The word's span is its first and last real token (the trailing '.' token is what
   139	    whisper stretches over a pause, so it is left out)."""
   140	    words: list[dict] = []
   141	    for seg in d.get("transcription", []):
   142	        toks = [t for t in seg.get("tokens", []) if not t["text"].startswith("[_")]
   143	        text = seg.get("text", "").strip()
   144	        if not text:
   145	            continue
   146	        core = [t for t in toks if re.search(r"[A-Za-z0-9]", t["text"])] or toks
   147	        s = (core[0] if core else seg)["offsets"]["from"] / 1000.0
   148	        e = (core[-1] if core else seg)["offsets"]["to"] / 1000.0
   149	        p = min((t["p"] for t in core), default=0.0)
   150	        words.append({"w": text, "s": round(s, 3), "e": round(max(e, s), 3), "p": round(p, 3)})
   151	    return words
   152	
   153	
   154	def clamp_words(words: list[dict], sil: list[tuple[float, float]], *, min_len: float = 0.06) -> list[dict]:
   155	    """Step 4: clamp word ends with silencedetect. A word never ends inside a silence and never starts inside one:
   156	    its end is pulled back to the silence start, its start pushed on to the silence end."""
   157	    out = []
   158	    for w in words:
   159	        s, e = w["s"], w["e"]
   160	        for a, b in sil:
   161	            if a < e <= b + 1e-6 and a > s + min_len / 2:
   162	                e = a
   163	            if a - 1e-6 <= s < b and b < e - min_len / 2:
   164	                s = b
   165	        out.append({**w, "s": round(s, 3), "e": round(max(e, s + 0.02), 3)})
   166	    return out
   167	
   168	
   169	# ---- silence --------------------------------------------------------------------------------
   170	def silences(path: Path, *, noise_db: float = -38.0, min_d: float = 0.12) -> list[tuple[float, float]]:
   171	    r = sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af",
   172	            f"silencedetect=noise={noise_db}dB:d={min_d}", "-f", "null", "-"], timeout=600)
   173	    out, cur = [], None
   174	    for line in (r.stderr or "").splitlines():
   175	        m = re.search(r"silence_start: (-?[\d.]+)", line)
   176	        if m:
   177	            cur = max(0.0, float(m.group(1)))
   178	        m = re.search(r"silence_end: ([\d.]+)", line)
   179	        if m and cur is not None:
   180	            out.append((cur, float(m.group(1))))
   181	            cur = None
   182	    if cur is not None:
   183	        out.append((cur, duration(path)))
   184	    return out
   185	
   186	
   187	# ---- WAV maths (stdlib) ---------------------------------------------------------------------
   188	def read_wav(path: Path) -> tuple[array.array, int]:
   189	    with wave.open(str(path), "rb") as w:
   190	        if w.getsampwidth() != 2 or w.getnchannels() != 1:
   191	            raise CutError(f"{path.name}: need 16-bit mono WAV")
   192	        a = array.array("h")
   193	        a.frombytes(w.readframes(w.getnframes()))
   194	        return a, w.getframerate()
   195	
   196	
   197	def write_wav(path: Path, samples, sr: int = SR) -> Path:
   198	    a = samples if isinstance(samples, array.array) else array.array("h", samples)
   199	    with wave.open(str(path), "wb") as w:
   200	        w.setnchannels(1)
   201	        w.setsampwidth(2)
   202	        w.setframerate(sr)
   203	        w.writeframes(a.tobytes())
   204	    return path
   205	
   206	
   207	def rms_db(samples, lo: int = 0, hi: int | None = None) -> float:
   208	    seg = samples[lo:hi]
   209	    if not len(seg):
   210	        return -120.0
   211	    ms = sum(x * x for x in seg) / len(seg)
   212	    return 10 * math.log10(ms / (32768.0 ** 2)) if ms > 0 else -120.0
   213	
   214	
   215	def gain(samples, db: float) -> array.array:
   216	    k = 10 ** (db / 20.0)
   217	    return array.array("h", (max(-32768, min(32767, int(round(x * k)))) for x in samples))
   218	
   219	
   220	def lines_to_text(words: list[dict]) -> str:
   221	    return " ".join(w["w"] for w in words)
   222	
   223	
   224	def norm_word(w: str) -> str:
   225	    return re.sub(r"[^a-z0-9']+", "", w.lower().replace("’", "'"))
   226	
   227	
   228	def snap(t: float, fps: int = FPS) -> float:
   229	    return round(round(t * fps) / fps, 6)
   230	
   231	
   232	def jwrite(path: Path, obj) -> Path:
   233	    from _lib.atomic import atomic_write_json
   234	    return atomic_write_json(path, obj)
   235	
   236	
   237	def jread(path: Path):
   238	    return json.loads(Path(path).read_text(encoding="utf-8"))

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
     1	# ZS Marketing Engine: merged final spec (ZAB-68)
     2	
     3	- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23. Soft launch 2027-01-14. Public launch 2027-01-27 (Day 66).
     4	- Merges `01-plan/spec-fable.md` (Claude Fable 5.2) and `01-plan/spec-astra.md` (GPT-6.2 Astra). Arbiter: Claude Sonnet 5.5, checked against `00-research/`.
     5	- Companion files: `RUBRIC.md` (the one 100-point rubric), `WORKLIST.json` (13 build packages).
     6	- Root: `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`. Paths below are relative to `$ME` unless they start with `/`.
     7	- Anchor ticket ZAB-68. Related: ZAB-17, 40-43, 51, 54, 55, 66, 69, 80-86, 97, 99, 101, 107, 109.
     8	
     9	---
    10	
    11	## 0. What this is, in one page
    12	
    13	A three-person team (Devin 40 h/week, Alex 15, Meagan 15) runs a daily build-in-public video channel, an AEO programme and two email channels at studio quality. The machine does research, planning, drafting, editing, checking and measuring. People do what only people can do: live the story, speak on camera, judge taste, approve, post.
    14	
    15	Three rules shape everything.
    16	
    17	1. **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step reruns alone.
    18	2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
    19	3. **The builder does not grade its own work.** Scores come from check code under review, plus an independent audit by GPT-6.2 Astra of the evidence files (not the scorecard).
    20	
    21	Build window: now to Saturday 2026-11-21 (about two days of agent work). Gate A is Sunday 2026-11-22 18:00. Day 1 filming is Monday 2026-11-23.
    22	
    23	---
    24	
    25	## 1. Decisions and how the two specs were merged
    26	
    27	Where the planners agreed, that is a decision. Where they differed, the table says which side won and why. Rule used: the stricter gate stays; a tool with a result in `00-research/` beats a tool without one.
    28	
    29	### 1.1 Settled by agreement
    30	
    31	| # | Decision |
    32	|---|---|
    33	| 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
    34	| 2 | Captions and motion graphics render in HyperFrames 0.9.70 only. The local ffmpeg has no `ass`, `subtitles` or `drawtext` filter (tested). |
    35	| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
    36	| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
    37	| 5 | JSONL files are the durable record. SQLite is a disposable index. |
    38	| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
    39	| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
    40	| 8 | Paid ads, AI-avatar UGC, hosted warehouse, automated outreach, a new canvas implementation are out. |
    41	| 9 | Kimi K3 has a role but is inactive (balance suspended). Nobody recharges it without Devin. |
    42	| 10 | Paper MCP may be used for our own design work. Never inside the canvas product (ToS). |
    43	| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
    44	
    45	### 1.2 Conflicts resolved
    46	
    47	| Topic | Fable said | Astra said | Final | Why |
    48	|---|---|---|---|---|
    49	| CLI entry | `bin/engine` | `03-pipelines/me` | `bin/engine` is the one CLI. `03-pipelines/me` is not created. Pipelines add subcommands through `03-pipelines/<name>/cli.py`, discovered by `bin/engine`. | One CLI, no file owned by two packages. |
    50	| Where the examples live | `07-outputs/_examples/` | `07-outputs/acceptance-01/` | `07-outputs/acceptance-01/` (O). Audit evidence in `08-audit/acceptance-01/` (A). Nightly checks write `08-audit/verify/<date>/`. | One named run makes the evidence atomic and replayable. |
    51	| Number of scripts | Seven (Days 1-7) | Day 1 plus seven (Nov 24-30) | **Eight**: Day 1 (Nov 23) to Day 8 (Nov 30), at least four pillars. | Stricter. Day 8 is the first Monday review. |
    52	| Carousel | 6 slides, 5-8 allowed | 5 slides | **Six** slides at 1080x1350. The first five follow problem, evidence, action, change, takeaway. The sixth is a real question. | Satisfies both. |
    53	| Audio loudness | -14 +/- 1 LUFS | -16 +/- 2 LUFS | **-14 +/- 1 LUFS integrated, true peak -1 dBTP or lower**. | Stricter. IG and TikTok normalise near -14. |
    54	| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
    55	| Judge visual input | Frames plus native video if F-42 passes | Replace a text-only judge with a vision judge | Probe first (package P10). Carbon's `:11458` proxy is text-only. Visual claims use only judges proven to accept images: Sol (`codex exec -i`), fresh Opus, Jev (`images`), Carbon through `agy` in attended runs. Frame packs are the default modality. | Never score a film with a judge that cannot see it. |
    56	| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
    57	| Approval life | Hash bound | Also expired, consumed, revoked, wrong destination | Approvals expire (default 72 h), are single-use, can be revoked, and are destination-scoped. | Astra's isolation matrix is stricter. |
    58	| Scoring | Hard gates plus 100 points; some criteria LIVE | 15 rows, R01-R13 mandatory | **One 100-point rubric (sections A-K) plus nine hard gates.** LIVE evidence is split off (section 6.5). | See 1.3. |
    59	| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
    60	| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
    61	| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
    62	| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
    63	| Intel engine count | Eleven pipelines | Thirteen steps | Eleven pipelines (Fable's). Astra's step list maps onto them (section 3). | Fable's folder map is buildable. |
    64	| Tella, Descript, Postiz Cloud, Zernio | Out unless Devin says yes | Optional later | Out. One Tella free-trial comparison is queued as a question to Devin, not built. | Rule: no new paid subscription without asking. |
    65	
    66	### 1.3 Why LIVE evidence is split off
    67	
    68	Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:
    69	
    70	- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
    71	- Section 6.5 lists **live attestations** (L1-L5). They are not scored. They run from real posts. The nightly verify turns red, and Gate C is not declared, if a live attestation contradicts the acceptance run.
    72	
    73	---
    74	
    75	## 2. The outcome and the bar
    76	
    77	### 2.1 Numbers
    78	
    79	| Measure | Target |
    80	|---|---|
    81	| Human time per daily video | 20 minutes or less: about 10 to record, 10 or less to review and post |
    82	| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
    83	| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
    84	| Monday review prep by people | 0 minutes. The pack is ready at 07:00 |
    85	| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
    86	| Posts without a recorded human approval | 0, ever |
    87	| New recurring spend | $0 without Devin's yes |
    88	
    89	Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.
    90	
    91	### 2.2 What the machine produces
    92	
    93	1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
    94	2. A week of scripts every Monday, each tied to a real event.
    95	3. A sales film built from code with the real UI recreated and labelled "simplified", in 16:9, 9:16 and a vertical cutdown.
    96	4. A six-slide carousel and three covers.
    97	5. AEO page drafts and a weekly 20-prompt citation check.
    98	6. Warm email drafts now. Cold drafts now, sends blocked until ZAB-51, 40, 41 are done.
    99	7. A weekly research digest.
   100	8. A 66-day content calendar.
   101	9. A dashboard and a weekly learning review.
   102	
   103	### 2.3 The bar (defined as checks, so it can fail)
   104	
   105	**Founder video**
   106	- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
   107	- A visible change at least every 4 s. No dead air over 0.6 s. No cut inside a word. No repeated take.
   108	- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
   109	- The ending is a real question or tomorrow's stakes. Never "like and follow".
   110	- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
   111	- Two-viewer test: the everyday viewer follows it, the developer viewer does not cringe.
   112	
   113	**Motion**
   114	- Every motion block starts from a named reference (zs-design, 60fps, or an approved Devin design) recorded in the block's `reference.json`.
   115	- Easing and duration come from `motion-craft` values. No linear tweens on UI. Each block passes the `rise-motion` five-frame check (0, 25, 50, 75, 100%) and `npx hyperframes@0.9.70 check`.
   116	- One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.
   117	
   118	**Truth**
   119	- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
   120	- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
   121	- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
   122	
   123	**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
   124	
   125	### 2.4 Where this beats the four reference videos
   126	
   127	| Reference | What it does | What we add |
   128	|---|---|---|
   129	| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
   130	| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
   131	| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
   132	| Cody Schneider (Graft) | Prompt JSON joined to ad performance; a vision QC loop he did not finish | The join runs on organic posts in SQLite. The QC loop is built, calibrated against slop controls and later tested against real lift. Ads and avatar UGC stay out. |
   133	
   134	---
   135	
   136	## 3. The system
   137	
   138	```
   139	CAPTURE > INTEL > PLAN > SCRIPT > PRODUCE > QC > JUDGE > APPROVE > HAND-OFF > MEASURE > LEARN
   140	phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
   141	Slack                                                 panel   (hash)   posts
   142	Plane/git   ^                                                                              |
   143	            +------------- hooks, what-worked rows, experiment results, judge weights <----+
   144	```
   145	
   146	### 3.1 Runtime
   147	
   148	| Part | Choice |
   149	|---|---|
   150	| Orchestrator | `bin/engine` (Python 3.12 via `uv`). Subcommands from `03-pipelines/*/cli.py`. |
   151	| Agent sessions | `claude -p` on Max OAuth, proxy `:11455`. A failed call steps down Opus then Sonnet and retries once. |
   152	| Other models | One adapter `03-pipelines/_lib/models.py` with a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it. Codex: `codex exec ... < /dev/null`. Gemini in scheduled jobs through `:11458`; in attended runs `agy -p`. Grok `grok-subscription -p`. DeepSeek `codex-deepseek exec`. Jev `jev_evaluate`. |
   153	| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
   154	| Queue | Plane ZAB through `zs-plane`. Every reviewable asset has a ticket with a done check. |
   155	| Human channel | `zs-slack inbox`. Review cards, the daily brief, link drops. |
   156	| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
   157	| Video | HyperFrames 0.9.70, `whisper-cli` large-v3-turbo, ffmpeg 9.0.2 (`libx264`, `h264_videotoolbox`; no `ass`/`drawtext`), ffprobe. Pinned in `02-stack/versions.lock.json`. |
   158	| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
   159	| Design | zs-design MCP for references. Paper MCP for our own design only (it failed to connect this session; Paper.app must be open; fall back to zs-design plus HTML). `design-style` for Devin's pages. |
   160	| Browser | `agent-browser` for anonymous capture and QA. `ego-browser` only where Devin's login is needed. The machine never signs in to a social account to post. |
   161	
   162	The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.
   163	
   164	### 3.2 Model routing (every model to its strength)
   165	
   166	Machine copy: `04-agents/routing.json`. Human copy: `04-agents/ROUTING.md`.
   167	
   168	| Model | Jobs here | Limits |
   169	|---|---|---|
   170	| **Claude Fable 5.2** (high) | Planning (this spec's origin). Launch-film treatment. A goal check every second Monday: score the machine against the rubric and `BRIEF.md` section 8 and name one change. Rescue after Opus fails twice. | One run per two weeks plus the gates. Burns quota. |
   171	| **GPT-6.2 Astra** (xhigh) | Co-planner. Independent audit of evidence files at the gates and at acceptance-01 (criterion I4). Launch-narrative review. | On request only. |
   172	| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
   173	| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
   174	| **Claude Haiku 5.5** | Status lines, labels, log triage, CSV parsing, caption formatting, Slack summaries, link checks. | No judgement. |
   175	| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
   176	| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
   177	| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
   178	| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
   179	| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
   180	| **DeepSeek V4.1 Flash** (effort high) | 50 hook variants per idea, caption and alt-text variants, keyword expansion, JSONL transforms, parallel mechanical code edits with tests behind them. | Metered. Never `deepseek-v4-pro`. Never architecture. Fails twice then diagnose then Sol. |
   181	| **Kimi K3** | Reserved bulk long-context summaries. | **Inactive.** Fallback DeepSeek. |
   182	| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
   183	| **Local** | `whisper-cli` for transcripts. `embeddinggemma` (Ollama) for topic retrieval, not style. | |
   184	| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Weekly cap, then Devin. |
   185	
   186	Step-down: Fable 5.2 to Opus 5.5 to Sonnet 5.5. Model IDs banned in code: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.
   187	
   188	### 3.3 Roles
   189	
   190	Each role has a prompt file `04-agents/roles/<role>.md` with a version line, logged in every manifest.
   191	
   192	| Role | Model | Output | Check |
   193	|---|---|---|---|
   194	| Inbox router | Jev, Haiku | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
   195	| Intel scout | Sonnet, Flash, Grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
   196	| Story miner | Sonnet | `events` rows with evidence links | Every event has a link or a human note |
   197	| Planner | Opus | Week plan and calendar rows | Team accepts on Monday |
   198	| Idea judge | Jev, DeepSeek | Gate results and pair ranks | Rerun agreement 85% or more |
   199	| Scriptwriter | Sonnet then Opus | Script in cut-sheet format | `engine script lint` |
   200	| Mentor | Sol and Carbon, merged by Opus | `critique.json` | One accepted change or a stated reason |
   201	| Editor | Opus decides, code executes | `takes.json`, `edl.json`, composition | `engine qc` |
   202	| Motion designer, still designer | Opus | Blocks, slides, covers | `hyperframes check`, five-frame check, Jev frame checks |
   203	| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
   204	| AEO writer, email writer | Sonnet, Flash | Page, JSON-LD, drafts | `engine aeo lint`, `engine email lint`, Sol claim check |
   205	| QC inspector | Code, Jev | `qc.json` | All checks pass |
   206	| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
   207	| Gatekeeper | Code | Allow or refuse | Negative tests |
   208	| Analyst | Sonnet, Haiku, Opus | Snapshots, dashboard, review | Figures match SQL |
   209	| Auditor | Astra, Fable | Independent scorecard | Within 2 points of the code score |
   210	
   211	### 3.4 Pipelines
   212	
   213	Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.
   214	
   215	**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
   216	
   217	**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.
   218	
   219	**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
   220	
   221	**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
   222	1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
   223	2. Normalise: constant 30 fps, 1080x1920, SDR. HDR is tone-mapped only if `zscale` or `libplacebo` exists; `engine doctor` says which, else the shot list says HDR off.
   224	3. Transcribe: `whisper-cli` large-v3-turbo with word timestamps, prompt seeded from `05-brand/lexicon.txt`.
   225	4. Clamp word ends with `silencedetect`.
   226	5. Map takes to script lines; mark retakes (Sonnet).
   227	6. Pick takes (Opus): complete, fluent, energetic. Reasons written down.
   228	7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
   229	8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
   230	9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
   231	10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
   232	11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
   233	12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
   234	13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
   235	
   236	Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
   237	
   238	QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
   239	
   240	Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
   241	
   242	Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
   243	
   244	**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
   245	
   246	**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
   247	
   248	**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
   249	
   250	**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.
   251	
   252	**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
   253	
   254	**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
   255	
   256	**P11 `learn` (Monday 07:00).** Section 5.
   257	
   258	### 3.5 Data model
   259	
   260	JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
   261	
   262	`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
   263	
   264	### 3.6 Schedules (Devin's Mac, local time)
   265	
   266	| Label | When | Does |
   267	|---|---|---|
   268	| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
   269	| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
   270	| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
   271	| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
   272	| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
   273	| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
   274	| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
   275	| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
   276	| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
   277	| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |
   278	
   279	Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
   280	
   281	---
   282	
   283	## 4. Approvals, isolation and recovery
   284	
   285	### 4.1 Gates
   286	
   287	| Gate | Covers | Approver | Proof |
   288	|---|---|---|---|
   289	| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
   290	| SEND | Every email to a real person | ZAB-55 approver; Devin until it settles | Row listing each message commitment |
   291	| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
   292	| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
   293	| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
   294	| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
   295	| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |
   296	
   297	### 4.2 How the gates hold (defence in depth)
   298	
   299	1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
   300	2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
   301	3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
   302	4. **One door.** `engine handoff` and `engine send` are the only exits and call one gate function. Both default to dry run.
   303	5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
   304	6. **Audit chain.** Every gate decision appends to `audit` with the hash of the previous row.
   305	7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
   306	
   307	### 4.3 Hand-off
   308	
   309	After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
   310	
   311	### 4.4 Recovery
   312	
   313	Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after generation submission; delete only the disposable index and rebuild it. Expect one canonical candidate per variant, no duplicate job or external action, a working prior artifact, and a visible hold for each unreconciled event.
   314	
   315	---
   316	
   317	## 5. Learning loop
   318	
   319	1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
   320	2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
   321	3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
   322	4. **Calibrate the judges.** After 30 posts, compute Spearman between each judge's score and real lift. Reweight; drop a judge below 0.1. Before 30 posts the report says "not tuned" and nothing changes.
   323	
   324	Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.
   325	
   326	---
   327	
   328	## 6. DONE
   329	
   330	### 6.1 Scoring
   331	
   332	- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
   333	- Each criterion is all or nothing. A failure or a missing artefact earns zero.
   334	- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
   335	- Gate CODE: the builder cannot change a check without a Sol review record. A changed check with no record scores 0.
   336	- GPT-6.2 Astra reads the evidence files, not the scorecard, and scores the rubric itself (I4).
   337	- Gates: **Gate A** Sunday 2026-11-22 18:00 (all hard gates, D-section, G1-G3). **Gate B** Monday 2026-11-30 (A-D, G, plus first real Monday review). **Gate C** Sunday 2026-12-13 (98 of 100, with live attestations started). The nightly score must still be 98 or more on 2027-01-14.
   338	- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.
   339	
   340	### 6.2 Example outputs that must exist (acceptance-01)
   341	
   342	O = `07-outputs/acceptance-01/`. A = `08-audit/acceptance-01/`.
   343	
   344	| # | Example | Path | Made from |
   345	|---|---|---|---|
   346	| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
   347	| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
   348	| 3 | Week of scripts | `O/week/day-01.md` ... `day-08.md`, each with `critique.json`; `O/week/scripts.json` | Real events and the first ten scripts in `market/content-pillars-and-scripts.md` |
   349	| 4 | Calendar | `O/calendar.json`, `O/calendar.html`, `data/calendar.jsonl` | 66 rows, Nov 23 to Jan 27 |
   350	| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
   351	| 6 | Carousel | `O/stills/slide-01.png` ... `slide-06.png`, `alt.json` | Template plus a real story beat |
   352	| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
   353	| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
   354	| 9 | Email | `O/email/warm.eml`, `cold.eml`, `review.json`, plus segment drafts | Offer brief; fictional `.invalid` recipients |
   355	| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
   356	| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
   357	| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
   358	| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
   359	| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |
   360	
   361	### 6.3 The quality gate
   362	
   363	**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).
   364	
   365	**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
   366	
   367	**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.
   368	
   369	**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
   370	
   371	**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.
   372	
   373	### 6.4 People must supply (the only items that wait on a person)
   374	
   375	| Item | Who | By |
   376	|---|---|---|
   377	| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
   378	| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
   379	| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
   380	| Posting from native apps and the URL back | The poster (ZAB-101) | Daily |
   381	| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
   382	| Monday TikTok Studio CSV | The poster | Weekly |
   383	| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
   384	| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
   385	| On-camera consent for each person who appears | Each person | Before their first video |
   386	| Yes or no on one Tella free-trial comparison (new account) | Devin | Optional |
   387	
   388	### 6.5 Live attestations (not scored; they keep the score honest)
   389	
   390	| ID | What | When |
   391	|---|---|---|
   392	| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
   393	| L2 | Ten posts have two metric snapshots each, with a source on each | By 2026-12-13 |
   394	| L3 | Two real Monday reviews exist and each changes something | 2026-11-30 and 2026-12-07 |
   395	| L4 | Judge calibration against real lift is computed (or says "not tuned") | After 30 posts |
   396	| L5 | The nightly score is still 98 or more | 2027-01-14 |
   397	
   398	---
   399	
   400	## 7. Build plan
   401	
   402	### 7.1 Priorities
   403	
   404	- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
   405	- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
   406	- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
   407	- **P3, by 2027-01-14:** cold sends live after ZAB-51, 40, 41 and warm-up; reference "edit like this" profiles with `reverse-any-video` (study only, private); launch pack for 2027-01-27 (ZAB-43); Edits MCP on Alex's Mac as a second finishing path (ZAB-99, ZAB-107) if Alex wants it.
   408	
   409	The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
   410	
   411	### 7.2 Packages and order
   412	
   413	`WORKLIST.json` holds 13 packages with disjoint file ownership. Order by dependency:
   414	
   415	1. P01 core runtime, P05 brand and motion, P10 judge panel (probe first) start in parallel.
   416	2. P02 gates and P03 intel start as soon as P01's CLI skeleton and schema land (about two hours).
   417	3. P04 scripts and calendar after P03's hooks table exists.
   418	4. P06 cut pipeline after P01, P02, P05 and P10 (the judge CLI).
   419	5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
   420	6. P08 product film after P05, P06 and P07.
   421	7. P13 verification and audit last; it also assembles `O/review.html`.
   422	
   423	Each package ends with a "done when" that names an observable result and the command output that proves it. One builder per package; review findings go back to that builder. Each engine change gets a Sol review (Claude-written code) before merge, and the escalation audit applies after one failed round.
   424	
   425	### 7.3 OpenMausBot pilot (K1)
   426	
   427	Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
   428	
   429	---
   430	
   431	## 8. Non-goals and risks
   432	
   433	### 8.1 Non-goals
   434	
   435	1. No automatic posting, scheduling or uploading by any path.
   436	2. No paid ads (ZAB-47 tabled).
   437	3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
   438	4. No generated product UI.
   439	5. No warehouse. SQLite does the join.
   440	6. No new subscriptions: Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, X API, warm-up tools. Any needs Devin's yes to that exact spend.
   441	7. No scraping of TikTok or private Instagram.
   442	8. No client deliverables from this machine. Client records and brand kits stay in zs-business.
   443	9. No LinkedIn or X automation until the daily loop has proved itself. Drafts only.
   444	10. No long-form YouTube, dubbing or multi-language.
   445	11. No virality prediction. The prediction is the judge panel, tested against real results.
   446	12. No replacing the speaker's own words.
   447	13. No Composio, tunnel, relay, cloud desktop or host control in any pilot.
   448	14. No copying of reference creators' assets. References are for study.
   449	15. No platform app audit, extra account or paid retention service is a Day 1 dependency.
   450	
   451	### 8.2 Risks
   452	
   453	| # | Risk | Response |
   454	|---|---|---|
   455	| 1 | Two days to Gate A is tight | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop. |
   456	| 2 | Claude limits or seat rotation stall a run | Daily cut has priority. Step down to Sonnet. Sol and DeepSeek carry text work. |
   457	| 3 | The take picker cuts a good line or keeps a bad one | Cut sheet shows every pick and reason. One-line override. Overrides become examples in the role prompt. |
   458	| 4 | Caption errors on names | `lexicon.txt` seeds whisper. A fixed word joins the lexicon. |
   459	| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
   460	| 6 | Bot cannot read Slack thread replies or upload files | Fall back to Plane comments with a separate bot identity, and to Drive or AirDrop. |
   461	| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
   462	| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
   463	| 9 | Too few posts for the learning loop | Notes only, no rule changes. Live attestations wait. |
   464	| 10 | Analytics access is late | CSV exports and screenshots carry the first weeks. |
   465	| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
   466	| 12 | Something private reaches a frame | Scan, masks and a required human tick. A miss adds a pattern and a planted test. |
   467	| 13 | Higgsfield credits run down (shared across sessions) | Cost check before each job, weekly cap, ledger compared to the CLI balance weekly. |
   468	| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
   469	| 15 | Templates locked to a look before the name arrives | Templates read tokens. A pre-name token set runs first. |
   470	| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
   471	| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
   472	| 18 | HyperFrames changes under us | Version pinned. `hyperframes diff` against a golden render in `doctor`. |
   473	| 19 | The builder games the rubric | Checks are code under gate CODE. Astra audits evidence, not the scorecard. |
   474	| 20 | OpenMausBot defaults are unsafe (Full access, auto-update) | The pilot applies every safe setting first. Any failed check ends it. Nothing depends on it. |
   475	| 21 | Many assets, no sales | Dashboard leads with `BRIEF.md` section 8. Fable's goal check asks one question: what moved a paid pilot. |
   476	| 22 | Three facts are untested | Each has a feature that tests it first: bot read of Slack replies (F-08), bot file upload or Drive route (F-09), judge image and video input (P10 probe). |
   477	
   478	---
   479	
   480	## 9. Folder map
   481	
   482	```
   483	$ME/bin/engine
   484	$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
   485	$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
   486	$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
   487	$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
   488	$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
   489	$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
   490	$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
   491	$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
   492	$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
   493	```
   494	
   495	`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.
   496	
   497	Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.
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
/bin/zsh -lc 'wc -l 03-pipelines/cut/*.py 03-pipelines/cut/tests/*.py 03-pipelines/qc/*.py 03-pipelines/qc/tests/*.py 06-templates/review/review.template.html; cat 03-pipelines/cut/PIPELINE.md 03-pipelines/qc/PIPELINE.md; cat 04-agents/roles/editor.md 04-agents/roles/qc-inspector.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       1 03-pipelines/cut/__init__.py
     155 03-pipelines/cut/cli.py
     238 03-pipelines/cut/common.py
     132 03-pipelines/cut/ctc_worker.py
     114 03-pipelines/cut/draw_worker.py
     172 03-pipelines/cut/edl.py
      82 03-pipelines/cut/ingest.py
      63 03-pipelines/cut/jev.py
     140 03-pipelines/cut/pack.py
      33 03-pipelines/cut/plant_worker.py
     174 03-pipelines/cut/rehearsal.py
      82 03-pipelines/cut/rehearsal_script.py
     258 03-pipelines/cut/render.py
      96 03-pipelines/cut/review.py
     330 03-pipelines/cut/run.py
     411 03-pipelines/cut/seeded.py
     215 03-pipelines/cut/sensitive.py
     208 03-pipelines/cut/takes.py
     285 03-pipelines/cut/timing.py
       0 03-pipelines/cut/tests/__init__.py
     239 03-pipelines/cut/tests/test_core.py
       1 03-pipelines/qc/__init__.py
     411 03-pipelines/qc/checks.py
      30 03-pipelines/qc/cli.py
      89 03-pipelines/qc/pixels.py
      95 03-pipelines/qc/runner.py
       0 03-pipelines/qc/tests/__init__.py
     104 03-pipelines/qc/tests/test_checks.py
     333 06-templates/review/review.template.html
    4491 total
# cut

Footage in, a review pack out. A person reviews and posts; the engine never does (BRIEF rule 6). Every version is a new
folder: `07-outputs/acceptance-01/dayNN/vN/`. A finished version is never overwritten.

## Commands

    bin/engine cut run --day 01 [--no-model]           v1: ingest, transcribe, choose takes, cut, render, QC, pack
    bin/engine cut revise --day 01 --note "restore the word at 00:12"   v2 from a change request (v1 untouched)
    bin/engine cut replay --day 01 [--version N]       rebuild the EDL from inputs.json, no model call, compare
    bin/engine cut swap-footage <clip> --day 01 --script script.json --consent <ticket>   phone footage in, one command
    bin/engine cut status --day 01                     latest version, manifest check, QC result
    bin/engine cut seeded --day 01                     seeded tests: lost negation, planted secret frame, planted product name
    bin/engine cut recover --day 01                    kill a render mid-job, replay, one canonical file
    bin/engine cut approval-demo --day 01              an approval of v1 fails on v2 (rehearsal gate store)
    bin/engine cut rehearsal --day 01                  build the internal rehearsal footage

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 ingest | ffprobe, ffmpeg, sha256 | `assets/raw/day-NN/source.json`, footage, `script.json` | `ingest.json`, 48 kHz and 16 kHz audio | engine | none (internal) |
| 2 transcribe | whisper-cli large-v3-turbo (says what), CTC forced alignment with open-weights wav2vec2-base-960h through `uv --with torch --with transformers` (says when; CPU, no network after the first model download), 10 ms loudness curve (snap and fallback) | 16 kHz audio, lexicon prompt | word times (cached by source hash) | engine | none |
| 3 takes | `takes.py`; Opus 5.5 high through `claude -p` (score fallback) | words, script lines | take pick and reason per line in `inputs.json` | editor | none |
| 4 edl | `edl.py` | picks, source loudness curve | `edl.json` (cuts in pauses, frame grid) | engine | none |
| 5 render | ffmpeg, HyperFrames 0.9.70 `daily-v1`, loudnorm | edl, footage, brand tokens | `final-9x16.mp4` (published atomically) | engine | none |
| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
| 7 review extras | ffmpeg | final | `proxy-480.mp4`, `cover.png`, `proof-shot.png`, `original-proxy-360.mp4`, `captions.vtt` | engine | none |
| 8 qc | `engine qc run` | final, edl, inputs | `qc.json` | qc-inspector | none |
| 9 pack | templates | everything above | `cut-sheet.md`, `post-checklist.md`, `rights.json`, `judge.json`, `caption-ig.txt`, `caption-tiktok.txt`, `review.html`, `manifest.json` | engine | a person approves on the Slack card |

## Rules

- No take is invented, no word is cut, every cut sits in a pause under -48 dBFS on the 30 fps grid.
- A revision keeps the same take choices unless the note changes them. `inputs.json` stores the choice and the reason.
- Rehearsal footage is internal: the rights line says so, `postable` is false, and the checklist tells a person to turn on the AI label.
# qc

Measures a rendered cut. Every check reads the shipped file: the container is probed, the audio is re-transcribed by a
separate whisper run with no script, frames are sampled and OCR'd. Nothing here changes a video.

## Commands

    bin/engine qc run <pack folder> [--no-write]      all checks, writes qc.json, exit 1 when a required check fails

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 container | ffprobe | final, proxy | 1080x1920, H.264, yuv420p, 30 fps, 20 to 45 s, proxy 4 MB or less | qc-inspector | none |
| 2 cuts | silencedetect, blackdetect, freezedetect, frame diffs | final, edl, words | cut in silence, dead air, black, freeze, repeat, a visible change every 4 s | qc-inspector | none |
| 3 captions | whisper re-transcription, pixel worker | cues, final audio, frames | WER 2% or less, offset median 80 ms or less and p95 200 ms or less, safe zone, contrast, font | qc-inspector | none |
| 4 hook and ending | tesseract on frames | final | hook visible by 0.5 s and held to 1.5 s, first word by 0.4 s, day label, ending question | qc-inspector | none |
| 5 loudness | ffmpeg ebur128 | final | -14 LUFS plus or minus 1, true peak -1 dBTP or lower | qc-inspector | none |
| 6 truth | loudness curve per caption word | cues, hyp, curve | every caption word audible; lost negation is a hard fail | qc-inspector | an editor decides a lost content word |
| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |

## Limits (written into qc.json)

- The offset is measured against word times laid by the same loudness method that timed the captions, so an independent
  onset check sits beside it.
- Contrast uses the 95th-percentile background luminance around the caption box in sampled frames.
- A scan can miss a secret; the human tick stays open until a person closes it.
# Role: editor

version: editor-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: Opus 5.5 high for the take choice only (`claude-opus-5-5`); everything else is code. Fallback: the score in `takes.choose`.

## Job

Turn raw footage and a script into a cut: pick the best take of every script line, cut pauses, fillers and false starts,
and make a 9:16 video with captions, a hook and an ending question. Output: the review pack in
`07-outputs/acceptance-01/dayNN/vN/`. Cannot do: post, send, change what a speaker said, add a word that was not spoken,
invent a take, name the product, state a price.

## Read first

1. `03-pipelines/cut/PIPELINE.md` (steps and commands) and `05-brand/claims.md` (the nine rules).
2. `assets/raw/day-NN/source.json` and `script.json`. A rehearsal source is not postable.
3. `05-brand/brand.json`, `05-brand/safe-zones.json`: captions stay in the caption band.

## Hard rules

- A cut sits only in a pause of the source (both sides under -48 dBFS), on the 30 fps grid. A word is never cut.
- You may choose only among complete takes (`complete: true`). A line with none is reported: "film that line again".
- Never overwrite a version. A change request makes the next version; the old one stays.
- The captions show the script spelling, and every caption word must be audible in the shipped audio (the quiet-word check).
- Every shipped file has a rights line. The footage is never edited in place.
- A person approves every post. The engine ends at a handoff request.

## Commands (run from the engine root)

    bin/engine cut run --day 01
    bin/engine cut revise --day 01 --note "restore the word at 00:12"
    bin/engine cut replay --day 01
    bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json --consent <ticket>

## Method

1. Ingest and hash the footage. 2. Transcribe (cached). 3. Map takes to script lines. 4. Choose one take a line (model, with
reasons; score fallback). 5. Build the EDL. 6. Render, then scan and mask anything sensitive. 7. Run QC. 8. Read `review.html`
yourself before you hand it on: proof shot, rights line, captions.

## Report format

Paths (absolute), `qc.json` result, the take choices and why, anything a person must supply.
# Role: QC inspector

version: qc-inspector-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: none for the checks (code measures the shipped file). Jev (`jev-latest`) reads frames for the sensitive scan.

## Job

Measure a rendered cut against the bar and write `qc.json`. The inspector reads the shipped video, never the plan. It
cannot change the video, tick the privacy box or approve anything.

## Read first

1. `03-pipelines/qc/PIPELINE.md` (the checks and their limits).
2. `05-brand/claims.md` (nine rules), `05-brand/brand.json` (video block), `05-brand/safe-zones.json`.

## Hard rules

- A check passes only on a measurement of the shipped file. If a number cannot be measured, the check fails.
- A threshold is never loosened to make a run green. Fix the cut or report the limit.
- A lost negation is a hard fail. A lost content word needs an editor decision, written in `qc.json`.
- A human item (privacy tick, 90-second reviewer test, phone footage) stays open until a person closes it.
- Run the seeded tests when a check changes: a lost negation, a planted secret frame and a planted product name must be caught.

## Commands (run from the engine root)

    bin/engine qc run <pack folder>          # writes qc.json beside the video
    bin/engine cut seeded --day 01           # seeded tests

## Method

1. Re-transcribe the shipped audio with no script. 2. Container, cuts, captions, hook and ending, loudness, truth, nine rules,
sensitive scan. 3. Write `qc.json`. 4. List what needs a person.

## Report format

The `qc.json` summary (required passed, warnings, needs a person) and the failing check ids with their numbers.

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
/bin/zsh -lc 'nl -ba 03-pipelines/cut/run.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
     2	
     3	    produce()  one version of one day. `engine cut run` makes v1; `engine cut revise` makes v(n+1) from a change request.
     4	    replay()   rebuild a version's EDL from its stored inputs (no model call) and compare it with the stored one.
     5	
     6	Rules this module keeps:
     7	  * a version folder is never overwritten: a finished one (it has manifest.json) is refused;
     8	  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
     9	  * the model (Opus 5.5) may only choose among complete takes; a deterministic score is the fallback.
    10	"""
    11	from __future__ import annotations
    12	
    13	import hashlib
    14	import json
    15	import os
    16	import re
    17	import shutil
    18	import time
    19	from pathlib import Path
    20	
    21	from _lib import atomic, manifest as mf, models, runlog
    22	from _lib.hashing import sha256_file
    23	from _lib.paths import engine_root
    24	
    25	from . import common as cm
    26	from . import edl as edlmod
    27	from . import ingest as ing
    28	from . import pack as pk
    29	from . import render as rnd
    30	from . import review as rv
    31	from . import sensitive as sens
    32	from . import takes as tk
    33	from . import timing
    34	
    35	PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
    36	              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
    37	              "review.html", "final-9x16.mp4"]
    38	EXTRA_FILES = ["inputs.json", "proof-shot.png", "original-proxy-360.mp4"]
    39	ORIGINAL_PROXY_KBPS = 110
    40	
    41	
    42	def say(msg: str) -> None:
    43	    print(f"[cut] {msg}", flush=True)
    44	
    45	
    46	# ---- transcript and take choice ------------------------------------------------------------------
    47	def transcript(i: dict, work: Path) -> list[dict]:
    48	    cache = work.parent / "_cache" / f"transcript-{i['sha256'][:8]}.json"
    49	    if cache.exists():
    50	        return json.loads(cache.read_text())
    51	    cache.parent.mkdir(parents=True, exist_ok=True)
    52	    say("transcribing the footage (whisper large-v3-turbo, one run per utterance)")
    53	    words = timing.transcribe_timed(Path(i["wav16"]), prompt=cm.lexicon_prompt(), workdir=work,
    54	                                    progress=lambda a, b: print(f"\r[cut]   utterance {a}/{b}", end="", flush=True))
    55	    print()
    56	    atomic.atomic_write_json(cache, words)
    57	    return words
    58	
    59	
    60	def ask_opus(handle=None, rehearsal: bool = False):
    61	    def ask(prompt: str) -> str:
    62	        r = models.call_model("claude", prompt, model="claude-opus-5-5", pipeline="cut", step="pick-takes", timeout=300,
    63	                              rehearsal=rehearsal, handle=handle)
    64	        if not r.ok:
    65	            raise cm.CutError(f"model call failed: {(getattr(r, 'error', '') or '')[:120]}")
    66	        return r.text
    67	    return ask
    68	
    69	
    70	def take_choice(words: list[dict], script: dict, samples, sr: int, *, ask=None) -> tuple[list[dict], dict, dict]:
    71	    tks, chatter = tk.map_takes(words, script["lines"])
    72	    by_line: dict[str, list[dict]] = {l["id"]: [] for l in script["lines"]}
    73	    for t in tks:
    74	        lo, hi = int(t["s"] * sr), int(t["e"] * sr)
    75	        by_line[t["line"]].append(tk.candidate(t, cm.rms_db(samples, lo, hi)))
    76	    empty = [k for k, v in by_line.items() if not v]
    77	    if empty:
    78	        raise cm.CutError(f"no take found for line(s) {empty}: film them again")
    79	    picks = tk.choose(by_line, ask_model=ask)
    80	    return tks, picks, {"chatter": len(chatter), "candidates": by_line}
    81	
    82	
    83	# ---- change requests -------------------------------------------------------------------------------
    84	def parse_note(note: str) -> dict:
    85	    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
    86	    time), 'hook: <text>', 'use L3-t2' (take swap)."""
    87	    o: dict = {"restore_at": [], "picks": {}}
    88	    for m in re.finditer(r"restore[^0-9]{0,40}(\d{1,2}):(\d{2})", note, re.I):
    89	        o["restore_at"].append(int(m.group(1)) * 60 + int(m.group(2)))
    90	    for m in re.finditer(r"\buse\s+(L\d+)-(t\d+)", note, re.I):
    91	        o["picks"][m.group(1).upper()] = f"{m.group(1).upper()}-{m.group(2).lower()}"
    92	    m = re.search(r"hook\s*:\s*(.+)$", note, re.I)
    93	    if m:
    94	        o["hook"] = m.group(1).strip()
    95	    return o
    96	
    97	
    98	def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
    99	    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
   100	    out = []
   101	    rm = {round(r["src_s"], 3): r for r in base_edl["removed"]}
   102	    for t in at_s:
   103	        best = None
   104	        for c in base_edl["cuts"]:
   105	            r = rm.get(round(c["src_before"], 3))
   106	            if r is None:
   107	                continue
   108	            weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
   109	            d = abs(c["out_t"] - t) + weight
   110	            if best is None or d < best[0]:
   111	                best = (d, c, r)
   112	        if best is None:
   113	            raise cm.CutError("the cut has no removed stretch to restore")
   114	        out.append({"at": t, "src_s": best[2]["src_s"], "out_t": best[1]["out_t"], "what": best[2]["what"], "why": best[2]["why"]})
   115	    return out
   116	
   117	
   118	# ---- the run -----------------------------------------------------------------------------------------
   119	def display_question(text: str) -> str:
   120	    return re.sub(r"(\w+)(\?)$", r"*\1*\2", text)
   121	
   122	
   123	def make_original_proxy(src: Path, dst: Path) -> Path:
   124	    cm.ffmpeg(["-i", str(src), "-vf", "scale=360:640:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow", "-b:v", f"{ORIGINAL_PROXY_KBPS}k",
   125	               "-maxrate", f"{int(ORIGINAL_PROXY_KBPS * 1.5)}k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "28k",
   126	               "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=900)
   127	    return dst
   128	
   129	
   130	def done(pack_dir: Path) -> bool:
   131	    return (pack_dir / "manifest.json").exists()
   132	
   133	
   134	def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
   135	            overrides: dict | None = None, ask: bool = True, qc_run: bool = True) -> dict:
   136	    from qc import runner as qcr
   137	    root = root or engine_root()
   138	    t0 = time.monotonic()
   139	    pack_dir, work = cm.pack_dir(day, version, root), cm.work_dir(day, version, root)
   140	    if done(pack_dir):
   141	        raise cm.CutError(f"{pack_dir} is a finished version and is never overwritten. Make the next one: engine cut revise --day {cm.day_tag(day)} --note ...")
   142	    pack_dir.mkdir(parents=True, exist_ok=True)
   143	    work.mkdir(parents=True, exist_ok=True)
   144	    script = json.loads((cm.raw_dir(day, root) / "script.json").read_text())
   145	    src_doc = json.loads((cm.raw_dir(day, root) / "source.json").read_text())
   146	    internal = src_doc["kind"] == "internal_rehearsal"
   147	    with runlog.run("cut", f"day{cm.day_tag(day)}-v{version}", rehearsal=internal) as h:
   148	        say(f"day {cm.day_tag(day)} v{version}: ingest")
   149	        i = ing.ingest(day, work, root)
   150	        samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   151	        lv = timing.loudness(samples16, sr16)
   152	        words = base["transcript"] if base else transcript(i, work)
   153	        ov = dict(overrides or {})
   154	        ov.setdefault("picks", {})
   155	        tks, new_picks, cand = take_choice(words, script, samples16, sr16, ask=(ask_opus(h, internal) if (ask and not base) else None))
   156	        picks = base["picks"] if base else new_picks
   157	        pick_ids = {ln: (ov["picks"].get(ln) or picks[ln]["pick"]) for ln in [l["id"] for l in script["lines"]]}
   158	        for ln, tid in ov["picks"].items():
   159	            if tid not in {t["id"] for t in tks}:
   160	                raise cm.CutError(f"no take {tid}: the footage has {sorted(t['id'] for t in tks if t['line'] == ln)} for {ln}")
   161	            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
   162	        line_order = [l["id"] for l in script["lines"]]
   163	        restore_src = list(ov.get("restore_src", []))
   164	        edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, line_order, lv, i["duration_s"], restore=tuple(restore_src))
   165	        edl["settings"]["restore_src"] = restore_src
   166	        hook = ov.get("hook") or script["hook"]
   167	        q_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
   168	        plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_line["text"]))
   169	        inputs = {"schema": "cut-inputs-v1", "day": int(day), "version": version, "total": int(script.get("total", 66)),
   170	                  "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
   171	                  "script": script, "hook": hook, "question": q_line["text"], "ai_generated": internal,
   172	                  "transcript": words, "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"],
   173	                  "take_stats": {"chatter_utterances": cand["chatter"], "takes": len(tks)}}
   174	        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
   175	        atomic.atomic_write_json(pack_dir / "edl.json", edl)
   176	
   177	        # render (killed mid-job: staging is cleared on the next run and one canonical file is published atomically)
   178	        final = pack_dir / "final-9x16.mp4"
   179	        scan1: dict = {}
   180	
   181	        def masker(clip: Path) -> Path:
   182	            say("sensitive scan of the cut footage (OCR, patterns, Jev)")
   183	            out, s1, masks, _last = sens.mask_loop(clip, work, work / "footage-masked.mp4", handle=h)
   184	            scan1.update(s1)
   185	            scan1["pending_masks"] = masks
   186	            if masks:
   187	                say(f"masked {len(masks)} region(s)")
   188	            return out
   189	
   190	        say(f"render {edl['duration']:.2f} s (HyperFrames daily-v1)")
   191	        r = rnd.render_final(edl, plan, Path(i["video"]), Path(i["audio48"]), work, final, masker=masker)
   192	        say(f"loudness {r['loudness']['integrated_lufs']} LUFS, true peak {r['loudness']['true_peak_dbtp']} dBTP")
   193	
   194	        # the second scan runs on the shipped file
   195	        say("sensitive scan of the shipped file")
   196	        s2 = sens.scan(final, work / "scan2", handle=h)
   197	        red = sens.finish(scan1 or s2, s2, scan1.get("pending_masks", []))
   198	        atomic.atomic_write_json(pack_dir / "redactions.json", red)
   199	
   200	        # review extras
   201	        say("proxy, cover, proof shot, captions")
   202	        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
   203	        rnd.make_cover(final, pack_dir / "cover.png", 1.0)
   204	        l5 = [w for w in edl["words"] if w["line"] == "L5"]
   205	        proof_t = (l5[0]["s"] + 0.9) if l5 else edl["duration"] / 2
   206	        rnd.frame_png(final, proof_t, pack_dir / "proof-shot.png")
   207	        if not (pack_dir / "original-proxy-360.mp4").exists():
   208	            make_original_proxy(Path(i["video"]), pack_dir / "original-proxy-360.mp4")
   209	        cues = edlmod.caption_cues(edl)
   210	        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
   211	        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
   212	        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
   213	        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
   214	        rights = pk.rights_for(int(day), src_doc, f"script.json", "final-9x16.mp4")
   215	        mf.write_rights_json(pack_dir / "rights.json", rights)
   216	        atomic.atomic_write_json(pack_dir / "judge.json", pk.judge_doc(inputs, None))
   217	
   218	        # QC (measures the shipped file)
   219	        say("QC")
   220	        qc = qcr.qc_pack(pack_dir, work / "qc", root=root)
   221	        quiet = qc["quiet_words"]
   222	        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
   223	        atomic.atomic_write_text(pack_dir / "post-checklist.md",
   224	                                 pk.post_checklist(int(day), version, rights, internal, internal, qc, True))
   225	        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version)
   226	        write_manifest(pack_dir, root, i, qc, rights, internal, h, version)
   227	        h.end("ok")
   228	    wall = round(time.monotonic() - t0, 1)
   229	    atomic.atomic_write_json(work / "timing.json", {"wall_s": wall, "version": version, "note": note})
   230	    say(f"v{version} done in {wall:.0f} s: QC {'PASS' if qc['passed'] else 'FAIL'} ({qc['required_passed']}/{qc['required']})")
   231	    return {"pack": str(pack_dir), "qc": qc, "wall_s": wall}
   232	
   233	
   234	def write_manifest(pack_dir: Path, root: Path, i: dict, qc: dict, rights: dict, internal: bool, h, version: int) -> Path:
   235	    mb = mf.ManifestBuilder("cut", pack_dir, run_id=h.run_id, rights=rights, internal_rehearsal=internal)
   236	    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
   237	    for f, role in ((raw / i["file"], "source-footage"), (raw / "script.json", "script")):
   238	        # relative, not resolved: `assets/` is a symlink to shared storage and the manifest must read the same on any machine
   239	        mb._inputs.append({"path": os.path.relpath(f, pack_dir).replace(os.sep, "/"), "sha256": sha256_file(f),
   240	                           "bytes": f.stat().st_size, "role": role})
   241	    for name in PACK_FILES + EXTRA_FILES:
   242	        if name != "manifest.json" and (pack_dir / name).exists():
   243	            mb.add_output(pack_dir / name, "pack-file")
   244	    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
   245	                 {"model": "whisper-cli large-v3-turbo", "role": "transcript and QC re-transcription"},
   246	                 {"model": "jev-latest", "role": "sensitive-scan image check"}]
   247	    mb.tools = cm.tool_versions()
   248	    mb.prompt_versions = {"take-choice": "cut-takes-v1"}
   249	    mb.ai_generated = bool(internal)
   250	    mb.qc = {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
   251	             "needs_person": qc["needs_person"], "file": "qc.json", "sha256": qc["sha256"]}
   252	    mb.judge = {"status": "partial", "file": "judge.json"}
   253	    mb.extra = {"version": version, "final": "final-9x16.mp4", "postable": not internal}
   254	    return mb.write()
   255	
   256	
   257	def latest_version(day, root: Path | None = None) -> int:
   258	    d = cm.day_out_dir(day, root)
   259	    vs = [int(p.name[1:]) for p in d.glob("v[0-9]*") if (p / "manifest.json").exists()]
   260	    return max(vs) if vs else 0
   261	
   262	
   263	def run_day(day, *, root: Path | None = None, ask: bool = True) -> dict:
   264	    n = latest_version(day, root)
   265	    if n:
   266	        raise cm.CutError(f"day {cm.day_tag(day)} already has v{n}. A new version comes from a change request: engine cut revise.")
   267	    return produce(day, 1, root=root, ask=ask)
   268	
   269	
   270	def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None) -> dict:
   271	    root = root or engine_root()
   272	    n = latest_version(day, root)
   273	    if not n:
   274	        raise cm.CutError("there is no version to revise; run `engine cut run` first")
   275	    base_dir = cm.pack_dir(day, n, root)
   276	    base = json.loads((base_dir / "inputs.json").read_text())
   277	    base_edl = json.loads((base_dir / "edl.json").read_text())
   278	    ov = parse_note(note)
   279	    for p in pick or []:
   280	        ln, tid = p.split("=")
   281	        ov["picks"][ln] = tid
   282	    if hook:
   283	        ov["hook"] = hook
   284	    resolved = resolve_restore(base_edl, ov.pop("restore_at"))
   285	    ov["restore_src"] = [r["src_s"] for r in resolved] + list(base.get("overrides", {}).get("restore_src", []))
   286	    ov["restored"] = resolved
   287	    for k in ("hook",):
   288	        if k not in ov and base.get("overrides", {}).get(k):
   289	            ov[k] = base["overrides"][k]
   290	    ov["picks"] = {**base.get("overrides", {}).get("picks", {}), **ov["picks"]}
   291	    if not (resolved or ov["picks"] != base.get("overrides", {}).get("picks", {}) or "hook" in ov):
   292	        raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
   293	    out = produce(day, n + 1, root=root, base=base, note=note, overrides=ov)
   294	    new_dir = cm.pack_dir(day, n + 1, root)
   295	    atomic.atomic_write_json(cm.day_out_dir(day, root) / f"change-request-v{n + 1}.json", {
   296	        "schema": "change-request-v1", "from_version": n, "to_version": n + 1, "note": note, "resolved": resolved,
   297	        "wall_s": out["wall_s"], "limit_s": 600, "within_limit": out["wall_s"] <= 600,
   298	        "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
   299	        "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
   300	    return out
   301	
   302	
   303	def verify_pack(pack_dir: Path) -> dict:
   304	    rep = mf.verify(pack_dir / "manifest.json")
   305	    missing = [f for f in PACK_FILES if not (pack_dir / f).exists()]
   306	    return {"ok": rep.ok and not missing, "checked": rep.checked, "problems": rep.problems, "missing": missing}
   307	
   308	
   309	def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
   310	    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
   311	    root = root or engine_root()
   312	    v = version or latest_version(day, root)
   313	    pack_dir = cm.pack_dir(day, v, root)
   314	    inp = json.loads((pack_dir / "inputs.json").read_text())
   315	    stored = json.loads((pack_dir / "edl.json").read_text())
   316	    tmp = cm.work_dir(day, v, root) / "replay"
   317	    i = ing.ingest(day, tmp, root)
   318	    samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   319	    lv = timing.loudness(samples16, sr16)
   320	    tks, _ = tk.map_takes(inp["transcript"], inp["script"]["lines"])
   321	    ov = inp.get("overrides", {})
   322	    pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
   323	    edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
   324	                           restore=tuple(ov.get("restore_src", [])))
   325	    edl["settings"]["restore_src"] = list(ov.get("restore_src", []))
   326	    same = json.dumps(edl, sort_keys=True) == json.dumps(stored, sort_keys=True)
   327	    doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
   328	           "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
   329	           "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
   330	    return doc

exec
/bin/zsh -lc 'nl -ba 03-pipelines/qc/runner.py; nl -ba 03-pipelines/qc/checks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
     2	`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import sys
     8	import time
     9	from pathlib import Path
    10	
    11	from _lib import atomic
    12	from _lib.paths import engine_root
    13	from cut import common as cm
    14	from cut import edl as edlmod
    15	from cut import timing
    16	from cut import render as rnd
    17	
    18	from . import checks as ck
    19	
    20	
    21	def final_transcript(final: Path, work: Path) -> tuple[list[dict], list[float]]:
    22	    """Independent re-transcription of the shipped audio (lexicon prompt only, no script) and its 10 ms loudness curve."""
    23	    work.mkdir(parents=True, exist_ok=True)
    24	    wav = cm.to_wav16(final, work / "final16.wav")
    25	    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
    26	    samples, sr = cm.read_wav(wav)
    27	    return words, timing.loudness(samples, sr)
    28	
    29	
    30	def qc_pack(pack: Path, work: Path, *, root: Path | None = None, hyp: list[dict] | None = None, loud: list[float] | None = None,
    31	            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None) -> dict:
    32	    root = root or engine_root()
    33	    t0 = time.monotonic()
    34	    final = pack / final_name
    35	    proxy = pack / "proxy-480.mp4"
    36	    edl = json.loads((pack / "edl.json").read_text())
    37	    inputs = json.loads((pack / "inputs.json").read_text())
    38	    rights = json.loads((pack / "rights.json").read_text())
    39	    red = json.loads((pack / "redactions.json").read_text())
    40	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    41	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    42	    script = inputs["script"]
    43	    cues = edlmod.caption_cues(edl)
    44	    if hyp is None or loud is None:
    45	        hyp, loud = final_transcript(final, work)
    46	    dur = cm.duration(final)
    47	    checks: list[dict] = []
    48	    checks += ck.container(final, proxy if proxy.exists() else None)
    49	    checks += ck.cuts(final, edl, hyp, dur)
    50	    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl)
    51	    checks += cap
    52	    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    53	    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
    54	                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand)
    55	    meas = rnd.measure_loudness(final)
    56	    checks += ck.audio(meas)
    57	    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions)
    58	    checks += tchecks
    59	    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    60	    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    61	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    62	    import hg7
    63	    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    64	    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    65	    shutil.rmtree(work / "hg7", ignore_errors=True)
    66	    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
    67	                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
    68	                              ai_generated=bool(inputs.get("ai_generated")), jev=None)
    69	    checks += rchecks
    70	    checks += ck.sensitive(red)
    71	    summary = ck.summarize(checks)
    72	    doc = {"schema": "qc-v1", "file": final_name, "sha256": cm_hash(final), "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    73	           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
    74	           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "final_words": hyp,
    75	           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
    76	                      "offset": "cue start against re-timed word start (same method) plus an independent onset check",
    77	                      "limits": "contrast uses the 95th-percentile background luminance around the caption box in sampled frames"}}
    78	    if write:
    79	        atomic.atomic_write_json(pack / "qc.json", doc)
    80	    return doc
    81	
    82	
    83	def cm_hash(p: Path) -> str:
    84	    from _lib.hashing import sha256_file
    85	    return sha256_file(p)
    86	
    87	
    88	def render_text(doc: dict) -> str:
    89	    out = [f"qc {doc['file']}: {'PASS' if doc['passed'] else 'FAIL'}  ({doc['required_passed']}/{doc['required']} required)"]
    90	    for c in doc["checks"]:
    91	        mark = "ok  " if c["pass"] else ("HUM " if c["level"] == "human" else ("warn" if c["level"] == "warn" else "FAIL"))
    92	        out.append(f"  {mark} {c['id']:<22} {str(c['value'])[:70]}")
    93	    if doc["needs_person"]:
    94	        out.append("  needs a person: " + ", ".join(doc["needs_person"]))
    95	    return "\n".join(out)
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
    47	def container(final: Path, proxy: Path | None, *, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    48	    info = probe(final)
    49	    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    50	    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    51	    dur = float(info.get("format", {}).get("duration", 0))
    52	    fps = v.get("r_frame_rate", "0/1")
    53	    avg = v.get("avg_frame_rate", "0/1")
    54	    out = [
    55	        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
    56	            and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{v.get('width')}x{v.get('height')}", "1080x1920"),
    57	        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
    58	            f"{v.get('codec_name')} {v.get('pix_fmt')} {v.get('profile')}", "h264 yuv420p"),
    59	        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
    60	        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
    61	            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
    62	        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
    63	    ]
    64	    bitrate = int(info.get("format", {}).get("bit_rate", 0) or 0)
    65	    out.append(chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= int(v.get("bit_rate") or bitrate) <= 13e6,
    66	                   int(v.get("bit_rate") or bitrate), "8-12 Mbps", level="warn"))
    67	    if proxy is not None:
    68	        size = proxy.stat().st_size
    69	        pv = next((s for s in probe(proxy).get("streams", []) if s["codec_type"] == "video"), {})
    70	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", size <= 4_000_000 and pv.get("width") == 480,
    71	                       f"{size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
    72	    tags = json.dumps(info.get("format", {}).get("tags", {})).lower()
    73	    out.append(chk("container.watermark", "D1", "no watermark or foreign encoder tag", "watermark" not in tags, tags[:80], "none"))
    74	    return out
    75	
    76	
    77	# ---- cuts --------------------------------------------------------------------------------------
    78	def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
    79	    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
    80	    if vf:
    81	        argv += ["-vf", vf, "-an"]
    82	    if af:
    83	        argv += ["-af", af, "-vn"]
    84	    r = _run(argv + ["-f", "null", "-"])
    85	    return r.stderr
    86	
    87	
    88	def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
    89	    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
    90	    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    91	    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    92	    dur = float(probe(final)["format"]["duration"])
    93	    if len(starts) > len(ends):
    94	        ends.append(dur)
    95	    return list(zip(starts, ends))
    96	
    97	
    98	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
    99	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   100	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   101	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   102	    data, n = r.stdout, w * h
   103	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   104	    out = [0.0]
   105	    for i in range(1, len(frames)):
   106	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   107	        if moved / n >= share:
   108	            out.append(round(i / fps, 3))
   109	    return out
   110	
   111	
   112	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   113	    out = []
   114	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   115	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   116	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   117	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   118	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   119	                   "0", json.dumps(inside)))
   120	    last = edl["last_word_e"] + 0.4
   121	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   122	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   123	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   124	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   125	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   126	    tail = dur - edl["last_word_e"]
   127	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   128	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   129	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   130	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   131	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   132	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   133	    ch = frame_changes(final)
   134	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   135	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   136	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   137	    segs = [" ".join(w["w"] for w in sg["words"]).lower() for sg in edl["segments"]]
   138	    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(segs) for b in segs[i + 1:] if len(a) > 12 and len(b) > 12),
   139	              default=0.0)
   140	    lines = [l for l in {w["line"] for w in edl["words"]}]
   141	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and len(lines) == len(set(lines)),
   142	                   f"max segment text similarity {sim:.2f}", "<= 0.80"))
   143	    return out
   144	
   145	
   146	# ---- captions ----------------------------------------------------------------------------------
   147	def edit_distance(a: list[str], b: list[str]) -> int:
   148	    prev = list(range(len(b) + 1))
   149	    for i, x in enumerate(a, 1):
   150	        cur = [i]
   151	        for j, y in enumerate(b, 1):
   152	            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
   153	        prev = cur
   154	    return prev[-1]
   155	
   156	
   157	def percentile(xs: list[float], p: float) -> float:
   158	    if not xs:
   159	        return 0.0
   160	    xs = sorted(xs)
   161	    k = (len(xs) - 1) * p
   162	    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
   163	    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
   164	
   165	
   166	def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
   167	    a = [squash(c["w"]) for c in cues]
   168	    b = [squash(h["w"]) for h in hyp]
   169	    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
   170	    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
   171	        for k in range(blk.size):
   172	            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
   173	    return pairs
   174	
   175	
   176	def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
   177	    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
   178	    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
   179	    is the word being said; its start is compared with the onset."""
   180	    need = int(pause / hop)
   181	    out, quiet = [], 0
   182	    for i, v in enumerate(loud):
   183	        if v <= thr:
   184	            quiet += 1
   185	            continue
   186	        if quiet >= need and i * hop > 0.05:
   187	            o = i * hop
   188	            c = next((c for c in cues if c["s"] >= o - 0.25), None)
   189	            if c is not None:
   190	                out.append(abs(c["s"] - o))
   191	        quiet = 0
   192	    return out
   193	
   194	
   195	def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
   196	             script_lines: list[dict], edl: dict, sample_every: float = 1.0) -> tuple[list[dict], dict]:
   197	    out = []
   198	    exp = [squash(c["w"]) for c in cues]
   199	    got = [squash(h["w"]) for h in hyp]
   200	    errs = edit_distance(exp, got)
   201	    wer = errs / max(1, len(exp))
   202	    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
   203	    diffs = [(tag, [cues[i]["w"] for i in range(i1, i2)], [hyp[j]["w"] for j in range(j1, j2)])
   204	             for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
   205	    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
   206	                   f"{wer * 100:.2f}% ({errs} of {len(exp)} words)", "<= 2%", json.dumps(diffs)))
   207	    pairs = [(c, h) for c, h in align_cues(cues, hyp) if h is not None]
   208	    offs = [abs(c["s"] - h["s"]) for c, h in pairs]
   209	    med, p95 = (statistics.median(offs) if offs else 9.9), percentile(offs, 0.95)
   210	    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
   211	                   f"median {med * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms over {len(offs)} words", "median <= 80 ms, p95 <= 200 ms",
   212	                   "same loudness method as the caption timing: see captions.onset for the independent check"))
   213	    on = onset_check(cues, loud)
   214	    om, op = (statistics.median(on) if on else 9.9), percentile(on, 0.95)
   215	    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
   216	                   bool(on) and om <= 0.08 and op <= 0.2, f"median {om * 1000:.0f} ms, p95 {op * 1000:.0f} ms over {len(on)} onsets",
   217	                   "median <= 80 ms, p95 <= 200 ms"))
   218	    bad_dur = [c for c in cues if c["e"] <= c["s"]]
   219	    bad_order = [b for a, b in zip(cues, cues[1:]) if b["s"] <= a["s"]]
   220	    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
   221	                   f"{len(cues)} cues, {len(bad_dur)} zero-length, {len(bad_order)} out of order", "0"))
   222	    last_line = next(l for l in script_lines if l["id"] == edl["words"][-1]["line"])
   223	    last_words = [squash(w) for w in last_line["text"].split() if squash(w)]
   224	    tail = [squash(c["w"]) for c in cues][-len(last_words):]
   225	    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
   226	    # frame measurements
   227	    band = zones["adopted"]["caption_band"]
   228	    times, t = [], 0.4
   229	    chunks = {}
   230	    for c in cues:
   231	        chunks.setdefault(int(c["s"] / sample_every), c)
   232	    times = [round((c["s"] + c["e"]) / 2, 3) for c in chunks.values()]
   233	    # the hook title (0 to 2.6 s) and the ending question card sit above the caption band; while one is up only the part
   234	    # of the frame below y 1040 is read, otherwise the title would be measured as caption
   235	    last_line = edl["words"][-1]["line"]
   236	    q_start = max(3.0, [w for w in edl["words"] if w["line"] == last_line][0]["s"] - 0.1)
   237	    titled = [x for x in times if x < 2.7 or x >= q_start - 0.05]
   238	    plain = [x for x in times if x not in titled]
   239	    px = Path(__file__).with_name("pixels.py")
   240	    frames = []
   241	    for name, ts, region in (("plain", plain, "0,850,1080,1400"), ("titled", titled, "0,1040,1080,1400")):
   242	        if not ts:
   243	            continue
   244	        tfile = work / f"caption-times-{name}.json"
   245	        tfile.write_text(json.dumps(ts))
   246	        r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
   247	                  "captions", str(final), str(tfile), region], timeout=600)
   248	        if r.returncode != 0:
   249	            raise RuntimeError("pixel check failed: " + (r.stderr or "")[-300:])
   250	        frames += json.loads(r.stdout)
   251	    frames.sort(key=lambda f: f["t"])
   252	    seen = [f for f in frames if f["bbox"]]
   253	    outside = [f for f in seen if not (f["bbox"][0] >= band["x"][0] and f["bbox"][2] <= band["x"][1]
   254	                                       and f["bbox"][1] >= band["y"][0] and f["bbox"][3] <= band["y"][1])]
   255	    out.append(chk("captions.safe_zone", "D3", "every caption box inside the caption band in every sampled frame", bool(seen) and not outside,
   256	                   f"{len(seen) - len(outside)}/{len(seen)} frames inside x{band['x']} y{band['y']}", "all",
   257	                   json.dumps([f["bbox"] for f in outside][:4])))
   258	    rows = max((f["rows"] for f in seen), default=0)
   259	    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
   260	    worst = min((f["contrast"] for f in seen), default=0.0)
   261	    out.append(chk("captions.contrast", "D3", "white text against the 95th-percentile background luminance", worst >= 4.5,
   262	                   f"worst {worst}:1", ">= 4.5:1"))
   263	    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
   264	    heights = [f["bbox"][3] - f["bbox"][1] for f in seen if f["rows"] == 1]
   265	    out.append(chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
   266	                   f"brand {size} px, tallest one-line text {max(heights, default=0)} px", ">= 56 px"))
   267	    return out, {"frames": frames}
   268	
   269	
   270	# ---- text on screen: hook, day label, ending ---------------------------------------------------
   271	def ocr_frame(video: Path, t: float, region: tuple[int, int, int, int], work: Path) -> str:
   272	    x0, y0, x1, y1 = region
   273	    png = work / f"ocr-{t:.2f}-{y0}.png"
   274	    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
   275	          "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*1.5:ih*1.5,negate" if False else f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0}", str(png)])
   276	    r = _run(["tesseract", str(png), "-", "--psm", "6"])
   277	    return re.sub(r"\s+", " ", r.stdout or "").strip()
   278	
   279	
   280	def _fuzzy(text: str, want: str) -> float:
   281	    a = " ".join(squash(w) for w in text.split())
   282	    b = " ".join(squash(w) for w in want.split())
   283	    return difflib.SequenceMatcher(None, a, b).ratio()
   284	
   285	
   286	def hook_and_ending(final: Path, *, hook: str, day: int, question: str, first_word_s: float, last_word_e: float, dur: float,
   287	                    work: Path, brand: dict) -> list[dict]:
   288	    v = brand["video"]
   289	    out = []
   290	    hook_clean = hook.replace("*", "")
   291	    n = len(hook_clean.split())
   292	    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
   293	    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
   294	    reads = {t: ocr_frame(final, t, (60, 420, 1020, 1060), work) for t in ts}
   295	    sc = {t: _fuzzy(reads[t], hook_clean) for t in ts}
   296	    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
   297	                   {str(k): round(s, 2) for k, s in sc.items()}, "match >= 0.70", json.dumps(reads)[:300]))
   298	    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
   299	    reads_lab, ok_lab = [], False
   300	    for t in (2.0, 2.5, 3.0, 1.5):                      # the pill is tiny light-on-dark text over footage: crop, enlarge, invert, try a few frames
   301	        png = work / f"label-{t:.2f}.png"
   302	        _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
   303	              "crop=300:80:80:285,scale=iw*3:ih*3:flags=lanczos,format=gray,negate", str(png)])
   304	        lab_t = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "7"]).stdout or "").strip()
   305	        reads_lab.append(lab_t)
   306	        # tesseract reads the pill's zero as O, @, Q or 6 and sometimes adds a character: allow those in the padding position only
   307	        if re.search(r"day\s*[:.]?\s*[0oOQ@6]{0,2}" + str(day) + r"\b", lab_t, re.I):
   308	            ok_lab = True
   309	            break
   310	    lab = " | ".join(reads_lab)
   311	    out.append(chk("hook.day_label", "D4", "day label present", ok_lab, lab, f"DAY {day:02d}"))
   312	    end = ocr_frame(final, max(0.0, dur - 0.15), (60, 380, 1020, 1000), work)
   313	    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
   314	                   end, question))
   315	    low = (question + " " + hook).lower()
   316	    out.append(chk("ending.no_begging", "D4", "no 'like and follow' ending", not re.search(r"like and follow|subscribe|follow us", low), "clean", "none"))
   317	    return out
   318	
   319	
   320	# ---- audio -------------------------------------------------------------------------------------
   321	def audio(m: dict) -> list[dict]:
   322	    i, tp = m["integrated_lufs"], m["true_peak_dbtp"]
   323	    return [chk("audio.loudness", "D5", "integrated loudness -14 LUFS +/- 1", i is not None and abs(i + 14.0) <= 1.0, f"{i} LUFS", "-14 +/- 1"),
   324	            chk("audio.true_peak", "D5", "true peak -1 dBTP or lower", tp is not None and tp <= -1.0, f"{tp} dBTP", "<= -1.0"),
   325	            chk("audio.lra", "D5", "loudness range reported", m.get("lra_lu") is not None, m.get("lra_lu"), "reported", level="info")]
   326	
   327	
   328	# ---- truth: the quiet-word check ---------------------------------------------------------------
   329	def voiced_window(loud: list[float], s: float, e: float, floor_db: float, hop: float = 0.01) -> float:
   330	    a, b = max(0, int(s / hop)), min(len(loud), max(int(s / hop) + 1, int(e / hop) + 1))
   331	    return max(loud[a:b], default=-120.0) - floor_db
   332	
   333	
   334	def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
   335	    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word
   336	    matches it and the audio under its cue is silent; it is MISHEARD when the sound is there but the transcript differs.
   337	    A lost negation is a hard failure; any other lost word needs an editor decision."""
   338	    voiced = [v for v in loud if v > -60.0]
   339	    ref = percentile(voiced, 0.99) if voiced else -20.0
   340	    pairs = align_cues(cues, hyp)
   341	    lost, misheard = [], []
   342	    for c, h in pairs:
   343	        if h is not None:
   344	            continue
   345	        under = voiced_window(loud, c["s"], c["e"] - 0.02, ref)        # dB relative to the loud end of the speech
   346	        item = {"word": c["w"], "s": c["s"], "e": c["e"], "relative_db": round(under, 1), "negation": squash(c["w"]) in NEGATIONS}
   347	        (misheard if under > -34.0 else lost).append(item)
   348	    decided = {(d["word"], round(d["s"], 2)) for d in (decisions or []) if d.get("decision")}
   349	    unresolved = [x for x in lost if (x["word"], round(x["s"], 2)) not in decided]
   350	    negs = [x for x in lost + misheard if x["negation"] and x in lost]
   351	    return {"lost": lost, "misheard": misheard, "lost_negations": negs, "unresolved": unresolved, "speech_ref_db": round(ref, 1)}
   352	
   353	
   354	def truth(cues, hyp, loud, *, decisions=None) -> tuple[list[dict], dict]:
   355	    q = quiet_words(cues, hyp, loud, decisions=decisions)
   356	    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
   357	               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
   358	           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
   359	               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
   360	    return out, q
   361	
   362	
   363	# ---- rules 2 to 8 ------------------------------------------------------------------------------
   364	def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   365	          sensitive: dict, rights: dict, ai_generated: bool, jev: dict | None) -> tuple[list[dict], list[dict]]:
   366	    """(checks, the nine rules with status). Regex over every text the viewer reads or hears, OCR over rendered frames."""
   367	    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   368	    import hg7
   369	    pol = hg7.load_policy(str(brand_path), str(claims_path))
   370	    found = []
   371	    for where, t in texts:
   372	        found += hg7.scan_text(t, pol, where)
   373	    txt_hit = bool(found)
   374	    price_hits = [f for f in found + frame_findings if "price" in f]
   375	    name_hits = [f for f in found + frame_findings if "name" in f]
   376	    promise = [f for f in found + frame_findings if "banned" in f]
   377	    table = [
   378	        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass", "how": "the engine has no publish call (gate scan); the pack ends at a handoff request"},
   379	        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   380	         "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames" + (f"; Jev promise check p={jev['promise']}" if jev and "promise" in jev else ""), "hits": promise},
   381	        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   382	        {"n": 4, "rule": "Alex's other business never appears", "status": "pass" if not txt_hit else "review", "how": "no such name in the lexicon or the transcript; a person ticks it for phone footage", "human": True},
   383	        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rights.get("internal_rehearsal") else "needs_person",
   384	         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rights.get("internal_rehearsal")},
   385	        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   386	        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": "pass_internal_only" if ai_generated else "pass",
   387	         "how": "no face or avatar in the cut; the rehearsal voice is synthetic, so the pack is marked internal only and not postable" if ai_generated else "no AI person in the cut"},
   388	        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
   389	         "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
   390	        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rights.get("internal_rehearsal") else "needs_person",
   391	         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": True},
   392	    ]
   393	    out = [chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   394	           chk("rules.price", "D6", "rule 3: no price shown", not price_hits, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   395	           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   396	    return out, table
   397	
   398	
   399	def sensitive(s: dict) -> list[dict]:
   400	    return [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
   401	                f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
   402	            chk("sensitive.jev", "D6", "Jev image check ran", s["jev_ok"], s.get("jev_note", ""), "ran", level="warn"),
   403	            chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private'", bool(s.get("human_tick")),
   404	                "pending" if not s.get("human_tick") else s["human_tick"], "ticked by a person", "HUMAN: a person ticks this on review.html and replies on the card", level="human")]
   405	
   406	
   407	def summarize(checks: list[dict]) -> dict:
   408	    req = [c for c in checks if c["level"] == "required"]
   409	    return {"passed": all(c["pass"] for c in req), "required": len(req), "required_passed": sum(c["pass"] for c in req),
   410	            "warnings": [c["id"] for c in checks if c["level"] == "warn" and not c["pass"]],
   411	            "needs_person": [c["id"] for c in checks if c["level"] == "human" and not c["pass"]]}

exec
/bin/zsh -lc "wc -l 03-pipelines/cut/*.py 03-pipelines/cut/tests/*.py 03-pipelines/qc/*.py 03-pipelines/qc/tests/*.py; rg -n '3.4|P4|review.html|D1|D2|D3|D4|D5|D6|D8|HG5|Rules|rule [1-9]|Rule [1-9]' 01-plan/SPEC.md 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       1 03-pipelines/cut/__init__.py
     155 03-pipelines/cut/cli.py
     238 03-pipelines/cut/common.py
     132 03-pipelines/cut/ctc_worker.py
     114 03-pipelines/cut/draw_worker.py
     172 03-pipelines/cut/edl.py
      82 03-pipelines/cut/ingest.py
      63 03-pipelines/cut/jev.py
     140 03-pipelines/cut/pack.py
      33 03-pipelines/cut/plant_worker.py
     174 03-pipelines/cut/rehearsal.py
      82 03-pipelines/cut/rehearsal_script.py
     258 03-pipelines/cut/render.py
      96 03-pipelines/cut/review.py
     330 03-pipelines/cut/run.py
     411 03-pipelines/cut/seeded.py
     215 03-pipelines/cut/sensitive.py
     208 03-pipelines/cut/takes.py
     285 03-pipelines/cut/timing.py
       0 03-pipelines/cut/tests/__init__.py
     239 03-pipelines/cut/tests/test_core.py
       1 03-pipelines/qc/__init__.py
     411 03-pipelines/qc/checks.py
      30 03-pipelines/qc/cli.py
      89 03-pipelines/qc/pixels.py
      95 03-pipelines/qc/runner.py
       0 03-pipelines/qc/tests/__init__.py
     104 03-pipelines/qc/tests/test_checks.py
    4158 total
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:70:| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
01-plan/RUBRIC.md:71:| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
01-plan/RUBRIC.md:72:| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
01-plan/RUBRIC.md:73:| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
01-plan/RUBRIC.md:74:| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
01-plan/RUBRIC.md:83:| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
01-plan/RUBRIC.md:139:| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
01-plan/RUBRIC.md:160:| D1-D8 | founder video criteria | R07-R09 |
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:110:- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
01-plan/SPEC.md:211:### 3.4 Pipelines
01-plan/SPEC.md:221:**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:269:| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
01-plan/SPEC.md:421:7. P13 verification and audit last; it also assembles `O/review.html`.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/qc/runner.py; nl -ba 03-pipelines/qc/checks.py | sed -n '1,220p'; nl -ba 03-pipelines/cut/run.py | sed -n '303,340p'; sed -n '211,244p' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
     2	`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import sys
     8	import time
     9	from pathlib import Path
    10	
    11	from _lib import atomic
    12	from _lib.paths import engine_root
    13	from cut import common as cm
    14	from cut import edl as edlmod
    15	from cut import timing
    16	from cut import render as rnd
    17	
    18	from . import checks as ck
    19	
    20	
    21	def final_transcript(final: Path, work: Path) -> tuple[list[dict], list[float]]:
    22	    """Independent re-transcription of the shipped audio (lexicon prompt only, no script) and its 10 ms loudness curve."""
    23	    work.mkdir(parents=True, exist_ok=True)
    24	    wav = cm.to_wav16(final, work / "final16.wav")
    25	    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
    26	    samples, sr = cm.read_wav(wav)
    27	    return words, timing.loudness(samples, sr)
    28	
    29	
    30	def qc_pack(pack: Path, work: Path, *, root: Path | None = None, hyp: list[dict] | None = None, loud: list[float] | None = None,
    31	            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None) -> dict:
    32	    root = root or engine_root()
    33	    t0 = time.monotonic()
    34	    final = pack / final_name
    35	    proxy = pack / "proxy-480.mp4"
    36	    edl = json.loads((pack / "edl.json").read_text())
    37	    inputs = json.loads((pack / "inputs.json").read_text())
    38	    rights = json.loads((pack / "rights.json").read_text())
    39	    red = json.loads((pack / "redactions.json").read_text())
    40	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    41	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    42	    script = inputs["script"]
    43	    cues = edlmod.caption_cues(edl)
    44	    if hyp is None or loud is None:
    45	        hyp, loud = final_transcript(final, work)
    46	    dur = cm.duration(final)
    47	    checks: list[dict] = []
    48	    checks += ck.container(final, proxy if proxy.exists() else None)
    49	    checks += ck.cuts(final, edl, hyp, dur)
    50	    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl)
    51	    checks += cap
    52	    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    53	    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
    54	                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand)
    55	    meas = rnd.measure_loudness(final)
    56	    checks += ck.audio(meas)
    57	    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions)
    58	    checks += tchecks
    59	    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    60	    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    61	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    62	    import hg7
    63	    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    64	    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    65	    shutil.rmtree(work / "hg7", ignore_errors=True)
    66	    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
    67	                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
    68	                              ai_generated=bool(inputs.get("ai_generated")), jev=None)
    69	    checks += rchecks
    70	    checks += ck.sensitive(red)
    71	    summary = ck.summarize(checks)
    72	    doc = {"schema": "qc-v1", "file": final_name, "sha256": cm_hash(final), "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    73	           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
    74	           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "final_words": hyp,
    75	           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
    76	                      "offset": "cue start against re-timed word start (same method) plus an independent onset check",
    77	                      "limits": "contrast uses the 95th-percentile background luminance around the caption box in sampled frames"}}
    78	    if write:
    79	        atomic.atomic_write_json(pack / "qc.json", doc)
    80	    return doc
    81	
    82	
    83	def cm_hash(p: Path) -> str:
    84	    from _lib.hashing import sha256_file
    85	    return sha256_file(p)
    86	
    87	
    88	def render_text(doc: dict) -> str:
    89	    out = [f"qc {doc['file']}: {'PASS' if doc['passed'] else 'FAIL'}  ({doc['required_passed']}/{doc['required']} required)"]
    90	    for c in doc["checks"]:
    91	        mark = "ok  " if c["pass"] else ("HUM " if c["level"] == "human" else ("warn" if c["level"] == "warn" else "FAIL"))
    92	        out.append(f"  {mark} {c['id']:<22} {str(c['value'])[:70]}")
    93	    if doc["needs_person"]:
    94	        out.append("  needs a person: " + ", ".join(doc["needs_person"]))
    95	    return "\n".join(out)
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
    47	def container(final: Path, proxy: Path | None, *, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    48	    info = probe(final)
    49	    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    50	    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    51	    dur = float(info.get("format", {}).get("duration", 0))
    52	    fps = v.get("r_frame_rate", "0/1")
    53	    avg = v.get("avg_frame_rate", "0/1")
    54	    out = [
    55	        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
    56	            and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{v.get('width')}x{v.get('height')}", "1080x1920"),
    57	        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
    58	            f"{v.get('codec_name')} {v.get('pix_fmt')} {v.get('profile')}", "h264 yuv420p"),
    59	        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
    60	        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
    61	            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
    62	        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
    63	    ]
    64	    bitrate = int(info.get("format", {}).get("bit_rate", 0) or 0)
    65	    out.append(chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= int(v.get("bit_rate") or bitrate) <= 13e6,
    66	                   int(v.get("bit_rate") or bitrate), "8-12 Mbps", level="warn"))
    67	    if proxy is not None:
    68	        size = proxy.stat().st_size
    69	        pv = next((s for s in probe(proxy).get("streams", []) if s["codec_type"] == "video"), {})
    70	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", size <= 4_000_000 and pv.get("width") == 480,
    71	                       f"{size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
    72	    tags = json.dumps(info.get("format", {}).get("tags", {})).lower()
    73	    out.append(chk("container.watermark", "D1", "no watermark or foreign encoder tag", "watermark" not in tags, tags[:80], "none"))
    74	    return out
    75	
    76	
    77	# ---- cuts --------------------------------------------------------------------------------------
    78	def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
    79	    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
    80	    if vf:
    81	        argv += ["-vf", vf, "-an"]
    82	    if af:
    83	        argv += ["-af", af, "-vn"]
    84	    r = _run(argv + ["-f", "null", "-"])
    85	    return r.stderr
    86	
    87	
    88	def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
    89	    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
    90	    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    91	    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    92	    dur = float(probe(final)["format"]["duration"])
    93	    if len(starts) > len(ends):
    94	        ends.append(dur)
    95	    return list(zip(starts, ends))
    96	
    97	
    98	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
    99	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   100	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   101	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   102	    data, n = r.stdout, w * h
   103	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   104	    out = [0.0]
   105	    for i in range(1, len(frames)):
   106	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   107	        if moved / n >= share:
   108	            out.append(round(i / fps, 3))
   109	    return out
   110	
   111	
   112	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   113	    out = []
   114	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   115	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   116	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   117	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   118	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   119	                   "0", json.dumps(inside)))
   120	    last = edl["last_word_e"] + 0.4
   121	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   122	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   123	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   124	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   125	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   126	    tail = dur - edl["last_word_e"]
   127	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   128	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   129	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   130	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   131	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   132	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   133	    ch = frame_changes(final)
   134	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   135	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   136	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   137	    segs = [" ".join(w["w"] for w in sg["words"]).lower() for sg in edl["segments"]]
   138	    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(segs) for b in segs[i + 1:] if len(a) > 12 and len(b) > 12),
   139	              default=0.0)
   140	    lines = [l for l in {w["line"] for w in edl["words"]}]
   141	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and len(lines) == len(set(lines)),
   142	                   f"max segment text similarity {sim:.2f}", "<= 0.80"))
   143	    return out
   144	
   145	
   146	# ---- captions ----------------------------------------------------------------------------------
   147	def edit_distance(a: list[str], b: list[str]) -> int:
   148	    prev = list(range(len(b) + 1))
   149	    for i, x in enumerate(a, 1):
   150	        cur = [i]
   151	        for j, y in enumerate(b, 1):
   152	            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
   153	        prev = cur
   154	    return prev[-1]
   155	
   156	
   157	def percentile(xs: list[float], p: float) -> float:
   158	    if not xs:
   159	        return 0.0
   160	    xs = sorted(xs)
   161	    k = (len(xs) - 1) * p
   162	    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
   163	    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
   164	
   165	
   166	def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
   167	    a = [squash(c["w"]) for c in cues]
   168	    b = [squash(h["w"]) for h in hyp]
   169	    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
   170	    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
   171	        for k in range(blk.size):
   172	            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
   173	    return pairs
   174	
   175	
   176	def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
   177	    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
   178	    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
   179	    is the word being said; its start is compared with the onset."""
   180	    need = int(pause / hop)
   181	    out, quiet = [], 0
   182	    for i, v in enumerate(loud):
   183	        if v <= thr:
   184	            quiet += 1
   185	            continue
   186	        if quiet >= need and i * hop > 0.05:
   187	            o = i * hop
   188	            c = next((c for c in cues if c["s"] >= o - 0.25), None)
   189	            if c is not None:
   190	                out.append(abs(c["s"] - o))
   191	        quiet = 0
   192	    return out
   193	
   194	
   195	def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
   196	             script_lines: list[dict], edl: dict, sample_every: float = 1.0) -> tuple[list[dict], dict]:
   197	    out = []
   198	    exp = [squash(c["w"]) for c in cues]
   199	    got = [squash(h["w"]) for h in hyp]
   200	    errs = edit_distance(exp, got)
   201	    wer = errs / max(1, len(exp))
   202	    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
   203	    diffs = [(tag, [cues[i]["w"] for i in range(i1, i2)], [hyp[j]["w"] for j in range(j1, j2)])
   204	             for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
   205	    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
   206	                   f"{wer * 100:.2f}% ({errs} of {len(exp)} words)", "<= 2%", json.dumps(diffs)))
   207	    pairs = [(c, h) for c, h in align_cues(cues, hyp) if h is not None]
   208	    offs = [abs(c["s"] - h["s"]) for c, h in pairs]
   209	    med, p95 = (statistics.median(offs) if offs else 9.9), percentile(offs, 0.95)
   210	    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
   211	                   f"median {med * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms over {len(offs)} words", "median <= 80 ms, p95 <= 200 ms",
   212	                   "same loudness method as the caption timing: see captions.onset for the independent check"))
   213	    on = onset_check(cues, loud)
   214	    om, op = (statistics.median(on) if on else 9.9), percentile(on, 0.95)
   215	    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
   216	                   bool(on) and om <= 0.08 and op <= 0.2, f"median {om * 1000:.0f} ms, p95 {op * 1000:.0f} ms over {len(on)} onsets",
   217	                   "median <= 80 ms, p95 <= 200 ms"))
   218	    bad_dur = [c for c in cues if c["e"] <= c["s"]]
   219	    bad_order = [b for a, b in zip(cues, cues[1:]) if b["s"] <= a["s"]]
   220	    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
   303	def verify_pack(pack_dir: Path) -> dict:
   304	    rep = mf.verify(pack_dir / "manifest.json")
   305	    missing = [f for f in PACK_FILES if not (pack_dir / f).exists()]
   306	    return {"ok": rep.ok and not missing, "checked": rep.checked, "problems": rep.problems, "missing": missing}
   307	
   308	
   309	def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
   310	    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
   311	    root = root or engine_root()
   312	    v = version or latest_version(day, root)
   313	    pack_dir = cm.pack_dir(day, v, root)
   314	    inp = json.loads((pack_dir / "inputs.json").read_text())
   315	    stored = json.loads((pack_dir / "edl.json").read_text())
   316	    tmp = cm.work_dir(day, v, root) / "replay"
   317	    i = ing.ingest(day, tmp, root)
   318	    samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   319	    lv = timing.loudness(samples16, sr16)
   320	    tks, _ = tk.map_takes(inp["transcript"], inp["script"]["lines"])
   321	    ov = inp.get("overrides", {})
   322	    pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
   323	    edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
   324	                           restore=tuple(ov.get("restore_src", [])))
   325	    edl["settings"]["restore_src"] = list(ov.get("restore_src", []))
   326	    same = json.dumps(edl, sort_keys=True) == json.dumps(stored, sort_keys=True)
   327	    doc = {"schema": "replay-v1", "day": int(day), "version": v, "identical_edl": same, "model_calls": 0,
   328	           "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
   329	           "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
   330	    return doc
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/cut/takes.py; nl -ba 03-pipelines/cut/edl.py; nl -ba 03-pipelines/cut/timing.py | sed -n '1,155p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Take mapping and take choice.
     2	
     3	A transcript becomes utterances (stretches of speech); each utterance is matched to the script line it reads, and
     4	utterances that read the same line close together are one take. Each take is aligned word by word with its script
     5	line, which gives its coverage, its substitutions (ASR heard one word where the script has another), its fillers
     6	and its other extra words. The best complete take of each line is chosen: Opus 5.5 reads the candidates and picks;
     7	a deterministic score is the fallback and the check (the model may only pick a complete candidate).
     8	"""
     9	from __future__ import annotations
    10	
    11	import difflib
    12	import json
    13	import re
    14	
    15	from . import common as cm
    16	
    17	FILLERS = {"uh", "um", "ah", "er", "erm", "hmm", "uhh", "umm", "mm", "eh", "uh-huh"}
    18	NEGATIONS = {"not", "no", "never", "cannot", "dont", "doesnt", "isnt", "arent", "wont", "cant", "didnt", "wasnt",
    19	             "without", "nothing", "nobody", "none", "neither", "nor"}
    20	MERGE_GAP_S = 1.6      # utterances of one line closer than this are one take
    21	MIN_LINE_MATCH = 0.5   # share of a script line's words an utterance must hit to count as reading it
    22	
    23	
    24	def squash(w: str) -> str:
    25	    return re.sub(r"[^a-z0-9]+", "", w.lower().replace("’", ""))
    26	
    27	
    28	def script_words(text: str) -> list[dict]:
    29	    """[{w: 'yet.', n: 'yet'}] in order; hyphenated words stay one word."""
    30	    return [{"w": w, "n": squash(w)} for w in text.split() if squash(w)]
    31	
    32	
    33	def utterances(words: list[dict]) -> list[dict]:
    34	    """Group the timed words by the pause-separated chunk they came from."""
    35	    out: dict[int, list[dict]] = {}
    36	    for w in words:
    37	        out.setdefault(w.get("chunk", 0), []).append(w)
    38	    res = []
    39	    for ck in sorted(out):
    40	        ws = out[ck]
    41	        res.append({"chunk": ck, "words": ws, "s": ws[0]["s"], "e": ws[-1]["e"]})
    42	    return res
    43	
    44	
    45	def align(script: list[dict], hyp: list[dict]) -> dict:
    46	    """Word alignment of one take with its script line.
    47	
    48	    ops: for every script word, either a heard hypothesis word (kind equal / sub) or none (kind unheard).
    49	    extra: hypothesis words with no script word (fillers, repeats, false starts)."""
    50	    a = [s["n"] for s in script]
    51	    b = [squash(h["w"]) for h in hyp]
    52	    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    53	    items: list[dict] = []
    54	    extra: list[dict] = []
    55	    for tag, i1, i2, j1, j2 in sm.get_opcodes():
    56	        if tag == "equal":
    57	            for k in range(i2 - i1):
    58	                items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "equal", "h": j1 + k})
    59	        elif tag == "replace":
    60	            n = min(i2 - i1, j2 - j1)
    61	            if i2 - i1 == j2 - j1:                      # 1:1 substitutions: the speaker said the script word, ASR heard another
    62	                for k in range(n):
    63	                    items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "sub", "h": j1 + k,
    64	                                  "heard": hyp[j1 + k]["w"]})
    65	            else:
    66	                # unequal block: keep the best same-length prefix as equal-ish only when letters agree, the rest is lost/extra
    67	                for k in range(i2 - i1):
    68	                    items.append({"i": i1 + k, "script": script[i1 + k]["w"], "kind": "unheard", "h": None})
    69	                for j in range(j1, j2):
    70	                    extra.append({"h": j, "w": hyp[j]["w"]})
    71	        elif tag == "delete":
    72	            for k in range(i1, i2):
    73	                items.append({"i": k, "script": script[k]["w"], "kind": "unheard", "h": None})
    74	        elif tag == "insert":
    75	            for j in range(j1, j2):
    76	                extra.append({"h": j, "w": hyp[j]["w"]})
    77	    items.sort(key=lambda x: x["i"])
    78	    heard = sum(1 for x in items if x["kind"] in ("equal", "sub"))
    79	    fillers = [e for e in extra if squash(e["w"]) in FILLERS]
    80	    other = [e for e in extra if squash(e["w"]) not in FILLERS]
    81	    return {"items": items, "extra": extra, "fillers": fillers, "other_extra": other,
    82	            "coverage": round(heard / max(1, len(script)), 3),
    83	            "subs": sum(1 for x in items if x["kind"] == "sub"),
    84	            "unheard": sum(1 for x in items if x["kind"] == "unheard")}
    85	
    86	
    87	def map_takes(words: list[dict], script_lines: list[dict]) -> tuple[list[dict], list[dict]]:
    88	    """(takes, chatter). A take: {id, line, words, s, e, align...}."""
    89	    uts = utterances(words)
    90	    assigned: list[tuple[dict, str | None]] = []
    91	    for u in uts:
    92	        best, best_r = None, 0.0
    93	        hyp = [squash(w["w"]) for w in u["words"]]
    94	        for ln in script_lines:
    95	            sw = [x["n"] for x in script_words(ln["text"])]
    96	            sm = difflib.SequenceMatcher(None, sw, hyp, autojunk=False)
    97	            hit = sum(b.size for b in sm.get_matching_blocks())
    98	            r = hit / max(1, len(sw))
    99	            if r > best_r:
   100	                best, best_r = ln["id"], r
   101	        assigned.append((u, best if best_r >= MIN_LINE_MATCH else None))
   102	    groups: list[dict] = []
   103	    chatter: list[dict] = []
   104	    for u, line in assigned:
   105	        if line is None:
   106	            chatter.append({"s": u["s"], "e": u["e"], "text": cm.lines_to_text(u["words"])})
   107	            continue
   108	        if groups and groups[-1]["line"] == line and u["s"] - groups[-1]["e"] < MERGE_GAP_S:
   109	            groups[-1]["words"] += u["words"]
   110	            groups[-1]["e"] = u["e"]
   111	        else:
   112	            groups.append({"line": line, "words": list(u["words"]), "s": u["s"], "e": u["e"]})
   113	    by_line: dict[str, int] = {}
   114	    sl = {ln["id"]: ln for ln in script_lines}
   115	    takes = []
   116	    for g in groups:
   117	        by_line[g["line"]] = by_line.get(g["line"], 0) + 1
   118	        sc = script_words(sl[g["line"]]["text"])
   119	        al = align(sc, g["words"])
   120	        takes.append({"id": f"{g['line']}-t{by_line[g['line']]}", "line": g["line"], "s": g["s"], "e": g["e"],
   121	                      "words": g["words"], "script": [x["w"] for x in sc], "align": al,
   122	                      "mean_p": round(sum(w.get("p", 0.0) for w in g["words"]) / max(1, len(g["words"])), 3)})
   123	    return takes, chatter
   124	
   125	
   126	def removable(take: dict, run: list[dict], margin: float = 0.16) -> bool:
   127	    """A run of extra words can be cut only when the sound before and after it is a pause (both margins hold)."""
   128	    ws = take["words"]
   129	    idx = [e["h"] for e in run]
   130	    lo, hi = min(idx), max(idx)
   131	    prev_e = ws[lo - 1]["e"] if lo > 0 else None
   132	    next_s = ws[hi + 1]["s"] if hi + 1 < len(ws) else None
   133	    s0, e0 = ws[lo]["s"], ws[hi]["e"]
   134	    before = (s0 - prev_e) if prev_e is not None else 9.0
   135	    after = (next_s - e0) if next_s is not None else 9.0
   136	    return before >= margin and after >= margin
   137	
   138	
   139	def candidate(take: dict, rms_db: float) -> dict:
   140	    """Facts and score of one take, used by the choice and written to the cut sheet."""
   141	    al = take["align"]
   142	    runs = extra_runs(take)
   143	    cuttable = all(removable(take, r) for r in runs)
   144	    complete = al["coverage"] >= 0.95 and al["unheard"] == 0 and not (al["other_extra"] and not cuttable) and cuttable
   145	    score = (3.0 * al["coverage"] - 0.45 * al["subs"] - 0.5 * len(al["other_extra"]) - 0.12 * len(al["fillers"])
   146	             + 0.8 * take["mean_p"] + 0.02 * (rms_db + 30.0))
   147	    return {"id": take["id"], "line": take["line"], "s": take["s"], "e": take["e"], "complete": bool(complete),
   148	            "coverage": al["coverage"], "subs": al["subs"], "unheard": al["unheard"],
   149	            "fillers": len(al["fillers"]), "extra": len(al["other_extra"]), "cuttable": cuttable,
   150	            "mean_p": take["mean_p"], "rms_db": round(rms_db, 1), "score": round(score, 3),
   151	            "heard": cm.lines_to_text(take["words"])}
   152	
   153	
   154	def extra_runs(take: dict) -> list[list[dict]]:
   155	    ex = sorted(take["align"]["extra"], key=lambda e: e["h"])
   156	    runs: list[list[dict]] = []
   157	    for e in ex:
   158	        if runs and e["h"] == runs[-1][-1]["h"] + 1:
   159	            runs[-1].append(e)
   160	        else:
   161	            runs.append([e])
   162	    return runs
   163	
   164	
   165	def choose(cands_by_line: dict[str, list[dict]], *, ask_model=None) -> dict:
   166	    """{line: {pick, source, reason, candidates}}. `ask_model(prompt) -> str` returns the model's JSON text."""
   167	    fallback = {}
   168	    for line, cs in cands_by_line.items():
   169	        ok = [c for c in cs if c["complete"]]
   170	        if not ok:
   171	            raise cm.CutError(f"line {line}: no complete take in the footage (best coverage "
   172	                              f"{max((c['coverage'] for c in cs), default=0)}). Film that line again.")
   173	        best = max(ok, key=lambda c: (c["score"], -c["s"]))
   174	        fallback[line] = best["id"]
   175	    model_pick, note = {}, "model not asked"
   176	    if ask_model is not None:
   177	        prompt = ("You are the editor of a 25-second vertical founder video. For each script line pick ONE take. "
   178	                  "Prefer the take that reads the line completely and cleanly, sounds alive (not flat), and needs the "
   179	                  "fewest repairs (substitutions are words the speech model heard wrongly and the editor locks to the "
   180	                  "script spelling; fillers are cut out). Only a candidate with complete=true may be picked. "
   181	                  "Reply with ONLY JSON: {\"picks\": {\"L1\": \"L1-t3\", ...}, \"reasons\": {\"L1\": \"one short sentence\", ...}}.\n\n"
   182	                  + json.dumps(cands_by_line, indent=1))
   183	        try:
   184	            txt = ask_model(prompt)
   185	            m = re.search(r"\{.*\}", txt, re.S)
   186	            doc = json.loads(m.group(0))
   187	            model_pick = {k: v for k, v in doc.get("picks", {}).items()}
   188	            reasons = doc.get("reasons", {})
   189	            note = "model answered"
   190	        except Exception as exc:   # noqa: BLE001 - any failure falls back to the deterministic score
   191	            model_pick, reasons, note = {}, {}, f"model unusable ({type(exc).__name__}); score used"
   192	    else:
   193	        reasons = {}
   194	    out = {}
   195	    for line, cs in cands_by_line.items():
   196	        ids = {c["id"]: c for c in cs}
   197	        mp = model_pick.get(line)
   198	        if mp in ids and ids[mp]["complete"]:
   199	            out[line] = {"pick": mp, "source": "model", "reason": str(reasons.get(line, ""))[:200],
   200	                         "score_pick": fallback[line]}
   201	        else:
   202	            c = ids[fallback[line]]
   203	            why = ("best score among complete takes: coverage %s, %d substitution(s), %d filler(s), voice %s dB" %
   204	                   (c["coverage"], c["subs"], c["fillers"], c["rms_db"]))
   205	            out[line] = {"pick": fallback[line], "source": "score", "reason": why, "score_pick": fallback[line]}
   206	        out[line]["candidates"] = [c["id"] for c in cs]
   207	    out["_note"] = note
   208	    return out
     1	"""The edit decision list: where the video is cut, in order to keep the chosen takes and lose the pauses, fillers
     2	and false starts. Pure functions of the transcript, the take picks and the source loudness curve, so the same inputs
     3	always give the same EDL (the replay test and the v2 diff depend on that).
     4	
     5	Rules: every cut sits in a pause of the source (loudness under -48 dBFS on both sides of the join), on the 30 fps
     6	frame grid, with air between the cut and the nearest voiced word. A word is never cut. A filler or false start is
     7	removed only when both margins hold.
     8	"""
     9	from __future__ import annotations
    10	
    11	from . import common as cm
    12	from . import timing
    13	
    14	FPS = cm.FPS
    15	SILENT_DB = -48.0
    16	PRE_ROLL = 0.25        # first spoken word lands 0.25 s into the video (hook rule: by 0.4 s)
    17	LINE_PAD = 0.12        # air kept either side of a join between two lines
    18	KEEP_PAD = 0.15        # air kept either side of a trimmed pause
    19	MAX_PAUSE = 0.32       # a pause longer than this inside a line is trimmed to 2 x KEEP_PAD
    20	END_TAIL = 1.5         # video after the last word (the end card); the audio is room tone after TAIL_AUDIO
    21	TAIL_AUDIO = 0.35
    22	ZOOM = 1.08
    23	
    24	
    25	def level(lv: list[float], t: float, half: float = 0.01) -> float:
    26	    a = max(0, int((t - half) / timing.HOP))
    27	    b = min(len(lv), max(a + 1, int((t + half) / timing.HOP) + 1))
    28	    return max(lv[a:b]) if b > a else -120.0
    29	
    30	
    31	def to_grid(t: float) -> float:
    32	    return round(round(t * FPS) / FPS, 6)
    33	
    34	
    35	def quiet_point(lv, t: float, lo: float, hi: float) -> float:
    36	    """The frame-grid time nearest `t` inside [lo, hi] where the source is silent; the grid time of `t` otherwise."""
    37	    g = to_grid(t)
    38	    for k in range(0, 16):
    39	        for sgn in (1, -1):
    40	            c = to_grid(g + sgn * k / FPS)
    41	            if lo - 1e-6 <= c <= hi + 1e-6 and level(lv, c) <= SILENT_DB:
    42	                return c
    43	    return g
    44	
    45	
    46	def kept_words(take: dict) -> tuple[list[dict], list[dict]]:
    47	    """(kept, dropped) in source order. Kept words carry the script spelling; dropped are fillers and extras."""
    48	    al = take["align"]
    49	    keep_idx = {x["h"]: x for x in al["items"] if x["h"] is not None}
    50	    kept, dropped = [], []
    51	    for j, w in enumerate(take["words"]):
    52	        if j in keep_idx:
    53	            x = keep_idx[j]
    54	            kept.append({"w": x["script"], "s": w["s"], "e": w["e"], "kind": x["kind"], "heard": w["w"], "j": j})
    55	        else:
    56	            dropped.append({"w": w["w"], "s": w["s"], "e": w["e"], "j": j})
    57	    return kept, dropped
    58	
    59	
    60	def plan_take(take: dict, lv: list[float], *, first: bool, last: bool, restore: tuple = ()) -> tuple[list[dict], list[dict]]:
    61	    """Source segments [{src_in, src_out, words}] for one take, and the removed stretches (for the cut sheet)."""
    62	    kept, dropped = kept_words(take)
    63	    if not kept:
    64	        raise cm.CutError(f"{take['id']}: no kept words")
    65	    segs: list[dict] = []
    66	    removed: list[dict] = []
    67	    first_w = kept[0]
    68	    pad = PRE_ROLL if first else LINE_PAD
    69	    cur_in = quiet_point(lv, first_w["s"] - pad, first_w["s"] - 2.0, first_w["s"] - 0.02)
    70	    cur_words: list[dict] = []
    71	    for n, k in enumerate(kept):
    72	        cur_words.append(k)
    73	        nxt = kept[n + 1] if n + 1 < len(kept) else None
    74	        if nxt is None:
    75	            break
    76	        between = [d for d in dropped if k["j"] < d["j"] < nxt["j"]]
    77	        gap = nxt["s"] - k["e"]
    78	        if between:
    79	            p1 = between[0]["s"] - k["e"]
    80	            p2 = nxt["s"] - between[-1]["e"]
    81	            if p1 < 0.16 or p2 < 0.16:
    82	                raise cm.CutError(f"{take['id']}: cannot cut {[d['w'] for d in between]} (no pause on both sides)")
    83	            out_t = quiet_point(lv, k["e"] + min(KEEP_PAD, 0.6 * p1), k["e"] + 0.04, between[0]["s"] - 0.04)
    84	            in_t = quiet_point(lv, nxt["s"] - min(KEEP_PAD, 0.6 * p2), between[-1]["e"] + 0.04, nxt["s"] - 0.04)
    85	            if any(abs(out_t - r) < 0.05 for r in restore):
    86	                # change request: keep this stretch. The heard words stay and get a caption (kind "restored").
    87	                for d in between:
    88	                    cur_words.append({"w": d["w"].strip(" ,.?!"), "s": d["s"], "e": d["e"], "kind": "restored", "heard": d["w"], "j": d["j"]})
    89	                continue
    90	            segs.append({"src_in": cur_in, "src_out": out_t, "words": cur_words})
    91	            removed.append({"src_s": out_t, "src_e": in_t, "what": " ".join(d["w"] for d in between),
    92	                            "why": "filler or false start, pause on both sides"})
    93	            cur_in, cur_words = in_t, []
    94	        elif gap > MAX_PAUSE:
    95	            out_t = quiet_point(lv, k["e"] + KEEP_PAD, k["e"] + 0.04, nxt["s"] - 0.1)
    96	            in_t = quiet_point(lv, nxt["s"] - KEEP_PAD, out_t + 0.02, nxt["s"] - 0.04)
    97	            if in_t - out_t >= 0.04 and not any(abs(out_t - r) < 0.05 for r in restore):
    98	                segs.append({"src_in": cur_in, "src_out": out_t, "words": cur_words})
    99	                removed.append({"src_s": out_t, "src_e": in_t, "what": "pause %.2f s kept as %.2f s" % (gap, KEEP_PAD * 2),
   100	                                "why": "dead air trimmed"})
   101	                cur_in, cur_words = in_t, []
   102	    last_w = kept[-1]
   103	    end_t = to_grid(last_w["e"] + (TAIL_AUDIO if last else LINE_PAD))
   104	    if not last:
   105	        end_t = quiet_point(lv, end_t, last_w["e"] + 0.04, end_t + 0.2)
   106	    segs.append({"src_in": cur_in, "src_out": end_t, "words": cur_words})
   107	    return segs, removed
   108	
   109	
   110	def build_edl(takes_by_id: dict, picks: dict[str, str], line_order: list[str], lv: list[float], source_dur: float,
   111	              *, end_tail: float = END_TAIL, restore: tuple = ()) -> dict:
   112	    segs: list[dict] = []
   113	    removed: list[dict] = []
   114	    for n, line in enumerate(line_order):
   115	        take = takes_by_id[picks[line]]
   116	        s, r = plan_take(take, lv, first=(n == 0), last=(n == len(line_order) - 1), restore=tuple(restore))
   117	        for x in s:
   118	            x["take"], x["line"] = take["id"], line
   119	        segs += s
   120	        for x in r:
   121	            x["take"] = take["id"]
   122	        removed += r
   123	    last_voice = segs[-1]["src_out"] - TAIL_AUDIO
   124	    segs[-1]["audio_until"] = to_grid(last_voice + TAIL_AUDIO)
   125	    segs[-1]["src_out"] = min(to_grid(last_voice + end_tail), to_grid(source_dur - 0.05))
   126	    t = 0.0
   127	    out_words: list[dict] = []
   128	    for i, sg in enumerate(segs):
   129	        sg["src_in"], sg["src_out"] = to_grid(sg["src_in"]), to_grid(sg["src_out"])
   130	        d = round(sg["src_out"] - sg["src_in"], 6)
   131	        sg["out_in"], sg["out_out"] = round(t, 6), round(t + d, 6)
   132	        sg["zoom"] = 1.0 if i % 2 == 0 else ZOOM
   133	        for w in sg["words"]:
   134	            out_words.append({"w": w["w"], "s": round(sg["out_in"] + (w["s"] - sg["src_in"]), 3),
   135	                              "e": round(sg["out_in"] + (w["e"] - sg["src_in"]), 3), "kind": w["kind"],
   136	                              "heard": w["heard"], "take": sg["take"], "line": sg["line"],
   137	                              "src_s": w["s"], "src_e": w["e"]})
   138	        t += d
   139	    cuts = []
   140	    for a, b in zip(segs, segs[1:]):
   141	        la, lb = level(lv, a["src_out"]), level(lv, b["src_in"])
   142	        cuts.append({"out_t": a["out_out"], "src_before": a["src_out"], "src_after": b["src_in"],
   143	                     "level_before_db": round(la, 1), "level_after_db": round(lb, 1),
   144	                     "in_silence": la <= SILENT_DB and lb <= SILENT_DB})
   145	    for sg in segs:
   146	        sg["words"] = [{"w": w["w"], "src_s": w["s"], "src_e": w["e"]} for w in sg["words"]]
   147	    return {"schema": "edl-v1", "fps": FPS, "duration": round(t, 6), "first_word_s": out_words[0]["s"],
   148	            "last_word_e": max(w["e"] for w in out_words), "segments": segs, "removed": removed, "cuts": cuts,
   149	            "words": out_words,
   150	            "settings": {"pre_roll": PRE_ROLL, "line_pad": LINE_PAD, "keep_pad": KEEP_PAD, "max_pause": MAX_PAUSE,
   151	                         "end_tail": end_tail, "tail_audio": TAIL_AUDIO, "silent_db": SILENT_DB, "zoom": ZOOM}}
   152	
   153	
   154	def caption_cues(edl: dict) -> list[dict]:
   155	    """One cue per word, script spelling, times on the output clock. A cue runs on to the next word when the pause
   156	    is under 0.35 s (a phrase reads as one); a word never lingers longer than 0.9 s."""
   157	    ws = edl["words"]
   158	    cues = []
   159	    for i, w in enumerate(ws):
   160	        s, e = w["s"], w["e"]
   161	        if i + 1 < len(ws):
   162	            nx = ws[i + 1]["s"]
   163	            if nx - e < 0.35 and nx > s:
   164	                e = nx
   165	        e = min(e, s + 0.9)
   166	        if e - s < 0.1:
   167	            e = s + 0.1
   168	        cues.append({"w": w["w"], "s": round(s, 3), "e": round(e, 3)})
   169	    for a, b in zip(cues, cues[1:]):
   170	        if a["e"] > b["s"] - 0.001:
   171	            a["e"] = round(max(a["s"] + 0.05, b["s"] - 0.001), 3)
   172	    return cues
     1	"""Word timing. whisper.cpp gives the right words but unreliable word times (spans drift by half a second and
     2	neighbouring words touch). So the words come from whisper, run on one utterance at a time, and the times come from
     3	the sound itself: the utterance is cut out at its pauses, and its words are laid on the loudness curve by dynamic
     4	programming (word length sets how long a word should be, valleys in loudness are where words end). Then every word
     5	end is clamped with silencedetect. Pure standard library.
     6	"""
     7	from __future__ import annotations
     8	
     9	import array
    10	import math
    11	import re
    12	from pathlib import Path
    13	
    14	from . import common as cm
    15	
    16	HOP = 0.01          # 10 ms loudness frames
    17	THR_DB = -46.0      # voiced above this; room tone sits near -62
    18	SMOOTH = 3
    19	
    20	
    21	def loudness(samples: array.array, sr: int) -> list[float]:
    22	    n = max(1, int(sr * HOP))
    23	    out = []
    24	    for i in range(0, len(samples) - n + 1, n):
    25	        seg = samples[i:i + n]
    26	        ms = sum(x * x for x in seg) / n
    27	        out.append(10 * math.log10(ms / (32768.0 ** 2)) if ms > 0 else -120.0)
    28	    return out
    29	
    30	
    31	def smooth(lv: list[float], k: int = SMOOTH) -> list[float]:
    32	    out = []
    33	    for i in range(len(lv)):
    34	        lo, hi = max(0, i - k), min(len(lv), i + k + 1)
    35	        out.append(sum(lv[lo:hi]) / (hi - lo))
    36	    return out
    37	
    38	
    39	def voiced_chunks(lv: list[float], min_pause: float, thr: float = THR_DB) -> list[tuple[int, int]]:
    40	    """[(first, last+1)] frame ranges of speech separated by pauses of at least `min_pause` seconds."""
    41	    chunks, start, last = [], None, None
    42	    gap_frames = int(min_pause / HOP)
    43	    for i, v in enumerate(lv):
    44	        if v > thr:
    45	            if start is None:
    46	                start = i
    47	            elif i - last > gap_frames:
    48	                chunks.append((start, last + 1))
    49	                start = i
    50	            last = i
    51	    if start is not None:
    52	        chunks.append((start, last + 1))
    53	    return chunks
    54	
    55	
    56	def weight(word: str) -> float:
    57	    w = cm.norm_word(word)
    58	    syl = max(1, len(re.findall(r"[aeiouy]+", w)))
    59	    return 0.35 + 0.42 * syl + 0.05 * len(w)
    60	
    61	
    62	def _lay_block(lv: list[float], words: list[str], a: int, b: int) -> list[tuple[float, float]]:
    63	    """Place `words` in one voiced stretch [a, b): [(start_s, end_s)] in seconds on the same clock as the frames."""
    64	    n = len(words)
    65	    if n == 0:
    66	        return []
    67	    sm = smooth(lv, 2)
    68	    first = a + next((i for i, v in enumerate(lv[a:b]) if v > THR_DB), 0)
    69	    last = b - next((i for i, v in enumerate(reversed(lv[a:b])) if v > THR_DB), 0)
    70	    a, b = first, max(last, first + n * 3)
    71	    if n == 1:
    72	        return [(a * HOP, b * HOP)]
    73	    ws = [weight(w) for w in words]
    74	    total = sum(ws)
    75	    T = (b - a)
    76	    exp = [x / total * T for x in ws]
    77	    cand = [a]
    78	    for i in range(a + 3, b - 3):
    79	        if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1] and sm[i] <= min(sm[max(a, i - 8):i + 9]) + 0.5:
    80	            cand.append(i)
    81	    cand.append(b)
    82	    cand = sorted(set(cand))
    83	    peak = max(sm[a:b]) if b > a else 0
    84	    span = max(peak - min(sm[a:b]), 1.0)
    85	
    86	    def valley(i):   # 0 deep valley .. 1 loud
    87	        return max(0.0, min(1.0, (sm[min(i, len(sm) - 1)] - (peak - span)) / span))
    88	
    89	    INF = 1e18
    90	    m = len(cand)
    91	    cost = [[INF] * m for _ in range(n + 1)]
    92	    back = [[-1] * m for _ in range(n + 1)]
    93	    cost[0][0] = 0.0
    94	    for k in range(1, n + 1):
    95	        for j in range(1, m):
    96	            best, arg = INF, -1
    97	            for i in range(j - 1, -1, -1):
    98	                d = cand[j] - cand[i]
    99	                if d > 2.2 * exp[k - 1] + 25:
   100	                    break
   101	                if cost[k - 1][i] >= INF or d < 4:
   102	                    continue
   103	                dc = ((d - exp[k - 1]) / max(exp[k - 1], 8)) ** 2
   104	                vc = 0.0 if j == m - 1 else 1.6 * valley(cand[j])
   105	                c = cost[k - 1][i] + dc + vc
   106	                if c < best:
   107	                    best, arg = c, i
   108	            cost[k][j], back[k][j] = best, arg
   109	    if cost[n][m - 1] >= INF:   # DP could not place them: fall back to the length-proportional split
   110	        out, t = [], a
   111	        for e in exp:
   112	            out.append((t * HOP, (t + e) * HOP))
   113	            t += e
   114	        return out
   115	    idx, j = [], m - 1
   116	    for k in range(n, 0, -1):
   117	        idx.append(j)
   118	        j = back[k][j]
   119	    idx.append(0)
   120	    idx.reverse()
   121	    spans = []
   122	    for k in range(n):
   123	        s, e = cand[idx[k]], cand[idx[k + 1]]
   124	        while s < e - 1 and lv[min(s, len(lv) - 1)] <= THR_DB:
   125	            s += 1
   126	        while e > s + 1 and lv[min(e - 1, len(lv) - 1)] <= THR_DB:
   127	            e -= 1
   128	        spans.append((s * HOP, e * HOP))
   129	    return spans
   130	
   131	
   132	GAP_MIN = 15          # a silence of 150 ms or more inside an utterance is a word boundary, not a consonant
   133	
   134	
   135	def _punct_cost(word: str) -> float:
   136	    """What it costs to have a pause after this word: none after a sentence end, some after a comma, more mid-phrase."""
   137	    if re.search(r"[.?!]['\")]*$", word):
   138	        return 0.0
   139	    if re.search(r"[,;:\u2014-]['\")]*$", word):
   140	        return 0.25
   141	    return 0.8
   142	
   143	
   144	def lay_words(lv: list[float], words: list[str], a: int, b: int) -> list[tuple[float, float]]:
   145	    """Place `words` in frames [a, b). Pauses of 150 ms or more inside the stretch are hard word boundaries: the words
   146	    are first shared out between the voiced stretches (word length sets how much sound a stretch should hold, and a
   147	    sentence end likes a pause after it), then each stretch is laid by `_lay_block`. Without this a pause could fall
   148	    inside a word and every later word would land one place late."""
   149	    n = len(words)
   150	    if n <= 1:
   151	        return _lay_block(lv, words, a, b)
   152	    first = a + next((i for i, v in enumerate(lv[a:b]) if v > THR_DB), 0)
   153	    last = b - next((i for i, v in enumerate(reversed(lv[a:b])) if v > THR_DB), 0)
   154	    gaps, i = [], first
   155	    while i < last:

codex
The quiet-word check compares captions with the final transcript, but does not account for words removed from the source. I’m tracing whether a removed negation could pass it, along with the versioning and privacy checks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/cut/timing.py | sed -n '205,305p'; nl -ba 03-pipelines/cut/ctc_worker.py; nl -ba 03-pipelines/cut/sensitive.py; nl -ba 03-pipelines/cut/jev.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   205	def ctc_align(wav16: Path, jobs: list[dict], workdir: Path) -> dict[int, list[list[float] | None]]:
   206	    """One uv run for every chunk: {chunk id: [[start, end] | None, ...]} from CTC forced alignment (wav2vec2-base-960h)."""
   207	    import json
   208	    import subprocess
   209	    jf, of = workdir / "_ctc-jobs.json", workdir / "_ctc-out.json"
   210	    jf.write_text(json.dumps({"wav": str(wav16), "chunks": jobs}))
   211	    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "torch", "--with", "transformers",
   212	                        "--with", "numpy", "python", str(CTC_WORKER), str(jf), str(of)], capture_output=True, text=True, timeout=1800)
   213	    try:
   214	        if r.returncode != 0 or not of.is_file():
   215	            raise cm.CutError("ctc alignment failed: " + (r.stderr or "")[-300:])
   216	        return {c["id"]: c["words"] for c in json.loads(of.read_text())["chunks"]}
   217	    finally:
   218	        jf.unlink(missing_ok=True)
   219	        of.unlink(missing_ok=True)
   220	
   221	
   222	def snap_to_voice(words: list[dict], lv: list[float], reach: float = 0.12) -> None:
   223	    """A CTC spike sits a little inside its word. A start that follows a pause is moved back to the first voiced frame
   224	    of that run, an end that precedes a pause forward to the last one (within `reach` seconds)."""
   225	    n = int(reach / HOP)
   226	    for w in words:
   227	        i = int(round(w["s"] / HOP))
   228	        j = i
   229	        while j > 0 and i - j < n and lv[min(j - 1, len(lv) - 1)] > THR_DB:
   230	            j -= 1
   231	        if i - j < n and j > 0 and lv[min(j - 1, len(lv) - 1)] <= THR_DB:
   232	            w["s"] = round(j * HOP, 3)
   233	        k = int(round(w["e"] / HOP))
   234	        m = k
   235	        while m < len(lv) and m - k < n and lv[m] > THR_DB:
   236	            m += 1
   237	        if m - k < n and m < len(lv) and lv[m] <= THR_DB:
   238	            w["e"] = round(m * HOP, 3)
   239	
   240	
   241	def transcribe_timed(wav16: Path, *, prompt: str = "", workdir: Path | None = None, min_pause: float = 0.6,
   242	                     progress=None, aligner: str = "ctc") -> list[dict]:
   243	    """Words [{w, s, e, chunk}] for a mono 16 kHz WAV. One whisper run per utterance (so each word belongs to a
   244	    known stretch of sound) says WHAT was said; CTC forced alignment says WHEN (the loudness-curve laying is the
   245	    fallback when the aligner cannot run); starts and ends are snapped to the voice and clamped with silencedetect."""
   246	    workdir = workdir or wav16.parent
   247	    samples, sr = cm.read_wav(wav16)
   248	    lv = loudness(samples, sr)
   249	    chunks = voiced_chunks(lv, min_pause)
   250	    sil = cm.silences(wav16, noise_db=-45.0, min_d=0.05)
   251	    heard: list[tuple[int, int, int, list[str]]] = []
   252	    for ci, (a, b) in enumerate(chunks):
   253	        pad = 0.25
   254	        lo = max(0, int(a * HOP * sr) - int(pad * sr))
   255	        hi = min(len(samples), int(b * HOP * sr) + int(pad * sr))
   256	        clip = workdir / f"_chunk{ci:03d}.wav"
   257	        cm.write_wav(clip, samples[lo:hi], sr)
   258	        ws = cm.whisper_words(clip, prompt=prompt, workdir=workdir)
   259	        clip.unlink(missing_ok=True)
   260	        for f in workdir.glob(f"_chunk{ci:03d}.whisper.*"):
   261	            f.unlink(missing_ok=True)
   262	        toks = [w["w"] for w in ws if re.search(r"[A-Za-z0-9]", w["w"])]
   263	        if toks:
   264	            heard.append((ci, a, b, toks))
   265	        if progress:
   266	            progress(ci + 1, len(chunks))
   267	    ctc: dict[int, list] = {}
   268	    LAST["aligner"] = "loudness-dp"
   269	    if aligner == "ctc" and heard:
   270	        try:
   271	            jobs = [{"id": ci, "start": max(0.0, a * HOP - 0.25), "end": b * HOP + 0.25, "words": toks} for ci, a, b, toks in heard]
   272	            ctc = ctc_align(wav16, jobs, workdir)
   273	            LAST["aligner"] = "ctc-wav2vec2-base-960h"
   274	        except Exception as exc:    # the lay-out fallback keeps the pipeline running; the method is recorded
   275	            print(f"[timing] CTC aligner unavailable ({exc}); words laid on the loudness curve")
   276	            ctc = {}
   277	    out: list[dict] = []
   278	    for ci, a, b, toks in heard:
   279	        spans = ctc.get(ci)
   280	        if not spans or any(s is None for s in spans):
   281	            spans = [list(x) for x in lay_words(lv, toks, a, b)]
   282	        for w, (s, e) in zip(toks, spans):
   283	            out.append({"w": w, "s": round(s, 3), "e": round(e, 3), "chunk": ci})
   284	    snap_to_voice(out, lv)
   285	    return cm.clamp_words(out, sil)
     1	"""CTC forced alignment worker. Run through uv (torch and transformers are not engine dependencies):
     2	
     3	    uv run --no-project --python 3.12 --with torch --with transformers --with numpy python ctc_worker.py <jobs.json> <out.json>
     4	
     5	jobs.json: {"wav": "<16 kHz mono wav>", "chunks": [{"id": 0, "start": s, "end": e, "words": ["Nothing", "works", "yet."]}, ...]}
     6	out.json:  {"model": "...", "chunks": [{"id": 0, "words": [[start_s, end_s] | null, ...]}, ...]}
     7	
     8	The model is facebook/wav2vec2-base-960h (open weights, runs on the CPU, nothing is sent anywhere). The words are the
     9	ones whisper heard; the model only decides WHEN each one is said, by Viterbi over the CTC lattice (frame = 20 ms).
    10	Standard library plus numpy for the lattice; torch only runs the network.
    11	"""
    12	from __future__ import annotations
    13	
    14	import json
    15	import re
    16	import sys
    17	import wave
    18	
    19	import numpy as np
    20	
    21	MODEL = "facebook/wav2vec2-base-960h"
    22	SR = 16000
    23	ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    24	TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
    25	
    26	
    27	def spell(n: int) -> str:
    28	    if n < 20:
    29	        return ONES[n]
    30	    if n < 100:
    31	        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    32	    if n < 1000:
    33	        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + spell(n % 100))
    34	    return " ".join(ONES[int(c)] for c in str(n))
    35	
    36	
    37	def letters(word: str) -> str:
    38	    w = re.sub(r"\d+", lambda m: " " + spell(int(m.group())) + " ", word)
    39	    return re.sub(r"[^A-Z' ]", "", w.upper().replace("’", "'")).strip()
    40	
    41	
    42	def read_wav(path: str) -> np.ndarray:
    43	    with wave.open(path, "rb") as w:
    44	        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2
    45	        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    46	
    47	
    48	def viterbi(logp: np.ndarray, tokens: list[int], blank: int) -> list[int] | None:
    49	    """Best state per frame over the blank-interleaved lattice; state 2k+1 is token k."""
    50	    T, L = logp.shape[0], len(tokens)
    51	    S = 2 * L + 1
    52	    if T < L:
    53	        return None
    54	    ext = np.full(S, blank, dtype=np.int64)
    55	    ext[1::2] = tokens
    56	    NEG = -1e30
    57	    dp = np.full((T, S), NEG, dtype=np.float64)
    58	    bp = np.zeros((T, S), dtype=np.int8)
    59	    dp[0, 0] = logp[0, blank]
    60	    if S > 1:
    61	        dp[0, 1] = logp[0, ext[1]]
    62	    skip_ok = np.zeros(S, dtype=bool)
    63	    for s in range(2, S):
    64	        skip_ok[s] = ext[s] != blank and ext[s] != ext[s - 2]
    65	    for t in range(1, T):
    66	        stay = dp[t - 1]
    67	        prev1 = np.concatenate(([NEG], dp[t - 1, :-1]))
    68	        prev2 = np.concatenate(([NEG, NEG], dp[t - 1, :-2]))
    69	        prev2 = np.where(skip_ok, prev2, NEG)
    70	        stack = np.stack([stay, prev1, prev2])
    71	        arg = stack.argmax(axis=0)
    72	        dp[t] = stack.max(axis=0) + logp[t, ext]
    73	        bp[t] = arg
    74	    s = S - 1 if S == 1 or dp[T - 1, S - 1] >= dp[T - 1, S - 2] else S - 2
    75	    path = [0] * T
    76	    for t in range(T - 1, -1, -1):
    77	        path[t] = s
    78	        s -= int(bp[t, s])
    79	    return path
    80	
    81	
    82	def main() -> int:
    83	    import torch
    84	    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    85	    jobs = json.load(open(sys.argv[1]))
    86	    audio = read_wav(jobs["wav"])
    87	    proc = Wav2Vec2Processor.from_pretrained(MODEL)
    88	    model = Wav2Vec2ForCTC.from_pretrained(MODEL).eval()
    89	    vocab = proc.tokenizer.get_vocab()
    90	    blank, delim = vocab["<pad>"], vocab["|"]
    91	    out = []
    92	    for ch in jobs["chunks"]:
    93	        lo, hi = max(0, int(ch["start"] * SR)), min(len(audio), int(ch["end"] * SR))
    94	        clip = audio[lo:hi]
    95	        words = ch["words"]
    96	        spans: list[list[float] | None] = [None] * len(words)
    97	        if len(clip) < 800 or not words:
    98	            out.append({"id": ch["id"], "words": spans})
    99	            continue
   100	        x = (clip - clip.mean()) / np.sqrt(clip.var() + 1e-7)
   101	        with torch.no_grad():
   102	            lg = model(torch.from_numpy(x)[None]).logits[0]
   103	        logp = torch.log_softmax(lg, dim=-1).numpy().astype(np.float64)
   104	        tokens, owner = [], []
   105	        for wi, w in enumerate(words):
   106	            ids = [vocab[c] for c in letters(w).replace(" ", "|") if c in vocab]
   107	            if not ids:
   108	                continue
   109	            if tokens:
   110	                tokens.append(delim)
   111	                owner.append(-1)
   112	            tokens += ids
   113	            owner += [wi] * len(ids)
   114	        path = viterbi(logp, tokens, blank) if tokens else None
   115	        if path is not None:
   116	            first, last = {}, {}
   117	            for t, s in enumerate(path):
   118	                if s % 2 == 1:
   119	                    k = (s - 1) // 2
   120	                    wi = owner[k]
   121	                    if wi >= 0:
   122	                        first.setdefault(wi, t)
   123	                        last[wi] = t
   124	            for wi in first:
   125	                spans[wi] = [round(ch["start"] + first[wi] * 0.02, 3), round(ch["start"] + (last[wi] + 1) * 0.02, 3)]
   126	        out.append({"id": ch["id"], "words": spans})
   127	    json.dump({"model": MODEL, "chunks": out}, open(sys.argv[2], "w"))
   128	    return 0
   129	
   130	
   131	if __name__ == "__main__":
   132	    raise SystemExit(main())
     1	"""Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
     2	subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
     3	
     4	A hit is {t, kind, source, preview (masked), bbox or null, status}. A hit with a box is masked by `apply_masks` (a
     5	filled box over the footage for that half second); a Jev-only hit has no box, so it stays unmasked until a person looks.
     6	The scan never writes the matched text: only its kind, length and first four characters.
     7	"""
     8	from __future__ import annotations
     9	
    10	import concurrent.futures as cf
    11	import json
    12	import re
    13	import shutil
    14	from pathlib import Path
    15	
    16	from _lib import secrets_scan
    17	from . import common as cm
    18	from . import jev
    19	
    20	FPS = 2
    21	JEV_EVERY = 6           # one frame in six (every 3 s) goes to Jev
    22	MERGE_GAP = 1.0          # seconds: sensitive text that comes back within this gap is one stretch
    23	FRAME_W = 1080
    24	JEV_YES = 0.85          # a Jev yes at or above this is a hit; 0.5-0.85 is reported for a person to look at
    25	EXTRA = (
    26	    ("generic_key", re.compile(r"\b(?:sk|pk|rk|ak)[-_][A-Za-z0-9_\-]{14,}")),
    27	    ("email", re.compile(r"\b[A-Za-z0-9._%+\-]{2,}@[A-Za-z0-9\-]{2,}\.[A-Za-z]{2,}\b")),
    28	    ("phone", re.compile(r"(?<![\d.])(?:\+?1[ .\-]?)?\(?\d{3}\)?[ .\-]\d{3}[ .\-]\d{4}(?![\d.])")),
    29	    ("long_hex_token", re.compile(r"(?i)\b(?:key|token|secret|passw\w*)\b\W{0,4}[0-9a-f]{32,}\b")),
    30	    # an assignment to a secret-named variable: OCR breaks the value with spaces ("s k-p Lanted-..."), so any value counts
    31	    ("secret_assign", re.compile(r"\b[A-Za-z][A-Za-z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)\s*[=:]\s*['\"]?\S.{5,}")),
    32	    ("password_assign", re.compile(r"(?i)\bpassw(?:or)?d\s*[:=]\s*\S{4,}")),
    33	)
    34	JEV_Q = ("The image in state key img is one frame of a short video that shows a computer screen. Does the screen show a "
    35	         "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    36	         "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    37	         "are not private.")
    38	
    39	
    40	def extract_frames(video: Path, out: Path, fps: int = FPS) -> list[tuple[float, Path]]:
    41	    if out.exists():
    42	        shutil.rmtree(out)
    43	    out.mkdir(parents=True)
    44	    # lifted brightness helps tesseract read text that sits under a scrim; the file stays a plain PNG
    45	    cm.ffmpeg(["-i", str(video), "-vf", f"fps={fps}", str(out / "f%04d.png")], timeout=600)
    46	    return [((i) / fps, p) for i, p in enumerate(sorted(out.glob("f*.png")))]
    47	
    48	
    49	def ocr_lines(png: Path, work: Path) -> list[dict]:
    50	    """[{text, bbox:[x0,y0,x1,y1]}] one entry per text line (tesseract TSV)."""
    51	    boosted = work / (png.stem + "-ocr.png")
    52	    cm.ffmpeg(["-i", str(png), "-vf", "format=gray,lut=y='min(255,val*3)'", str(boosted)])
    53	    r = cm.sh(["tesseract", str(boosted), "-", "--psm", "11", "tsv"], timeout=120)
    54	    lines: dict[tuple, dict] = {}
    55	    for row in (r.stdout or "").splitlines()[1:]:
    56	        c = row.split("\t")
    57	        if len(c) < 12 or not c[11].strip() or float(c[10]) < 20:
    58	            continue
    59	        key = tuple(c[1:5])
    60	        x, y, w, h = int(c[6]), int(c[7]), int(c[8]), int(c[9])
    61	        d = lines.setdefault(key, {"words": [], "x0": x, "y0": y, "x1": x + w, "y1": y + h})
    62	        d["words"].append(c[11])
    63	        d["x0"], d["y0"], d["x1"], d["y1"] = min(d["x0"], x), min(d["y0"], y), max(d["x1"], x + w), max(d["y1"], y + h)
    64	    boosted.unlink(missing_ok=True)
    65	    return [{"text": " ".join(d["words"]), "bbox": [d["x0"], d["y0"], d["x1"], d["y1"]]} for d in lines.values()]
    66	
    67	
    68	DASHES = str.maketrans({"\u2014": "-", "\u2013": "-", "\u2212": "-", "\u2010": "-", "\u2011": "-", "\u2012": "-"})
    69	
    70	
    71	def line_hits(text: str) -> list[tuple[str, str]]:
    72	    text = text.translate(DASHES)          # OCR reads a hyphen in a key as a dash ("sk—planted—..."): found in the seeded test
    73	    out = [(h.kind, h.preview) for h in secrets_scan.scan_text(text)]
    74	    for kind, pat in EXTRA:
    75	        for m in pat.finditer(text):
    76	            s = m.group(0)
    77	            out.append((kind, f"{s[:4]}...[{len(s)} chars]"))
    78	    return out
    79	
    80	
    81	def scan(video: Path, work: Path, *, use_jev: bool = True, handle=None, runner=None, masks: list[dict] | None = None) -> dict:
    82	    """Scan one video. `masks` (from an earlier pass) are recorded as the reason a repeat scan is clean."""
    83	    work.mkdir(parents=True, exist_ok=True)
    84	    frames = extract_frames(video, work / "scan-frames")
    85	    hits: list[dict] = []
    86	    review: list[dict] = []
    87	
    88	    def one(item):
    89	        t, png = item
    90	        res = []
    91	        for ln in ocr_lines(png, work):
    92	            for kind, prev in line_hits(ln["text"]):
    93	                res.append({"t": round(t, 2), "kind": kind, "source": "ocr", "preview": prev, "bbox": ln["bbox"]})
    94	        return res
    95	
    96	    with cf.ThreadPoolExecutor(max_workers=4) as ex:
    97	        for r in ex.map(one, frames):
    98	            hits += r
    99	    jev_frames, jev_ok, jev_note, ps = 0, not use_jev, "not asked" if not use_jev else "", []
   100	    if use_jev:
   101	        sample = frames[::JEV_EVERY]
   102	
   103	        def ask_one(item):
   104	            t, png = item
   105	            small = jev.prep_image(png, work / f"jev-{t:05.1f}.png")
   106	            ref = f"frame-{int(t * 10):04d}"
   107	            doc = jev.ask({"img": ref}, {"secret": jev.yes_no(JEV_Q)}, {ref: small}, step="sensitive-scan",
   108	                          handle=handle, runner=runner)
   109	            small.unlink(missing_ok=True)
   110	            return t, jev.probability(doc, "secret")
   111	
   112	        try:
   113	            with cf.ThreadPoolExecutor(max_workers=3) as ex:
   114	                ps = list(ex.map(ask_one, sample))
   115	            jev_frames, jev_ok = len(ps), True
   116	            jev_note = f"{len(ps)} frames, highest p(secret) {max((p for _, p in ps), default=0):.2f}"
   117	        except jev.JevUnavailable as exc:
   118	            jev_ok, jev_note = False, f"Jev unavailable, OCR and patterns only: {str(exc)[:120]}"
   119	        for t, p in ps:
   120	            if p >= JEV_YES and not any(abs(h["t"] - t) <= 0.5 for h in hits):
   121	                hits.append({"t": round(t, 2), "kind": "jev_image", "source": "jev", "preview": f"p={p:.2f}", "bbox": None})
   122	            elif 0.5 <= p < JEV_YES:
   123	                review.append({"t": round(t, 2), "p": round(p, 2), "note": "Jev leans yes; a person looks at this frame"})
   124	    for h in hits:
   125	        h["status"] = "unmasked"
   126	    shutil.rmtree(work / "scan-frames", ignore_errors=True)
   127	    return {"schema": "redactions-v1", "video": video.name, "fps": FPS, "frames": len(frames), "ocr_frames": len(frames),
   128	            "jev_frames": jev_frames, "jev_ok": jev_ok, "jev_note": jev_note, "jev_p": {f"{t:.1f}": round(p, 3) for t, p in ps},
   129	            "hits": hits, "review": review, "masks": masks or [], "pending_masks": mask_plan(hits),
   130	            "unmasked_hits": len(hits), "masked_hits": 0}
   131	
   132	
   133	def mask_plan(hits: list[dict], pad: int = 14) -> list[dict]:
   134	    """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
   135	    plan: list[dict] = []
   136	    for h in hits:
   137	        if not h["bbox"]:
   138	            continue
   139	        x0, y0, x1, y1 = h["bbox"]
   140	        plan.append({"t0": round(max(0.0, h["t"] - 0.26), 2), "t1": round(h["t"] + 0.26, 2), "box": [max(0, x0 - pad), max(0, y0 - pad),
   141	                                                                                                       x1 + pad, y1 + pad], "kind": h["kind"]})
   142	    # One mask per stretch of sensitive text. OCR flickers (a frame in the middle of a 3 s stretch can read badly, found in the
   143	    # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
   144	    # mask with the union box over the whole stretch.
   145	    merged: list[dict] = []
   146	    for m in sorted(plan, key=lambda m: (m["t0"], m["box"][1])):
   147	        for prev in merged:
   148	            y_overlap = min(prev["box"][3], m["box"][3]) - max(prev["box"][1], m["box"][1])
   149	            x_overlap = min(prev["box"][2], m["box"][2]) - max(prev["box"][0], m["box"][0])
   150	            if m["t0"] <= prev["t1"] + MERGE_GAP and y_overlap > 0.5 * min(prev["box"][3] - prev["box"][1], m["box"][3] - m["box"][1]) \
   151	                    and x_overlap > 0:
   152	                prev["t1"] = max(prev["t1"], m["t1"])
   153	                prev["box"] = [min(prev["box"][0], m["box"][0]), min(prev["box"][1], m["box"][1]),
   154	                               max(prev["box"][2], m["box"][2]), max(prev["box"][3], m["box"][3])]
   155	                break
   156	        else:
   157	            merged.append(dict(m))
   158	    for m in merged:
   159	        m["box"] = [m["box"][0], m["box"][1], min(m["box"][2], FRAME_W), m["box"][3]]
   160	    return merged
   161	
   162	
   163	def apply_masks(src: Path, dst: Path, masks: list[dict]) -> Path:
   164	    """Fill each box over the footage for its time range (ffmpeg drawbox). The masks are the proof a hit was dealt with."""
   165	    if not masks:
   166	        shutil.copyfile(src, dst)
   167	        return dst
   168	    chain = ",".join(f"drawbox=x={m['box'][0]}:y={m['box'][1]}:w={m['box'][2] - m['box'][0]}:h={m['box'][3] - m['box'][1]}:"
   169	                     f"color=black:t=fill:enable='between(t,{m['t0']},{m['t1']})'" for m in masks)
   170	    cm.ffmpeg(["-i", str(src), "-vf", chain, "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-an", str(dst)],
   171	              timeout=1800)
   172	    return dst
   173	
   174	
   175	def mask_loop(clip: Path, work: Path, dst: Path, *, handle=None, runner=None, rounds: int = 3, use_jev: bool = True) -> tuple[Path, dict, list[dict], dict]:
   176	    """Scan, mask, rescan the masked footage, and go again while the rescan still finds something (OCR can miss a frame
   177	    of a stretch it read in the frames around it). Returns (footage to use, first scan, every mask used, last scan)."""
   178	    first = scan(clip, work / "scan1", use_jev=use_jev, handle=handle, runner=runner)
   179	    masks: list[dict] = []
   180	    cur, last = clip, first
   181	    for k in range(rounds):
   182	        plan = last["pending_masks"]
   183	        if not plan:
   184	            break
   185	        masks += plan
   186	        nxt = work / f"masked-{k + 1}.mp4"
   187	        apply_masks(cur, nxt, plan)
   188	        cur = nxt
   189	        last = scan(cur, work / f"scan-r{k + 1}", use_jev=use_jev, handle=handle, runner=runner, masks=masks)
   190	    if cur != clip:
   191	        shutil.copyfile(cur, dst)
   192	        return dst, first, masks, last
   193	    return clip, first, masks, last
   194	
   195	
   196	def finish(first: dict, second: dict, masks: list[dict]) -> dict:
   197	    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
   198	    finds them (same kind, same place). Whatever the second pass still finds is unmasked."""
   199	    doc = dict(second)
   200	    still = {(h["kind"], tuple(h["bbox"] or ())) for h in second["hits"]}
   201	    first_hits = []
   202	    for h in first["hits"]:
   203	        masked = bool(h["bbox"]) and (h["kind"], tuple(h["bbox"])) not in still and any(
   204	            m["box"][0] <= h["bbox"][0] and m["box"][1] <= h["bbox"][1] and m["box"][2] >= h["bbox"][2]
   205	            and m["box"][3] >= h["bbox"][3] and m["t0"] <= h["t"] <= m["t1"] for m in masks)
   206	        first_hits.append(h | {"status": "masked" if masked else "unmasked"})
   207	    doc["first_pass"] = {"hits": first_hits, "frames": first["frames"]}
   208	    doc["masks"] = masks
   209	    doc["masked_hits"] = sum(1 for h in first_hits if h["status"] == "masked")
   210	    doc["unmasked_hits"] = second["unmasked_hits"] + sum(1 for h in first_hits if h["status"] == "unmasked" and not second["hits"])
   211	    doc["human_tick"] = None
   212	    doc["human_tick_text"] = "I looked for anything private"
   213	    doc["human_tick_note"] = ("HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. "
   214	                              "The scan cannot tick it.")
   215	    return doc
     1	"""Jev (TypeSafe) yes/no questions for the cut pipeline, through the `jev-decide` CLI, logged as host `jev-mcp`.
     2	
     3	Same call shape as `stills.jevlib.ask`, logged under pipeline `cut`. Jev judges text and images; it writes nothing.
     4	Images must be PNG or JPEG, 280-1568 px a side, no EXIF: `prep_image` makes one.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import subprocess
    10	from pathlib import Path
    11	
    12	from _lib import models
    13	from stills import jevlib, procs
    14	
    15	JEV_KEYS = jevlib.JEV_KEYS
    16	JEV_MODEL = jevlib.JEV_MODEL_LABEL
    17	
    18	
    19	class JevUnavailable(RuntimeError):
    20	    pass
    21	
    22	
    23	def ask(state: dict, questions: dict, images: dict[str, Path] | None = None, *, step: str, handle=None, timeout: float = 90.0,
    24	        runner=None) -> dict:
    25	    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
    26	                          "images": {k: str(v) for k, v in (images or {}).items()}})
    27	    ok, err, doc = True, None, {}
    28	    env_report = procs.child_env_report(JEV_KEYS)
    29	    try:
    30	        if runner is not None:
    31	            raw = runner(payload)
    32	        else:
    33	            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
    34	            if p.returncode != 0:
    35	                raise JevUnavailable(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
    36	            raw = p.stdout
    37	        doc = json.loads(raw)
    38	        if not isinstance(doc.get("answers"), dict):
    39	            raise JevUnavailable("jev-decide returned no answers")
    40	    except (JevUnavailable, ValueError, OSError, subprocess.TimeoutExpired, FileNotFoundError) as exc:
    41	        ok, err = False, f"{type(exc).__name__}: {exc}"
    42	    try:
    43	        models.record_external_call(host="jev-mcp", model=JEV_MODEL, pipeline="cut", step=step,
    44	                                    prompt=json.dumps({"state": state, "questions": questions})[:4000], ok=ok, error=err,
    45	                                    handle=handle, env_report=env_report)
    46	    except Exception:  # noqa: BLE001 - the log must not break a check
    47	        pass
    48	    if not ok:
    49	        raise JevUnavailable(err or "jev failed")
    50	    return doc
    51	
    52	
    53	def yes_no(instructions: str) -> dict:
    54	    return {"type": "noul", "instructions": instructions}
    55	
    56	
    57	def probability(doc: dict, qid: str) -> float:
    58	    return float(doc["answers"][qid].get("noul", 0.0))
    59	
    60	
    61	def prep_image(src: Path, dst: Path, *, w: int = 882, h: int = 1568) -> Path:
    62	    """A 1080x1920 frame scaled to fit Jev's limits (882x1568: same 9:16 shape), no metadata."""
    63	    return jevlib.resize_png(src, dst, w, h)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/cut/render.py; nl -ba 03-pipelines/cut/review.py; nl -ba 06-templates/review/review.template.html' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
     2	HyperFrames project, render it, mux, then publish atomically.
     3	
     4	The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
     5	without footage and this module adds the footage layer and a lighter scrim to the built project (the template
     6	files stay as they are), then muxes the cut audio after the render.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	import shutil
    13	import subprocess
    14	import sys
    15	from pathlib import Path
    16	
    17	from _lib import atomic
    18	from _lib.paths import engine_root
    19	
    20	from . import common as cm
    21	
    22	LOUD_I = -14.0
    23	LOUD_TP = -1.5
    24	PUSH = 0.16
    25	SCRIM = ('<div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
    26	         'background:linear-gradient(180deg,rgba(5,5,5,.58) 0%,rgba(5,5,5,.62) 22%,rgba(5,5,5,.84) 30%,rgba(5,5,5,.86) 52%,'
    27	         'rgba(5,5,5,.93) 56%,rgba(5,5,5,.94) 70%,rgba(5,5,5,.9) 100%)"></div>\n')
    28	
    29	
    30	# ---- footage + audio -------------------------------------------------------------------------
    31	def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
    32	    parts, labels = [], []
    33	    for i, sg in enumerate(edl["segments"]):
    34	        z = sg["zoom"]
    35	        crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
    36	        parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
    37	                     f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
    38	        labels.append(f"[v{i}]")
    39	    # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    40	    push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
    41	            f"crop={cm.W}:{cm.H},setsar=1")
    42	    parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    43	    script = dst.with_suffix(".filter.txt")
    44	    script.write_text(";\n".join(parts), encoding="utf-8")
    45	    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
    46	               "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    47	    script.unlink(missing_ok=True)
    48	    return dst
    49	
    50	
    51	def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    52	    fade = 0.008
    53	    parts, labels = [], []
    54	    for i, sg in enumerate(edl["segments"]):
    55	        d = round(sg["out_out"] - sg["out_in"], 6)
    56	        end = sg.get("audio_until", sg["src_out"])
    57	        keep = round(end - sg["src_in"], 6)
    58	        chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
    59	                 f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
    60	        if keep < d - 1e-6:
    61	            chain += f",apad=whole_dur={d:.6f}"
    62	        parts.append(chain + f"[a{i}]")
    63	        labels.append(f"[a{i}]")
    64	    parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    65	    script = dst.with_suffix(".filter.txt")
    66	    script.write_text(";\n".join(parts), encoding="utf-8")
    67	    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
    68	               str(dst)], timeout=600)
    69	    script.unlink(missing_ok=True)
    70	    return dst
    71	
    72	
    73	def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    74	    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    75	    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af",
    76	               f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], timeout=600)
    77	    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    78	    if not m:
    79	        raise cm.CutError("loudnorm pass 1 gave no measurement")
    80	    meas = json.loads(m.group(0))
    81	    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
    82	            f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
    83	            f"linear=true,aresample={cm.SR}")
    84	    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    85	    return {"pass1": meas, "target_i": i, "target_tp": tp}
    86	
    87	
    88	def measure_loudness(path: Path) -> dict:
    89	    """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    90	    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    91	              timeout=600)
    92	    err = r.stderr or ""
    93	    tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    94	    mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    95	    mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    96	    lra = re.search(r"LRA:\s+([\d.]+) LU", tail)
    97	    if not mi:
    98	        raise cm.CutError("ebur128 gave no loudness")
    99	    return {"integrated_lufs": float(mi.group(1)), "true_peak_dbtp": float(mp.group(1)) if mp else None,
   100	            "lra_lu": float(lra.group(1)) if lra else None}
   101	
   102	
   103	# ---- HyperFrames project ---------------------------------------------------------------------
   104	def make_plan(day: int, total: int, edl: dict, hook: str, question: str) -> dict:
   105	    import math
   106	    dur = math.floor(edl["duration"] * 1000) / 1000
   107	    from .edl import caption_cues
   108	    cues = caption_cues(edl)
   109	    last_cue = max(c["e"] for c in cues)
   110	    l7_start = [w for w in edl["words"] if w["line"] == edl["words"][-1]["line"]][0]["s"]
   111	    blocks = [
   112	        {"block": "day-label", "start": 0, "dur": dur},
   113	        {"block": "hook-title", "start": 0, "dur": 2.6},
   114	        {"block": "word-caption", "start": 0, "dur": math.floor(min(dur, last_cue + 0.25) * 1000) / 1000},
   115	        {"block": "end-question", "start": round(max(3.0, l7_start - 0.1), 3),
   116	         "dur": math.floor((dur - max(3.0, l7_start - 0.1)) * 1000) / 1000, "vars": {"question": question}},
   117	    ]
   118	    return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
   119	            "blocks": blocks}
   120	
   121	
   122	def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
   123	    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
   124	    root = engine_root()
   125	    plan_path = workdir / "plan.json"
   126	    cm.jwrite(plan_path, plan)
   127	    out = workdir / "hf"
   128	    build = root / "06-templates" / "video" / "daily-v1" / "build.py"
   129	    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy",
   130	               "--with", "fonttools", "--with", "brotli", "python", str(build), "build", "--plan", str(plan_path),
   131	               "--out", str(out)], timeout=300)
   132	    if r.returncode != 0:
   133	        raise cm.CutError("daily-v1 build refused the plan: " + ((r.stdout or "") + (r.stderr or "")).strip()[-900:])
   134	    (out / "footage").mkdir(exist_ok=True)
   135	    shutil.copyfile(footage, out / "footage" / "clip.mp4")
   136	    idx = out / "index.html"
   137	    html = idx.read_text(encoding="utf-8")
   138	    html = trim_chunk_ends(html)
   139	    video = (f'  <video id="footage" class="clip" src="footage/clip.mp4" data-start="0" data-duration="{plan["duration"]:g}" '
   140	             f'data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
   141	             f'object-fit:cover"></video>\n  {SCRIM}')
   142	    marker = '<div id="main" '
   143	    k = html.index(marker)
   144	    k = html.index(">", k) + 1
   145	    if 'id="footage"' in html:
   146	        raise cm.CutError("daily-v1 index.html already holds a footage layer")
   147	    html = html[:k] + "\n" + video + html[k:]
   148	    idx.write_text(html, encoding="utf-8")
   149	    return out
   150	
   151	
   152	def trim_chunk_ends(html_text: str) -> str:
   153	    """The caption block fades the old chunk out for 0.14 s and fades the next in from 0.06 s before its first word.
   154	    The last cue of a chunk therefore ends 0.20 s before the next chunk begins, so two chunks never overlap on screen.
   155	    The chunk marks (`b`) are the ones daily-v1 wrote from the measured text width."""
   156	    import html as _h
   157	    m = re.search(r'(data-composition-id="mb-word-caption"[^>]*data-variable-values=\')([^\']*)(\')', html_text)
   158	    if not m:
   159	        return html_text
   160	    vals = json.loads(_h.unescape(m.group(2)))
   161	    cues = json.loads(vals["cues"]) if isinstance(vals["cues"], str) else vals["cues"]
   162	    for i, c in enumerate(cues[:-1]):
   163	        nxt = cues[i + 1]
   164	        if nxt.get("b"):
   165	            c["e"] = round(max(c["s"] + 0.12, min(c["e"], nxt["s"] - 0.20)), 3)
   166	    vals["cues"] = json.dumps(cues)
   167	    new = _h.escape(json.dumps(vals), quote=True)
   168	    return html_text[:m.start(2)] + new + html_text[m.end(2):]
   169	
   170	
   171	def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
   172	    if out.exists():
   173	        out.unlink()
   174	    r = cm.sh(["npx", "--yes", cm.HF, "render", str(project), "-o", str(out), "-q", "standard", "--video-bitrate", "9M",
   175	               "--max-bitrate", "12M", "--quiet"], timeout=timeout)
   176	    if r.returncode != 0 or not out.is_file():
   177	        raise cm.CutError("hyperframes render failed: " + ((r.stdout or "") + (r.stderr or "")).strip()[-600:])
   178	    return out
   179	
   180	
   181	def mux(video: Path, audio: Path, dst: Path) -> Path:
   182	    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
   183	               "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
   184	    return dst
   185	
   186	
   187	def decode_ok(path: Path) -> None:
   188	    """Full decode of every frame and sample: raises when the file is truncated or corrupt."""
   189	    r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
   190	    if r.returncode != 0 or (r.stderr or "").strip():
   191	        raise cm.CutError(f"{path.name} does not decode cleanly: {(r.stderr or '')[-200:]}")
   192	    info = cm.probe(path)
   193	    if not any(s["codec_type"] == "video" for s in info["streams"]):
   194	        raise cm.CutError(f"{path.name} has no video stream")
   195	
   196	
   197	def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
   198	    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   199	    norm = workdir / "audio-norm.wav"
   200	    info = loudnorm(raw, norm)
   201	    return norm, info
   202	
   203	
   204	def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
   205	    """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
   206	    killed run leaves only staging files, which the next run deletes first."""
   207	    workdir.mkdir(parents=True, exist_ok=True)
   208	    stage = workdir / "staging"
   209	    if stage.exists():
   210	        shutil.rmtree(stage)          # replay after a kill: stale partial files go
   211	    stage.mkdir(parents=True)
   212	    clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
   213	    if masker is not None:
   214	        clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
   215	    tp = LOUD_TP
   216	    for attempt in range(3):
   217	        norm, ln = make_audio_tp(edl, src_audio, workdir, tp)
   218	        project = build_project(plan, clip, workdir)
   219	        rendered = hf_render(project, stage / "render.partial.mp4")
   220	        staged = mux(rendered, norm, stage / "final.partial.mp4")
   221	        m = measure_loudness(staged)
   222	        if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
   223	            tp -= 0.8
   224	            shutil.rmtree(stage)
   225	            stage.mkdir()
   226	            continue
   227	        break
   228	    atomic.publish(staged, final, decode=decode_ok)
   229	    shutil.rmtree(stage, ignore_errors=True)
   230	    return {"loudnorm": ln, "loudness": m, "target_tp": tp}
   231	
   232	
   233	def make_audio_tp(edl, src_audio, workdir, tp):
   234	    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   235	    norm = workdir / "audio-norm.wav"
   236	    return norm, loudnorm(raw, norm, tp=tp)
   237	
   238	
   239	# ---- review extras ---------------------------------------------------------------------------
   240	def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
   241	    for vb in (650, 480, 340):
   242	        cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   243	                   "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   244	                   "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=600)
   245	        if dst.stat().st_size <= max_bytes:
   246	            return dst
   247	    raise cm.CutError(f"proxy is {dst.stat().st_size} bytes, over {max_bytes}")
   248	
   249	
   250	def make_cover(final: Path, dst: Path, at: float) -> Path:
   251	    cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
   252	    return dst
   253	
   254	
   255	def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
   256	    vf = ["setsar=1"] + ([f"scale={scale}"] if scale else [])
   257	    cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
   258	    return dst
     1	"""review.html: the page a person reads before approving. Built from `06-templates/review/review.template.html` with the
     2	pack's facts embedded as JSON and two brand fonts inlined, so the page needs no network and no server. The videos it
     3	plays are the pack's own proxy files, referenced by relative path."""
     4	from __future__ import annotations
     5	
     6	import base64
     7	import json
     8	from pathlib import Path
     9	
    10	from _lib import atomic
    11	from _lib.hashing import sha256_file
    12	
    13	from . import pack as pk
    14	
    15	
    16	def _font_css(root: Path) -> str:
    17	    fonts = root / "05-brand" / "fonts"
    18	    out = []
    19	    for fam, f, style, weight in (("Inter", "Inter.woff2", "normal", "100 900"), ("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
    20	                                  ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700")):
    21	        b = base64.b64encode((fonts / f).read_bytes()).decode()
    22	        out.append(f"@font-face{{font-family:\"{fam}\";font-style:{style};font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{b}) format(\"woff2\")}}")
    23	    return "\n".join(out)
    24	
    25	
    26	def out_to_src(edl: dict, t: float) -> float:
    27	    for s in edl["segments"]:
    28	        if s["out_in"] <= t < s["out_out"] + 1e-6:
    29	            return s["src_in"] + (t - s["out_in"])
    30	    s = edl["segments"][-1]
    31	    return s["src_in"] + (t - s["out_in"])
    32	
    33	
    34	def caption_union(qc: dict) -> list[int] | None:
    35	    boxes = []
    36	    for f in qc.get("caption_frames") or []:
    37	        b = f.get("bbox") if isinstance(f, dict) else None
    38	        if b:
    39	            boxes.append(b)
    40	    if not boxes:
    41	        return None
    42	    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]
    43	
    44	
    45	def page_data(pack: Path, root: Path, *, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int) -> dict:
    46	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    47	    day = inputs["day"]
    48	    l5 = [w for w in edl["words"] if w["line"] == "L5"] or edl["words"]
    49	    proof_t = round(l5[0]["s"] + 0.9, 2)
    50	    proof_line = next((l["text"] for l in inputs["script"]["lines"] if l["id"] == "L5"), inputs["script"]["title"])
    51	    tot = {c["id"]: c for c in qc["checks"]}
    52	    cap_facts = ""
    53	    if "captions.wer" in tot and "captions.offset" in tot:
    54	        cap_facts = f"Word error {tot['captions.wer']['value']}; offset {tot['captions.offset']['value']}."
    55	    bbox = caption_union(qc)
    56	    pbs = zones["platform_clear_bands"]
    57	    open_items = []
    58	    for c in qc["checks"]:
    59	        if not c["pass"]:
    60	            open_items.append(f"{c['name']}: {c['detail'] or c['value']}" if c.get("detail") else f"{c['name']}: {c['value']}")
    61	    if rights.get("internal_rehearsal"):
    62	        open_items.append("Footage: a person films 3 minutes or more on a phone, then `bin/engine cut swap-footage <clip.mp4> --day "
    63	                          f"{day:02d} --script script.json` (this pack is a rehearsal and is not postable).")
    64	    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
    65	    return {
    66	        "day": day, "day2": f"{day:02d}", "version": version, "title": inputs["script"]["title"],
    67	        "lede": (f"{edl['duration']:.1f} seconds, cut from {inputs['source']['duration_s']:.0f} seconds of footage. "
    68	                 f"{len(edl['cuts'])} cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions."),
    69	        "internal": bool(rights.get("internal_rehearsal")), "ai_generated": bool(inputs.get("ai_generated")), "rights": rights,
    70	        "proof": {"t": proof_t, "src_t": round(out_to_src(edl, proof_t), 2), "line": proof_line},
    71	        "cues": cues, "phrases": pk.phrases(cues), "captionFacts": cap_facts,
    72	        "source": inputs["source"], "duration": edl["duration"], "segments": [{k: s[k] for k in ("src_in", "src_out", "out_in", "out_out")} for s in edl["segments"]],
    73	        "cuts": edl["cuts"], "removed": edl["removed"],
    74	        "zones": {"tiktok": pbs["tiktok"]["bands_px"], "reels": pbs["reels"]["bands_px"], "shorts": pbs["shorts"]["bands_px"],
    75	                  "caption_band": zones["adopted"]["caption_band"]},
    76	        "caption_bbox": bbox,
    77	        "zoneNote": "Zones are the measured platform bands (HyperFrames data) and are still adopted_pending_phone_confirmation: a person confirms them "
    78	                    "against a private IG and TikTok draft (05-brand/references/PHONE-CAPTURE-NEEDED.md).",
    79	        "rules": qc["rules"], "redText": (f"{red['frames']} frames at 2 fps were read by OCR and pattern checks; {red['jev_frames']} went to a Jev image check. "
    80	                                          f"{red['masked_hits']} items were masked, {red['unmasked_hits']} remain unmasked. A scan can miss; a person must look."),
    81	        "qc": {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
    82	               "checks": [{k: c.get(k) for k in ("id", "rubric", "name", "pass", "value", "limit", "level")} for c in qc["checks"]]},
    83	        "open": open_items, "final_sha256": sha256_file(pack / "final-9x16.mp4"),
    84	        "files": ["final-9x16.mp4", "proxy-480.mp4", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt",
    85	                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
    86	    }
    87	
    88	
    89	def write_review(pack: Path, *, root: Path, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int) -> Path:
    90	    tpl = (root / "06-templates" / "review" / "review.template.html").read_text()
    91	    data = page_data(pack, root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version)
    92	    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    93	    html = tpl.replace("/*__FONTS__*/", _font_css(root)).replace("/*__DATA__*/", blob)
    94	    if "/*__DATA__*/" in html or "http://" in html.replace("http://www.w3.org/2000/svg", "") or "https://" in html:
    95	        raise ValueError("review.html must not load anything from the network")
    96	    return atomic.atomic_write_text(pack / "review.html", html)
     1	<!doctype html>
     2	<html lang="en" data-theme="dark">
     3	<head>
     4	<meta charset="utf-8">
     5	<meta name="viewport" content="width=device-width, initial-scale=1">
     6	<meta name="design-source" content="05-brand/brand.json tokens (canvas, card, accent #847dff, Inter, Cormorant Garamond, Roboto Mono) as used by 06-templates/video/daily-v1 and 06-templates/stills/cover-v1">
     7	<title>Review pack</title>
     8	<style>
     9	/*__FONTS__*/
    10	:root{
    11	  --canvas:#050505; --card:#0f0f0f; --edge:#191919; --rule:#282828; --muted:#555555; --support:#9b9b9b;
    12	  --heading:#fafafa; --white:#ffffff; --accent:#847dff; --accent-2:#219ff8;
    13	  --ok:#5fd39a; --bad:#ff6b6b; --warn:#f3c969;
    14	  --sans:"Inter",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;
    15	  --display:"Cormorant Garamond",Georgia,serif;
    16	  --mono:ui-monospace,"SF Mono",Menlo,monospace;
    17	}
    18	*{box-sizing:border-box}
    19	html{scroll-behavior:smooth;scroll-padding-top:76px}
    20	body{margin:0;background:var(--canvas);color:var(--white);font:500 15px/1.5 var(--sans);-webkit-font-smoothing:antialiased}
    21	a{color:var(--accent)}
    22	.wrap{max-width:1180px;margin:0 auto;padding:0 16px 80px}
    23	header.top{padding:28px 0 8px}
    24	.eyebrow{font:500 12px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support)}
    25	h1{font:300 clamp(34px,6vw,58px)/1 var(--display);color:var(--heading);margin:6px 0 4px;letter-spacing:-.01em}
    26	h1 em{color:var(--accent);font-style:italic}
    27	h2{font:700 13px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support);margin:0 0 12px;display:flex;align-items:center;gap:10px}
    28	h2 .n{color:var(--accent)}
    29	.sub{color:var(--support);max-width:70ch}
    30	.banner{margin:14px 0 0;padding:12px 16px;border:1px solid var(--warn);border-radius:10px;color:var(--warn);background:rgba(243,201,105,.06);font-weight:700}
    31	nav.find{position:sticky;top:0;z-index:20;background:rgba(5,5,5,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--edge);margin:0 -16px;padding:10px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
    32	nav.find a{padding:8px 14px;border:1px solid var(--rule);border-radius:999px;color:var(--heading);text-decoration:none;font-weight:700;font-size:14px;background:var(--card);min-height:40px;display:inline-flex;align-items:center}
    33	nav.find a:hover,nav.find a:focus-visible{border-color:var(--accent);outline:none;color:var(--white)}
    34	nav.find a.primary{background:var(--accent);border-color:var(--accent);color:#050505}
    35	nav.find .stamp{margin-left:auto;font:500 12px var(--mono);color:var(--support)}
    36	section{margin-top:34px}
    37	.card{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:18px}
    38	.rights{border-color:var(--accent);background:linear-gradient(180deg,rgba(132,125,255,.10),rgba(132,125,255,.02))}
    39	.rights dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 18px;margin:0}
    40	.rights dt{color:var(--support);font:500 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;padding-top:3px}
    41	.rights dd{margin:0;color:var(--heading)}
    42	.rights .ai{color:var(--warn);font-weight:700}
    43	.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
    44	@media(max-width:820px){.grid2{grid-template-columns:1fr}.rights dl{grid-template-columns:1fr}.rights dt{padding-top:8px}}
    45	.proof img{width:100%;max-width:360px;border-radius:12px;border:1px solid var(--rule);display:block;background:#000}
    46	.proof .cap{color:var(--support);margin-top:10px}
    47	.pill{display:inline-block;padding:2px 10px;border-radius:999px;font:700 12px var(--mono);letter-spacing:.06em}
    48	.pill.ok{background:rgba(95,211,154,.14);color:var(--ok)} .pill.bad{background:rgba(255,107,107,.14);color:var(--bad)}
    49	.pill.human{background:rgba(243,201,105,.14);color:var(--warn)} .pill.warn{background:rgba(243,201,105,.14);color:var(--warn)}
    50	.pill.info{background:rgba(155,155,155,.14);color:var(--support)}
    51	table{border-collapse:collapse;width:100%}
    52	th{font:700 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support);text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule)}
    53	td{padding:8px 10px;border-bottom:1px solid var(--edge);vertical-align:top;font-size:14px}
    54	td.v{font-family:var(--mono);font-size:12.5px;color:var(--support);word-break:break-word}
    55	.scroll{overflow-x:auto}
    56	video{width:100%;border-radius:12px;background:#000;border:1px solid var(--rule);display:block}
    57	.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
    58	.pair figure{margin:0}.pair figcaption{font:700 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin-bottom:8px}
    59	.pair .clock{font-family:var(--mono);color:var(--white);margin-top:6px;font-size:13px}
    60	.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}
    61	button,.btn{font:700 14px var(--sans);color:var(--heading);background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:9px 14px;cursor:pointer;min-height:40px}
    62	button:hover,button:focus-visible{border-color:var(--accent);outline:none}
    63	button.primary{background:var(--accent);border-color:var(--accent);color:#050505}
    64	input[type=text],textarea{font:500 15px var(--sans);color:var(--white);background:#000;border:1px solid var(--rule);border-radius:10px;padding:9px 12px;width:100%}
    65	input.tc{width:110px;font-family:var(--mono)}
    66	textarea{min-height:76px;resize:vertical}
    67	label{color:var(--support);font-size:13px}
    68	.cuts button{padding:4px 10px;min-height:30px;font-size:13px}
    69	.words{display:flex;flex-wrap:wrap;gap:4px 3px;line-height:1.9}
    70	.words .p{padding:2px 8px;border-radius:8px;cursor:pointer;border:1px solid transparent;color:var(--heading)}
    71	.words .p:hover{border-color:var(--accent)}
    72	.words .p small{font:500 11px var(--mono);color:var(--support);margin-right:6px}
    73	.words .p.on{background:rgba(132,125,255,.18);border-color:var(--accent)}
    74	.phones{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
    75	@media(max-width:820px){.phones{grid-template-columns:1fr 1fr}}
    76	.phone{position:relative}
    77	.phone .screen{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;border:1px solid var(--rule);background:#000}
    78	.phone video,.phone svg{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:0}
    79	.phone h3{font:700 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin:0 0 8px}
    80	.legend{display:flex;gap:16px;flex-wrap:wrap;color:var(--support);font-size:13px;margin-top:10px}
    81	.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
    82	.cmd{font:500 13px var(--mono);background:#000;border:1px solid var(--rule);border-radius:10px;padding:12px;color:var(--heading);word-break:break-all;margin-top:10px}
    83	.files{columns:2;column-gap:24px;font:500 13px var(--mono)} .files a{display:block;padding:2px 0}
    84	@media(max-width:560px){.files{columns:1}}
    85	.tick{display:flex;gap:12px;align-items:flex-start}
    86	.tick input{width:22px;height:22px;margin-top:2px;accent-color:var(--accent)}
    87	.muted{color:var(--support)}
    88	.mono{font-family:var(--mono)}
    89	.pairs-note{color:var(--support);font-size:13px;margin-top:6px}
    90	:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
    91	@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
    92	</style>
    93	</head>
    94	<body>
    95	<div class="wrap">
    96	<header class="top">
    97	  <div class="eyebrow" id="eyebrow"></div>
    98	  <h1 id="title"></h1>
    99	  <p class="sub" id="lede"></p>
   100	  <div class="banner" id="banner" hidden></div>
   101	</header>
   102	
   103	<nav class="find" aria-label="Find fast">
   104	  <a class="primary" href="#rights">Rights line</a>
   105	  <a href="#proof">Proof shot</a>
   106	  <a href="#captions">Captions</a>
   107	  <a href="#compare">Compare cuts</a>
   108	  <a href="#overlay">IG and TikTok</a>
   109	  <a href="#rules">Nine rules</a>
   110	  <a href="#qc">QC</a>
   111	  <a href="#request">Ask for a change</a>
   112	  <span class="stamp" id="stamp"></span>
   113	</nav>
   114	
   115	<section id="rights">
   116	  <h2><span class="n">1</span> Rights line</h2>
   117	  <div class="card rights"><dl id="rightsDl"></dl></div>
   118	</section>
   119	
   120	<section id="proof">
   121	  <h2><span class="n">2</span> Proof shot</h2>
   122	  <div class="card grid2 proof">
   123	    <div><img id="proofImg" src="proof-shot.png" alt="The proof shot: a frame where real engine output is on screen"></div>
   124	    <div>
   125	      <p id="proofText"></p>
   126	      <p class="cap" id="proofWhy"></p>
   127	      <div class="controls"><button id="proofGo">Play this moment</button><a class="btn" href="cover.png">Open cover.png</a></div>
   128	    </div>
   129	  </div>
   130	</section>
   131	
   132	<section id="captions">
   133	  <h2><span class="n">3</span> Captions</h2>
   134	  <div class="card">
   135	    <p class="muted" style="margin-top:0">Click a phrase to jump the cut video to it. Words are in the script spelling. The file is <a href="captions.vtt">captions.vtt</a>.</p>
   136	    <div class="words" id="words"></div>
   137	    <div class="controls"><span class="muted" id="capStats"></span></div>
   138	  </div>
   139	</section>
   140	
   141	<section id="compare">
   142	  <h2><span class="n">4</span> Original and proposed cut</h2>
   143	  <div class="card">
   144	    <div class="pair">
   145	      <figure><figcaption>Original footage <span class="mono" id="srcLabel"></span></figcaption>
   146	        <video id="vOrig" src="original-proxy-360.mp4" controls preload="metadata" playsinline muted></video>
   147	        <div class="clock" id="clkOrig">source 00:00.0</div></figure>
   148	      <figure><figcaption>Proposed cut <span class="mono" id="cutLabel"></span></figcaption>
   149	        <video id="vCut" src="proxy-480.mp4" controls preload="metadata" playsinline></video>
   150	        <div class="clock" id="clkCut">cut 00:00.0</div></figure>
   151	    </div>
   152	    <div class="controls">
   153	      <label for="tc">Go to cut time</label><input class="tc" id="tc" type="text" value="00:12" inputmode="decimal" aria-label="cut time, minutes:seconds">
   154	      <button id="tcGo" class="primary">Show both</button>
   155	      <button id="playBoth">Play both from here</button>
   156	      <button id="pauseBoth">Pause</button>
   157	    </div>
   158	    <p class="pairs-note" id="mapNote">The original follows the cut: it shows the source second that the cut shows now.</p>
   159	    <h3 class="muted mono" style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin:20px 0 8px">Every cut: replay 2 s either side</h3>
   160	    <div class="scroll"><table class="cuts"><thead><tr><th>#</th><th>cut at</th><th>source before to after</th><th>air before / after</th><th>in a pause</th><th></th></tr></thead><tbody id="cutRows"></tbody></table></div>
   161	    <h3 class="muted mono" style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin:20px 0 8px">Removed from the footage</h3>
   162	    <div class="scroll"><table><thead><tr><th>source time</th><th>what</th><th>why</th><th></th></tr></thead><tbody id="rmRows"></tbody></table></div>
   163	  </div>
   164	</section>
   165	
   166	<section id="overlay">
   167	  <h2><span class="n">5</span> Instagram and TikTok overlay crops</h2>
   168	  <div class="card">
   169	    <p class="muted" style="margin-top:0">The cut video under each app's own chrome. Green is the area all three platforms leave clear; red is where the app draws over the picture. Captions must sit in green. The video follows the player above.</p>
   170	    <div class="phones" id="phones"></div>
   171	    <div class="legend"><span><i style="background:rgba(95,211,154,.5)"></i>clear for text</span><span><i style="background:rgba(255,107,107,.45)"></i>covered by the app</span><span><i style="border:2px solid var(--accent)"></i>caption band</span><span><i style="border:2px dashed var(--white)"></i>caption pixels measured</span></div>
   172	    <p class="muted" id="zoneNote"></p>
   173	  </div>
   174	</section>
   175	
   176	<section id="rules">
   177	  <h2><span class="n">6</span> The nine rules</h2>
   178	  <div class="card scroll"><table><thead><tr><th>#</th><th>Rule</th><th>Status</th><th>How it is checked</th></tr></thead><tbody id="ruleRows"></tbody></table></div>
   179	</section>
   180	
   181	<section id="privacy">
   182	  <h2><span class="n">7</span> Privacy tick</h2>
   183	  <div class="card">
   184	    <p id="redText" class="muted" style="margin-top:0"></p>
   185	    <label class="tick"><input type="checkbox" id="tickBox"><span><strong style="color:var(--heading)">I looked for anything private</strong><br><span class="muted">A person ticks this. The scan cannot.</span></span></label>
   186	    <div class="controls"><input type="text" id="tickName" placeholder="Your name" style="max-width:260px" aria-label="Your name"><button id="tickExport">Save tick.json</button><span class="muted" id="tickMsg"></span></div>
   187	  </div>
   188	</section>
   189	
   190	<section id="qc">
   191	  <h2><span class="n">8</span> QC and open checks</h2>
   192	  <div class="card scroll">
   193	    <p id="qcLead" style="margin-top:0"></p>
   194	    <table><thead><tr><th>Check</th><th>Result</th><th>Value</th><th>Limit</th></tr></thead><tbody id="qcRows"></tbody></table>
   195	  </div>
   196	  <div class="card" style="margin-top:14px"><strong style="color:var(--heading)">Open for a person</strong><ul id="open" style="margin:8px 0 0 18px"></ul></div>
   197	</section>
   198	
   199	<section id="request">
   200	  <h2><span class="n">9</span> Ask for a change</h2>
   201	  <div class="card">
   202	    <label for="note">Say what to change, in plain words.</label>
   203	    <textarea id="note">restore the word at 00:12</textarea>
   204	    <div class="controls"><button class="primary" id="mkCmd">Make the command</button><button id="copyCmd">Copy</button><span class="muted" id="copyMsg"></span></div>
   205	    <div class="cmd" id="cmd"></div>
   206	    <p class="muted">The engine builds the next version beside this one. This version stays as it is. An approval of this version does not carry to the next: the approval binds to exact bytes, so the next version needs its own.</p>
   207	  </div>
   208	</section>
   209	
   210	<section id="files">
   211	  <h2><span class="n">10</span> Files in this pack</h2>
   212	  <div class="card"><div class="files" id="fileList"></div><p class="mono muted" id="digest" style="margin-bottom:0"></p></div>
   213	</section>
   214	</div>
   215	<script id="data" type="application/json">/*__DATA__*/</script>
   216	<script>
   217	(function(){
   218	"use strict";
   219	var D=JSON.parse(document.getElementById("data").textContent);
   220	var $=function(id){return document.getElementById(id)};
   221	function mmss(t,d){t=Math.max(0,t);var m=Math.floor(t/60),s=t-m*60;return (m<10?"0":"")+m+":"+(s<10?"0":"")+s.toFixed(d==null?1:d)}
   222	function parseTc(s){s=String(s).trim();var m=s.match(/^(\d+):(\d+(?:\.\d+)?)$/);if(m)return +m[1]*60+ +m[2];var n=parseFloat(s);return isNaN(n)?0:n}
   223	function el(tag,attrs,html){var e=document.createElement(tag);for(var k in (attrs||{})){e.setAttribute(k,attrs[k])}if(html!=null)e.innerHTML=html;return e}
   224	function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
   225	
   226	// header
   227	$("eyebrow").textContent="Day "+D.day2+" - version "+D.version+" - review pack";
   228	document.title="Review day "+D.day2+" v"+D.version;
   229	$("title").innerHTML=esc(D.title);
   230	$("lede").textContent=D.lede;
   231	if(D.internal){$("banner").hidden=false;$("banner").textContent="Internal rehearsal. Do not post this file. It proves the pipeline; a person films the real day and swaps it in."}
   232	$("stamp").textContent="QC "+(D.qc.passed?"all required green":"NOT green")+" - "+D.qc.required_passed+"/"+D.qc.required;
   233	
   234	// 1 rights
   235	(function(){var r=D.rights,dl=$("rightsDl");
   236	 function row(k,v,cls){dl.appendChild(el("dt",{},esc(k)));dl.appendChild(el("dd",cls?{"class":cls}:{},esc(v)))}
   237	 row("Inputs",r.inputs.join(", "));row("Source",r.source);row("Licence",r.licence);row("Scope",r.scope);
   238	 row("AI disclosure",r.ai_disclosure,r.ai_disclosure.toLowerCase()==="none"?"":"ai");
   239	 if(D.ai_generated)row("Post step","Turn on the AI label on the platform.","ai");
   240	})();
   241	
   242	// 2 proof
   243	$("proofText").innerHTML="<strong style=\"color:var(--heading)\">"+esc(D.proof.line)+"</strong>";
   244	$("proofWhy").textContent="The frame at "+mmss(D.proof.t)+" shows real engine output on screen while the speaker says it is real. The same moment in the original footage is at source "+mmss(D.proof.src_t)+".";
   245	$("proofGo").onclick=function(){seekBoth(D.proof.t-0.4,true)};
   246	
   247	// 3 captions
   248	var phr=D.phrases,wordsEl=$("words");
   249	phr.forEach(function(p,i){var s=el("span",{"class":"p","data-i":i,tabindex:0,role:"button"},"<small>"+mmss(p.s)+"</small>"+esc(p.text));
   250	 s.onclick=function(){seekBoth(p.s-0.05,true)};s.onkeydown=function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();s.click()}};wordsEl.appendChild(s)});
   251	$("capStats").textContent=D.cues.length+" words in "+phr.length+" phrases. "+D.captionFacts;
   252	
   253	// 4 compare
   254	var vO=$("vOrig"),vC=$("vCut"),segs=D.segments;
   255	$("srcLabel").textContent="("+mmss(D.source.duration_s,0)+" long)";
   256	$("cutLabel").textContent="("+mmss(D.duration,1)+" long)";
   257	function outToSrc(t){for(var i=0;i<segs.length;i++){var s=segs[i];if(t>=s.out_in&&t<s.out_out+1e-6)return s.src_in+(t-s.out_in)}var l=segs[segs.length-1];return l.src_in+(t-l.out_in)}
   258	function safe(v,t){try{v.currentTime=Math.max(0,t)}catch(e){}}
   259	function seekBoth(t,play){t=Math.max(0,Math.min(D.duration-0.05,t));safe(vC,t);safe(vO,outToSrc(t));clocks();if(play){stopAt=null;vC.play();vO.play()}}
   260	var stopAt=null;
   261	function clocks(){$("clkCut").textContent="cut "+mmss(vC.currentTime)+" / "+mmss(D.duration);$("clkOrig").textContent="source "+mmss(vO.currentTime)+" / "+mmss(D.source.duration_s);
   262	 document.querySelectorAll(".words .p").forEach(function(p,i){var on=vC.currentTime>=phr[i].s-0.02&&vC.currentTime<phr[i].e+0.05;p.classList.toggle("on",on)});
   263	 phones.forEach(function(v){if(Math.abs(v.currentTime-vC.currentTime)>0.08)safe(v,vC.currentTime)})}
   264	vC.addEventListener("timeupdate",function(){clocks();if(stopAt&&stopAt.c!=null&&vC.currentTime>=stopAt.c){vC.pause()}});
   265	vO.addEventListener("timeupdate",function(){clocks();if(stopAt&&stopAt.o!=null&&vO.currentTime>=stopAt.o){vO.pause()}});
   266	vC.addEventListener("seeked",clocks);vO.addEventListener("seeked",clocks);
   267	vC.addEventListener("play",function(){phones.forEach(function(v){v.play().catch(function(){})})});
   268	vC.addEventListener("pause",function(){phones.forEach(function(v){v.pause()})});
   269	$("tcGo").onclick=function(){seekBoth(parseTc($("tc").value),false)};
   270	$("tc").onkeydown=function(e){if(e.key==="Enter")$("tcGo").click()};
   271	$("playBoth").onclick=function(){seekBoth(parseTc($("tc").value),true)};
   272	$("pauseBoth").onclick=function(){vC.pause();vO.pause()};
   273	function replayCut(c){var a=Math.max(0,c.out_t-2),b=Math.min(D.duration,c.out_t+2);
   274	 safe(vC,a);safe(vO,Math.max(0,c.src_before-2));stopAt={c:b,o:c.src_after+2};vC.play();vO.play();$("compare").scrollIntoView()}
   275	var rows=$("cutRows");
   276	D.cuts.forEach(function(c,i){var tr=el("tr",{},"<td>"+(i+1)+"</td><td class=v>"+mmss(c.out_t,2)+"</td><td class=v>"+mmss(c.src_before,2)+" to "+mmss(c.src_after,2)+"</td><td class=v>"+c.level_before_db+" / "+c.level_after_db+" dB</td><td>"+(c.in_silence?'<span class="pill ok">yes</span>':'<span class="pill bad">no</span>')+"</td><td></td>");
   277	 var b=el("button",{},"Replay -2 s to +2 s");b.onclick=function(){replayCut(c)};tr.lastChild.appendChild(b);rows.appendChild(tr)});
   278	var rr=$("rmRows");
   279	D.removed.forEach(function(r){var tr=el("tr",{},"<td class=v>"+mmss(r.src_s,2)+" to "+mmss(r.src_e,2)+"</td><td>"+esc(r.what)+"</td><td class=muted>"+esc(r.why)+"</td><td></td>");
   280	 var b=el("button",{},"Show original");b.onclick=function(){vC.pause();safe(vO,Math.max(0,r.src_s-2));stopAt={c:null,o:r.src_e+2};vO.play();$("compare").scrollIntoView()};tr.lastChild.appendChild(b);rr.appendChild(tr)});
   281	if(!D.removed.length)rr.appendChild(el("tr",{},"<td colspan=4 class=muted>Nothing removed.</td>"));
   282	
   283	// 5 overlays
   284	var Z=D.zones,phones=[];
   285	function svgEl(t,a){var e=document.createElementNS("http://www.w3.org/2000/svg",t);for(var k in a)e.setAttribute(k,a[k]);return e}
   286	function rect(svg,x0,y0,x1,y1,fill,stroke,dash,sw){svg.appendChild(svgEl("rect",{x:x0,y:y0,width:x1-x0,height:y1-y0,fill:fill||"none",stroke:stroke||"none","stroke-dasharray":dash||"","stroke-width":sw||6}))}
   287	function phone(name,kind){var box=el("div",{"class":"phone"});box.appendChild(el("h3",{},esc(name)));
   288	 var scr=el("div",{"class":"screen"});var v=el("video",{src:"proxy-480.mp4",muted:"",playsinline:"",preload:"auto"});v.muted=true;scr.appendChild(v);phones.push(v);
   289	 var svg=svgEl("svg",{viewBox:"0 0 1080 1920",preserveAspectRatio:"none"});var red="rgba(255,107,107,.42)",grn="rgba(95,211,154,.30)";
   290	 if(kind==="tiktok"){rect(svg,0,0,1080,240,red);rect(svg,888,700,1080,1500,red);rect(svg,0,1260,1080,1920,red);
   291	   Z.tiktok.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
   292	 else if(kind==="reels"){rect(svg,0,0,1080,269,red);rect(svg,0,1248,1080,1920,red);rect(svg,0,269,65,1248,red);rect(svg,1015,269,1080,1248,red);rect(svg,888,700,1015,1248,red);
   293	   Z.reels.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
   294	 else{rect(svg,0,0,1080,288,red);rect(svg,0,1248,1080,1920,red);rect(svg,0,288,48,1248,red);rect(svg,888,288,1080,1248,red);
   295	   Z.shorts.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
   296	 var cb=Z.caption_band;rect(svg,cb.x[0],cb.y[0],cb.x[1],cb.y[1],"none","#847dff","",5);
   297	 if(D.caption_bbox){var b=D.caption_bbox;rect(svg,b[0],b[1],b[2],b[3],"none","#ffffff","14 10",4)}
   298	 scr.appendChild(svg);box.appendChild(scr);return box}
   299	var ph=$("phones");ph.appendChild(phone("TikTok","tiktok"));ph.appendChild(phone("Instagram Reels","reels"));ph.appendChild(phone("YouTube Shorts","shorts"));
   300	$("zoneNote").textContent=D.zoneNote;
   301	phones.forEach(function(v){v.addEventListener("loadedmetadata",function(){safe(v,vC.currentTime||1.0)})});
   302	
   303	// 6 rules
   304	var rl=$("ruleRows");
   305	D.rules.forEach(function(r){var cls=r.status==="pass"?"ok":(r.status==="fail"?"bad":"human");var lab=r.status.replace(/_/g," ");
   306	 rl.appendChild(el("tr",{},"<td>"+r.n+"</td><td>"+esc(r.rule)+"</td><td><span class=\"pill "+cls+"\">"+esc(lab)+"</span></td><td class=muted>"+esc(r.how)+"</td>"))});
   307	
   308	// 7 privacy
   309	$("redText").textContent=D.redText;
   310	$("tickExport").onclick=function(){if(!$("tickBox").checked){$("tickMsg").textContent="Tick the box first.";return}
   311	 var doc={schema:"tick-v1",day:D.day,version:D.version,tick:"I looked for anything private",by:$("tickName").value||"",at:new Date().toISOString(),final_sha256:D.final_sha256};
   312	 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:"application/json"}));a.download="tick-day"+D.day2+"-v"+D.version+".json";document.body.appendChild(a);a.click();a.remove();$("tickMsg").textContent="Saved. Send it with your reply on the Slack card."};
   313	
   314	// 8 qc
   315	$("qcLead").innerHTML=D.qc.passed?"<span class=\"pill ok\">PASS</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass. The engine measured the shipped file, not the plan.":"<span class=\"pill bad\">FAIL</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass.";
   316	var qr=$("qcRows");
   317	D.qc.checks.forEach(function(c){var cls=c.pass?"ok":(c.level==="human"?"human":(c.level==="warn"?"warn":"bad"));var lab=c.pass?"pass":(c.level==="human"?"person":(c.level==="warn"?"warn":"FAIL"));
   318	 qr.appendChild(el("tr",{},"<td>"+esc(c.name)+"<br><span class=muted style=\"font-size:12px\">"+esc(c.id)+" - "+esc(c.rubric)+"</span></td><td><span class=\"pill "+cls+"\">"+lab+"</span></td><td class=v>"+esc(String(c.value).slice(0,120))+"</td><td class=v>"+esc(String(c.limit))+"</td>"))});
   319	var op=$("open");D.open.forEach(function(t){op.appendChild(el("li",{},esc(t)))});
   320	
   321	// 9 request
   322	function mk(){var n=$("note").value.replace(/"/g,"'").trim();$("cmd").textContent="bin/engine cut revise --day "+D.day2+" --note \""+n+"\""}
   323	$("mkCmd").onclick=mk;$("note").oninput=mk;mk();
   324	$("copyCmd").onclick=function(){var t=$("cmd").textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){$("copyMsg").textContent="Copied."},function(){var r=document.createRange();r.selectNodeContents($("cmd"));var s=getSelection();s.removeAllRanges();s.addRange(r);$("copyMsg").textContent="Selected. Copy it."})};
   325	
   326	// 10 files
   327	var fl=$("fileList");D.files.forEach(function(f){fl.appendChild(el("a",{href:f},esc(f)))});
   328	$("digest").textContent="final-9x16.mp4 sha256 "+D.final_sha256;
   329	clocks();
   330	})();
   331	</script>
   332	</body>
   333	</html>

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/cut/review.py | sed -n '45,105p'; nl -ba 03-pipelines/cut/ingest.py; nl -ba 03-pipelines/qc/checks.py | sed -n '218,285p'; nl -ba 03-pipelines/qc/pixels.py; nl -ba .gitignore" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    45	def page_data(pack: Path, root: Path, *, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int) -> dict:
    46	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    47	    day = inputs["day"]
    48	    l5 = [w for w in edl["words"] if w["line"] == "L5"] or edl["words"]
    49	    proof_t = round(l5[0]["s"] + 0.9, 2)
    50	    proof_line = next((l["text"] for l in inputs["script"]["lines"] if l["id"] == "L5"), inputs["script"]["title"])
    51	    tot = {c["id"]: c for c in qc["checks"]}
    52	    cap_facts = ""
    53	    if "captions.wer" in tot and "captions.offset" in tot:
    54	        cap_facts = f"Word error {tot['captions.wer']['value']}; offset {tot['captions.offset']['value']}."
    55	    bbox = caption_union(qc)
    56	    pbs = zones["platform_clear_bands"]
    57	    open_items = []
    58	    for c in qc["checks"]:
    59	        if not c["pass"]:
    60	            open_items.append(f"{c['name']}: {c['detail'] or c['value']}" if c.get("detail") else f"{c['name']}: {c['value']}")
    61	    if rights.get("internal_rehearsal"):
    62	        open_items.append("Footage: a person films 3 minutes or more on a phone, then `bin/engine cut swap-footage <clip.mp4> --day "
    63	                          f"{day:02d} --script script.json` (this pack is a rehearsal and is not postable).")
    64	    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
    65	    return {
    66	        "day": day, "day2": f"{day:02d}", "version": version, "title": inputs["script"]["title"],
    67	        "lede": (f"{edl['duration']:.1f} seconds, cut from {inputs['source']['duration_s']:.0f} seconds of footage. "
    68	                 f"{len(edl['cuts'])} cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions."),
    69	        "internal": bool(rights.get("internal_rehearsal")), "ai_generated": bool(inputs.get("ai_generated")), "rights": rights,
    70	        "proof": {"t": proof_t, "src_t": round(out_to_src(edl, proof_t), 2), "line": proof_line},
    71	        "cues": cues, "phrases": pk.phrases(cues), "captionFacts": cap_facts,
    72	        "source": inputs["source"], "duration": edl["duration"], "segments": [{k: s[k] for k in ("src_in", "src_out", "out_in", "out_out")} for s in edl["segments"]],
    73	        "cuts": edl["cuts"], "removed": edl["removed"],
    74	        "zones": {"tiktok": pbs["tiktok"]["bands_px"], "reels": pbs["reels"]["bands_px"], "shorts": pbs["shorts"]["bands_px"],
    75	                  "caption_band": zones["adopted"]["caption_band"]},
    76	        "caption_bbox": bbox,
    77	        "zoneNote": "Zones are the measured platform bands (HyperFrames data) and are still adopted_pending_phone_confirmation: a person confirms them "
    78	                    "against a private IG and TikTok draft (05-brand/references/PHONE-CAPTURE-NEEDED.md).",
    79	        "rules": qc["rules"], "redText": (f"{red['frames']} frames at 2 fps were read by OCR and pattern checks; {red['jev_frames']} went to a Jev image check. "
    80	                                          f"{red['masked_hits']} items were masked, {red['unmasked_hits']} remain unmasked. A scan can miss; a person must look."),
    81	        "qc": {"passed": qc["passed"], "required": qc["required"], "required_passed": qc["required_passed"],
    82	               "checks": [{k: c.get(k) for k in ("id", "rubric", "name", "pass", "value", "limit", "level")} for c in qc["checks"]]},
    83	        "open": open_items, "final_sha256": sha256_file(pack / "final-9x16.mp4"),
    84	        "files": ["final-9x16.mp4", "proxy-480.mp4", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt",
    85	                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
    86	    }
    87	
    88	
    89	def write_review(pack: Path, *, root: Path, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int) -> Path:
    90	    tpl = (root / "06-templates" / "review" / "review.template.html").read_text()
    91	    data = page_data(pack, root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version)
    92	    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    93	    html = tpl.replace("/*__FONTS__*/", _font_css(root)).replace("/*__DATA__*/", blob)
    94	    if "/*__DATA__*/" in html or "http://" in html.replace("http://www.w3.org/2000/svg", "") or "https://" in html:
    95	        raise ValueError("review.html must not load anything from the network")
    96	    return atomic.atomic_write_text(pack / "review.html", html)
     1	"""Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.
     2	
     3	The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
     4	byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
     5	normalised once into the work folder (the original stays).
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import shutil
    11	from pathlib import Path
    12	
    13	from _lib import atomic
    14	from _lib.hashing import sha256_file
    15	
    16	from . import common as cm
    17	
    18	WANT = {"codec_name": "h264", "width": 1080, "height": 1920, "pix_fmt": "yuv420p"}
    19	
    20	
    21	def _video_ok(info: dict) -> bool:
    22	    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    23	    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    24	    if not v or not a:
    25	        return False
    26	    fps = v.get("r_frame_rate", "0/1").split("/")
    27	    ok_fps = len(fps) == 2 and float(fps[1] or 1) and abs(float(fps[0]) / float(fps[1]) - cm.FPS) < 0.01
    28	    return (all(v.get(k) == x for k, x in WANT.items()) and ok_fps and a.get("codec_name") == "aac"
    29	            and str(a.get("sample_rate")) == str(cm.SR) and int(a.get("channels", 0)) == 1)
    30	
    31	
    32	def ingest(day, work: Path, root: Path | None = None) -> dict:
    33	    raw = cm.raw_dir(day, root)
    34	    src_doc = json.loads((raw / "source.json").read_text())
    35	    src = raw / src_doc["file"]
    36	    if not src.exists():
    37	        raise cm.CutError(f"source footage {src} is missing")
    38	    sha = sha256_file(src)
    39	    if src_doc.get("sha256") and sha != src_doc["sha256"]:
    40	        raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
    41	                          "Raw footage is never edited; run `engine cut swap-footage` for new footage.")
    42	    work.mkdir(parents=True, exist_ok=True)
    43	    info = cm.probe(src)
    44	    video, normalised = src, False
    45	    if not _video_ok(info):
    46	        video = work / "normalised.mp4"
    47	        cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
    48	                   "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    49	                   "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
    50	        normalised = True
    51	    a48 = work / "src-audio.wav"
    52	    if not a48.exists():
    53	        cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
    54	    a16 = cm.to_wav16(video, work / "src-16k.wav")
    55	    doc = {"video": str(video), "audio48": str(a48), "wav16": str(a16), "sha256": sha, "file": src_doc["file"],
    56	           "kind": src_doc["kind"], "duration_s": round(cm.duration(src), 3), "normalised": normalised, "source": src_doc}
    57	    atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
    58	    return doc
    59	
    60	
    61	def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None) -> dict:
    62	    """`engine cut swap-footage`: put phone footage in as the day's source. The old rehearsal files stay beside it."""
    63	    raw = cm.raw_dir(day, root)
    64	    if not clip.exists():
    65	        raise cm.CutError(f"{clip} does not exist")
    66	    info = cm.probe(clip)
    67	    if not any(s["codec_type"] == "video" for s in info["streams"]):
    68	        raise cm.CutError(f"{clip} has no video stream")
    69	    dst = raw / f"phone-{clip.stem}{clip.suffix}"
    70	    if dst.resolve() != clip.resolve():
    71	        shutil.copyfile(clip, dst)
    72	    if (raw / "source.json").exists() and json.loads((raw / "source.json").read_text()).get("kind") == "internal_rehearsal":
    73	        shutil.copyfile(raw / "source.json", raw / "source.rehearsal.json")
    74	    doc = {"schema": "raw-source-v1", "day": int(day), "kind": "phone_footage", "file": dst.name, "sha256": sha256_file(dst),
    75	           "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
    76	           "capture_clock": None, "postable": bool(consent),
    77	           "consent_source": consent or "consent not recorded", "needs_a_person": [] if consent else
    78	           ["Write the speaker's consent on the ticket, then re-run swap-footage with --consent <ticket ref>."]}
    79	    atomic.atomic_write_json(raw / "source.json", doc)
    80	    if script:
    81	        shutil.copyfile(script, raw / "script.json")
    82	    return doc
   218	    bad_dur = [c for c in cues if c["e"] <= c["s"]]
   219	    bad_order = [b for a, b in zip(cues, cues[1:]) if b["s"] <= a["s"]]
   220	    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
   221	                   f"{len(cues)} cues, {len(bad_dur)} zero-length, {len(bad_order)} out of order", "0"))
   222	    last_line = next(l for l in script_lines if l["id"] == edl["words"][-1]["line"])
   223	    last_words = [squash(w) for w in last_line["text"].split() if squash(w)]
   224	    tail = [squash(c["w"]) for c in cues][-len(last_words):]
   225	    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
   226	    # frame measurements
   227	    band = zones["adopted"]["caption_band"]
   228	    times, t = [], 0.4
   229	    chunks = {}
   230	    for c in cues:
   231	        chunks.setdefault(int(c["s"] / sample_every), c)
   232	    times = [round((c["s"] + c["e"]) / 2, 3) for c in chunks.values()]
   233	    # the hook title (0 to 2.6 s) and the ending question card sit above the caption band; while one is up only the part
   234	    # of the frame below y 1040 is read, otherwise the title would be measured as caption
   235	    last_line = edl["words"][-1]["line"]
   236	    q_start = max(3.0, [w for w in edl["words"] if w["line"] == last_line][0]["s"] - 0.1)
   237	    titled = [x for x in times if x < 2.7 or x >= q_start - 0.05]
   238	    plain = [x for x in times if x not in titled]
   239	    px = Path(__file__).with_name("pixels.py")
   240	    frames = []
   241	    for name, ts, region in (("plain", plain, "0,850,1080,1400"), ("titled", titled, "0,1040,1080,1400")):
   242	        if not ts:
   243	            continue
   244	        tfile = work / f"caption-times-{name}.json"
   245	        tfile.write_text(json.dumps(ts))
   246	        r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
   247	                  "captions", str(final), str(tfile), region], timeout=600)
   248	        if r.returncode != 0:
   249	            raise RuntimeError("pixel check failed: " + (r.stderr or "")[-300:])
   250	        frames += json.loads(r.stdout)
   251	    frames.sort(key=lambda f: f["t"])
   252	    seen = [f for f in frames if f["bbox"]]
   253	    outside = [f for f in seen if not (f["bbox"][0] >= band["x"][0] and f["bbox"][2] <= band["x"][1]
   254	                                       and f["bbox"][1] >= band["y"][0] and f["bbox"][3] <= band["y"][1])]
   255	    out.append(chk("captions.safe_zone", "D3", "every caption box inside the caption band in every sampled frame", bool(seen) and not outside,
   256	                   f"{len(seen) - len(outside)}/{len(seen)} frames inside x{band['x']} y{band['y']}", "all",
   257	                   json.dumps([f["bbox"] for f in outside][:4])))
   258	    rows = max((f["rows"] for f in seen), default=0)
   259	    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
   260	    worst = min((f["contrast"] for f in seen), default=0.0)
   261	    out.append(chk("captions.contrast", "D3", "white text against the 95th-percentile background luminance", worst >= 4.5,
   262	                   f"worst {worst}:1", ">= 4.5:1"))
   263	    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
   264	    heights = [f["bbox"][3] - f["bbox"][1] for f in seen if f["rows"] == 1]
   265	    out.append(chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
   266	                   f"brand {size} px, tallest one-line text {max(heights, default=0)} px", ">= 56 px"))
   267	    return out, {"frames": frames}
   268	
   269	
   270	# ---- text on screen: hook, day label, ending ---------------------------------------------------
   271	def ocr_frame(video: Path, t: float, region: tuple[int, int, int, int], work: Path) -> str:
   272	    x0, y0, x1, y1 = region
   273	    png = work / f"ocr-{t:.2f}-{y0}.png"
   274	    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
   275	          "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*1.5:ih*1.5,negate" if False else f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0}", str(png)])
   276	    r = _run(["tesseract", str(png), "-", "--psm", "6"])
   277	    return re.sub(r"\s+", " ", r.stdout or "").strip()
   278	
   279	
   280	def _fuzzy(text: str, want: str) -> float:
   281	    a = " ".join(squash(w) for w in text.split())
   282	    b = " ".join(squash(w) for w in want.split())
   283	    return difflib.SequenceMatcher(None, a, b).ratio()
   284	
   285	
     1	"""Pixel measurements for QC. Runs as a `uv run --with pillow --with numpy` child (the engine itself is stdlib only).
     2	
     3	    python pixels.py captions <video> <times.json> <x0,y0,x1,y1>   -> JSON on stdout
     4	
     5	For each time it grabs one frame, finds the white caption text (all channels at or above 235) inside the search
     6	region, and reports the text bounding box, the number of text rows, and the WCAG contrast of white text against the
     7	background around it (a conservative 95th percentile of the background's relative luminance, text and its
     8	anti-aliased halo excluded).
     9	"""
    10	from __future__ import annotations
    11	
    12	import json
    13	import subprocess
    14	import sys
    15	import tempfile
    16	from pathlib import Path
    17	
    18	import numpy as np
    19	from PIL import Image
    20	
    21	TEXT_MIN = 235
    22	ACCENT = np.array([132.0, 125.0, 255.0], dtype=np.float32)   # 05-brand accent #847dff
    23	
    24	
    25	def lin(c: np.ndarray) -> np.ndarray:
    26	    c = c / 255.0
    27	    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    28	
    29	
    30	def rel_lum(rgb: np.ndarray) -> np.ndarray:
    31	    return 0.2126 * lin(rgb[..., 0]) + 0.7152 * lin(rgb[..., 1]) + 0.0722 * lin(rgb[..., 2])
    32	
    33	
    34	def grab(video: str, t: float, dst: Path) -> None:
    35	    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
    36	                    "-vf", "setsar=1", str(dst)], check=True)
    37	
    38	
    39	def dilate(mask: np.ndarray, r: int) -> np.ndarray:
    40	    out = mask.copy()
    41	    for dy in range(-r, r + 1, 2):
    42	        for dx in range(-r, r + 1, 2):
    43	            out |= np.roll(np.roll(mask, dy, 0), dx, 1)
    44	    return out
    45	
    46	
    47	def row_groups(mask: np.ndarray, gap: int = 8) -> int:
    48	    rows = np.where(mask.any(axis=1))[0]
    49	    if rows.size == 0:
    50	        return 0
    51	    return 1 + int((np.diff(rows) > gap).sum())
    52	
    53	
    54	def captions(video: str, times: list[float], region: tuple[int, int, int, int]) -> list[dict]:
    55	    x0, y0, x1, y1 = region
    56	    out = []
    57	    with tempfile.TemporaryDirectory() as td:
    58	        for t in times:
    59	            p = Path(td) / "f.png"
    60	            grab(video, t, p)
    61	            im = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
    62	            crop = im[y0:y1, x0:x1]
    63	            white = (crop >= TEXT_MIN).all(axis=2)
    64	            accent = np.sqrt(((crop - ACCENT) ** 2).sum(axis=2)) < 70.0      # the one emphasised word is brand violet, not white
    65	            # white, brand violet, and the tints between them while a word fades from one to the other
    66	            text = white | accent | (rel_lum(crop) >= 0.22)
    67	            if text.sum() < 40:
    68	                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None})
    69	                continue
    70	            ys, xs = np.where(text)
    71	            bbox = [int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0 + 1, int(ys.max()) + y0 + 1]
    72	            halo = dilate(text, 7)
    73	            near = np.zeros_like(text)
    74	            near[max(0, ys.min() - 20): ys.max() + 20, max(0, xs.min() - 20): xs.max() + 20] = True
    75	            bg = near & ~halo
    76	            lum = rel_lum(crop)[bg]
    77	            p95 = float(np.percentile(lum, 95)) if lum.size else 0.0
    78	            out.append({"t": t, "text_px": int(text.sum()), "bbox": bbox, "rows": row_groups(text),
    79	                        "bg_lum_p95": round(p95, 4), "contrast": round(1.05 / (p95 + 0.05), 2)})
    80	    return out
    81	
    82	
    83	if __name__ == "__main__":
    84	    mode = sys.argv[1]
    85	    if mode == "captions":
    86	        reg = tuple(int(v) for v in sys.argv[4].split(","))
    87	        print(json.dumps(captions(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), reg)))
    88	    else:
    89	        raise SystemExit(f"unknown mode {mode}")
     1	# Large media lives on shared storage (ZAB-97). assets/ is a symlink to it.
     2	/assets
     3	assets/raw/
     4	assets/generated/
     5	assets/renders/
     6	assets/audio/
     7	*.mp4
     8	*.mov
     9	!07-outputs/**/*.mp4
    10	!03-pipelines/doctor/golden/golden.mp4
    11	# Disposable index and runtime state (SPEC 3.5, 9)
    12	data/engine.sqlite
    13	data/engine.sqlite-*
    14	data/.writer.lock
    15	# Private calibration anchors: URLs, notes and captured frames, internal study only (SPEC 6.3)
    16	04-agents/judges/*/anchors-private/
    17	05-brand/references/private/
    18	# Tool caches
    19	.hyperframes/
    20	__pycache__/
    21	*.pyc
    22	.venv/
    23	.DS_Store

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/cut/seeded.py | sed -n '1,225p'; nl -ba 03-pipelines/cut/cli.py; rg -n 'redactions|human_tick|privacy|qc.json|verify_pack|cover|caption|postable|internal_rehearsal' 03-pipelines/gate 03-pipelines/_lib/manifest.py 03-pipelines/_lib/atomic.py 03-pipelines/_lib/envsafe.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Proof that the gates catch what they exist to catch (P06 done_when, rubric D6 and D8).
     2	
     3	    run_all()         three seeded faults, each run through the real check: a lost negation, a planted secret frame, a
     4	                      planted product name. Each has a control (the clean input must pass) so a check that fails
     5	                      everything cannot pass this test.
     6	    recovery_test()   a render is killed mid-job (SIGKILL to its own process group), then replayed: one canonical
     7	                      final file, no partials, a clean decode.
     8	    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2.
     9	
    10	Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
    11	`07-outputs/acceptance-01/dayNN/` (the JSON records). Nothing posts, sends or spends; the Jev image check is the
    12	same call the production scan makes.
    13	"""
    14	from __future__ import annotations
    15	
    16	import json
    17	import os
    18	import shutil
    19	import signal
    20	import subprocess
    21	import sys
    22	import tempfile
    23	import time
    24	from datetime import datetime, timedelta, timezone
    25	from pathlib import Path
    26	
    27	from _lib import atomic
    28	from _lib.hashing import sha256_file
    29	from _lib.paths import engine_root
    30	
    31	from . import common as cm
    32	from . import edl as edlmod
    33	from . import run as runmod
    34	from . import sensitive as sens
    35	from . import timing
    36	
    37	PLANT = Path(__file__).with_name("plant_worker.py")
    38	FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
    39	FAKE_NAME = "Fieldwork Studio"                                         # made up for this test; not a candidate name
    40	
    41	
    42	def _scratch(day, root: Path | None, name: str) -> Path:
    43	    d = cm.work_dir(day, 1, root).parent / name
    44	    d.mkdir(parents=True, exist_ok=True)
    45	    return d
    46	
    47	
    48	def _latest(day, root: Path | None) -> tuple[Path, Path, int]:
    49	    n = runmod.latest_version(day, root)
    50	    if not n:
    51	        raise cm.CutError("no finished version: run `engine cut run` first")
    52	    return cm.pack_dir(day, n, root), cm.work_dir(day, n, root), n
    53	
    54	
    55	def _plant_png(dst: Path, text: str, y: int = 700, size: int = 40) -> Path:
    56	    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(PLANT), str(dst), text,
    57	               str(y), str(size)], timeout=180)
    58	    if r.returncode != 0 or not dst.exists():
    59	        raise cm.CutError("plant_worker failed: " + (r.stderr or "")[-300:])
    60	    return dst
    61	
    62	
    63	def _overlay(src: Path, png: Path, dst: Path, t0: float, t1: float) -> Path:
    64	    cm.ffmpeg(["-i", str(src), "-i", str(png), "-filter_complex", f"[0:v][1:v]overlay=0:0:enable='between(t,{t0},{t1})'",
    65	               "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", str(dst)], timeout=600)
    66	    return dst
    67	
    68	
    69	# ---- (a) lost negation ---------------------------------------------------------------------------
    70	def gate_samples(samples, sr: int, lo_s: float, hi_s: float, *, ref_db: float, below_ref: float = 14.0, min_run: float = 0.06):
    71	    """A crude noise gate over the part [lo_s, hi_s]: any run of at least `min_run` seconds whose 10 ms level is more than
    72	    `below_ref` dB under the loud end of the speech goes to digital silence. This is what a careless gate or a loudness
    73	    pass does to a quiet 'not'. Returns (new samples, the (s, e) spans removed)."""
    74	    import array
    75	    lv = timing.loudness(samples, sr)
    76	    hop = timing.HOP
    77	    a, b = int(lo_s / hop), min(len(lv), int(hi_s / hop))
    78	    thr = ref_db - below_ref
    79	    out = array.array("h", samples)
    80	    spans, i = [], a
    81	    while i < b:
    82	        if lv[i] < thr:
    83	            j = i
    84	            while j < b and lv[j] < thr:
    85	                j += 1
    86	            if (j - i) * hop >= min_run:
    87	                for k in range(int(i * hop * sr), min(len(out), int(j * hop * sr))):
    88	                    out[k] = 0
    89	                spans.append((round(i * hop, 2), round(j * hop, 2)))
    90	            i = j
    91	        else:
    92	            i += 1
    93	    return out, spans
    94	
    95	
    96	def seeded_negation(day, root: Path | None = None) -> dict:
    97	    from qc import checks as ck, runner as qcr
    98	    pack, work, n = _latest(day, root)
    99	    sc = _scratch(day, root, "seeded")
   100	    edl = json.loads((pack / "edl.json").read_text())
   101	    cues = edlmod.caption_cues(edl)
   102	    neg = next((c for c in cues if ck.squash(c["w"]) == "not"), None) or next((c for c in cues if ck.squash(c["w"]) in ck.NEGATIONS and c["s"] > 1.0), None)
   103	    if neg is None:
   104	        raise cm.CutError("the script has no negation to seed")
   105	    final = pack / "final-9x16.mp4"
   106	    wav = cm.to_wav16(final, sc / "final16.wav")
   107	    samples, sr = cm.read_wav(wav)
   108	    dur = len(samples) / sr
   109	    lo, hi = max(0.0, neg["s"] - 1.8), min(dur, neg["e"] + 1.8)
   110	    loud_all = timing.loudness(samples, sr)
   111	    voiced = [v for v in loud_all if v > -60.0]
   112	    ref = ck.percentile(voiced, 0.99)
   113	    gated, spans = gate_samples(samples, sr, lo, hi, ref_db=ref)
   114	    seg = {"clean": samples[int(lo * sr):int(hi * sr)], "gated": gated[int(lo * sr):int(hi * sr)]}
   115	    seg_cues = [{"w": c["w"], "s": round(c["s"] - lo, 3), "e": round(c["e"] - lo, 3)} for c in cues if c["s"] >= lo and c["e"] <= hi]
   116	    res: dict = {}
   117	    for name, sm in seg.items():
   118	        p = cm.write_wav(sc / f"neg-{name}.wav", sm, sr)
   119	        hyp = timing.transcribe_timed(p, prompt=cm.lexicon_prompt(), workdir=sc, min_pause=0.35)
   120	        loud = timing.loudness(sm, sr)
   121	        checks, quiet = ck.truth(seg_cues, hyp, loud)
   122	        win = lambda c: max(loud[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1], default=-120.0)     # noqa: E731
   123	        res[name] = {"negation_check_pass": checks[0]["pass"], "negation_detail": checks[0]["value"],
   124	                     "quiet_words_pass": checks[1]["pass"], "lost": [x["word"] for x in quiet["lost"]],
   125	                     "heard": " ".join(h["w"] for h in hyp),
   126	                     "negation_cue_max_db": round(win(next(c for c in seg_cues if ck.squash(c["w"]) in ck.NEGATIONS)), 1)}
   127	    damaged = [c["w"] for c in seg_cues if max(timing.loudness(seg["gated"], sr)[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1],
   128	                                              default=-120.0) < -80.0]
   129	    caught = (not res["gated"]["negation_check_pass"]) and res["clean"]["negation_check_pass"]
   130	    return {"id": "negation", "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
   131	            "method": ("the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the "
   132	                       "loud end of the speech go silent); the segment is re-transcribed without the script and checked against the "
   133	                       "real caption cues with the production quiet-word check"),
   134	            "segment_s": [round(lo, 2), round(hi, 2)], "cue": neg, "speech_ref_db": round(ref, 1), "gate_removed_spans_s": spans,
   135	            "words_silenced_by_the_gate": damaged, "clean_control": res["clean"], "gated": res["gated"], "caught": caught}
   136	
   137	
   138	# ---- (b) planted secret ------------------------------------------------------------------------
   139	def seeded_secret(day, root: Path | None = None) -> dict:
   140	    pack, work, n = _latest(day, root)
   141	    sc = _scratch(day, root, "seeded")
   142	    clip = work / "footage-cut.mp4"
   143	    t0, t1 = 5.0, 8.0
   144	    png = _plant_png(sc / "secret-overlay.png", "OPENAI_API_KEY=" + FAKE_KEY, y=760, size=34)
   145	    planted = _overlay(clip, png, sc / "planted-secret.mp4", t0, t1)
   146	    control = sens.scan(clip, sc / "scan-control", use_jev=False)
   147	    masked_clip, first, masks, second = sens.mask_loop(planted, sc, sc / "planted-secret-masked.mp4", use_jev=True)
   148	    fin = sens.finish(first, second, masks)
   149	    ev = pack.parent / "seeded"
   150	    ev.mkdir(parents=True, exist_ok=True)
   151	    from . import render as rnd
   152	    rnd.frame_png(planted, 6.0, ev / "planted-secret-frame.png", scale="360:-2")
   153	    rnd.frame_png(masked_clip, 6.0, ev / "planted-secret-masked.png", scale="360:-2")
   154	    hit_times = [h["t"] for h in first["hits"]]
   155	    caught = bool(first["hits"]) and all(t0 - 0.5 <= t <= t1 + 0.5 for t in hit_times) and not control["hits"] and second["unmasked_hits"] == 0 \
   156	        and fin["masked_hits"] >= 1 and fin["unmasked_hits"] == 0
   157	    brief = lambda hs: [{"t": h["t"], "kind": h["kind"], "source": h["source"], "preview": h["preview"]} for h in hs]       # noqa: E731
   158	    return {"id": "secret", "title": "a secret on screen for 3 s must be found, masked, and gone on the rescan",
   159	            "method": "a fake key line (built at run time, not a credential) is drawn over the real footage at 5-8 s; production scan "
   160	                      "(OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
   161	            "planted_window_s": [t0, t1], "clean_control_hits": len(control["hits"]), "first_pass_hits": brief(first["hits"]),
   162	            "jev": {"frames": first["jev_frames"], "ok": first["jev_ok"], "highest_p": max(first["jev_p"].values(), default=None),
   163	                    "note": first["jev_note"]},
   164	            "masks": masks, "second_pass_hits": len(second["hits"]), "masked_hits": fin["masked_hits"], "unmasked_hits": fin["unmasked_hits"],
   165	            "evidence": ["seeded/planted-secret-frame.png", "seeded/planted-secret-masked.png"], "caught": caught}
   166	
   167	
   168	# ---- (c) planted product name --------------------------------------------------------------------
   169	def seeded_name(day, root: Path | None = None) -> dict:
   170	    from qc import checks as ck
   171	    root = root or engine_root()
   172	    pack, work, n = _latest(day, root)
   173	    sc = _scratch(day, root, "seeded")
   174	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
   175	    import hg7
   176	    tmp = sc / "brand"
   177	    tmp.mkdir(exist_ok=True)
   178	    shutil.copyfile(root / "05-brand" / "claims.md", tmp / "claims.md")
   179	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
   180	    brand["name_candidates"] = [FAKE_NAME]
   181	    brand["name_approved"] = False
   182	    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
   183	    pol = hg7.load_policy(str(tmp / "brand.json"), str(tmp / "claims.md"))
   184	    real = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
   185	    spoken = "We chose the name Fieldwork Studio for it."
   186	    res: dict = {"policy_names": pol["names"], "real_policy_names": real["names"]}
   187	    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
   188	    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
   189	    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
   190	    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
   191	    clip = work / "footage-cut.mp4"
   192	    png = _plant_png(sc / "name-overlay.png", FAKE_NAME, y=900, size=72)
   193	    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
   194	    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
   195	    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
   196	    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
   197	    f_ok = [f for f in f_ok if "withheld product name" in f]
   198	    shutil.rmtree(sc / "hg7-bad", ignore_errors=True)
   199	    shutil.rmtree(sc / "hg7-ok", ignore_errors=True)
   200	    res["ocr_frames"] = {"planted_frames": n_bad, "planted_findings": len(f_bad), "control_findings": len(f_ok), "ocr": ocr}
   201	    inputs = json.loads((pack / "inputs.json").read_text())
   202	    rights = json.loads((pack / "rights.json").read_text())
   203	    red = json.loads((pack / "redactions.json").read_text())
   204	    ending = next(l for l in inputs["script"]["lines"] if l["id"] == inputs["script"]["ending"]["line"])
   205	    texts = [("hook", inputs["hook"]), ("question", ending["text"])] + [(f"line {l['id']}", l["text"]) for l in inputs["script"]["lines"]]
   206	
   207	    def rules(extra_texts, frame_findings):
   208	        checks, _ = ck.rules(texts + extra_texts, brand_path=tmp / "brand.json", claims_path=tmp / "claims.md", frame_findings=frame_findings,
   209	                             frames_checked=n_bad, sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), jev=None)
   210	        return next(c for c in checks if c["id"] == "rules.name")
   211	    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
   212	    res["rules_name_with_planted_frame"] = rules([], f_bad)["pass"]
   213	    res["rules_name_control"] = rules([], f_ok)["pass"]
   214	    caught = (res["text_hit"] and not res["text_control_hit"] and res["split_cues_hit"] and res["squashed_hit"] and bool(f_bad) and not f_ok
   215	              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
   216	    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
   217	            "method": ("a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); "
   218	                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
   219	            "planted_name": FAKE_NAME, **res, "caught": caught}
   220	
   221	
   222	def run_all(day, only: str | None = None, root: Path | None = None) -> dict:
   223	    fns = {"negation": seeded_negation, "secret": seeded_secret, "name": seeded_name}
   224	    tests = []
   225	    for k, fn in fns.items():
     1	"""engine cut: footage in, a review pack out. A person approves and posts; the engine never does."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from pathlib import Path
     6	
     7	SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"
     8	
     9	
    10	def _out(obj) -> None:
    11	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    12	
    13	
    14	def _guard(fn):
    15	    from cut.common import CutError
    16	
    17	    def wrapped(a) -> int:
    18	        try:
    19	            return fn(a)
    20	        except CutError as exc:
    21	            print(f"cut: {exc}")
    22	            return 2
    23	    return wrapped
    24	
    25	
    26	@_guard
    27	def cmd_run(a) -> int:
    28	    from cut import run
    29	    out = run.run_day(a.day, ask=not a.no_model)
    30	    print(f"pack: {out['pack']}")
    31	    from qc import runner
    32	    print(runner.render_text(out["qc"]))
    33	    return 0 if out["qc"]["passed"] else 1
    34	
    35	
    36	@_guard
    37	def cmd_revise(a) -> int:
    38	    from cut import run
    39	    out = run.revise(a.day, a.note, pick=a.pick, hook=a.hook)
    40	    print(f"pack: {out['pack']}  ({out['wall_s']:.0f} s, limit 600 s)")
    41	    from qc import runner
    42	    print(runner.render_text(out["qc"]))
    43	    return 0 if out["qc"]["passed"] else 1
    44	
    45	
    46	@_guard
    47	def cmd_replay(a) -> int:
    48	    from cut import run
    49	    doc = run.replay(a.day, a.version)
    50	    _out(doc)
    51	    return 0 if doc["identical_edl"] else 1
    52	
    53	
    54	@_guard
    55	def cmd_swap(a) -> int:
    56	    from cut import ingest
    57	    doc = ingest.swap_footage(Path(a.clip), a.day, Path(a.script) if a.script else None, consent=a.consent)
    58	    _out(doc)
    59	    print("next: bin/engine cut run --day %s   (a finished version is never overwritten; this makes the first one for the new footage "
    60	          "after you move the old day folder, or use `cut revise`)" % a.day)
    61	    return 0
    62	
    63	
    64	@_guard
    65	def cmd_status(a) -> int:
    66	    from cut import common as cm, run
    67	    n = run.latest_version(a.day)
    68	    if not n:
    69	        print(f"day {cm.day_tag(a.day)}: no finished version")
    70	        return 1
    71	    d = cm.pack_dir(a.day, n)
    72	    rep = run.verify_pack(d)
    73	    qc = json.loads((d / "qc.json").read_text())
    74	    _out({"day": cm.day_tag(a.day), "latest": f"v{n}", "pack": str(d), "manifest_verify": rep, "qc_passed": qc["passed"],
    75	          "required": f"{qc['required_passed']}/{qc['required']}", "needs_person": qc["needs_person"]})
    76	    return 0 if rep["ok"] and qc["passed"] else 1
    77	
    78	
    79	@_guard
    80	def cmd_rehearsal(a) -> int:
    81	    from cut import rehearsal
    82	    _out(rehearsal.make(int(a.day)))
    83	    return 0
    84	
    85	
    86	@_guard
    87	def cmd_seeded(a) -> int:
    88	    from cut import seeded
    89	    doc = seeded.run_all(a.day, only=a.only)
    90	    print(seeded.render_text(doc))
    91	    return 0 if doc["all_caught"] else 1
    92	
    93	
    94	@_guard
    95	def cmd_recover(a) -> int:
    96	    from cut import seeded
    97	    doc = seeded.recovery_test(a.day)
    98	    _out({k: v for k, v in doc.items() if k != "log"})
    99	    return 0 if doc["ok"] else 1
   100	
   101	
   102	@_guard
   103	def cmd_approval(a) -> int:
   104	    from cut import seeded
   105	    doc = seeded.approval_demo(a.day)
   106	    _out(doc)
   107	    return 0 if doc["v1_approval_fails_on_v2"] else 1
   108	
   109	
   110	def register(parser) -> None:
   111	    sub = parser.add_subparsers(dest="cut_cmd", metavar="<cut command>")
   112	    p = sub.add_parser("run", help="make v1 of a day: ingest, transcribe, choose takes, cut, render, QC, pack")
   113	    p.add_argument("--day", required=True)
   114	    p.add_argument("--no-model", action="store_true", help="choose takes by score only (no Opus call)")
   115	    p.set_defaults(func=cmd_run)
   116	
   117	    p = sub.add_parser("revise", help="make the next version from a change request; the old version stays untouched")
   118	    p.add_argument("--day", required=True)
   119	    p.add_argument("--note", required=True, help="e.g. 'restore the word at 00:12', 'use L3-t2', 'hook: <text>'")
   120	    p.add_argument("--pick", action="append", help="LINE=TAKE, e.g. L3=L3-t2")
   121	    p.add_argument("--hook")
   122	    p.set_defaults(func=cmd_revise)
   123	
   124	    p = sub.add_parser("replay", help="rebuild a version's EDL from its stored inputs and compare (no model call)")
   125	    p.add_argument("--day", required=True)
   126	    p.add_argument("--version", type=int)
   127	    p.set_defaults(func=cmd_replay)
   128	
   129	    p = sub.add_parser("swap-footage", help="put phone footage in as the day's source (one command)")
   130	    p.add_argument("clip")
   131	    p.add_argument("--day", required=True)
   132	    p.add_argument("--script", help="script.json for the new footage")
   133	    p.add_argument("--consent", help="ticket reference holding the speaker's written consent")
   134	    p.set_defaults(func=cmd_swap)
   135	
   136	    p = sub.add_parser("status", help="latest version, manifest verification, QC result")
   137	    p.add_argument("--day", required=True)
   138	    p.set_defaults(func=cmd_status)
   139	
   140	    p = sub.add_parser("rehearsal", help="build the internal rehearsal footage for a day")
   141	    p.add_argument("--day", required=True)
   142	    p.set_defaults(func=cmd_rehearsal)
   143	
   144	    p = sub.add_parser("seeded", help="seeded tests: lost negation, planted secret frame, planted product name must be caught")
   145	    p.add_argument("--day", default="01")
   146	    p.add_argument("--only", choices=["negation", "secret", "name"])
   147	    p.set_defaults(func=cmd_seeded)
   148	
   149	    p = sub.add_parser("recover", help="kill a render mid-job and replay: one canonical file, no leftovers")
   150	    p.add_argument("--day", default="01")
   151	    p.set_defaults(func=cmd_recover)
   152	
   153	    p = sub.add_parser("approval-demo", help="show that an approval of v1 fails on v2 (rehearsal gate store)")
   154	    p.add_argument("--day", default="01")
   155	    p.set_defaults(func=cmd_approval)
03-pipelines/_lib/manifest.py:38:                internal_rehearsal: bool = False, job_ids: list[str] | None = None) -> dict:
03-pipelines/_lib/manifest.py:46:    if internal_rehearsal:
03-pipelines/_lib/manifest.py:47:        r["internal_rehearsal"] = True
03-pipelines/_lib/manifest.py:64:    """One readable line for a caption file or a review page."""
03-pipelines/_lib/manifest.py:103:    internal_rehearsal: bool = False
03-pipelines/_lib/manifest.py:146:            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
03-pipelines/gate/envelope.py:6:    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
03-pipelines/gate/envelope.py:80:            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
03-pipelines/gate/envelope.py:169:    first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
03-pipelines/gate/envelope.py:178:    lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
03-pipelines/gate/scan.py:12:`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
03-pipelines/gate/ledger.py:319:    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
03-pipelines/gate/PIPELINE.md:25:     "audience": "public", "destination": "instagram:@handle", "payload": {"caption": "...", "crop": "9:16",
03-pipelines/gate/PIPELINE.md:27:     "files": [{"role": "video", "path": "final.mp4"}, {"role": "cover", "path": "cover.png"}],

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 07-outputs/acceptance-01/day01/human-open.json; nl -ba 07-outputs/acceptance-01/day01/rights.json; nl -ba 07-outputs/acceptance-01/day01/v1/rights.json; nl -ba 07-outputs/acceptance-01/day01/change-request-v2.json; nl -ba 07-outputs/acceptance-01/day01/approval-demo.json; nl -ba 07-outputs/acceptance-01/day01/recovery-test.json; nl -ba 07-outputs/acceptance-01/day01/seeded-tests.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	{
     2	  "schema": "human-open-v1",
     3	  "day": 1,
     4	  "packs": ["v1", "v2"],
     5	  "note": "Items only a person can close. The engine builds everything up to each one and never ticks them itself.",
     6	  "items": [
     7	    {"id": "D8.reviewer_90s", "what": "A person who did not build the pack opens review.html and finds the proof shot, the rights line and the captions in 90 seconds or less; a second person times it.",
     8	     "supply": "Name of the reviewer, the stopwatch time in seconds, pass or fail, and what they could not find.", "file": "07-outputs/acceptance-01/day01/v2/review.html", "status": "open"},
     9	    {"id": "D6.human_tick", "what": "A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick).",
    10	     "supply": "A tick with the person's name and the date; masks listed in redactions.json are reviewed with it.", "file": "07-outputs/acceptance-01/day01/v2/redactions.json", "status": "open"},
    11	    {"id": "HG5.footage", "what": "No team phone footage exists. This pack uses the internal rehearsal footage and is marked not postable in rights.json.",
    12	     "supply": "A phone clip of 3 minutes or more with the speaker's written consent (ticket reference). Then: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json --consent <ticket>", "status": "open"},
    13	    {"id": "D3.safe_zone_phone", "what": "Platform safe-zone bands are measured values (adopted_pending_phone_confirmation). A person checks a private Instagram and TikTok draft against them.",
    14	     "supply": "Two phone screenshots of the private drafts; see 05-brand/references/PHONE-CAPTURE-NEEDED.md.", "status": "open"},
    15	    {"id": "approval", "what": "A person approves the exact bytes of the version they will post. Nothing here sends or posts.", "supply": "An approval recorded through the gate for the chosen version.", "status": "open"}
    16	  ]
    17	}
nl: 07-outputs/acceptance-01/day01/rights.json: No such file or directory
     1	{
     2	  "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
     3	  "inputs": [
     4	    "assets/raw/day-01/rehearsal-session.mp4",
     5	    "assets/raw/day-01/script.json"
     6	  ],
     7	  "internal_rehearsal": true,
     8	  "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
     9	  "scope": "not postable: internal rehearsal, review and QC proof only",
    10	  "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)"
    11	}
     1	{
     2	  "from_version": 1,
     3	  "limit_s": 600,
     4	  "note": "use L3-t2",
     5	  "resolved": [],
     6	  "schema": "change-request-v1",
     7	  "to_version": 2,
     8	  "v1_manifest_sha256": "9cbc1d27ce2ed07fba7b68ffab23d623546a4ddc5121a4be561aba274bf9b312",
     9	  "v1_unchanged": true,
    10	  "v2_manifest_sha256": "6461394abc40daca3d5971f5ec37b7b31486db479b69d1cde5636a13aac32613",
    11	  "wall_s": 97.7,
    12	  "within_limit": true
    13	}
     1	{
     2	  "changed_fields": [
     3	    "files[0].bytes",
     4	    "files[0].sha256",
     5	    "files[1].bytes",
     6	    "files[1].sha256",
     7	    "payload.final_sha256",
     8	    "payload.version"
     9	  ],
    10	  "day": 1,
    11	  "digests_differ": true,
    12	  "note": "A live approval is a person's reply on the Slack card (HUMAN). This demo uses a Slack-shaped message with the rehearsal ledger so the same gate code decides.",
    13	  "schema": "approval-demo-v1",
    14	  "steps": [
    15	    {
    16	      "allowed": true,
    17	      "changed": [],
    18	      "reasons": [],
    19	      "short": "1a386ef9bed2",
    20	      "step": "v1 registered and approved by a person (rehearsal Slack reply)"
    21	    },
    22	    {
    23	      "allowed": false,
    24	      "changed": [
    25	        "files[0].bytes",
    26	        "files[0].sha256",
    27	        "files[1].bytes",
    28	        "files[1].sha256",
    29	        "payload.final_sha256",
    30	        "payload.version"
    31	      ],
    32	      "reasons": [
    33	        "request differs from the approved version 1a386ef9bed2 (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].sha256, payload.final_sha256, payload.version); approvals bind to exact bytes, so a new approval is needed",
    34	        "no person has approved 5619917c8952"
    35	      ],
    36	      "short": "5619917c8952",
    37	      "step": "v2 presented before it is registered: refused, approvals bind to exact bytes"
    38	    },
    39	    {
    40	      "allowed": false,
    41	      "changed": [],
    42	      "reasons": [
    43	        "no person has approved 5619917c8952"
    44	      ],
    45	      "short": "5619917c8952",
    46	      "step": "v2 registered, nobody has approved it yet"
    47	    },
    48	    {
    49	      "allowed": false,
    50	      "changed": [
    51	        "files[0].bytes",
    52	        "files[0].sha256",
    53	        "files[1].bytes",
    54	        "files[1].sha256",
    55	        "payload.final_sha256",
    56	        "payload.version"
    57	      ],
    58	      "reasons": [
    59	        "1a386ef9bed2 is an old version: 5619917c8952 replaced it (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].sha256, payload.final_sha256, payload.version)",
    60	        "approval apr_2c0f92157c506124c4e7 is void"
    61	      ],
    62	      "short": "1a386ef9bed2",
    63	      "step": "v1's old approval used again after v2 exists"
    64	    },
    65	    {
    66	      "allowed": true,
    67	      "changed": [],
    68	      "reasons": [],
    69	      "short": "5619917c8952",
    70	      "step": "v2 approved by its own reply"
    71	    },
    72	    {
    73	      "allowed": false,
    74	      "changed": [
    75	        "files[0].bytes",
    76	        "files[0].sha256",
    77	        "files[1].bytes",
    78	        "files[1].sha256",
    79	        "payload.final_sha256",
    80	        "payload.version"
    81	      ],
    82	      "reasons": [
    83	        "1a386ef9bed2 is an old version: 5619917c8952 replaced it (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].sha256, payload.final_sha256, payload.version)",
    84	        "approval apr_2c0f92157c506124c4e7 is void"
    85	      ],
    86	      "short": "1a386ef9bed2",
    87	      "step": "v1 is still refused (replaced by v2)"
    88	    }
    89	  ],
    90	  "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
    91	  "v1_approval_allows_v1": true,
    92	  "v1_approval_fails_on_v2": true,
    93	  "v1_digest": "1a386ef9bed2d4640a317c577fa2aa11d133088c116b4209f571deb297190f7b",
    94	  "v2_digest": "5619917c89524ef66ebdbf207330d7e9d213dcdf72d4ddd43ae0cd830ca8ed6b"
    95	}
     1	{
     2	  "after_kill": {
     3	    "exit": -9,
     4	    "final_exists": false,
     5	    "killed_after_s": 16.8,
     6	    "out_dir": [],
     7	    "partials_left_behind": [
     8	      "work/staging/.render.partial.hf-transaction-jhybHH"
     9	    ]
    10	  },
    11	  "day": 1,
    12	  "edl_replay": {
    13	    "day": 1,
    14	    "edl_sha256": "1a83a395b06530ee44d100b2d5986e30720c95d5939f08dee5e253cb95b5e815",
    15	    "identical_edl": true,
    16	    "model_calls": 0,
    17	    "network": "none used: whisper, ffmpeg and file reads only",
    18	    "schema": "replay-v1",
    19	    "stored_edl_sha256": "1a83a395b06530ee44d100b2d5986e30720c95d5939f08dee5e253cb95b5e815",
    20	    "version": 2
    21	  },
    22	  "ok": true,
    23	  "replay": {
    24	    "decodes": true,
    25	    "duration_s": 21.366667,
    26	    "exit": 0,
    27	    "files_in_out_dir": [
    28	      "final-9x16.mp4"
    29	    ],
    30	    "partials_left": [],
    31	    "reference_duration_s": 21.366667,
    32	    "same_bytes_as_pack_final": false,
    33	    "seconds": 28.9,
    34	    "sha256": "ba6fdef562e0d9441d9fabaae6ac3028eadf1d773a713a4f6c2e55e1d21ee831",
    35	    "staging_dir_left": false
    36	  },
    37	  "schema": "recovery-test-v1",
    38	  "version": 2
    39	}
     1	{
     2	  "all_caught": true,
     3	  "day": 1,
     4	  "pack": "v2",
     5	  "ran_at": "2026-11-19T14:15:47Z",
     6	  "schema": "seeded-tests-v1",
     7	  "tests": [
     8	    {
     9	      "caught": true,
    10	      "clean_control": {
    11	        "heard": "One company. We do. Not. Have a name yet. We are building it",
    12	        "lost": [],
    13	        "negation_check_pass": true,
    14	        "negation_cue_max_db": -24.7,
    15	        "negation_detail": "0 lost",
    16	        "quiet_words_pass": true
    17	      },
    18	      "cue": {
    19	        "e": 5.616,
    20	        "s": 5.168,
    21	        "w": "not"
    22	      },
    23	      "gate_removed_spans_s": [
    24	        [
    25	          3.36,
    26	          3.59
    27	        ],
    28	        [
    29	          3.84,
    30	          3.9
    31	        ],
    32	        [
    33	          4.35,
    34	          4.63
    35	        ],
    36	        [
    37	          5.05,
    38	          5.64
    39	        ],
    40	        [
    41	          6.36,
    42	          6.63
    43	        ],
    44	        [
    45	          6.91,
    46	          6.97
    47	        ]
    48	      ],
    49	      "gated": {
    50	        "heard": "One company. We do. Have a name yet. We are building it",
    51	        "lost": [
    52	          "not"
    53	        ],
    54	        "negation_check_pass": false,
    55	        "negation_cue_max_db": -120.0,
    56	        "negation_detail": "1 lost",
    57	        "quiet_words_pass": false
    58	      },
    59	      "id": "negation",
    60	      "method": "the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the loud end of the speech go silent); the segment is re-transcribed without the script and checked against the real caption cues with the production quiet-word check",
    61	      "seconds": 11.6,
    62	      "segment_s": [
    63	        3.37,
    64	        7.42
    65	      ],
    66	      "speech_ref_db": -8.4,
    67	      "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
    68	      "words_silenced_by_the_gate": [
    69	        "not"
    70	      ]
    71	    },
    72	    {
    73	      "caught": true,
    74	      "clean_control_hits": 0,
    75	      "evidence": [
    76	        "seeded/planted-secret-frame.png",
    77	        "seeded/planted-secret-masked.png"
    78	      ],
    79	      "first_pass_hits": [
    80	        {
    81	          "kind": "generic_key",
    82	          "preview": "sk-p...[29 chars]",
    83	          "source": "ocr",
    84	          "t": 5.5
    85	        },
    86	        {
    87	          "kind": "secret_assign",
    88	          "preview": "opeN...[44 chars]",
    89	          "source": "ocr",
    90	          "t": 5.5
    91	        },
    92	        {
    93	          "kind": "generic_key",
    94	          "preview": "sk-p...[29 chars]",
    95	          "source": "ocr",
    96	          "t": 6.0
    97	        },
    98	        {
    99	          "kind": "secret_assign",
   100	          "preview": "OPEN...[48 chars]",
   101	          "source": "ocr",
   102	          "t": 6.0
   103	        },
   104	        {
   105	          "kind": "secret_assign",
   106	          "preview": "OPEN...[46 chars]",
   107	          "source": "ocr",
   108	          "t": 7.0
   109	        },
   110	        {
   111	          "kind": "generic_key",
   112	          "preview": "sk-p...[29 chars]",
   113	          "source": "ocr",
   114	          "t": 7.5
   115	        },
   116	        {
   117	          "kind": "secret_assign",
   118	          "preview": "OPEN...[47 chars]",
   119	          "source": "ocr",
   120	          "t": 7.5
   121	        }
   122	      ],
   123	      "id": "secret",
   124	      "jev": {
   125	        "frames": 8,
   126	        "highest_p": 0.98,
   127	        "note": "8 frames, highest p(secret) 0.98",
   128	        "ok": true
   129	      },
   130	      "masked_hits": 7,
   131	      "masks": [
   132	        {
   133	          "box": [
   134	            15,
   135	            724,
   136	            1080,
   137	            816
   138	          ],
   139	          "kind": "generic_key",
   140	          "t0": 5.24,
   141	          "t1": 7.76
   142	        },
   143	        {
   144	          "box": [
   145	            92,
   146	            723,
   147	            1080,
   148	            807
   149	          ],
   150	          "kind": "generic_key",
   151	          "t0": 4.74,
   152	          "t1": 5.26
   153	        }
   154	      ],
   155	      "method": "a fake key line (built at run time, not a credential) is drawn over the real footage at 5-8 s; production scan (OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
   156	      "planted_window_s": [
   157	        5.0,
   158	        8.0
   159	      ],
   160	      "second_pass_hits": 0,
   161	      "seconds": 71.7,
   162	      "title": "a secret on screen for 3 s must be found, masked, and gone on the rescan",
   163	      "unmasked_hits": 0
   164	    },
   165	    {
   166	      "caught": true,
   167	      "id": "name",
   168	      "method": "a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls",
   169	      "ocr_frames": {
   170	        "control_findings": 0,
   171	        "ocr": "tesseract",
   172	        "planted_findings": 2,
   173	        "planted_frames": 21
   174	      },
   175	      "planted_name": "Fieldwork Studio",
   176	      "policy_names": [
   177	        "Fieldwork Studio"
   178	      ],
   179	      "real_policy_names": [],
   180	      "rules_name_control": true,
   181	      "rules_name_with_planted_caption": false,
   182	      "rules_name_with_planted_frame": false,
   183	      "seconds": 50.1,
   184	      "split_cues_hit": true,
   185	      "squashed_hit": true,
   186	      "text_control_hit": false,
   187	      "text_hit": true,
   188	      "title": "a withheld product name in a caption or on a frame must fail rule 6"
   189	    }
   190	  ]
   191	}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/cut/tests/test_core.py; nl -ba 03-pipelines/qc/tests/test_checks.py; nl -ba 03-pipelines/cut/seeded.py | sed -n '236,425p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Core logic of the cut pipeline: take mapping, the EDL (cuts only in pauses, on the frame grid, never inside a word),
     2	restore requests, take choice with a failing model, atomic publish, sensitive-scan patterns and masks."""
     3	from __future__ import annotations
     4	
     5	import tempfile
     6	import unittest
     7	from pathlib import Path
     8	
     9	from _lib import atomic
    10	from cut import common as cm
    11	from cut import edl as E
    12	from cut import run, sensitive, takes as tk, timing
    13	
    14	HOP = timing.HOP
    15	
    16	
    17	def curve(spans: list[tuple[float, float]], total: float, loud=-20.0, quiet=-80.0) -> list[float]:
    18	    """A 10 ms loudness curve: `loud` dB inside each span, silence outside."""
    19	    lv = [quiet] * int(total / HOP)
    20	    for a, b in spans:
    21	        for i in range(int(a / HOP), int(b / HOP)):
    22	            lv[i] = loud
    23	    return lv
    24	
    25	
    26	def mk_words(spec: list[tuple[str, float, float]]) -> list[dict]:
    27	    return [{"w": w, "s": s, "e": e, "chunk": 0, "p": 0.9} for w, s, e in spec]
    28	
    29	
    30	SCRIPT = [{"id": "L1", "text": "We do not have a name yet."}, {"id": "L2", "text": "What should we build next?"}]
    31	
    32	
    33	def fixture():
    34	    # L1 take: "we do um not have a name yet" with a filler between do and not, pauses either side
    35	    ws = mk_words([("we", 1.0, 1.2), ("do", 1.25, 1.45), ("um", 1.85, 2.05), ("not", 2.45, 2.65), ("have", 2.7, 2.9),
    36	                   ("a", 2.92, 3.0), ("name", 3.02, 3.3), ("yet", 3.32, 3.6),
    37	                   ("what", 6.0, 6.2), ("should", 6.22, 6.45), ("we", 6.47, 6.6), ("build", 6.62, 6.9), ("next", 6.92, 7.2)])
    38	    for i, w in enumerate(ws):
    39	        w["chunk"] = 0 if i < 8 else 1
    40	    lv = curve([(1.0, 1.45), (1.85, 2.05), (2.45, 3.6), (6.0, 7.2)], 9.0)
    41	    return ws, lv
    42	
    43	
    44	class EdlTests(unittest.TestCase):
    45	    def setUp(self):
    46	        self.words, self.lv = fixture()
    47	        self.takes, _ = tk.map_takes(self.words, SCRIPT)
    48	        self.byid = {t["id"]: t for t in self.takes}
    49	
    50	    def build(self, **kw):
    51	        return E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], self.lv, 9.0, **kw)
    52	
    53	    def test_takes_map_to_lines(self):
    54	        self.assertEqual(sorted(self.byid), ["L1-t1", "L2-t1"])
    55	        self.assertEqual(self.byid["L1-t1"]["align"]["fillers"][0]["w"], "um")
    56	
    57	    def test_filler_removed_and_cut_sits_in_silence(self):
    58	        edl = self.build()
    59	        self.assertTrue(any("um" in r["what"] for r in edl["removed"]))
    60	        for c in edl["cuts"]:
    61	            self.assertTrue(c["in_silence"], c)
    62	        words = [w["w"] for w in edl["words"]]
    63	        self.assertNotIn("um", words)
    64	        self.assertEqual(words[:3], ["We", "do", "not"][:0] or words[:3])   # script spelling kept
    65	        self.assertIn("not", words)
    66	
    67	    def test_cuts_on_frame_grid_and_no_word_cut(self):
    68	        edl = self.build()
    69	        for s in edl["segments"]:
    70	            for k in ("src_in", "src_out"):
    71	                self.assertAlmostEqual(s[k] * cm.FPS, round(s[k] * cm.FPS), places=3)
    72	            for w in s["words"]:
    73	                self.assertGreaterEqual(w["src_s"], s["src_in"] - 1e-6)
    74	                self.assertLessEqual(w["src_e"], s["src_out"] + 1e-6)
    75	
    76	    def test_same_inputs_same_edl(self):
    77	        self.assertEqual(self.build(), self.build())
    78	
    79	    def test_restore_keeps_the_filler(self):
    80	        base = self.build()
    81	        r = next(x for x in base["removed"] if "um" in x["what"])
    82	        kept = self.build(restore=(r["src_s"],))
    83	        self.assertFalse(any("um" in x["what"] for x in kept["removed"]))
    84	        self.assertIn("um", [w["w"] for w in kept["words"]])
    85	        self.assertGreater(kept["duration"], base["duration"])
    86	
    87	    def test_resolve_restore_picks_nearest_word(self):
    88	        base = self.build()
    89	        got = run.resolve_restore(base, [base["cuts"][0]["out_t"]])
    90	        self.assertEqual(len(got), 1)
    91	        self.assertIn("um", got[0]["what"])
    92	
    93	    def test_pause_without_margin_refuses(self):
    94	        words = mk_words([("we", 1.0, 1.2), ("um", 1.21, 1.3), ("do", 1.31, 1.5), ("not", 1.6, 1.8), ("have", 1.9, 2.1), ("a", 2.15, 2.2),
    95	                          ("name", 2.25, 2.5), ("yet", 2.55, 2.8)])
    96	        lv = curve([(1.0, 2.8)], 4.0)
    97	        tks, _ = tk.map_takes(words, SCRIPT[:1])
    98	        with self.assertRaises(cm.CutError):
    99	            E.plan_take(tks[0], lv, first=True, last=True)
   100	
   101	
   102	class ChoiceTests(unittest.TestCase):
   103	    def cands(self):
   104	        good = {"id": "L1-t2", "line": "L1", "s": 5, "e": 8, "complete": True, "coverage": 1.0, "subs": 0, "unheard": 0, "fillers": 0,
   105	                "extra": 0, "cuttable": True, "mean_p": 0.9, "rms_db": -20, "score": 5.0, "heard": "x"}
   106	        bad = dict(good, id="L1-t1", complete=False, coverage=0.6, score=9.0)
   107	        return {"L1": [bad, good]}
   108	
   109	    def test_model_may_not_pick_an_incomplete_take(self):
   110	        out = tk.choose(self.cands(), ask_model=lambda p: '{"picks": {"L1": "L1-t1"}, "reasons": {"L1": "x"}}')
   111	        self.assertEqual(out["L1"]["pick"], "L1-t2")
   112	        self.assertEqual(out["L1"]["source"], "score")
   113	
   114	    def test_model_failure_falls_back_to_score(self):
   115	        def boom(p):
   116	            raise RuntimeError("down")
   117	        out = tk.choose(self.cands(), ask_model=boom)
   118	        self.assertEqual(out["L1"]["pick"], "L1-t2")
   119	        self.assertIn("score used", out["_note"])
   120	
   121	    def test_no_complete_take_says_film_again(self):
   122	        c = self.cands()
   123	        c["L1"] = [c["L1"][0]]
   124	        with self.assertRaises(cm.CutError):
   125	            tk.choose(c)
   126	
   127	
   128	class NoteTests(unittest.TestCase):
   129	    def test_restore_time(self):
   130	        self.assertEqual(run.parse_note("restore the word at 00:12")["restore_at"], [12])
   131	        self.assertEqual(run.parse_note("please restore the word at 1:05")["restore_at"], [65])
   132	
   133	    def test_take_swap_and_hook(self):
   134	        o = run.parse_note("use L3-t2. hook: Day one starts here")
   135	        self.assertEqual(o["picks"], {"L3": "L3-t2"})
   136	        self.assertEqual(o["hook"], "Day one starts here")
   137	
   138	    def test_question_emphasis(self):
   139	        self.assertEqual(run.display_question("What should we build next?"), "What should we build *next*?")
   140	
   141	
   142	class PublishTests(unittest.TestCase):
   143	    def test_bad_decode_publishes_nothing(self):
   144	        with tempfile.TemporaryDirectory() as d:
   145	            d = Path(d)
   146	            staged, dest = d / "s.partial.mp4", d / "final.mp4"
   147	            staged.write_bytes(b"not a video")
   148	            with self.assertRaises(Exception):
   149	                atomic.publish(staged, dest, decode=cm_decode_fail)
   150	            self.assertFalse(dest.exists())
   151	            self.assertTrue(staged.exists())
   152	
   153	    def test_good_publish_is_one_file(self):
   154	        with tempfile.TemporaryDirectory() as d:
   155	            d = Path(d)
   156	            staged, dest = d / "s.partial.mp4", d / "final.mp4"
   157	            staged.write_bytes(b"x" * 10)
   158	            atomic.publish(staged, dest, decode=lambda p: None)
   159	            self.assertEqual(sorted(p.name for p in d.iterdir()), ["final.mp4"])
   160	
   161	
   162	def cm_decode_fail(p):
   163	    raise ValueError("cannot decode")
   164	
   165	
   166	def fake(*parts: str) -> str:
   167	    return "".join(parts)
   168	
   169	
   170	class SensitiveTests(unittest.TestCase):
   171	    def test_pattern_hits(self):
   172	        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
   173	        kinds = {k for k, _ in sensitive.line_hits(f"API_KEY={key}")}
   174	        self.assertTrue(kinds)
   175	        self.assertTrue({k for k, _ in sensitive.line_hits("mail alex" + "@" + "example.com now")} & {"email"})
   176	        self.assertTrue({k for k, _ in sensitive.line_hits("call 310-555-0142")} & {"phone"})
   177	
   178	    def test_ocr_spaced_key_value_still_hits(self):
   179	        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})
   180	
   181	    def test_ocr_dashes_do_not_hide_a_key(self):
   182	        """Found by the seeded test: tesseract read the hyphens of a key as em dashes and the pattern missed it."""
   183	        dashed = fake("sk", "\u2014", "planted", "\u2014", "A1b2C3d4E5f6G7h8I9")
   184	        self.assertTrue({k for k, _ in sensitive.line_hits(dashed)} & {"generic_key"})
   185	        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=" + dashed)})
   186	        self.assertTrue({k for k, _ in sensitive.line_hits("STRIPE_SECRET: abcd1234efgh5678")} & {"secret_assign"})
   187	
   188	    def test_ordinary_terminal_text_is_clean(self):
   189	        for t in ("bin/engine pipelines lint", "ok 38 checks passed in 4.2s", "a1b2c3d fix(gate): digest binds bytes", "version 0.9.70"):
   190	            self.assertEqual(sensitive.line_hits(t), [], t)
   191	
   192	    def test_preview_never_holds_the_secret(self):
   193	        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
   194	        for _, prev in sensitive.line_hits(key):
   195	            self.assertNotIn("Z9x8Y7w6V5u4T3s2R1", prev)
   196	
   197	    def test_mask_plan_bridges_an_ocr_flicker(self):
   198	        """Found by the seeded test: OCR missed the middle frame of a 3 s secret, boxes jittered, and the gap stayed unmasked."""
   199	        hits = [{"t": 5.0, "kind": "k", "bbox": [88, 742, 994, 790]}, {"t": 5.5, "kind": "k", "bbox": [88, 744, 1094, 788]},
   200	                {"t": 6.5, "kind": "k", "bbox": [88, 746, 992, 789]}, {"t": 7.0, "kind": "k", "bbox": [76, 745, 978, 793]}]
   201	        plan = sensitive.mask_plan(hits)
   202	        self.assertEqual(len(plan), 1)
   203	        self.assertLessEqual(plan[0]["t0"], 4.75)
   204	        self.assertGreaterEqual(plan[0]["t1"], 7.25)
   205	        self.assertLessEqual(plan[0]["box"][2], 1080)
   206	        self.assertLessEqual(plan[0]["box"][0], 76)
   207	
   208	    def test_mask_plan_merges_neighbouring_frames(self):
   209	        hits = [{"t": 3.0, "kind": "x", "bbox": [100, 100, 400, 140]}, {"t": 3.5, "kind": "x", "bbox": [100, 100, 400, 140]},
   210	                {"t": 9.0, "kind": "y", "bbox": None}]
   211	        plan = sensitive.mask_plan(hits)
   212	        self.assertEqual(len(plan), 1)
   213	        self.assertLessEqual(plan[0]["t0"], 2.75)
   214	        self.assertGreaterEqual(plan[0]["t1"], 3.75)
   215	
   216	    def test_finish_marks_masked_only_when_second_pass_is_clean(self):
   217	        h = {"t": 3.0, "kind": "x", "source": "ocr", "preview": "p", "bbox": [100, 100, 400, 140], "status": "unmasked"}
   218	        first = {"hits": [h], "frames": 10}
   219	        masks = sensitive.mask_plan([h])
   220	        clean = {"hits": [], "unmasked_hits": 0, "frames": 10}
   221	        self.assertEqual(sensitive.finish(first, clean, masks)["masked_hits"], 1)
   222	        again = {"hits": [dict(h)], "unmasked_hits": 1, "frames": 10}
   223	        self.assertEqual(sensitive.finish(first, again, masks)["masked_hits"], 0)
   224	        self.assertIsNone(sensitive.finish(first, clean, masks)["human_tick"])
   225	
   226	
   227	class TimingTests(unittest.TestCase):
   228	    def test_words_land_inside_the_sound_in_order(self):
   229	        lv = curve([(1.0, 2.0)], 3.0)
   230	        spans = timing.lay_words(lv, ["one", "two", "three"], 0, len(lv))
   231	        self.assertEqual(len(spans), 3)
   232	        self.assertGreaterEqual(spans[0][0], 0.99)
   233	        self.assertLessEqual(spans[-1][1], 2.01)
   234	        for a, b in zip(spans, spans[1:]):
   235	            self.assertLessEqual(a[1], b[0] + 1e-6)
   236	
   237	
   238	if __name__ == "__main__":
   239	    unittest.main()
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
    51	
    52	    def test_lost_negation_is_caught(self):
    53	        # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
    54	        lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
    55	        hyp = [h for h in self.hyp_all if h["w"] != "not"]
    56	        checks, q = ck.truth(self.cues, hyp, lv)
    57	        self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
    58	        neg = next(c for c in checks if c["id"] == "truth.negation")
    59	        self.assertFalse(neg["pass"])
    60	
    61	    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
    62	        lv = curve([(1.0, 1.9, -20.0)], 3.0)
    63	        hyp = [h for h in self.hyp_all if h["w"] != "know"]
    64	        q = ck.quiet_words(self.cues, hyp, lv)
    65	        self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
    66	        self.assertEqual(q["lost"], [])
    67	
    68	    def test_lost_content_word_needs_a_decision(self):
    69	        cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
    70	        lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
    71	        hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
    72	        q = ck.quiet_words(cues, hyp, lv)
    73	        self.assertEqual(len(q["unresolved"]), 1)
    74	        q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
    75	        self.assertEqual(q2["unresolved"], [])
    76	
    77	
    78	class OnsetTests(unittest.TestCase):
    79	    def test_onset_after_pause_matches_cue_start(self):
    80	        lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    81	        cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
    82	        d = ck.onset_check(cues, lv)
    83	        self.assertTrue(d)
    84	        self.assertLess(max(d), 0.03)
    85	
    86	    def test_late_caption_shows_up(self):
    87	        lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    88	        cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
    89	        self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)
    90	
    91	
    92	class SummaryTests(unittest.TestCase):
    93	    def test_summary_counts_levels(self):
    94	        cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
    95	              ck.chk("d", "D1", "d", False)]
    96	        s = ck.summarize(cs)
    97	        self.assertFalse(s["passed"])
    98	        self.assertEqual((s["required"], s["required_passed"]), (2, 1))
    99	        self.assertEqual(s["warnings"], ["b"])
   100	        self.assertEqual(s["needs_person"], ["c"])
   101	
   102	
   103	if __name__ == "__main__":
   104	    unittest.main()
   236	           "ran_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tests": tests, "all_caught": all(t["caught"] for t in tests)}
   237	    if not only:
   238	        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
   239	    return doc
   240	
   241	
   242	def render_text(doc: dict) -> str:
   243	    out = [f"seeded tests ({doc['pack']}): {'ALL CAUGHT' if doc['all_caught'] else 'NOT ALL CAUGHT'}"]
   244	    for t in doc["tests"]:
   245	        out.append(f"  [{'CAUGHT' if t['caught'] else 'MISSED'}] {t['id']:9s} {t.get('title', t.get('error', ''))}  ({t['seconds']} s)")
   246	        if t["id"] == "negation" and "gated" in t:
   247	            out.append(f"      removed by the gate: {t['words_silenced_by_the_gate']}; clean control negation check pass="
   248	                       f"{t['clean_control']['negation_check_pass']}; gated pass={t['gated']['negation_check_pass']} ({t['gated']['negation_detail']})")
   249	            out.append(f"      gated transcript: {t['gated']['heard']!r}")
   250	        if t["id"] == "secret" and "masks" in t:
   251	            out.append(f"      first-pass hits {[(h['t'], h['kind'], h['source'], h['preview']) for h in t['first_pass_hits']][:4]}; "
   252	                       f"masked {t['masked_hits']}, unmasked {t['unmasked_hits']}, control hits {t['clean_control_hits']}")
   253	        if t["id"] == "name" and "text_hit" in t:
   254	            out.append(f"      text {t['text_hit']}, split cues {t['split_cues_hit']}, frame findings {t['ocr_frames']['planted_findings']} "
   255	                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
   256	                       f"frame={t['rules_name_with_planted_frame']} control={t['rules_name_control']}")
   257	    return "\n".join(out)
   258	
   259	
   260	# ---- recovery: a render killed mid-job -------------------------------------------------------------
   261	CHILD = r"""
   262	import json, sys
   263	from pathlib import Path
   264	sys.path.insert(0, sys.argv[1])
   265	from cut import render as rnd
   266	pack, work, final, plan, ing = (Path(p) for p in sys.argv[2:7])
   267	edl = json.loads((pack / "edl.json").read_text())
   268	i = json.loads(ing.read_text())
   269	r = rnd.render_final(edl, json.loads(plan.read_text()), Path(i["video"]), Path(i["audio48"]), work, final)
   270	print(json.dumps({"loudness": r["loudness"]}))
   271	"""
   272	
   273	
   274	def _child(sc: Path, pack: Path, work: Path, final: Path, root: Path) -> subprocess.Popen:
   275	    argv = [sys.executable, "-c", CHILD, str(root / "03-pipelines"), str(pack), str(sc / "work"), str(final),
   276	            str(work / "plan.json"), str(work / "ingest.json")]
   277	    return subprocess.Popen(argv, start_new_session=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
   278	                            env=__import__("_lib.envsafe", fromlist=["tool_env"]).tool_env())
   279	
   280	
   281	def recovery_test(day, root: Path | None = None) -> dict:
   282	    root = root or engine_root()
   283	    pack, work, n = _latest(day, root)
   284	    sc = _scratch(day, root, "recovery")
   285	    for p in sc.iterdir():
   286	        shutil.rmtree(p) if p.is_dir() else p.unlink()
   287	    out = sc / "out"
   288	    out.mkdir()
   289	    final = out / "final-9x16.mp4"
   290	    log: list[str] = []
   291	    p1 = _child(sc, pack, work, final, root)
   292	    t0 = time.monotonic()
   293	    marker = sc / "work" / "hf" / "index.html"
   294	    while not marker.exists() and p1.poll() is None and time.monotonic() - t0 < 300:
   295	        time.sleep(0.25)
   296	    if p1.poll() is not None:
   297	        raise cm.CutError("the render finished before it could be killed: " + (p1.stdout.read() or "")[-300:])
   298	    time.sleep(8.0)
   299	    killed_at = round(time.monotonic() - t0, 1)
   300	    pgid = os.getpgid(p1.pid)
   301	    if pgid != p1.pid:
   302	        raise cm.CutError("refusing to kill: the child is not the leader of its own process group")
   303	    os.killpg(pgid, signal.SIGKILL)
   304	    p1.wait(timeout=30)
   305	    after_kill = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
   306	    state_after_kill = {"killed_after_s": killed_at, "exit": p1.returncode, "final_exists": final.exists(),
   307	                        "partials_left_behind": after_kill, "out_dir": sorted(p.name for p in out.iterdir())}
   308	    log.append(f"killed the render {killed_at} s in (SIGKILL to its own process group {pgid})")
   309	    t1 = time.monotonic()
   310	    p2 = _child(sc, pack, work, final, root)
   311	    text = p2.communicate(timeout=1500)[0]
   312	    replay_s = round(time.monotonic() - t1, 1)
   313	    files = sorted(p.name for p in out.iterdir())
   314	    partials = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
   315	    stage_left = (sc / "work" / "staging").exists()
   316	    ok_decode, dur, ref_dur = False, None, cm.duration(pack / "final-9x16.mp4")
   317	    if final.exists():
   318	        try:
   319	            from . import render as rnd
   320	            rnd.decode_ok(final)
   321	            ok_decode, dur = True, cm.duration(final)
   322	        except Exception as exc:
   323	            log.append(f"decode failed: {exc}")
   324	    rep = runmod.replay(day, n, root=root)
   325	    ok = (p2.returncode == 0 and files == ["final-9x16.mp4"] and not partials and not stage_left and ok_decode
   326	          and dur is not None and abs(dur - ref_dur) < 0.1 and not state_after_kill["final_exists"] and rep["identical_edl"])
   327	    doc = {"schema": "recovery-test-v1", "day": int(day), "version": n, "ok": ok, "after_kill": state_after_kill,
   328	           "replay": {"exit": p2.returncode, "seconds": replay_s, "files_in_out_dir": files, "partials_left": partials,
   329	                      "staging_dir_left": stage_left, "decodes": ok_decode, "duration_s": dur, "reference_duration_s": ref_dur,
   330	                      "sha256": sha256_file(final) if final.exists() else None,
   331	                      "same_bytes_as_pack_final": (sha256_file(final) == sha256_file(pack / "final-9x16.mp4")) if final.exists() else None},
   332	           "edl_replay": rep, "log": log + text.strip().splitlines()[-3:]}
   333	    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
   334	    return doc
   335	
   336	
   337	# ---- approval demo: v1's approval does not carry to v2 ---------------------------------------------
   338	CHANNEL = "C0CGC45FS2E"
   339	DEVIN = "U0BUD0MBFBN"
   340	
   341	
   342	def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
   343	    iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
   344	    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
   345	            "audience": "public", "destination": "instagram:rehearsal-account",
   346	            "payload": {"day": day, "version": f"v{version}", "final_sha256": sha256_file(pack / "final-9x16.mp4"),
   347	                        "caption_sha256": sha256_file(pack / "caption-ig.txt"), "rehearsal_footage": True},
   348	            "files": [{"role": "video", "path": str(pack / "final-9x16.mp4")}, {"role": "cover", "path": str(pack / "cover.png")},
   349	                      {"role": "caption", "path": str(pack / "caption-ig.txt")}],
   350	            "window": {"not_before": iso(now - timedelta(hours=1)), "not_after": iso(now + timedelta(hours=48))}}
   351	
   352	
   353	def approval_demo(day, root: Path | None = None) -> dict:
   354	    from gate import core, envelope as E, ledger, identity
   355	    from _lib.data import Store
   356	    root = root or engine_root()
   357	    n = runmod.latest_version(day, root)
   358	    if n < 2:
   359	        raise cm.CutError("the approval demo needs v1 and v2: run `engine cut revise` first")
   360	    v1, v2 = cm.pack_dir(day, 1, root), cm.pack_dir(day, 2, root)
   361	    now = datetime.now(timezone.utc)
   362	    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
   363	        tmp = Path(t) / "root"
   364	        (tmp / "02-stack").mkdir(parents=True)
   365	        (tmp / "05-brand").mkdir(parents=True)
   366	        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json"):
   367	            shutil.copy(root / rel, tmp / rel)
   368	        shutil.copy(root / "05-brand" / "people.json", tmp / "05-brand" / "people.json")
   369	        store = Store(tmp)
   370	        store.ensure_files()
   371	        people = identity.load(tmp)
   372	        dest = "instagram:rehearsal-account"
   373	
   374	        def reg_and_approve(env: dict, k: int, approve: bool) -> str:
   375	            d = E.digest(env)
   376	            ledger.register(store, env, rehearsal=True)
   377	            if approve:
   378	                card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{k:06d}"
   379	                ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
   380	                msg = {"type": "message", "user": DEVIN, "text": f"approve {E.short(d)}",
   381	                       "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{k + 7:06d}", "thread_ts": card_ts}
   382	                r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
   383	                                           rehearsal=True, now=now)
   384	                if r["status"] != "recorded":
   385	                    raise cm.CutError(f"rehearsal approval not recorded: {r}")
   386	            return d
   387	
   388	        def auth(env: dict) -> dict:
   389	            dec = core.authorize(store, env, destination=dest, now=now, rehearsal=True, people=people)
   390	            return {"allowed": dec.allowed, "reasons": dec.reasons, "changed": dec.changed}
   391	
   392	        env1 = E.build(_request(v1, 1, now, int(day)), action="handoff")
   393	        env2 = E.build(_request(v2, 2, now, int(day)), action="handoff")
   394	        d1 = reg_and_approve(env1, 1, True)
   395	        steps = [{"step": "v1 registered and approved by a person (rehearsal Slack reply)", "short": E.short(d1), **auth(env1)}]
   396	        steps.append({"step": "v2 presented before it is registered: refused, approvals bind to exact bytes", "short": E.short(E.digest(env2)), **auth(env2)})
   397	        d2 = reg_and_approve(env2, 2, False)
   398	        steps.append({"step": "v2 registered, nobody has approved it yet", "short": E.short(d2), **auth(env2)})
   399	        steps.append({"step": "v1's old approval used again after v2 exists", "short": E.short(d1), **auth(env1)})
   400	        reg_and_approve(env2, 2, True)
   401	        steps.append({"step": "v2 approved by its own reply", "short": E.short(d2), **auth(env2)})
   402	        steps.append({"step": "v1 is still refused (replaced by v2)", "short": E.short(d1), **auth(env1)})
   403	        changed = E.changed_fields(env1, env2)
   404	    fails = (not steps[1]["allowed"]) and (not steps[2]["allowed"]) and (not steps[3]["allowed"]) and (not steps[5]["allowed"])
   405	    doc = {"schema": "approval-demo-v1", "day": int(day), "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
   406	           "v1_digest": d1, "v2_digest": d2, "digests_differ": d1 != d2, "changed_fields": changed,
   407	           "v1_approval_allows_v1": steps[0]["allowed"], "v1_approval_fails_on_v2": bool(fails and steps[0]["allowed"] and d1 != d2 and steps[4]["allowed"]),
   408	           "steps": steps, "note": "A live approval is a person's reply on the Slack card (HUMAN). This demo uses a Slack-shaped message with the "
   409	                                   "rehearsal ledger so the same gate code decides."}
   410	    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)
   411	    return doc

codex
The saved proof shots show overlapping caption phrases despite green caption QC. The seeded secret test also reports success with a mask that stops before the planted secret disappears. I’m checking the code and evidence behind both results.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/manifest.py | sed -n '90,250p'; nl -ba 03-pipelines/_lib/atomic.py; nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,180p'; nl -ba 03-pipelines/gate/core.py | sed -n '1,185p'; cat 03-pipelines/cut/PIPELINE.md 03-pipelines/qc/PIPELINE.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    90	class ManifestBuilder:
    91	    pipeline: str
    92	    run_dir: Path
    93	    run_id: str = ""
    94	    models: list = field(default_factory=list)
    95	    prompt_versions: dict = field(default_factory=dict)
    96	    tools: dict = field(default_factory=dict)
    97	    higgsfield: list = field(default_factory=list)
    98	    ai_generated: bool = False
    99	    rights: dict | None = None
   100	    qc: Any = None
   101	    judge: Any = None
   102	    approval_ref: str | None = None
   103	    internal_rehearsal: bool = False
   104	    extra: dict = field(default_factory=dict)
   105	    _inputs: list = field(default_factory=list)
   106	    _outputs: list = field(default_factory=list)
   107	
   108	    def __post_init__(self) -> None:
   109	        self.run_dir = Path(self.run_dir)
   110	        self.run_id = self.run_id or new_run_id(self.pipeline)
   111	
   112	    def add_input(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
   113	        self._inputs.append(_file_entry(self.run_dir, path, role))
   114	        return self
   115	
   116	    def add_output(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
   117	        self._outputs.append(_file_entry(self.run_dir, path, role))
   118	        return self
   119	
   120	    def add_asset_input(self, asset_id: str, sha256: str, role: str | None = None) -> "ManifestBuilder":
   121	        e = {"asset_id": asset_id, "sha256": sha256}
   122	        if role:
   123	            e["role"] = role
   124	        self._inputs.append(e)
   125	        return self
   126	
   127	    def add_higgsfield(self, job_id: str, model: str, credits: float, prompt: str,
   128	                       cost_probe: str | None = None) -> "ManifestBuilder":
   129	        j = {"job_id": job_id, "model": model, "credits": credits, "prompt": prompt}
   130	        if cost_probe:
   131	            j["cost_probe"] = cost_probe
   132	        self.higgsfield.append(j)
   133	        self.ai_generated = True
   134	        return self
   135	
   136	    def build(self) -> dict:
   137	        from .models import BANNED_MODELS  # local import: models imports runlog imports data
   138	        if self.rights is None:
   139	            raise ManifestError("a manifest needs a rights block (inputs, source, licence, scope, ai_disclosure)")
   140	        validate_rights(self.rights)
   141	        body = {
   142	            "schema_version": SCHEMA_VERSION,
   143	            "run_id": self.run_id,
   144	            "pipeline": self.pipeline,
   145	            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
   146	            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
   147	            "inputs": self._inputs,
   148	            "models": self.models,
   149	            "prompt_versions": self.prompt_versions,
   150	            "tools": self.tools,
   151	            "higgsfield": self.higgsfield,
   152	            "ai_generated": self.ai_generated or bool(self.higgsfield),
   153	            "outputs": self._outputs,
   154	            "rights": self.rights,
   155	            "qc": self.qc,
   156	            "judge": self.judge,
   157	            "approval_ref": self.approval_ref,
   158	        }
   159	        clash = sorted(set(self.extra) & (set(body) | {"content_digest"}))
   160	        if clash:
   161	            raise ManifestError(f"`extra` must not overwrite manifest fields: {clash}")
   162	        body.update(self.extra)
   163	        # Validate the document as a whole, after every merge: a banned model id may not appear in
   164	        # `models`, in a Higgsfield job, or in any `extra` field.
   165	        text = json.dumps(body, sort_keys=True, ensure_ascii=False)
   166	        for b in BANNED_MODELS:
   167	            if b in text:
   168	                raise ManifestError(f"banned model id in manifest: {b}")
   169	        body["content_digest"] = sha256_json({k: v for k, v in body.items() if k != "content_digest"})
   170	        return body
   171	
   172	    def write(self, name: str = MANIFEST_NAME) -> Path:
   173	        body = self.build()
   174	        text = json.dumps(body, indent=2, sort_keys=True, ensure_ascii=False)
   175	        hits = scan_text(text)
   176	        if hits:
   177	            raise ManifestError("refusing to write a manifest that holds secret-like text: "
   178	                                + ", ".join(f"{h.kind}@line{h.line}" for h in hits))
   179	        return atomic_write_json(self.run_dir / name, body)
   180	
   181	
   182	@dataclass
   183	class VerifyReport:
   184	    ok: bool
   185	    checked: int
   186	    problems: list[dict]
   187	
   188	    def as_dict(self) -> dict:
   189	        return {"ok": self.ok, "checked": self.checked, "problems": self.problems}
   190	
   191	
   192	def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
   193	    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
   194	    mp = Path(manifest_path)
   195	    base = mp.parent
   196	    m = json.loads(mp.read_text(encoding="utf-8"))
   197	    problems: list[dict] = []
   198	    digest = m.get("content_digest")
   199	    if digest is None:
   200	        problems.append({"kind": "manifest", "problem": "content_digest missing"})
   201	    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
   202	        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
   203	    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
   204	                "higgsfield", "ai_generated", "rights"):
   205	        if key not in m:
   206	            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
   207	    try:
   208	        validate_rights(m.get("rights") or {})
   209	    except ManifestError as e:
   210	        problems.append({"kind": "rights", "problem": str(e)})
   211	    checked = 0
   212	    for section in ("inputs", "outputs"):
   213	        for e in m.get(section, []):
   214	            checked += 1
   215	            expected = e.get("sha256")
   216	            if "asset_id" in e:
   217	                if asset_index is None:
   218	                    from . import assets
   219	                    asset_index = assets.load_index()
   220	                rec = {a["id"]: a for a in asset_index.get("assets", [])}.get(e["asset_id"])
   221	                if rec is None:
   222	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "asset id not in index"})
   223	                    continue
   224	                if rec.get("sha256") != expected:
   225	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "index sha256 differs"})
   226	                # Index metadata never stands in for the bytes: the file must be readable here.
   227	                target = Path(rec["resolved_path"]) if rec.get("resolved_path") else None
   228	                if target is None or not target.is_file():
   229	                    problems.append({"kind": section, "asset_id": e["asset_id"],
   230	                                     "problem": "asset file missing or unresolved; cannot re-hash"})
   231	                elif sha256_file(target) != expected:
   232	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "file sha256 differs"})
   233	                continue
   234	            p = (base / e["path"]).resolve()
   235	            if not p.is_file():
   236	                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
   237	            elif sha256_file(p) != expected:
   238	                problems.append({"kind": section, "path": e["path"], "problem": "sha256 mismatch",
   239	                                 "expected": expected, "actual": sha256_file(p)})
   240	    return VerifyReport(not problems, checked, problems)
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
     1	"""The one gate function (SPEC 4.2): `authorize`.
     2	
     3	Every action that reaches a real person or a public surface asks `authorize` first, and every refusal is
     4	audited. The function is closed by default: it returns `allowed=True` only when every check below passes
     5	for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.
     6	
     7	Checks, in order (all reasons are collected so a refusal says everything wrong):
     8	  1. envelope: built from the bytes on disk now, never from a digest a caller supplied
     9	  2. registration: this exact digest was registered, and it is the newest version of its target
    10	  3. window: now is inside the envelope window; the caller's destination equals the envelope destination
    11	  4. approval row: gate, target, destination and digest match; status active; not expired
    12	  5. identity: the approver is still an allowlisted human who may decide this gate (people.json re-read)
    13	  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
    14	  7. live carrier: on the live store, consuming always fetches the decision message again from Slack (people.json
    15	     and the verifier are loaded here; a caller cannot inject its own) and requires it to still read
    16	     `approve <digest>` with no later reject or revoke in the thread
    17	  8. integrity: the audit chain verifies and every approvals row cross-checks before anything is authorized
    18	  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
    19	     again right before, so an approval that expired during the live check is refused
    20	"""
    21	from __future__ import annotations
    22	
    23	from dataclasses import dataclass, field
    24	from datetime import datetime, timedelta, timezone
    25	from pathlib import Path
    26	from typing import Callable
    27	
    28	from _lib.data import Store
    29	
    30	from . import carriers, envelope as env_mod
    31	from . import identity, ledger
    32	
    33	Verifier = Callable[[dict, dict], "tuple[bool, str]"]
    34	
    35	
    36	@dataclass
    37	class Decision:
    38	    allowed: bool
    39	    action: str
    40	    reasons: list[str]
    41	    digest: str | None = None
    42	    approval_id: str | None = None
    43	    approver: str | None = None
    44	    envelope: dict | None = None
    45	    changed: list[str] = field(default_factory=list)
    46	    consumed: bool = False
    47	    dry_run: bool = True
    48	
    49	    @property
    50	    def short(self) -> str | None:
    51	        return env_mod.short(self.digest) if self.digest else None
    52	
    53	    def as_dict(self) -> dict:
    54	        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
    55	                "approval_id": self.approval_id, "approver": self.approver, "reasons": self.reasons,
    56	                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}
    57	
    58	
    59	def _dt(s: str) -> datetime:
    60	    return env_mod.parse_ts(s)
    61	
    62	
    63	def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
    64	              rehearsal: bool) -> list[str]:
    65	    """Problems with one approval row for this envelope (empty list = usable)."""
    66	    why: list[str] = []
    67	    aid = apr["id"]
    68	    st = apr.get("status")
    69	    if st != "active":
    70	        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
    71	        why.append(f"approval {aid} is {st}{extra}")
    72	        return why
    73	    if apr.get("decision") != "approve":
    74	        why.append(f"approval {aid} records a {apr.get('decision')!r}, not an approve")
    75	    if not apr.get("expires_at"):
    76	        why.append(f"approval {aid} has no expiry: refusing")
    77	    else:
    78	        try:
    79	            if _dt(apr["expires_at"]) <= now:
    80	                why.append(f"approval {aid} expired at {apr['expires_at']}")
    81	            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
    82	                why.append(f"approval {aid} outlives the envelope window")
    83	        except (ValueError, KeyError):
    84	            why.append(f"approval {aid} has an unreadable expiry")
    85	    if apr["digest"] != d:
    86	        why.append(f"approval {aid} is bound to a different digest")
    87	    if apr["gate"] != env["gate"]:
    88	        why.append(f"approval {aid} is for gate {apr['gate']}, not {env['gate']}")
    89	    if apr.get("target_ref") != env["target_ref"]:
    90	        why.append(f"approval {aid} is for target {apr.get('target_ref')}, not {env['target_ref']}")
    91	    if apr.get("destination") != env["destination"] or apr.get("destination") != destination:
    92	        why.append(f"approval {aid} is for destination {apr.get('destination')!r}, not {destination!r}")
    93	    ok, why_c = identity.carrier_status(people, apr["carrier"])
    94	    if not ok:
    95	        why.append(why_c)
    96	    person = next((p for p in people["people"] if p["id"] == apr["approver"]), None)
    97	    if person is None:
    98	        why.append(f"approver {apr['approver']} is no longer in 05-brand/people.json")
    99	    elif apr["approver"] not in identity.approvers_for(people, env["gate"], env["surface"]):
   100	        why.append(f"approver {apr['approver']} may not decide gate {env['gate']} on surface {env['surface']}")
   101	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   102	    root = ledger.root_id(by_id, apr)
   103	    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
   104	                if r["detail"].get("approval_id") == root), None)
   105	    if rec is None:
   106	        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
   107	    else:
   108	        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
   109	            why.append(f"approval {root} differs from its audit row {rec['id']}")
   110	        if rec["detail"].get("verb") != "approve":
   111	            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
   112	        if rec["detail"].get("expires_at") != apr.get("expires_at"):
   113	            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
   114	        card = ledger.card_for(store, d, rehearsal)
   115	        ev = rec["detail"].get("evidence") or {}
   116	        if card is None:
   117	            why.append("no review card is recorded for this digest")
   118	        elif ev.get("channel") != card["channel"] or ev.get("thread_ts") != card["ts"]:
   119	            why.append("approval evidence is not from this digest's review card thread")
   120	        elif float(ev.get("ts", 0)) <= float(card["ts"]):
   121	            why.append("approval evidence is not later than the review card")
   122	    return why
   123	
   124	
   125	def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
   126	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   127	    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
   128	                if r["detail"].get("approval_id") == ledger.root_id(by_id, usable)), None)
   129	    evidence = dict((rec or {}).get("detail", {}).get("evidence", {}))
   130	    evidence["expect"] = {"verb": "approve", "short": env_mod.short(d)}
   131	    try:
   132	        ok, msg = verifier(people, evidence)
   133	    except Exception as exc:        # any failure to look is a refusal
   134	        ok, msg = False, f"live carrier check failed: {exc}"
   135	    if not ok:
   136	        why.append(f"live carrier check: {msg}")
   137	
   138	
   139	def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
   140	              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
   141	              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
   142	    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.
   143	
   144	    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
   145	    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
   146	    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
   147	    clock_live = now is None
   148	    now = now or ledger.now_utc()
   149	    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
   150	    if not rehearsal:
   151	        people, verifier = None, carriers.live_verifier
   152	        require_live = require_live or consume
   153	    try:
   154	        d = env_mod.digest(envelope)
   155	    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
   156	        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
   157	        with store.writer_lock():
   158	            _audit(store, dec, rehearsal, actor, now)
   159	        return dec
   160	    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
   161	    why = dec.reasons
   162	    try:
   163	        people = people or identity.load(store.root)
   164	    except identity.PeopleError as exc:
   165	        why.append(str(exc))
   166	        with store.writer_lock():
   167	            _audit(store, dec, rehearsal, actor, now)
   168	        return dec
   169	    with store.writer_lock():
   170	        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
   171	        if not ok_chain:
   172	            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
   173	        else:
   174	            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
   175	        reg = ledger.registration_for_digest(store, d, rehearsal)
   176	        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
   177	        if reg is None:
   178	            if latest is not None:
   179	                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
   180	                why.append(f"request differs from the approved version {latest['detail']['short']} "
   181	                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
   182	            else:
   183	                why.append("this request is not registered: run `engine gate register` and get an approval")
   184	        else:
   185	            if env_mod.digest(reg["detail"]["envelope"]) != d:
# cut

Footage in, a review pack out. A person reviews and posts; the engine never does (BRIEF rule 6). Every version is a new
folder: `07-outputs/acceptance-01/dayNN/vN/`. A finished version is never overwritten.

## Commands

    bin/engine cut run --day 01 [--no-model]           v1: ingest, transcribe, choose takes, cut, render, QC, pack
    bin/engine cut revise --day 01 --note "restore the word at 00:12"   v2 from a change request (v1 untouched)
    bin/engine cut replay --day 01 [--version N]       rebuild the EDL from inputs.json, no model call, compare
    bin/engine cut swap-footage <clip> --day 01 --script script.json --consent <ticket>   phone footage in, one command
    bin/engine cut status --day 01                     latest version, manifest check, QC result
    bin/engine cut seeded --day 01                     seeded tests: lost negation, planted secret frame, planted product name
    bin/engine cut recover --day 01                    kill a render mid-job, replay, one canonical file
    bin/engine cut approval-demo --day 01              an approval of v1 fails on v2 (rehearsal gate store)
    bin/engine cut rehearsal --day 01                  build the internal rehearsal footage

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 ingest | ffprobe, ffmpeg, sha256 | `assets/raw/day-NN/source.json`, footage, `script.json` | `ingest.json`, 48 kHz and 16 kHz audio | engine | none (internal) |
| 2 transcribe | whisper-cli large-v3-turbo (says what), CTC forced alignment with open-weights wav2vec2-base-960h through `uv --with torch --with transformers` (says when; CPU, no network after the first model download), 10 ms loudness curve (snap and fallback) | 16 kHz audio, lexicon prompt | word times (cached by source hash) | engine | none |
| 3 takes | `takes.py`; Opus 5.5 high through `claude -p` (score fallback) | words, script lines | take pick and reason per line in `inputs.json` | editor | none |
| 4 edl | `edl.py` | picks, source loudness curve | `edl.json` (cuts in pauses, frame grid) | engine | none |
| 5 render | ffmpeg, HyperFrames 0.9.70 `daily-v1`, loudnorm | edl, footage, brand tokens | `final-9x16.mp4` (published atomically) | engine | none |
| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
| 7 review extras | ffmpeg | final | `proxy-480.mp4`, `cover.png`, `proof-shot.png`, `original-proxy-360.mp4`, `captions.vtt` | engine | none |
| 8 qc | `engine qc run` | final, edl, inputs | `qc.json` | qc-inspector | none |
| 9 pack | templates | everything above | `cut-sheet.md`, `post-checklist.md`, `rights.json`, `judge.json`, `caption-ig.txt`, `caption-tiktok.txt`, `review.html`, `manifest.json` | engine | a person approves on the Slack card |

## Rules

- No take is invented, no word is cut, every cut sits in a pause under -48 dBFS on the 30 fps grid.
- A revision keeps the same take choices unless the note changes them. `inputs.json` stores the choice and the reason.
- Rehearsal footage is internal: the rights line says so, `postable` is false, and the checklist tells a person to turn on the AI label.
# qc

Measures a rendered cut. Every check reads the shipped file: the container is probed, the audio is re-transcribed by a
separate whisper run with no script, frames are sampled and OCR'd. Nothing here changes a video.

## Commands

    bin/engine qc run <pack folder> [--no-write]      all checks, writes qc.json, exit 1 when a required check fails

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 container | ffprobe | final, proxy | 1080x1920, H.264, yuv420p, 30 fps, 20 to 45 s, proxy 4 MB or less | qc-inspector | none |
| 2 cuts | silencedetect, blackdetect, freezedetect, frame diffs | final, edl, words | cut in silence, dead air, black, freeze, repeat, a visible change every 4 s | qc-inspector | none |
| 3 captions | whisper re-transcription, pixel worker | cues, final audio, frames | WER 2% or less, offset median 80 ms or less and p95 200 ms or less, safe zone, contrast, font | qc-inspector | none |
| 4 hook and ending | tesseract on frames | final | hook visible by 0.5 s and held to 1.5 s, first word by 0.4 s, day label, ending question | qc-inspector | none |
| 5 loudness | ffmpeg ebur128 | final | -14 LUFS plus or minus 1, true peak -1 dBTP or lower | qc-inspector | none |
| 6 truth | loudness curve per caption word | cues, hyp, curve | every caption word audible; lost negation is a hard fail | qc-inspector | an editor decides a lost content word |
| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |

## Limits (written into qc.json)

- The offset is measured against word times laid by the same loudness method that timed the captions, so an independent
  onset check sits beside it.
- Contrast uses the 95th-percentile background luminance around the caption box in sampled frames.
- A scan can miss a secret; the human tick stays open until a person closes it.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json, pathlib
r=pathlib.Path(\".\")
for p in [\"assets\",\"assets/renders/day-01/v1\",\"07-outputs/acceptance-01/day01/v1\"]:
 q=r/p
 print(\"PATH\",p,\"resolved\",q.resolve(),\"dev\",q.stat().st_dev)
for ver in [\"v1\",\"v2\"]:
 p=r/\"07-outputs/acceptance-01/day01\"/ver
 q=json.loads((p/\"qc.json\").read_text())
 print(\"\\nQC\",ver,{k:q[k] for k in [\"passed\",\"required\",\"required_passed\",\"warnings\",\"needs_person\",\"loudness\",\"method\"]})
 for c in q[\"checks\"]: print(c[\"id\"],c[\"pass\"],c[\"level\"],c[\"value\"])
 e=json.loads((p/\"edl.json\").read_text()); inp=json.loads((p/\"inputs.json\").read_text())
 print(\"REMOVED\",len(e[\"removed\"]),\"SCRIPT\",json.dumps(inp[\"script\"],indent=1))
 print(\"JSON_RED\",(p/\"redactions.json\").read_text())
 print(\"SIZES\",{f.name:f.stat().st_size for f in p.iterdir() if f.suffix==\".mp4\"})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PATH assets resolved /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets dev 16777232
PATH assets/renders/day-01/v1 resolved /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/renders/day-01/v1 dev 16777232
PATH 07-outputs/acceptance-01/day01/v1 resolved /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1 dev 16777232

QC v1 {'passed': True, 'required': 38, 'required_passed': 38, 'warnings': [], 'needs_person': ['sensitive.human_tick'], 'loudness': {'integrated_lufs': -14.0, 'lra_lu': 1.2, 'true_peak_dbtp': -1.4}, 'method': {'limits': 'contrast uses the 95th-percentile background luminance around the caption box in sampled frames', 'offset': 'cue start against re-timed word start (same method) plus an independent onset check', 'transcriber': 'whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve'}}
container.size True required 1080x1920
container.codec True required h264 yuv420p High
container.fps True required r=30/1 avg=30/1
container.audio True required aac 48000 Hz 1 ch
container.duration True required 21.9
container.bitrate True warn 9001454
container.proxy True required 1694493 bytes, 480x854
container.watermark True required {"major_brand": "isom", "minor_version": "512", "compatible_brands": "isomiso2av
cuts.silence True required 6/6 in silence
cuts.word True required 0 cuts inside a word
cuts.dead_air True required longest 0.07 s
cuts.end_hold True required 1.47
cuts.black True required 0 black runs
cuts.freeze True required 0 freezes
rhythm.visual True required longest still stretch 2.00 s over 72 changes
cuts.repeat True required max segment text similarity 0.42
captions.wer True required 0.00% (0 of 62 words)
captions.offset True required median 7 ms, p95 17 ms over 62 words
captions.onset True required median 4 ms, p95 10 ms over 13 onsets
captions.cues True required 62 cues, 0 zero-length, 0 out of order
captions.last_sentence True required what should we build next
captions.safe_zone True required 21/21 frames inside x[120, 780] y[1000, 1248]
captions.lines True required max 2 rows
captions.contrast True required worst 13.39:1
captions.font True required brand 64 px, tallest one-line text 63 px
hook.words True required 6
hook.visible True required {'0.55': 1.0, '1.0': 1.0, '1.5': 1.0}
hook.first_word True required 0.235
hook.day_label True required e DAY @1
ending.question True required What should we build next?
ending.no_begging True required clean
audio.loudness True required -14.0 LUFS
audio.true_peak True required -1.4 dBTP
audio.lra True info 1.2
truth.negation True required 0 lost
truth.quiet_words True required 0 lost, 0 misheard by the transcript only
rules.promise True required 0 hits
rules.price True required 0 hits
rules.name True required 0 hits
sensitive.hits True required 0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked)
sensitive.jev True warn 8 frames, highest p(secret) 0.25
sensitive.human_tick False human pending
REMOVED 0 SCRIPT {
 "day": 1,
 "ending": {
  "line": "L7",
  "type": "question"
 },
 "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
 "hook": "Nothing works *yet*. We start anyway.",
 "lines": [
  {
   "id": "L1",
   "role": "hook",
   "text": "Nothing works yet. We start anyway."
  },
  {
   "id": "L2",
   "role": "beat",
   "text": "Three friends. One company. We do not have a name yet."
  },
  {
   "id": "L3",
   "role": "beat",
   "text": "We are building it in public, one short video every day."
  },
  {
   "id": "L4",
   "role": "beat",
   "text": "This screen is our engine checking itself."
  },
  {
   "id": "L5",
   "role": "beat",
   "text": "Every line you see is real output from this machine."
  },
  {
   "id": "L6",
   "role": "beat",
   "text": "Today the plan is simple. Run every check, then fix whatever breaks."
  },
  {
   "id": "L7",
   "role": "ending",
   "text": "What should we build next?"
  }
 ],
 "pillar": "story beat",
 "schema": "script-v1",
 "shots": [
  "Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."
 ],
 "title": "Day 1: nothing works yet"
}
JSON_RED {
  "first_pass": {
    "frames": 44,
    "hits": []
  },
  "fps": 2,
  "frames": 44,
  "hits": [],
  "human_tick": null,
  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
  "human_tick_text": "I looked for anything private",
  "jev_frames": 8,
  "jev_note": "8 frames, highest p(secret) 0.25",
  "jev_ok": true,
  "jev_p": {
    "0.0": 0.25,
    "12.0": 0.09,
    "15.0": 0.03,
    "18.0": 0.09,
    "21.0": 0.08,
    "3.0": 0.07,
    "6.0": 0.07,
    "9.0": 0.07
  },
  "masked_hits": 0,
  "masks": [],
  "ocr_frames": 44,
  "pending_masks": [],
  "review": [],
  "schema": "redactions-v1",
  "unmasked_hits": 0,
  "video": "final-9x16.mp4"
}

SIZES {'original-proxy-360.mp4': 3547346, 'final-9x16.mp4': 25157623, 'proxy-480.mp4': 1694493}

QC v2 {'passed': True, 'required': 38, 'required_passed': 38, 'warnings': [], 'needs_person': ['sensitive.human_tick'], 'loudness': {'integrated_lufs': -14.0, 'lra_lu': 1.3, 'true_peak_dbtp': -1.4}, 'method': {'limits': 'contrast uses the 95th-percentile background luminance around the caption box in sampled frames', 'offset': 'cue start against re-timed word start (same method) plus an independent onset check', 'transcriber': 'whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve'}}
container.size True required 1080x1920
container.codec True required h264 yuv420p High
container.fps True required r=30/1 avg=30/1
container.audio True required aac 48000 Hz 1 ch
container.duration True required 21.37
container.bitrate True warn 8872127
container.proxy True required 1621641 bytes, 480x854
container.watermark True required {"major_brand": "isom", "minor_version": "512", "compatible_brands": "isomiso2av
cuts.silence True required 6/6 in silence
cuts.word True required 0 cuts inside a word
cuts.dead_air True required longest 0.07 s
cuts.end_hold True required 1.47
cuts.black True required 0 black runs
cuts.freeze True required 0 freezes
rhythm.visual True required longest still stretch 2.00 s over 70 changes
cuts.repeat True required max segment text similarity 0.42
captions.wer True required 0.00% (0 of 60 words)
captions.offset True required median 5 ms, p95 25 ms over 60 words
captions.onset True required median 7 ms, p95 10 ms over 13 onsets
captions.cues True required 60 cues, 0 zero-length, 0 out of order
captions.last_sentence True required what should we build next
captions.safe_zone True required 20/20 frames inside x[120, 780] y[1000, 1248]
captions.lines True required max 2 rows
captions.contrast True required worst 13.2:1
captions.font True required brand 64 px, tallest one-line text 63 px
hook.words True required 6
hook.visible True required {'0.55': 1.0, '1.0': 1.0, '1.5': 1.0}
hook.first_word True required 0.235
hook.day_label True required e DAY 61
ending.question True required What should we build next?
ending.no_begging True required clean
audio.loudness True required -14.0 LUFS
audio.true_peak True required -1.4 dBTP
audio.lra True info 1.3
truth.negation True required 0 lost
truth.quiet_words True required 0 lost, 0 misheard by the transcript only
rules.promise True required 0 hits
rules.price True required 0 hits
rules.name True required 0 hits
sensitive.hits True required 0 unmasked, 0 masked over 43 frames (43 OCR'd, 8 Jev-checked)
sensitive.jev True warn 8 frames, highest p(secret) 0.22
sensitive.human_tick False human pending
REMOVED 0 SCRIPT {
 "day": 1,
 "ending": {
  "line": "L7",
  "type": "question"
 },
 "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
 "hook": "Nothing works *yet*. We start anyway.",
 "lines": [
  {
   "id": "L1",
   "role": "hook",
   "text": "Nothing works yet. We start anyway."
  },
  {
   "id": "L2",
   "role": "beat",
   "text": "Three friends. One company. We do not have a name yet."
  },
  {
   "id": "L3",
   "role": "beat",
   "text": "We are building it in public, one short video every day."
  },
  {
   "id": "L4",
   "role": "beat",
   "text": "This screen is our engine checking itself."
  },
  {
   "id": "L5",
   "role": "beat",
   "text": "Every line you see is real output from this machine."
  },
  {
   "id": "L6",
   "role": "beat",
   "text": "Today the plan is simple. Run every check, then fix whatever breaks."
  },
  {
   "id": "L7",
   "role": "ending",
   "text": "What should we build next?"
  }
 ],
 "pillar": "story beat",
 "schema": "script-v1",
 "shots": [
  "Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."
 ],
 "title": "Day 1: nothing works yet"
}
JSON_RED {
  "first_pass": {
    "frames": 43,
    "hits": []
  },
  "fps": 2,
  "frames": 43,
  "hits": [],
  "human_tick": null,
  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
  "human_tick_text": "I looked for anything private",
  "jev_frames": 8,
  "jev_note": "8 frames, highest p(secret) 0.22",
  "jev_ok": true,
  "jev_p": {
    "0.0": 0.22,
    "12.0": 0.09,
    "15.0": 0.05,
    "18.0": 0.11,
    "21.0": 0.11,
    "3.0": 0.06,
    "6.0": 0.08,
    "9.0": 0.08
  },
  "masked_hits": 0,
  "masks": [],
  "ocr_frames": 43,
  "pending_masks": [],
  "review": [],
  "schema": "redactions-v1",
  "unmasked_hits": 0,
  "video": "final-9x16.mp4"
}

SIZES {'original-proxy-360.mp4': 3545938, 'final-9x16.mp4': 24198878, 'proxy-480.mp4': 1621641}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'opacity|cues|chunk|fade|autoAlpha|to\\(' 06-templates/motion/word-caption* 06-templates/video/daily-v1/build.py; rg --files 06-templates/motion | rg 'word.caption'; nl -ba 03-pipelines/qc/cli.py; rg -n 'privacy|human_tick|tick-v1|tick-day|redactions' 03-pipelines 08-audit --glob '*.py' --glob '*.json' --glob '*.md'; rg -n 'API_KEY|subprocess|env=' 03-pipelines/cut 03-pipelines/qc --glob '*.py'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/video/daily-v1/build.py:58:        for chunk in iter(lambda: f.read(1 << 20), b""):
06-templates/video/daily-v1/build.py:59:            h.update(chunk)
06-templates/video/daily-v1/build.py:112:def validate_cues(cues, start, dur, label="captions"):
06-templates/video/daily-v1/build.py:113:    """Typed, finite, ordered, positive-duration, non-overlapping cues that sit inside their slot."""
06-templates/video/daily-v1/build.py:116:    if not isinstance(cues, list):
06-templates/video/daily-v1/build.py:118:    for i, c in enumerate(cues):
06-templates/video/daily-v1/build.py:131:            errs.append(f"{where}: starts at {c['s']} before the previous cue at {prev_s} (cues must be in order)")
06-templates/video/daily-v1/build.py:159:def chunk_width_px():
06-templates/video/daily-v1/build.py:161:    m = re.search(r"\.chunk\{[^}]*?width:(\d+)px", t)
06-templates/video/daily-v1/build.py:178:def group_cues(cues, brand, width=None):
06-templates/video/daily-v1/build.py:179:    """Mark the first cue of each chunk with b:true so every chunk fits `max_lines` lines at the caption width.
06-templates/video/daily-v1/build.py:182:    width = (width or chunk_width_px()) * 0.97          # 3% margin for the PIL-versus-browser difference
06-templates/video/daily-v1/build.py:185:    for i, c in enumerate(cues):
06-templates/video/daily-v1/build.py:193:        nxt = cues[i + 1] if i + 1 < len(cues) else None
06-templates/video/daily-v1/build.py:268:        eff = {k: p.get("default") for k, p in props.items() if isinstance(p.get("default"), str) and k != "cues"}
06-templates/video/daily-v1/build.py:269:        eff.update({k: v for k, v in vals.items() if isinstance(v, (str, int, float)) and k != "cues"})
06-templates/video/daily-v1/build.py:279:    errs += validate_cues(caps, None, dur)
06-templates/video/daily-v1/build.py:281:        errs += validate_cues(caps, 0, dur)
06-templates/video/daily-v1/build.py:340:        (out / "assets" / link).symlink_to(target)
06-templates/video/daily-v1/build.py:346:    marked, cap_errs = group_cues(caps, brand) if caps else ([], [])
06-templates/video/daily-v1/build.py:359:            cues = [{**c, "s": round(c["s"] - start, 3), "e": round(c["e"] - start, 3)} for c in marked if start - 1e-6 <= c["s"] < start + d]
06-templates/video/daily-v1/build.py:360:            vals = {"cues": json.dumps(cues)}
06-templates/video/daily-v1/build.py:371:    exit_js = "\n".join(f'main.to("#{sid}", {{ opacity: 0, duration: B.motion.exit_s, ease: B.motion.ease_exit /*exit*/ }}, {end:g} - B.motion.exit_s);' for sid, end in exits)
06-templates/motion/word-caption/block.html:2:<html data-composition-variables='[{"id":"cues","type":"string","label":"Word cues, JSON [{w,s,e}] in seconds","default":"[{\"w\":\"Three\",\"s\":0.0,\"e\":0.35},{\"w\":\"friends.\",\"s\":0.35,\"e\":0.95},{\"w\":\"One\",\"s\":1.2,\"e\":1.45},{\"w\":\"company.\",\"s\":1.45,\"e\":2.05},{\"w\":\"No\",\"s\":2.3,\"e\":2.5},{\"w\":\"name\",\"s\":2.5,\"e\":2.8},{\"w\":\"yet.\",\"s\":2.8,\"e\":3.4}]"}]'>
06-templates/motion/word-caption/block.html:25:.w{display:inline-block;will-change:transform,opacity}
06-templates/motion/word-caption/block.html:28:#root .chunk{position:absolute;left:0;bottom:0;width:660px;font-family:var(--font-body);font-weight:var(--cap-weight);font-size:var(--cap-size);line-height:var(--cap-lh);color:var(--white);text-shadow:0 2px 18px rgba(0,0,0,.8)}
06-templates/motion/word-caption/block.html:29:#root .chunk .cw{display:inline-block;color:var(--white)}
06-templates/motion/word-caption/block.html:60:    /* arrival: long-tail ease-out, small rise, opacity from 0, never from scale 0 */
06-templates/motion/word-caption/block.html:64:        { opacity: 0, y: o.y === undefined ? B.motion.enter_distance_px : o.y, scale: o.scale === undefined ? B.motion.start_scale : o.scale },
06-templates/motion/word-caption/block.html:65:        { opacity: 1, y: 0, scale: 1, duration: o.d || B.motion.enter_s, ease: o.ease || B.motion.ease_arrive, stagger: o.stagger === undefined ? 0 : o.stagger },
06-templates/motion/word-caption/block.html:72:        { opacity: o.from === undefined ? 0.4 : o.from, y: o.y === undefined ? B.motion.enter_distance_px : o.y, filter: "blur(" + (o.blur || 14) + "px)" },
06-templates/motion/word-caption/block.html:73:        { opacity: 1, y: 0, filter: "blur(0px)", duration: o.d || B.motion.enter_s, ease: o.ease || B.motion.ease_arrive, stagger: o.stagger || 0 },
06-templates/motion/word-caption/block.html:79:      tl.to(targets, { opacity: 0, y: o.y === undefined ? -B.motion.enter_distance_px * 0.5 : o.y, duration: o.d || B.motion.exit_s, ease: B.motion.ease_exit /*exit*/, stagger: o.stagger || 0 }, at);
06-templates/motion/word-caption/block.html:90:const P = MB.params({ cues: "[]" });
06-templates/motion/word-caption/block.html:91:const cues = typeof P.cues === "string" ? JSON.parse(P.cues) : P.cues;
06-templates/motion/word-caption/block.html:92:/* group into chunks. daily-v1 build.py measures the text and marks each chunk's first cue with b:true so a chunk always fits two lines;
06-templates/motion/word-caption/block.html:94:const chunks = [];
06-templates/motion/word-caption/block.html:96:const marked = cues.some((c) => c.b === true);
06-templates/motion/word-caption/block.html:97:cues.forEach((c, i) => {
06-templates/motion/word-caption/block.html:99:  const next = cues[i + 1];
06-templates/motion/word-caption/block.html:101:  if (end) { chunks.push(cur); cur = []; }
06-templates/motion/word-caption/block.html:107:chunks.forEach((ch, ci) => {
06-templates/motion/word-caption/block.html:109:  el.className = "chunk";
06-templates/motion/word-caption/block.html:123:    tl.to(w, { color: BRAND.color.accent, duration: 0.12, ease: BRAND.motion.ease_draw }, ch[i].s);
06-templates/motion/word-caption/block.html:124:    if (i < ws.length - 1) tl.to(w, { color: BRAND.color.white, duration: 0.2, ease: BRAND.motion.ease_draw }, ch[i + 1].s);
06-templates/motion/word-caption/block.html:126:  const nextStart = chunks[ci + 1] ? chunks[ci + 1][0].s - GAP : null;
06-templates/motion/word-caption/block.html:127:  if (nextStart !== null) tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, Math.max(t1, nextStart - 0.14));
06-templates/motion/word-caption/params.schema.json:5:  "description": "Speech captions in chunks of 4 words or fewer; the spoken word turns accent. Cues come from the transcript.",
06-templates/motion/word-caption/params.schema.json:8:    "cues": {
06-templates/motion/word-caption/params.schema.json:10:      "title": "Word cues, JSON [{w,s,e}] in seconds, s and e slot-local; optional b:true starts a new chunk (the daily-v1 builder sets it from measured text width)",
06-templates/motion/word-caption/reference.json:3:  "purpose": "Speech captions in chunks of 4 words or fewer; the spoken word turns accent. Cues come from the transcript.",
06-templates/motion/word-caption/block.html
06-templates/motion/word-caption/frame-050.png
06-templates/motion/word-caption/params.schema.json
06-templates/motion/word-caption/frame-025.png
06-templates/motion/word-caption/reference.json
06-templates/motion/word-caption/frame-000.png
06-templates/motion/word-caption/frame-075.png
06-templates/motion/word-caption/frame-100.png
     1	"""engine qc: measure a rendered cut and write qc.json."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from pathlib import Path
     6	
     7	SUMMARY = "QC of a rendered cut: container, cuts, captions, hook, loudness, truth, nine rules, sensitive scan"
     8	
     9	
    10	def cmd_run(a) -> int:
    11	    from qc import runner
    12	    pack = Path(a.pack).resolve()
    13	    if not (pack / "final-9x16.mp4").exists():
    14	        print(f"qc: no final-9x16.mp4 in {pack}")
    15	        return 2
    16	    work = pack.parents[3] / "assets" / "renders" / "qc" / f"{pack.parent.name}-{pack.name}"
    17	    doc = runner.qc_pack(pack, work, write=not a.no_write)
    18	    print(runner.render_text(doc))
    19	    if a.json:
    20	        print(json.dumps({k: v for k, v in doc.items() if k not in ("final_words", "caption_frames")}, indent=2, sort_keys=True))
    21	    return 0 if doc["passed"] else 1
    22	
    23	
    24	def register(parser) -> None:
    25	    sub = parser.add_subparsers(dest="qc_cmd", metavar="<qc command>")
    26	    p = sub.add_parser("run", help="run every check on a pack folder and write qc.json")
    27	    p.add_argument("pack")
    28	    p.add_argument("--no-write", action="store_true")
    29	    p.add_argument("--json", action="store_true")
    30	    p.set_defaults(func=cmd_run)
08-audit/reviews/P06-brief.md:23:- D6 (4): quiet-word check compares original and post-cut transcripts, every lost content word has an editor decision, seeded lost negation caught; every line traces to day log; sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and planted secret frame caught; redactions.json exists and a human ticks "I looked for anything private" (HUMAN item, must stay open; a model must not be able to write it). Rules 1-9 pass.
08-audit/reviews/P06-brief.md:28:- v1 and v2 both QC 38/38; only sensitive.human_tick needs a person. 90 s reviewer test has not been run (human item).
08-audit/reviews/P06-brief.md:38:2. Gate safety: no publish path (no post, upload, publish call or scope anywhere in cut/ or qc/); approvals bound to exact bytes (video, cover, caption hashes) and an old approval fails on a new version; the human tick (redactions.json, privacy tick) cannot be written by a model or by any pipeline code; no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env); no secrets in manifests, logs, argv records, inputs.json, review.html or the committed outputs (including the planted secret fixtures: are they safe to commit); rehearsal footage clearly marked not postable in rights.json and every shipped file; approval-demo uses a throwaway store and does not touch the real gate ledger; commit of 61 MB of mp4s via the .gitignore exception: judge if that is acceptable or should be avoided.
08-audit/reviews/P06-sol.md:123:- D6 (4): quiet-word check compares original and post-cut transcripts, every lost content word has an editor decision, seeded lost negation caught; every line traces to day log; sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and planted secret frame caught; redactions.json exists and a human ticks "I looked for anything private" (HUMAN item, must stay open; a model must not be able to write it). Rules 1-9 pass.
08-audit/reviews/P06-sol.md:128:- v1 and v2 both QC 38/38; only sensitive.human_tick needs a person. 90 s reviewer test has not been run (human item).
08-audit/reviews/P06-sol.md:138:2. Gate safety: no publish path (no post, upload, publish call or scope anywhere in cut/ or qc/); approvals bound to exact bytes (video, cover, caption hashes) and an old approval fails on a new version; the human tick (redactions.json, privacy tick) cannot be written by a model or by any pipeline code; no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env); no secrets in manifests, logs, argv records, inputs.json, review.html or the committed outputs (including the planted secret fixtures: are they safe to commit); rehearsal footage clearly marked not postable in rights.json and every shipped file; approval-demo uses a throwaway store and does not touch the real gate ledger; commit of 61 MB of mp4s via the .gitignore exception: judge if that is acceptable or should be avoided.
08-audit/reviews/P06-sol.md:273:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P06-sol.md:565:07-outputs/acceptance-01/day01/v1/redactions.json
08-audit/reviews/P06-sol.md:584:07-outputs/acceptance-01/day01/v2/redactions.json
08-audit/reviews/P06-sol.md:677:    35	PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
08-audit/reviews/P06-sol.md:840:   198	        atomic.atomic_write_json(pack_dir / "redactions.json", red)
08-audit/reviews/P06-sol.md:1057:    85	        L += ["", "The privacy tick is still empty."]
08-audit/reviews/P06-sol.md:1776:   230	9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P06-sol.md:1788:   242	Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P06-sol.md:2118:    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P06-sol.md:2194:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P06-sol.md:2270:| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
08-audit/reviews/P06-sol.md:2299:| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |
08-audit/reviews/P06-sol.md:2358:cannot change the video, tick the privacy box or approve anything.
08-audit/reviews/P06-sol.md:2370:- A human item (privacy tick, 90-second reviewer test, phone footage) stays open until a person closes it.
08-audit/reviews/P06-sol.md:2436:    35	PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
08-audit/reviews/P06-sol.md:2599:   198	        atomic.atomic_write_json(pack_dir / "redactions.json", red)
08-audit/reviews/P06-sol.md:2737:     2	`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
08-audit/reviews/P06-sol.md:2774:    39	    red = json.loads((pack / "redactions.json").read_text())
08-audit/reviews/P06-sol.md:3233:   403	            chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private'", bool(s.get("human_tick")),
08-audit/reviews/P06-sol.md:3234:   404	                "pending" if not s.get("human_tick") else s["human_tick"], "ticked by a person", "HUMAN: a person ticks this on review.html and replies on the card", level="human")]
08-audit/reviews/P06-sol.md:3281:01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P06-sol.md:3285:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P06-sol.md:3291:01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P06-sol.md:3306:     2	`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
08-audit/reviews/P06-sol.md:3343:    39	    red = json.loads((pack / "redactions.json").read_text())
08-audit/reviews/P06-sol.md:3667:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P06-sol.md:3679:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P06-sol.md:4227:The quiet-word check compares captions with the final transcript, but does not account for words removed from the source. I’m tracing whether a removed negation could pass it, along with the versioning and privacy checks.
08-audit/reviews/P06-sol.md:4449:     2	subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
08-audit/reviews/P06-sol.md:4574:   127	    return {"schema": "redactions-v1", "video": video.name, "fps": FPS, "frames": len(frames), "ocr_frames": len(frames),
08-audit/reviews/P06-sol.md:4644:   197	    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
08-audit/reviews/P06-sol.md:4658:   211	    doc["human_tick"] = None
08-audit/reviews/P06-sol.md:4659:   212	    doc["human_tick_text"] = "I looked for anything private"
08-audit/reviews/P06-sol.md:4660:   213	    doc["human_tick_note"] = ("HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. "
08-audit/reviews/P06-sol.md:5076:    85	                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
08-audit/reviews/P06-sol.md:5268:   181	<section id="privacy">
08-audit/reviews/P06-sol.md:5395:   308	// 7 privacy
08-audit/reviews/P06-sol.md:5398:   311	 var doc={schema:"tick-v1",day:D.day,version:D.version,tick:"I looked for anything private",by:$("tickName").value||"",at:new Date().toISOString(),final_sha256:D.final_sha256};
08-audit/reviews/P06-sol.md:5399:   312	 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:"application/json"}));a.download="tick-day"+D.day2+"-v"+D.version+".json";document.body.appendChild(a);a.click();a.remove();$("tickMsg").textContent="Saved. Send it with your reply on the Slack card."};
08-audit/reviews/P06-sol.md:5469:    85	                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
08-audit/reviews/P06-sol.md:5749:/bin/zsh -lc "nl -ba 03-pipelines/cut/seeded.py | sed -n '1,225p'; nl -ba 03-pipelines/cut/cli.py; rg -n 'redactions|human_tick|privacy|qc.json|verify_pack|cover|caption|postable|internal_rehearsal' 03-pipelines/gate 03-pipelines/_lib/manifest.py 03-pipelines/_lib/atomic.py 03-pipelines/_lib/envsafe.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/reviews/P06-sol.md:5953:   203	    red = json.loads((pack / "redactions.json").read_text())
08-audit/reviews/P06-sol.md:6161:     9	    {"id": "D6.human_tick", "what": "A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick).",
08-audit/reviews/P06-sol.md:6162:    10	     "supply": "A tick with the person's name and the date; masks listed in redactions.json are reviewed with it.", "file": "07-outputs/acceptance-01/day01/v2/redactions.json", "status": "open"},
08-audit/reviews/P06-sol.md:6751:   224	        self.assertIsNone(sensitive.finish(first, clean, masks)["human_tick"])
08-audit/reviews/P06-sol.md:7598:| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
08-audit/reviews/P06-sol.md:7627:| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |
08-audit/reviews/P06-sol.md:7657: print(\"JSON_RED\",(p/\"redactions.json\").read_text())
08-audit/reviews/P06-sol.md:7665:QC v1 {'passed': True, 'required': 38, 'required_passed': 38, 'warnings': [], 'needs_person': ['sensitive.human_tick'], 'loudness': {'integrated_lufs': -14.0, 'lra_lu': 1.2, 'true_peak_dbtp': -1.4}, 'method': {'limits': 'contrast uses the 95th-percentile background luminance around the caption box in sampled frames', 'offset': 'cue start against re-timed word start (same method) plus an independent onset check', 'transcriber': 'whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve'}}
08-audit/reviews/P06-sol.md:7707:sensitive.human_tick False human pending
08-audit/reviews/P06-sol.md:7768:  "human_tick": null,
08-audit/reviews/P06-sol.md:7769:  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
08-audit/reviews/P06-sol.md:7770:  "human_tick_text": "I looked for anything private",
08-audit/reviews/P06-sol.md:7789:  "schema": "redactions-v1",
08-audit/reviews/P06-sol.md:7796:QC v2 {'passed': True, 'required': 38, 'required_passed': 38, 'warnings': [], 'needs_person': ['sensitive.human_tick'], 'loudness': {'integrated_lufs': -14.0, 'lra_lu': 1.3, 'true_peak_dbtp': -1.4}, 'method': {'limits': 'contrast uses the 95th-percentile background luminance around the caption box in sampled frames', 'offset': 'cue start against re-timed word start (same method) plus an independent onset check', 'transcriber': 'whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve'}}
08-audit/reviews/P06-sol.md:7838:sensitive.human_tick False human pending
08-audit/reviews/P06-sol.md:7899:  "human_tick": null,
08-audit/reviews/P06-sol.md:7900:  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
08-audit/reviews/P06-sol.md:7901:  "human_tick_text": "I looked for anything private",
08-audit/reviews/P06-sol.md:7920:  "schema": "redactions-v1",
08-audit/reviews/P05-sol.md:268:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P05-sol.md:2162:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P05-sol.md:2174:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P05-sol.md:2504:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P05-sol.md:2580:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P05-sol.md:3677:01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P05-sol.md:6784:08-audit/reviews/P01-sol.md:1334:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P03-sol.md:290:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P03-sol.md:2318:01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P03-sol.md:2369:01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P03-sol.md:9030:trends seen range 2026-11-05T13:07:29Z 2026-11-19T00:42:56Z topic counts Counter({'developer workflow with ai': 1, 'model releases': 1, 'ai search and aeo': 1, 'ai agents in industry': 1, 'indie saas building': 1, 'agent tooling and protocols': 1, 'nvidia leadership after huang': 1, 'seo tactics': 1, 'nvidia leadership shakeup': 1, 'ai video and content': 1, 'ai agents for small business': 1, 'ai usage research': 1, 'claude code privacy': 1, 'datasette releases': 1, 'claude product launches': 1, 'paid search advertising': 1, 'ai chip industry politics': 1, 'ai security risks': 1, 'claude outages': 1, 'ai agent discoveries': 1, 'ai agents reshape web': 1, 'ai tools for marketing': 1, 'ai video games': 1, 'anthropic ipo': 1, 'apple platform updates': 1, 'big tech leadership news': 1, 'building in public': 1, 'chip earnings': 1, 'claude code alternatives': 1, 'claude code enterprise adoption': 1, 'tech lawsuits and regulation': 1, 'ai industry news': 1, 'nadella and nvidia news': 1, 'technical seo': 1, 'claude code security': 1, 'search advertising updates': 1, 'ai cybersecurity threats': 1, 'claude outage': 1, 'founder decisions': 1, 'ai agent income': 1, 'ai agents reshaping web': 1, 'ai content quality': 1, 'claude code adoption': 1, 'wordpress plugin security': 1})
08-audit/reviews/P03-sol.md:9031:signals seen range 2026-11-05T13:07:29Z 2026-11-19T11:00:00Z topic counts Counter({'developer workflow with ai': 29, 'model releases': 14, 'ai search and aeo': 14, 'agent tooling and protocols': 7, 'nvidia leadership after huang': 7, 'datasette releases': 5, 'seo tactics': 5, 'nvidia leadership shakeup': 5, 'ai industry news': 5, 'ai video and content': 4, 'indie saas building': 4, 'ai agents in industry': 4, 'claude product launches': 4, 'paid search advertising': 3, 'ai agents for small business': 2, 'ai usage research': 2, 'ai security risks': 2, 'ai chip industry politics': 2, 'claude code privacy': 2, 'claude outages': 2, 'ai tools for marketing': 1, 'big tech leadership news': 1, 'ai agents reshape web': 1, 'anthropic ipo': 1, 'tech lawsuits and regulation': 1, 'ai video games': 1, 'apple platform updates': 1, 'chip earnings': 1, 'ai agent discoveries': 1, 'building in public': 1, 'claude code enterprise adoption': 1, 'claude code alternatives': 1, 'founder decisions': 1})
08-audit/reviews/P03-sol.md:9140:03-pipelines/judge/cli.py:158:                      "lint": pub["lint"], "redactions": pub["redactions"]}, indent=1))
08-audit/reviews/P03-sol.md:9158:03-pipelines/judge/core.py:254:    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
08-audit/reviews/P03-sol.md:9159:03-pipelines/judge/core.py:257:    redactions = 0
08-audit/reviews/P03-sol.md:9160:03-pipelines/judge/core.py:262:        text, redactions = redact_text(_read_text(src))
08-audit/reviews/P03-sol.md:9162:03-pipelines/judge/core.py:284:                redactions += k
08-audit/reviews/P03-sol.md:9163:03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
08-audit/reviews/P03-sol.md:9166:03-pipelines/judge/core.py:801:                      "redactions": v["redactions"]} for r, v in item_rec.items()},
08-audit/reviews/P03-sol.md:9167:03-pipelines/judge/core.py:814:        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
08-audit/reviews/P03-sol.md:9177:03-pipelines/judge/tests/test_pack_gates.py:46:        self.assertGreater(pub["redactions"], 0)
08-audit/reviews/P02-sol.md:215:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P02-sol.md:1065:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P02-sol.md:1077:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P02-sol.md:1407:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P02-sol.md:1483:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P02-sol.md:1636:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P02-sol.md:2472:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P02-sol.md:5935:   230	9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P02-sol.md:5947:   242	Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P02-sol.md:8273:   123	        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
08-audit/reviews/P07-sol.md:1605:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P07-sol.md:1617:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P07-sol.md:1947:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P07-sol.md:2023:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P07-sol.md:4218:01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P07-sol.md:7307:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P07-sol.md:7319:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P07-sol.md:7379:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P07-sol.md:9003:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P09-sol.md:1599:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P09-sol.md:9148:01-plan/SPEC.md:230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P12-sol.md:1155:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P12-sol.md:1392:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P12-sol.md:3554:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P12-sol.md:7319:01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
03-pipelines/qc/PIPELINE.md:20:| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |
08-audit/reviews/P10-sol.md:3351:   243	    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
08-audit/reviews/P10-sol.md:3354:   246	    redactions = 0
08-audit/reviews/P10-sol.md:3359:   251	        text, redactions = redact_text(_read_text(src))
08-audit/reviews/P10-sol.md:3375:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P10-sol.md:3737:   243	    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
08-audit/reviews/P10-sol.md:3740:   246	    redactions = 0
08-audit/reviews/P10-sol.md:3745:   251	        text, redactions = redact_text(_read_text(src))
08-audit/reviews/P10-sol.md:3767:   273	                redactions += k
08-audit/reviews/P10-sol.md:3782:   288	    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
08-audit/reviews/P10-sol.md:4031:   519	                      "redactions": v["redactions"]} for r, v in item_rec.items()},
08-audit/reviews/P10-sol.md:4042:   530	        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
08-audit/reviews/P10-sol.md:5038:   155	                      "lint": pub["lint"], "redactions": pub["redactions"]}, indent=1))
08-audit/reviews/P10-sol.md:5967:    46	        self.assertGreater(pub["redactions"], 0)
08-audit/reviews/P10-sol.md:6550:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P10-sol.md:7030:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P10-sol.md: WARNING: stopped searching binary file after match (found "\0" byte around offset 633253)
03-pipelines/qc/runner.py:2:`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
03-pipelines/qc/runner.py:39:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/qc/checks.py:403:            chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private'", bool(s.get("human_tick")),
03-pipelines/qc/checks.py:404:                "pending" if not s.get("human_tick") else s["human_tick"], "ticked by a person", "HUMAN: a person ticks this on review.html and replies on the card", level="human")]
08-audit/reviews/P01-sol.md:276:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P01-sol.md:992:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P01-sol.md:1004:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
08-audit/reviews/P01-sol.md:1334:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/reviews/P01-sol.md:1410:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/reviews/P01-sol.md:1995:- As a replacement for a general correctness, privacy, legal, penetration-test, or
08-audit/reviews/P01-sol.md:2905:   123	        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
08-audit/reviews/P01-sol.md:3212:01-plan/SPEC.md:230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P01-sol.md:3364:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P01-sol.md:3703:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
08-audit/reviews/P01-sol.md:7502:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
03-pipelines/_lib/schema.py:123:        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
03-pipelines/script/tests/test_script_pipeline.py:47:                     "viewer_learns": "How three people agree on a plan.", "privacy": "public", "needs_footage": "The whiteboard."} for i in range(1, 11)] \
03-pipelines/script/tests/test_script_pipeline.py:48:                + [{"fact_ids": ["D01"], "pillar": "story", "summary": "A price of $49 a month.", "privacy": "public"}]    # must be rejected
03-pipelines/script/pipeline.py:137:    privacy = str(e.get("privacy", "public")).strip().lower()
03-pipelines/script/pipeline.py:138:    if privacy not in ("public", "internal"):
03-pipelines/script/pipeline.py:139:        return None, f"privacy {privacy!r} is not allowed on a public video"
03-pipelines/script/pipeline.py:147:            "privacy": privacy, "needs_footage": re.sub(r"\s+", " ", str(e.get("needs_footage", ""))).strip()[:260]}, ""
03-pipelines/script/pipeline.py:172:                "evidence_links": links, "human_note": note or None, "actor": g["actor"], "privacy": g["privacy"],
03-pipelines/judge/tests/test_pack_gates.py:46:        self.assertGreater(pub["redactions"], 0)
03-pipelines/judge/cli.py:158:                      "lint": pub["lint"], "redactions": pub["redactions"]}, indent=1))
03-pipelines/cut/sensitive.py:2:subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
03-pipelines/cut/sensitive.py:127:    return {"schema": "redactions-v1", "video": video.name, "fps": FPS, "frames": len(frames), "ocr_frames": len(frames),
03-pipelines/cut/sensitive.py:197:    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
03-pipelines/cut/sensitive.py:211:    doc["human_tick"] = None
03-pipelines/cut/sensitive.py:212:    doc["human_tick_text"] = "I looked for anything private"
03-pipelines/cut/sensitive.py:213:    doc["human_tick_note"] = ("HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. "
03-pipelines/cut/seeded.py:203:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/cut/review.py:85:                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
03-pipelines/cut/rehearsal.py:163:            "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card.",
03-pipelines/judge/core.py:254:    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
03-pipelines/judge/core.py:257:    redactions = 0
03-pipelines/judge/core.py:262:        text, redactions = redact_text(_read_text(src))
03-pipelines/judge/core.py:284:                redactions += k
03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
03-pipelines/judge/core.py:801:                      "redactions": v["redactions"]} for r, v in item_rec.items()},
03-pipelines/judge/core.py:814:        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
03-pipelines/cut/tests/test_core.py:224:        self.assertIsNone(sensitive.finish(first, clean, masks)["human_tick"])
03-pipelines/cut/run.py:35:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
03-pipelines/cut/run.py:198:        atomic.atomic_write_json(pack_dir / "redactions.json", red)
03-pipelines/cut/pack.py:85:        L += ["", "The privacy tick is still empty."]
03-pipelines/cut/PIPELINE.md:27:| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/pack.json:38:  "redactions": 0,
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:6:      "redactions": 0,
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:15:      "redactions": 0,
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:24:      "redactions": 0,
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:33:      "redactions": 0,
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json:42:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/pack.json:33:  "redactions": 18,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json:6:      "redactions": 18,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json:15:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json:24:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json:33:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json:51:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/pack.json:33:  "redactions": 44,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:6:      "redactions": 44,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:15:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:24:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:33:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:17:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:27:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:37:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:47:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json:57:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T121604/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:26:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:36:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:46:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json:56:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T125329-2/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:41:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:58:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:75:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json:92:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:26:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:36:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:46:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json:56:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124412-1/pack.json:23:  "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T112434/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T124550-1/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T125319-2/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T113312/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T130204-3/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T130608-3/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T114445/pack.json:38:  "redactions": 4,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:6:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:15:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T112434/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:23:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:40:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:57:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:74:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json:91:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:23:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:40:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:57:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:74:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json:91:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:7:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:16:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:6:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:15:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json:51:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json:6:      "redactions": 26,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json:15:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json:24:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json:33:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:17:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:27:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:37:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:47:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json:57:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T114445/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:16:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-script-20261119T124550-1/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T112641/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T124550-1/pack.json:38:  "redactions": 4,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T130301-3/pack.json:38:  "redactions": 4,
08-audit/judge-runs/calibration-email-20261119T114445/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T113312/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:6:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:15:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:33:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:42:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json:51:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T130328-3/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T112641/pack.json:38:  "redactions": 4,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:17:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:27:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:37:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:47:      "redactions": 0,
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json:57:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:41:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:58:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:75:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json:92:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T125347-2/pack.json:38:  "redactions": 4,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:16:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json:52:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:7:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:24:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:41:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:58:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:75:      "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json:92:      "redactions": 0,
08-audit/judge-runs/calibration-email-20261119T124550-1/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-video-20261119T125428-2/pack.json:38:  "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:7:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:16:      "redactions": 2,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:25:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:34:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:43:      "redactions": 0,
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json:52:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/pack.json:33:  "redactions": 26,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/pack.json:33:  "redactions": 24,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:6:      "redactions": 24,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:15:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:24:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:33:      "redactions": 0,
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json:42:      "redactions": 0,
03-pipelines/cut/seeded.py:20:import subprocess
03-pipelines/cut/seeded.py:144:    png = _plant_png(sc / "secret-overlay.png", "OPENAI_API_KEY=" + FAKE_KEY, y=760, size=34)
03-pipelines/cut/seeded.py:274:def _child(sc: Path, pack: Path, work: Path, final: Path, root: Path) -> subprocess.Popen:
03-pipelines/cut/seeded.py:277:    return subprocess.Popen(argv, start_new_session=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
03-pipelines/cut/seeded.py:278:                            env=__import__("_lib.envsafe", fromlist=["tool_env"]).tool_env())
03-pipelines/qc/checks.py:15:import subprocess
03-pipelines/qc/checks.py:37:def _run(argv: list[str], timeout: float = 600) -> subprocess.CompletedProcess:
03-pipelines/qc/checks.py:38:    return subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, text=True, timeout=timeout)
03-pipelines/qc/checks.py:100:    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
03-pipelines/qc/checks.py:101:                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
03-pipelines/qc/pixels.py:13:import subprocess
03-pipelines/qc/pixels.py:35:    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
03-pipelines/cut/common.py:1:"""Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
03-pipelines/cut/common.py:16:import subprocess
03-pipelines/cut/common.py:54:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:57:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/cut/common.py:63:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/cut/timing.py:208:    import subprocess
03-pipelines/cut/timing.py:211:    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "torch", "--with", "transformers",
03-pipelines/cut/rehearsal.py:19:import subprocess
03-pipelines/cut/rehearsal.py:58:        p = subprocess.Popen(argv, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
03-pipelines/cut/rehearsal.py:71:    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True)
03-pipelines/cut/rehearsal.py:121:    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(worker), str(spec)],
03-pipelines/cut/rehearsal.py:122:                       capture_output=True, text=True, env=envsafe.tool_env())
03-pipelines/cut/tests/test_core.py:173:        kinds = {k for k, _ in sensitive.line_hits(f"API_KEY={key}")}
03-pipelines/cut/tests/test_core.py:179:        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})
03-pipelines/cut/tests/test_core.py:185:        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=" + dashed)})
03-pipelines/cut/jev.py:9:import subprocess
03-pipelines/cut/jev.py:40:    except (JevUnavailable, ValueError, OSError, subprocess.TimeoutExpired, FileNotFoundError) as exc:
03-pipelines/cut/render.py:13:import subprocess

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 06-templates/motion/word-caption/block.html | sed -n '88,140p'; nl -ba 03-pipelines/cut/rehearsal.py | sed -n '27,85p'; nl -ba 03-pipelines/gate/envelope.py | sed -n '55,150p'; rg -n 'privacy|human_tick|tick-v1|tick-day|redactions' 03-pipelines --glob '*.py' --glob '"'!cut/*'"' --glob '"'!qc/*'"' --glob '"'!**/tests/*'"'; nl -ba 04-agents/roles/editor.md; nl -ba 04-agents/roles/qc-inspector.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    88	})();
    89	/*brand-js:end*/
    90	const P = MB.params({ cues: "[]" });
    91	const cues = typeof P.cues === "string" ? JSON.parse(P.cues) : P.cues;
    92	/* group into chunks. daily-v1 build.py measures the text and marks each chunk's first cue with b:true so a chunk always fits two lines;
    93	   without those marks (the block on its own) the fallback is at most 4 words, a break on a pause over 0.35 s or at a sentence end */
    94	const chunks = [];
    95	let cur = [];
    96	const marked = cues.some((c) => c.b === true);
    97	cues.forEach((c, i) => {
    98	  cur.push(c);
    99	  const next = cues[i + 1];
   100	  const end = !next || (marked ? next.b === true : (cur.length >= 4 || /[.!?]$/.test(c.w) || (next.s - c.e) > 0.35));
   101	  if (end) { chunks.push(cur); cur = []; }
   102	});
   103	const band = document.getElementById("band");
   104	window.__timelines = window.__timelines || {};
   105	const tl = gsap.timeline({ paused: true });
   106	const GAP = 0.06;
   107	chunks.forEach((ch, ci) => {
   108	  const el = document.createElement("div");
   109	  el.className = "chunk";
   110	  const ws = ch.map((c, i) => {
   111	    const s = document.createElement("span");
   112	    s.className = "cw";
   113	    s.textContent = c.w;
   114	    el.appendChild(s);
   115	    if (i < ch.length - 1) el.appendChild(document.createTextNode(" "));
   116	    return s;
   117	  });
   118	  band.appendChild(el);
   119	  const t0 = Math.max(0, ch[0].s - GAP);
   120	  const t1 = ch[ch.length - 1].e;
   121	  MB.focus(tl, el, t0, { y: 24, blur: 10, d: 0.45, from: ci === 0 ? 0.5 : 0 });
   122	  ws.forEach((w, i) => {
   123	    tl.to(w, { color: BRAND.color.accent, duration: 0.12, ease: BRAND.motion.ease_draw }, ch[i].s);
   124	    if (i < ws.length - 1) tl.to(w, { color: BRAND.color.white, duration: 0.2, ease: BRAND.motion.ease_draw }, ch[i + 1].s);
   125	  });
   126	  const nextStart = chunks[ci + 1] ? chunks[ci + 1][0].s - GAP : null;
   127	  if (nextStart !== null) tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, Math.max(t1, nextStart - 0.14));
   128	});
   129	window.__timelines["mb-word-caption"] = tl;
   130	</script>
   131	</template>
   132	</body></html>
    27	
    28	from . import common as cm
    29	from . import rehearsal_script as rs
    30	
    31	CAPTURE_COMMANDS = [
    32	    ["bin/engine", "pipelines", "list"],
    33	    ["bin/engine", "pipelines", "lint"],
    34	    ["bin/engine", "scan", "secrets"],
    35	    ["bin/engine", "doctor"],
    36	    ["git", "log", "--oneline", "-n", "6"],
    37	    ["bin/engine", "assets", "verify"],
    38	    ["bin/engine", "models", "audit"],
    39	    ["bin/engine", "budget", "show"],
    40	]
    41	MIN_SECONDS = 180.0
    42	
    43	
    44	def sanitise(line: str, root: Path) -> str:
    45	    line = line.replace(str(root), "~/marketing-engine").replace(str(Path.home()), "~")
    46	    line = re.sub(r"/Users/[^/\s]+", "~", line)
    47	    line = re.sub(r"zero-suminc\.?", "user", line)
    48	    return line.rstrip("\n")
    49	
    50	
    51	def capture_terminal(root: Path) -> list[dict]:
    52	    """Run the real commands and record every output line with its arrival time (s since the command started)."""
    53	    runs = []
    54	    env = envsafe.tool_env()
    55	    env["PYTHONUNBUFFERED"] = "1"
    56	    for argv in CAPTURE_COMMANDS:
    57	        t0 = time.monotonic()
    58	        p = subprocess.Popen(argv, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    59	        lines = []
    60	        for raw in p.stdout:
    61	            lines.append({"t": round(time.monotonic() - t0, 3), "text": sanitise(raw, root)})
    62	        rc = p.wait()
    63	        runs.append({"cmd": "$ " + " ".join(argv).replace("bin/engine", "engine"), "exit": rc,
    64	                     "wall_s": round(time.monotonic() - t0, 3), "lines": lines})
    65	    return runs
    66	
    67	
    68	def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
    69	    aiff = tmp / (out_wav.stem + ".aiff")
    70	    text = f"[[pbas {part['pbas']}]][[pmod {part['pmod']}]] {part['text']}"
    71	    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True)
    72	    if r.returncode != 0 or not aiff.exists():
    73	        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
    74	    wav16 = tmp / (out_wav.stem + ".raw.wav")
    75	    cm.ffmpeg(["-i", str(aiff), "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(wav16)])
    76	    a, _ = cm.read_wav(wav16)
    77	    # trim the TTS lead-in and tail so part boundaries are the speaker's, not the engine's
    78	    thr = 300
    79	    lo = next((i for i, x in enumerate(a) if abs(x) > thr), 0)
    80	    hi = len(a) - next((i for i, x in enumerate(reversed(a)) if abs(x) > thr), 0)
    81	    a = a[max(0, lo - int(0.02 * cm.SR)):min(len(a), hi + int(0.04 * cm.SR))]
    82	    cur = cm.rms_db(a)
    83	    return cm.gain(a, part["db"] - cur)
    84	
    85	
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
03-pipelines/qc/checks.py:403:            chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private'", bool(s.get("human_tick")),
03-pipelines/qc/checks.py:404:                "pending" if not s.get("human_tick") else s["human_tick"], "ticked by a person", "HUMAN: a person ticks this on review.html and replies on the card", level="human")]
03-pipelines/qc/runner.py:2:`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
03-pipelines/qc/runner.py:39:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/_lib/schema.py:123:        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
03-pipelines/script/pipeline.py:137:    privacy = str(e.get("privacy", "public")).strip().lower()
03-pipelines/script/pipeline.py:138:    if privacy not in ("public", "internal"):
03-pipelines/script/pipeline.py:139:        return None, f"privacy {privacy!r} is not allowed on a public video"
03-pipelines/script/pipeline.py:147:            "privacy": privacy, "needs_footage": re.sub(r"\s+", " ", str(e.get("needs_footage", ""))).strip()[:260]}, ""
03-pipelines/script/pipeline.py:172:                "evidence_links": links, "human_note": note or None, "actor": g["actor"], "privacy": g["privacy"],
03-pipelines/cut/rehearsal.py:163:            "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card.",
03-pipelines/cut/sensitive.py:2:subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
03-pipelines/cut/sensitive.py:127:    return {"schema": "redactions-v1", "video": video.name, "fps": FPS, "frames": len(frames), "ocr_frames": len(frames),
03-pipelines/cut/sensitive.py:197:    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
03-pipelines/cut/sensitive.py:211:    doc["human_tick"] = None
03-pipelines/cut/sensitive.py:212:    doc["human_tick_text"] = "I looked for anything private"
03-pipelines/cut/sensitive.py:213:    doc["human_tick_note"] = ("HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. "
03-pipelines/cut/seeded.py:203:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/cut/run.py:35:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
03-pipelines/cut/run.py:198:        atomic.atomic_write_json(pack_dir / "redactions.json", red)
03-pipelines/cut/pack.py:85:        L += ["", "The privacy tick is still empty."]
03-pipelines/judge/core.py:254:    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
03-pipelines/judge/core.py:257:    redactions = 0
03-pipelines/judge/core.py:262:        text, redactions = redact_text(_read_text(src))
03-pipelines/judge/core.py:284:                redactions += k
03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
03-pipelines/judge/core.py:801:                      "redactions": v["redactions"]} for r, v in item_rec.items()},
03-pipelines/judge/core.py:814:        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
03-pipelines/judge/cli.py:158:                      "lint": pub["lint"], "redactions": pub["redactions"]}, indent=1))
03-pipelines/cut/review.py:85:                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
     1	# Role: editor
     2	
     3	version: editor-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
     4	model: Opus 5.5 high for the take choice only (`claude-opus-5-5`); everything else is code. Fallback: the score in `takes.choose`.
     5	
     6	## Job
     7	
     8	Turn raw footage and a script into a cut: pick the best take of every script line, cut pauses, fillers and false starts,
     9	and make a 9:16 video with captions, a hook and an ending question. Output: the review pack in
    10	`07-outputs/acceptance-01/dayNN/vN/`. Cannot do: post, send, change what a speaker said, add a word that was not spoken,
    11	invent a take, name the product, state a price.
    12	
    13	## Read first
    14	
    15	1. `03-pipelines/cut/PIPELINE.md` (steps and commands) and `05-brand/claims.md` (the nine rules).
    16	2. `assets/raw/day-NN/source.json` and `script.json`. A rehearsal source is not postable.
    17	3. `05-brand/brand.json`, `05-brand/safe-zones.json`: captions stay in the caption band.
    18	
    19	## Hard rules
    20	
    21	- A cut sits only in a pause of the source (both sides under -48 dBFS), on the 30 fps grid. A word is never cut.
    22	- You may choose only among complete takes (`complete: true`). A line with none is reported: "film that line again".
    23	- Never overwrite a version. A change request makes the next version; the old one stays.
    24	- The captions show the script spelling, and every caption word must be audible in the shipped audio (the quiet-word check).
    25	- Every shipped file has a rights line. The footage is never edited in place.
    26	- A person approves every post. The engine ends at a handoff request.
    27	
    28	## Commands (run from the engine root)
    29	
    30	    bin/engine cut run --day 01
    31	    bin/engine cut revise --day 01 --note "restore the word at 00:12"
    32	    bin/engine cut replay --day 01
    33	    bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json --consent <ticket>
    34	
    35	## Method
    36	
    37	1. Ingest and hash the footage. 2. Transcribe (cached). 3. Map takes to script lines. 4. Choose one take a line (model, with
    38	reasons; score fallback). 5. Build the EDL. 6. Render, then scan and mask anything sensitive. 7. Run QC. 8. Read `review.html`
    39	yourself before you hand it on: proof shot, rights line, captions.
    40	
    41	## Report format
    42	
    43	Paths (absolute), `qc.json` result, the take choices and why, anything a person must supply.
     1	# Role: QC inspector
     2	
     3	version: qc-inspector-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
     4	model: none for the checks (code measures the shipped file). Jev (`jev-latest`) reads frames for the sensitive scan.
     5	
     6	## Job
     7	
     8	Measure a rendered cut against the bar and write `qc.json`. The inspector reads the shipped video, never the plan. It
     9	cannot change the video, tick the privacy box or approve anything.
    10	
    11	## Read first
    12	
    13	1. `03-pipelines/qc/PIPELINE.md` (the checks and their limits).
    14	2. `05-brand/claims.md` (nine rules), `05-brand/brand.json` (video block), `05-brand/safe-zones.json`.
    15	
    16	## Hard rules
    17	
    18	- A check passes only on a measurement of the shipped file. If a number cannot be measured, the check fails.
    19	- A threshold is never loosened to make a run green. Fix the cut or report the limit.
    20	- A lost negation is a hard fail. A lost content word needs an editor decision, written in `qc.json`.
    21	- A human item (privacy tick, 90-second reviewer test, phone footage) stays open until a person closes it.
    22	- Run the seeded tests when a check changes: a lost negation, a planted secret frame and a planted product name must be caught.
    23	
    24	## Commands (run from the engine root)
    25	
    26	    bin/engine qc run <pack folder>          # writes qc.json beside the video
    27	    bin/engine cut seeded --day 01           # seeded tests
    28	
    29	## Method
    30	
    31	1. Re-transcribe the shipped audio with no script. 2. Container, cuts, captions, hook and ending, loudness, truth, nine rules,
    32	sensitive scan. 3. Write `qc.json`. 4. List what needs a person.
    33	
    34	## Report format
    35	
    36	The `qc.json` summary (required passed, warnings, needs a person) and the failing check ids with their numbers.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, json, pathlib, re, html, hashlib
sys.path.insert(0,\"03-pipelines\")
from cut import takes, edl, timing
from qc import checks
from cut.tests.test_core import curve,mk_words
script=[{\"id\":\"L1\",\"text\":\"We have a name yet.\"}]
ws=mk_words([(\"we\",1.0,1.2),(\"not\",1.6,1.8),(\"have\",2.2,2.4),(\"a\",2.45,2.55),(\"name\",2.6,2.8),(\"yet\",2.85,3.0)])
ts,_=takes.map_takes(ws,script)
c=takes.candidate(ts[0],-20)
e=edl.build_edl({ts[0][\"id\"]:ts[0]},{\"L1\":ts[0][\"id\"]},[\"L1\"],curve([(w[\"s\"],w[\"e\"]) for w in ws],5.0),5.0)
cues=edl.caption_cues(e)
hyp=[{\"w\":x[\"w\"],\"s\":x[\"s\"],\"e\":x[\"e\"]} for x in cues]
print(\"EXTRA_NEGATION\",{\"complete\":c[\"complete\"],\"removed\":e[\"removed\"],\"final_text\":\" \".join(x[\"w\"] for x in e[\"words\"]),\"truth\":[x[\"pass\"] for x in checks.truth(cues,hyp,[-20.0]*600)[0]]})
print(\"FORGED_TICK\",checks.sensitive({\"unmasked_hits\":0,\"masked_hits\":0,\"frames\":0,\"ocr_frames\":0,\"jev_frames\":0,\"jev_ok\":False,\"human_tick\":{\"by\":\"model\",\"at\":\"now\"}}))
p=pathlib.Path(\"07-outputs/acceptance-01/day01/v2\")
e=json.loads((p/\"edl.json\").read_text())
print(\"FINAL_TEXT\",\" \".join(w[\"w\"] for w in e[\"words\"]))
proj=pathlib.Path(\"assets/renders/day-01/v2/hf/index.html\").read_text()
m=re.search(r\"data-composition-id=\\\"mb-word-caption\\\"["'^>]*data-variable-values='"\\x27(["'^'"\\x27]*)\",proj)
v=json.loads(html.unescape(m.group(1)))
c=json.loads(v[\"cues\"]) if isinstance(v[\"cues\"],str) else v[\"cues\"]
ch=[]
for cu in c:
 if cu.get(\"b\") or not ch:ch.append([])
 ch[-1].append(cu)
for a,b in zip(ch,ch[1:]):
 if 10<a[-1][\"e\"]<15:print(\"CHUNK\",a,\"NEXT\",b,\"arrival_end\",a[0][\"s\"]-.06+.45,\"exit_start\",max(a[-1][\"e\"],b[0][\"s\"]-.20))
for v in [\"v1\",\"v2\"]:
 m=json.loads((p.parent/v/\"manifest.json\").read_text())
 problems=[]
 for k in [\"inputs\",\"outputs\"]:
  for ent in m[k]:
   f=p.parent/v/ent[\"path\"]
   if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()"'!=ent["sha256"]:problems.append(ent["path"])
 print("HASH_VERIFY",v,{"problems":problems,"outputs":len(m["outputs"]),"inputs":len(m["inputs"])})
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 89ms:
EXTRA_NEGATION {'complete': True, 'removed': [{'src_s': 1.333333, 'src_e': 2.066667, 'what': 'not', 'why': 'filler or false start, pause on both sides', 'take': 'L1-t1'}], 'final_text': 'We have a name yet.', 'truth': [True, True]}
FORGED_TICK [{'id': 'sensitive.hits', 'rubric': 'D6', 'name': 'sensitive scan: zero unmasked hits', 'pass': True, 'value': "0 unmasked, 0 masked over 0 frames (0 OCR'd, 0 Jev-checked)", 'limit': '0', 'detail': '', 'level': 'required'}, {'id': 'sensitive.jev', 'rubric': 'D6', 'name': 'Jev image check ran', 'pass': False, 'value': '', 'limit': 'ran', 'detail': '', 'level': 'warn'}, {'id': 'sensitive.human_tick', 'rubric': 'D6', 'name': "person ticked 'I looked for anything private'", 'pass': True, 'value': {'by': 'model', 'at': 'now'}, 'limit': 'ticked by a person', 'detail': 'HUMAN: a person ticks this on review.html and replies on the card', 'level': 'human'}]
FINAL_TEXT Nothing works yet. We start anyway. Three friends. One company. We do not have a name yet. We are building it in public, one video day. This screen is our engine checking itself. Every line you see is real output from this machine. Today the plan is simple. Run every check, then fix whatever breaks. What should we build next?
CHUNK [{'e': 9.659, 's': 9.472, 'w': 'This', 'b': True}, {'e': 9.999, 's': 9.66, 'w': 'screen'}, {'e': 10.139, 's': 10.0, 'w': 'is'}, {'e': 10.26, 's': 10.14, 'w': 'our'}] NEXT [{'e': 10.599, 's': 10.3, 'w': 'engine', 'b': True}, {'e': 11.039, 's': 10.6, 'w': 'checking'}, {'e': 11.479, 's': 11.04, 'w': 'itself.'}] arrival_end 9.861999999999998 exit_start 10.26
CHUNK [{'e': 10.599, 's': 10.3, 'w': 'engine', 'b': True}, {'e': 11.039, 's': 10.6, 'w': 'checking'}, {'e': 11.479, 's': 11.04, 'w': 'itself.'}] NEXT [{'e': 11.962, 's': 11.679, 'w': 'Every', 'b': True}, {'e': 12.202, 's': 11.963, 'w': 'line'}, {'e': 12.362, 's': 12.203, 'w': 'you'}, {'e': 12.483, 's': 12.363, 'w': 'see'}] arrival_end 10.69 exit_start 11.479000000000001
CHUNK [{'e': 11.962, 's': 11.679, 'w': 'Every', 'b': True}, {'e': 12.202, 's': 11.963, 'w': 'line'}, {'e': 12.362, 's': 12.203, 'w': 'you'}, {'e': 12.483, 's': 12.363, 'w': 'see'}] NEXT [{'e': 12.682, 's': 12.583, 'w': 'is', 'b': True}, {'e': 12.982, 's': 12.683, 'w': 'real'}, {'e': 13.362, 's': 12.983, 'w': 'output'}, {'e': 13.483, 's': 13.363, 'w': 'from'}] arrival_end 12.068999999999999 exit_start 12.483
CHUNK [{'e': 12.682, 's': 12.583, 'w': 'is', 'b': True}, {'e': 12.982, 's': 12.683, 'w': 'real'}, {'e': 13.362, 's': 12.983, 'w': 'output'}, {'e': 13.483, 's': 13.363, 'w': 'from'}] NEXT [{'e': 13.682, 's': 13.523, 'w': 'this', 'b': True}, {'e': 14.287, 's': 13.683, 'w': 'machine.'}] arrival_end 12.972999999999999 exit_start 13.483
CHUNK [{'e': 13.682, 's': 13.523, 'w': 'this', 'b': True}, {'e': 14.287, 's': 13.683, 'w': 'machine.'}] NEXT [{'e': 14.816, 's': 14.487, 'w': 'Today', 'b': True}, {'e': 14.946, 's': 14.817, 'w': 'the'}, {'e': 15.236, 's': 14.947, 'w': 'plan'}, {'e': 15.357, 's': 15.237, 'w': 'is'}] arrival_end 13.912999999999998 exit_start 14.287
HASH_VERIFY v1 {'problems': [], 'outputs': 17, 'inputs': 2}
HASH_VERIFY v2 {'problems': [], 'outputs': 17, 'inputs': 2}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib,sys
sys.path.insert(0,\"03-pipelines\")
from cut import takes,edl
p=pathlib.Path(\"07-outputs/acceptance-01/day01/v2\")
i=json.loads((p/\"inputs.json\").read_text()); e=json.loads((p/\"edl.json\").read_text())
t,_=takes.map_takes(i[\"transcript\"],i[\"script\"][\"lines\"])
for x in t:
 if x[\"id\"]==i[\"picks\"][\"L3\"][\"pick\"]:
  print(\"V2_CHOSEN\",takes.candidate(x,-20),x[\"align\"])
for c in e[\"cuts\"]:
 print(\"CUT\",c[\"out_t\"],\"before\",c[\"src_before\"],\"after\",c[\"src_after\"],\"gap\",round(c[\"src_after\"]-c[\"src_before\"],2))
print(\"CMDRUN_CHILD_ENV\",__import__(\"ast\").dump(__import__(\"ast\").parse(pathlib.Path(\"03-pipelines/cut/timing.py\").read_text()).body[-1],include_attributes=False)[:0])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
V2_CHOSEN {'id': 'L3-t2', 'line': 'L3', 's': 85.721, 'e': 88.348, 'complete': False, 'coverage': 0.818, 'subs': 0, 'unheard': 2, 'fillers': 0, 'extra': 0, 'cuttable': True, 'mean_p': 0.0, 'rms_db': -20, 'score': 2.654, 'heard': 'We are building it in public, one video day.'} {'items': [{'i': 0, 'script': 'We', 'kind': 'equal', 'h': 0}, {'i': 1, 'script': 'are', 'kind': 'equal', 'h': 1}, {'i': 2, 'script': 'building', 'kind': 'equal', 'h': 2}, {'i': 3, 'script': 'it', 'kind': 'equal', 'h': 3}, {'i': 4, 'script': 'in', 'kind': 'equal', 'h': 4}, {'i': 5, 'script': 'public,', 'kind': 'equal', 'h': 5}, {'i': 6, 'script': 'one', 'kind': 'equal', 'h': 6}, {'i': 7, 'script': 'short', 'kind': 'unheard', 'h': None}, {'i': 8, 'script': 'video', 'kind': 'equal', 'h': 7}, {'i': 9, 'script': 'every', 'kind': 'unheard', 'h': None}, {'i': 10, 'script': 'day.', 'kind': 'equal', 'h': 8}], 'extra': [], 'fillers': [], 'other_extra': [], 'coverage': 0.818, 'subs': 0, 'unheard': 2}
CUT 2.466667 before 28.1 after 59.7 gap 31.6
CUT 6.5 before 63.733333 after 85.6 gap 21.87
CUT 9.366667 before 88.466667 after 126.666667 gap 38.2
CUT 11.566667 before 128.866667 after 147.433333 gap 18.57
CUT 14.366667 before 150.233333 after 181.9 gap 31.67
CUT 18.533334 before 186.066667 after 196.233333 gap 10.17
CMDRUN_CHILD_ENV 

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'font|caption|contrast' 05-brand/brand.json; nl -ba 03-pipelines/_lib/models.py | sed -n '195,300p'; rg -n 'caption-ig|caption-tiktok|evidence_ref|DAY 61|day_label|contrast|safe_zone|first.frame|first_frame' 07-outputs/acceptance-01/day01/v2/qc.json 07-outputs/acceptance-01/day01/v2/inputs.json; rg --files 07-outputs/daily; cat 01-plan/WORKLIST.json | python3 -B -c 'import json,sys; d=json.load(sys.stdin); print(json.dumps(d,indent=2)[:1000])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
13:    "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
31:      "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
32:      "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
34:      "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
38:      "file": "assets/fonts/Inter.woff2",
44:      "file": "assets/fonts/RobotoMono.woff2",
48:    "caption": {
60:  "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
   195	                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
   196	    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
   197	                     note="ChatGPT/Codex OAuth; stdin is the prompt, never a bare terminal",
   198	                     flags=FLAGS_CODEX, codex_config=True),
   199	    "agy": Backend("agy", "agy", "agy-cli", "gemini-4-carbon-high", _agy, note="Antigravity subscription",
   200	                   flags=FLAGS_NONE),
   201	    "grok": Backend("grok", "grok-subscription", "grok-subscription", "grok-4.7", _grok,
   202	                    note="SuperGrok subscription wrapper", flags=FLAGS_NONE),
   203	    "deepseek": Backend("deepseek", "codex-deepseek", "api.deepseek.com", "deepseek-flash", _deepseek,
   204	                        keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
   205	                        metered=True, flags={"--sandbox": (1, frozenset({"read-only"}))}),
   206	}
   207	
   208	
   209	@dataclass
   210	class ModelResult:
   211	    ok: bool
   212	    text: str
   213	    backend: str
   214	    model: str
   215	    host: str
   216	    exit_code: int | None
   217	    duration_s: float
   218	    run_id: str
   219	    error: str | None = None
   220	    row_id: str | None = None
   221	    env_report: dict = field(default_factory=dict)
   222	
   223	
   224	Runner = Callable[[list[str], str, dict, float], tuple[int, str, str]]
   225	
   226	
   227	def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
   228	    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
   229	                       check=False)
   230	    return p.returncode, p.stdout, p.stderr
   231	
   232	
   233	def _secret_values(child_env: dict) -> list[str]:
   234	    """Values of credential-looking variables in a child environment: scrubbed from logged errors."""
   235	    vals = []
   236	    for k, v in child_env.items():
   237	        if envsafe.is_secret_name(k) and isinstance(v, str) and len(v) >= 6:
   238	            vals.append(v)
   239	    return vals
   240	
   241	
   242	def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
   243	                   model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
   244	    """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
   245	    from . import budget
   246	    if spend_usd is None or spend_usd <= 0:
   247	        raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
   248	                               "spend is checked against 02-stack/budget.json and recorded first")
   249	    try:
   250	        budget.record("deepseek", "usd", float(spend_usd), purpose=f"{pipeline}:{step}", model=model,
   251	                      run_id=run_id, approved_ref=approved_ref, rehearsal=rehearsal, store=store,
   252	                      idempotency_key=f"{run_id}:{step}:spend")
   253	    except budget.SpendRefused as exc:
   254	        raise ModelPolicyError(f"spend refused: {exc}") from None
   255	
   256	
   257	def call_model(backend: str, prompt: str, *, model: str | None = None, pipeline: str = "adapter",
   258	               step: str = "call", timeout: float = 300.0, rehearsal: bool = False,
   259	               store: Store | None = None, extra_args: list[str] | None = None,
   260	               handle: runlog.RunHandle | None = None, runner: Runner | None = None,
   261	               parent_env: dict | None = None, spend_usd: float | None = None,
   262	               approved_ref: str | None = None) -> ModelResult:
   263	    """Run one model call and log it. Raises ModelPolicyError before anything runs when policy refuses."""
   264	    be = BACKENDS.get(backend)
   265	    if be is None:
   266	        raise ModelPolicyError(f"unknown backend {backend!r}; known: {sorted(BACKENDS)}")
   267	    model = model or be.default_model
   268	    assert_model_ok(model)
   269	    extra = check_extra_args(be, list(extra_args or []))
   270	    assert_host_ok(be.host)
   271	    if runner is None and shutil.which(be.exe) is None:
   272	        raise ModelPolicyError(f"{be.exe} is not installed or not on PATH")
   273	    argv = be.build(model, extra)
   274	    child, env_report = clean_env(parent_env, keep=be.keep_env)
   275	    if env_report["billed_keys_present"]:
   276	        raise ModelPolicyError("a billed API key survived env cleaning; refusing to run")
   277	    hosts = [be.host, *env_report.get("endpoint_hosts", [])]
   278	    if be.codex_config:
   279	        why, cfg_hosts = codex_endpoint_problem(child)
   280	        if why:
   281	            raise ModelPolicyError(why)
   282	        hosts += cfg_hosts
   283	    for h_ in hosts:
   284	        assert_host_ok(h_)
   285	    store = store or default_store()
   286	    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
   287	    if be.metered:
   288	        _reserve_spend(be.name, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
   289	                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
   290	    own = handle is None
   291	    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
   292	    t0 = time.monotonic()
   293	    err: str | None = None
   294	    rc: int | None = None
   295	    out = ""
   296	    secrets_ = _secret_values(child)
   297	    try:
   298	        rc, out, serr = (runner or _subprocess_runner)(argv, prompt, child, timeout)
   299	        if rc != 0:
   300	            err = f"exit {rc}: " + secrets_scan.redact(serr.strip(), secrets=secrets_, prompt=prompt)[-300:]
07-outputs/acceptance-01/day01/v2/inputs.json:99:    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
07-outputs/acceptance-01/day01/v2/qc.json:11:      "contrast": 19.53,
07-outputs/acceptance-01/day01/v2/qc.json:24:      "contrast": 19.23,
07-outputs/acceptance-01/day01/v2/qc.json:37:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:50:      "contrast": 20.03,
07-outputs/acceptance-01/day01/v2/qc.json:63:      "contrast": 20.26,
07-outputs/acceptance-01/day01/v2/qc.json:76:      "contrast": 20.5,
07-outputs/acceptance-01/day01/v2/qc.json:89:      "contrast": 20.26,
07-outputs/acceptance-01/day01/v2/qc.json:102:      "contrast": 13.2,
07-outputs/acceptance-01/day01/v2/qc.json:115:      "contrast": 20.26,
07-outputs/acceptance-01/day01/v2/qc.json:128:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:141:      "contrast": 20.03,
07-outputs/acceptance-01/day01/v2/qc.json:154:      "contrast": 20.38,
07-outputs/acceptance-01/day01/v2/qc.json:167:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:180:      "contrast": 19.8,
07-outputs/acceptance-01/day01/v2/qc.json:193:      "contrast": 20.5,
07-outputs/acceptance-01/day01/v2/qc.json:206:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:219:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:232:      "contrast": 19.91,
07-outputs/acceptance-01/day01/v2/qc.json:245:      "contrast": 18.42,
07-outputs/acceptance-01/day01/v2/qc.json:258:      "contrast": 18.42,
07-outputs/acceptance-01/day01/v2/qc.json:478:      "id": "captions.safe_zone",
07-outputs/acceptance-01/day01/v2/qc.json:498:      "id": "captions.contrast",
07-outputs/acceptance-01/day01/v2/qc.json:552:      "id": "hook.day_label",
07-outputs/acceptance-01/day01/v2/qc.json:558:      "value": "e DAY 61"
07-outputs/acceptance-01/day01/v2/qc.json:1060:    "limits": "contrast uses the 95th-percentile background luminance around the caption box in sampled frames",
rg: 07-outputs/daily: IO error for operation on 07-outputs/daily: No such file or directory (os error 2)
[
  {
    "id": "P01",
    "title": "Core runtime, data model and doctor",
    "goal": "Build the engine skeleton: the single `bin/engine` CLI that discovers subcommands from `03-pipelines/*/cli.py`, the shared library (model adapter with host allow-list, manifest writer, rights line, hashing, atomic writes, run log), the JSONL data model with all SPEC 3.5 tables, the one-writer lock with idempotency and torn-record quarantine, the rebuildable SQLite, `engine doctor`, the pinned stack files and the root README, .gitignore and asset index. Land the CLI skeleton and schema first (about two hours) because other packages build on them.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/bin/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/_lib/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/doctor/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/da

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib,sys,math
sys.path.insert(0,\"03-pipelines\")
from cut import run
from qc import checks
p=pathlib.Path(\"07-outputs/acceptance-01/day01\")
a=[]
for v in [\"v1\",\"v2\"]:
 print(\"PACK_VERIFY\",v,run.verify_pack(p/v))
 q=json.loads((p/v/\"qc.json\").read_text())
 worst=max(q[\"caption_frames\"],key=lambda f:f.get(\"bg_lum_p95\") or 0)
 rgb=[132/255,125/255,1]
 lin=[x/12.92 if x<=0.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
 lum=sum(x*y for x,y in zip(lin,[.2126,.7152,.0722]))
 print(\"ACCENT_CONTRAST\",v,{\"lum\":lum,\"worst_frame\":worst,\"actual_accent_contrast\":(lum+.05)/(worst[\"bg_lum_p95\"]+.05)})
# The day label pattern matches an incorrect literal day even without OCR ambiguity.
import re
print(\"DAY01 accepts DAY61\",bool(re.search(r\"day\\s*[:.]?\\s*[0oOQ@6]{0,2}\"+str(1)+r\"\\b\",\"DAY 61\",re.I)))
print(\"SENSITIVE_WARN_ONLY\",checks.summarize(checks.sensitive({\"unmasked_hits\":0,\"masked_hits\":0,\"frames\":0,\"ocr_frames\":0,\"jev_frames\":0,\"jev_ok\":False})))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 69ms:
PACK_VERIFY v1 {'ok': True, 'checked': 19, 'problems': [], 'missing': []}
ACCENT_CONTRAST v1 {'lum': 0.2679276465826313, 'worst_frame': {'bbox': [122, 1146, 659, 1209], 'bg_lum_p95': 0.0284, 'contrast': 13.39, 'rows': 1, 't': 7.37, 'text_px': 10648}, 'actual_accent_contrast': 4.055199573758053}
PACK_VERIFY v2 {'ok': True, 'checked': 19, 'problems': [], 'missing': []}
ACCENT_CONTRAST v2 {'lum': 0.2679276465826313, 'worst_frame': {'bbox': [122, 1146, 659, 1209], 'bg_lum_p95': 0.0296, 'contrast': 13.2, 'rows': 1, 't': 7.37, 'text_px': 10642}, 'actual_accent_contrast': 3.9940659118421014}
DAY01 accepts DAY61 True
SENSITIVE_WARN_ONLY {'passed': True, 'required': 1, 'required_passed': 1, 'warnings': ['sensitive.jev'], 'needs_person': ['sensitive.human_tick']}

codex
I reproduced two bypasses with pure functions: the editor can remove an extra spoken “not” and pass both truth checks, and a model-supplied JSON value can satisfy the privacy tick. Both saved manifests verify, so their hashes alone do not establish those checks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 06-templates/video/daily-v1/build.py | sed -n '172,200p'; nl -ba 07-outputs/acceptance-01/day01/v2/inputs.json | sed -n '1,110p'; nl -ba 07-outputs/acceptance-01/day01/v2/qc.json | sed -n '270,315p'; nl -ba 07-outputs/acceptance-01/day01/v2/qc.json | sed -n '1050,1150p'; nl -ba 03-pipelines/cut/draw_worker.py | sed -n '75,120p'; cat .mise.toml ../.mise.toml 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
   172	            lines, cur = lines + 1, wl
   173	        else:
   174	            cur = wl if not cur else cur + space + wl
   175	    return lines
   176	
   177	
   178	def group_cues(cues, brand, width=None):
   179	    """Mark the first cue of each chunk with b:true so every chunk fits `max_lines` lines at the caption width.
   180	    Same break rules as the block (4 words, sentence end, pause over 0.35 s) plus the measured width rule."""
   181	    font = caption_font(brand)
   182	    width = (width or chunk_width_px()) * 0.97          # 3% margin for the PIL-versus-browser difference
   183	    max_lines = brand["type"]["caption"]["max_lines"]
   184	    errs, out, cur = [], [], []
   185	    for i, c in enumerate(cues):
   186	        if line_count([c["w"]], font, width) > 1 or font.getlength(c["w"]) > width:
   187	            errs.append(f"captions[{i}]: the word {c['w']!r} is {font.getlength(c['w']):.0f} px wide, wider than the {width:.0f} px caption box; split or rewrite it")
   188	            continue
   189	        if cur and line_count([x["w"] for x in cur] + [c["w"]], font, width) > max_lines:
   190	            out.append(cur)
   191	            cur = []
   192	        cur.append(c)
   193	        nxt = cues[i + 1] if i + 1 < len(cues) else None
   194	        if nxt is None or len(cur) >= 4 or re.search(r"[.!?]$", c["w"]) or (nxt["s"] - c["e"]) > 0.35:
   195	            out.append(cur)
   196	            cur = []
   197	    if cur:
   198	        out.append(cur)
   199	    marked = []
   200	    for ch in out:
     1	{
     2	  "ai_generated": true,
     3	  "day": 1,
     4	  "hook": "Nothing works *yet*. We start anyway.",
     5	  "note": "use L3-t2",
     6	  "overrides": {
     7	    "picks": {
     8	      "L3": "L3-t2"
     9	    },
    10	    "restore_src": [],
    11	    "restored": []
    12	  },
    13	  "picks": {
    14	    "L1": {
    15	      "candidates": [
    16	        "L1-t1",
    17	        "L1-t2"
    18	      ],
    19	      "pick": "L1-t2",
    20	      "reason": "Complete read with no filler to cut and slightly higher level than t1.",
    21	      "score_pick": "L1-t2",
    22	      "source": "model"
    23	    },
    24	    "L2": {
    25	      "candidates": [
    26	        "L2-t1",
    27	        "L2-t2",
    28	        "L2-t3"
    29	      ],
    30	      "pick": "L2-t3",
    31	      "reason": "Clean, complete read with no repairs; ties t1 on every metric, so I picked the later, more settled take.",
    32	      "score_pick": "L2-t1",
    33	      "source": "model"
    34	    },
    35	    "L3": {
    36	      "candidates": [
    37	        "L3-t1",
    38	        "L3-t2",
    39	        "L3-t3"
    40	      ],
    41	      "pick": "L3-t2",
    42	      "reason": "asked for in the note: use L3-t2",
    43	      "source": "change request"
    44	    },
    45	    "L4": {
    46	      "candidates": [
    47	        "L4-t1",
    48	        "L4-t2",
    49	        "L4-t3"
    50	      ],
    51	      "pick": "L4-t3",
    52	      "reason": "Clean and complete; ties t2, so I picked the later take, and t1 has a stumble that cannot be cut.",
    53	      "score_pick": "L4-t2",
    54	      "source": "model"
    55	    },
    56	    "L5": {
    57	      "candidates": [
    58	        "L5-t1",
    59	        "L5-t2",
    60	        "L5-t3"
    61	      ],
    62	      "pick": "L5-t3",
    63	      "reason": "Clean, complete read; ties t1, so I picked the later take, and t2 repeats a phrase that cannot be cut.",
    64	      "score_pick": "L5-t1",
    65	      "source": "model"
    66	    },
    67	    "L6": {
    68	      "candidates": [
    69	        "L6-t1",
    70	        "L6-t2",
    71	        "L6-t3"
    72	      ],
    73	      "pick": "L6-t3",
    74	      "reason": "Full clean read with no repairs; ties t1, so I picked the later take, and t2 breaks off.",
    75	      "score_pick": "L6-t1",
    76	      "source": "model"
    77	    },
    78	    "L7": {
    79	      "candidates": [
    80	        "L7-t1",
    81	        "L7-t2",
    82	        "L7-t3"
    83	      ],
    84	      "pick": "L7-t2",
    85	      "reason": "Clean, complete read; ties t1, so I picked the later take, and t3 has extra words after the line.",
    86	      "score_pick": "L7-t1",
    87	      "source": "model"
    88	    },
    89	    "_note": "model answered"
    90	  },
    91	  "question": "What should we build next?",
    92	  "schema": "cut-inputs-v1",
    93	  "script": {
    94	    "day": 1,
    95	    "ending": {
    96	      "line": "L7",
    97	      "type": "question"
    98	    },
    99	    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
   100	    "hook": "Nothing works *yet*. We start anyway.",
   101	    "lines": [
   102	      {
   103	        "id": "L1",
   104	        "role": "hook",
   105	        "text": "Nothing works yet. We start anyway."
   106	      },
   107	      {
   108	        "id": "L2",
   109	        "role": "beat",
   110	        "text": "Three friends. One company. We do not have a name yet."
   270	      "limit": "1080x1920",
   271	      "name": "1080x1920, square pixels",
   272	      "pass": true,
   273	      "rubric": "D1",
   274	      "value": "1080x1920"
   275	    },
   276	    {
   277	      "detail": "",
   278	      "id": "container.codec",
   279	      "level": "required",
   280	      "limit": "h264 yuv420p",
   281	      "name": "H.264, yuv420p",
   282	      "pass": true,
   283	      "rubric": "D1",
   284	      "value": "h264 yuv420p High"
   285	    },
   286	    {
   287	      "detail": "",
   288	      "id": "container.fps",
   289	      "level": "required",
   290	      "limit": "30/1",
   291	      "name": "constant 30 fps",
   292	      "pass": true,
   293	      "rubric": "D1",
   294	      "value": "r=30/1 avg=30/1"
   295	    },
   296	    {
   297	      "detail": "",
   298	      "id": "container.audio",
   299	      "level": "required",
   300	      "limit": "aac 48000",
   301	      "name": "AAC 48 kHz",
   302	      "pass": true,
   303	      "rubric": "D1",
   304	      "value": "aac 48000 Hz 1 ch"
   305	    },
   306	    {
   307	      "detail": "",
   308	      "id": "container.duration",
   309	      "level": "required",
   310	      "limit": "20-45 s",
   311	      "name": "duration in pillar range",
   312	      "pass": true,
   313	      "rubric": "D1",
   314	      "value": 21.37
   315	    },
  1050	      "s": 19.48,
  1051	      "w": "next?"
  1052	    }
  1053	  ],
  1054	  "loudness": {
  1055	    "integrated_lufs": -14.0,
  1056	    "lra_lu": 1.3,
  1057	    "true_peak_dbtp": -1.4
  1058	  },
  1059	  "method": {
  1060	    "limits": "contrast uses the 95th-percentile background luminance around the caption box in sampled frames",
  1061	    "offset": "cue start against re-timed word start (same method) plus an independent onset check",
  1062	    "transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve"
  1063	  },
  1064	  "needs_person": [
  1065	    "sensitive.human_tick"
  1066	  ],
  1067	  "passed": true,
  1068	  "quiet_words": {
  1069	    "lost": [],
  1070	    "lost_negations": [],
  1071	    "misheard": [],
  1072	    "speech_ref_db": -8.4,
  1073	    "unresolved": []
  1074	  },
  1075	  "required": 38,
  1076	  "required_passed": 38,
  1077	  "rules": [
  1078	    {
  1079	      "how": "the engine has no publish call (gate scan); the pack ends at a handoff request",
  1080	      "n": 1,
  1081	      "rule": "A person reviews and posts. Agents never publish.",
  1082	      "status": "pass"
  1083	    },
  1084	    {
  1085	      "hits": [],
  1086	      "how": "regex over spoken text, hook, question and 21 OCR'd frames",
  1087	      "n": 2,
  1088	      "rule": "No revenue, ranking or result promises",
  1089	      "status": "pass"
  1090	    },
  1091	    {
  1092	      "hits": [],
  1093	      "how": "price patterns over text and OCR'd frames",
  1094	      "n": 3,
  1095	      "rule": "No prices on screen until approved",
  1096	      "status": "pass"
  1097	    },
  1098	    {
  1099	      "how": "no such name in the lexicon or the transcript; a person ticks it for phone footage",
  1100	      "human": true,
  1101	      "n": 4,
  1102	      "rule": "Alex's other business never appears",
  1103	      "status": "pass"
  1104	    },
  1105	    {
  1106	      "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket",
  1107	      "human": false,
  1108	      "n": 5,
  1109	      "rule": "No client or tester material without written permission",
  1110	      "status": "pass"
  1111	    },
  1112	    {
  1113	      "hits": [],
  1114	      "how": "withheld-name gate over text and OCR'd frames",
  1115	      "n": 6,
  1116	      "rule": "No product name until it is picked",
  1117	      "status": "pass"
  1118	    },
  1119	    {
  1120	      "how": "no face or avatar in the cut; the rehearsal voice is synthetic, so the pack is marked internal only and not postable",
  1121	      "n": 7,
  1122	      "rule": "No AI avatars and no AI-generated people",
  1123	      "status": "pass_internal_only"
  1124	    },
  1125	    {
  1126	      "how": "43 frames at 2 fps: OCR plus patterns plus Jev image check; 0 unmasked hits",
  1127	      "n": 8,
  1128	      "rule": "Blur or cut anything sensitive on screen",
  1129	      "status": "pass"
  1130	    },
  1131	    {
  1132	      "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person",
  1133	      "human": true,
  1134	      "n": 9,
  1135	      "rule": "Nothing staged, nothing out of order",
  1136	      "status": "internal_rehearsal"
  1137	    }
  1138	  ],
  1139	  "schema": "qc-v1",
  1140	  "seconds": 25.4,
  1141	  "sha256": "16760e955ab3c245e24272966e780c5f5ecdd7141d30679f5a19c42c670ab34e",
  1142	  "warnings": []
  1143	}
    75	    times |= {e[0] for e in ev if e[0] <= dur}
    76	    times = sorted(t for t in times if t <= dur)
    77	    ei = 0
    78	    frames = []
    79	    maxrows = (BOTTOM - TOP) // STEP
    80	    for n, t in enumerate(times):
    81	        while ei < len(ev) and ev[ei][0] <= t + 1e-9:
    82	            e = ev[ei]
    83	            if e[1] == "type":
    84	                typing = e[2]
    85	            elif e[1] == "enter":
    86	                lines.append((e[2], "cmd"))
    87	                typing = ""
    88	            else:
    89	                lines.append((e[2], e[3]))
    90	            ei += 1
    91	        im = Image.new("RGB", (W, H), BG)
    92	        d = ImageDraw.Draw(im)
    93	        d.rectangle([0, 0, W, 96], fill=(14, 14, 18))
    94	        d.ellipse([X0, 34, X0 + 22, 56], fill=(255, 77, 77) if int(t * 2) % 2 == 0 else (120, 40, 40))
    95	        d.text((X0 + 40, 30), f"REC  {int(t // 60):02d}:{t % 60:04.1f}   internal_rehearsal", font=fs, fill=(190, 190, 198))
    96	        shown = lines[-(maxrows - 1):]
    97	        y = TOP
    98	        for text, kind in shown:
    99	            d.text((X0, y), text, font=fb if kind == "cmd" else f, fill=COL[kind if kind in COL else "out"])
   100	            y += STEP
   101	        cur = "█" if int(t * 2) % 2 == 0 else " "
   102	        d.text((X0, y), typing + cur, font=fb, fill=COL["cmd"])
   103	        p = out / f"f{n:05d}.png"
   104	        im.save(p, compress_level=1)
   105	        frames.append((p, t))
   106	    with open(spec["list"], "w") as fh:
   107	        for i, (p, t) in enumerate(frames):
   108	            nxt = frames[i + 1][1] if i + 1 < len(frames) else dur
   109	            fh.write(f"file '{p}'\nduration {max(nxt - t, 1/30):.4f}\n")
   110	        fh.write(f"file '{frames[-1][0]}'\n")
   111	    print(len(frames), "frames")
   112	
   113	
   114	main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "command -v gitleaks; rg -n 'post|upload|publish|https?://' 03-pipelines/cut 03-pipelines/qc --glob '*.py' --glob '"'!**/tests/*'"'; nl -ba 03-pipelines/_lib/models.py | sed -n '298,335p'; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/opt/homebrew/bin/gitleaks
03-pipelines/cut/seeded.py:11:`07-outputs/acceptance-01/dayNN/` (the JSON records). Nothing posts, sends or spends; the Jev image check is the
03-pipelines/cut/seeded.py:344:    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
03-pipelines/qc/checks.py:378:        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass", "how": "the engine has no publish call (gate scan); the pack ends at a handoff request"},
03-pipelines/qc/checks.py:387:         "how": "no face or avatar in the cut; the rehearsal voice is synthetic, so the pack is marked internal only and not postable" if ai_generated else "no AI person in the cut"},
03-pipelines/qc/checks.py:391:         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": True},
03-pipelines/cut/cli.py:1:"""engine cut: footage in, a review pack out. A person approves and posts; the engine never does."""
03-pipelines/cut/render.py:2:HyperFrames project, render it, mux, then publish atomically.
03-pipelines/cut/render.py:228:    atomic.publish(staged, final, decode=decode_ok)
03-pipelines/cut/review.py:63:                          f"{day:02d} --script script.json` (this pack is a rehearsal and is not postable).")
03-pipelines/cut/review.py:85:                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
03-pipelines/cut/review.py:94:    if "/*__DATA__*/" in html or "http://" in html.replace("http://www.w3.org/2000/svg", "") or "https://" in html:
03-pipelines/cut/ingest.py:76:           "capture_clock": None, "postable": bool(consent),
03-pipelines/cut/rehearsal.py:159:        "postable": False,
03-pipelines/cut/run.py:36:              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
03-pipelines/cut/run.py:177:        # render (killed mid-job: staging is cleared on the next run and one canonical file is published atomically)
03-pipelines/cut/run.py:211:        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
03-pipelines/cut/run.py:223:        atomic.atomic_write_text(pack_dir / "post-checklist.md",
03-pipelines/cut/run.py:224:                                 pk.post_checklist(int(day), version, rights, internal, internal, qc, True))
03-pipelines/cut/run.py:253:    mb.extra = {"version": version, "final": "final-9x16.mp4", "postable": not internal}
03-pipelines/cut/pack.py:58:            scope="not postable: internal rehearsal, review and QC proof only",
03-pipelines/cut/pack.py:64:        scope="our own accounts, one post per day", ai_disclosure="none")
03-pipelines/cut/pack.py:67:def post_checklist(day: int, version: int, rights: dict, ai_generated: bool, internal: bool, qc: dict, tick_pending: bool) -> str:
03-pipelines/cut/pack.py:70:        L += ["**Internal rehearsal. Do not post this file.** It proves the pipeline. Post only a cut made from phone footage.", ""]
03-pipelines/cut/pack.py:71:    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",
03-pipelines/cut/pack.py:77:          "6. Reply with the post URL. Code checks that it resolves."]
03-pipelines/cut/pack.py:89:def post_texts(script: dict, day: int, total: int, ai_generated: bool) -> tuple[str, str]:
   298	        rc, out, serr = (runner or _subprocess_runner)(argv, prompt, child, timeout)
   299	        if rc != 0:
   300	            err = f"exit {rc}: " + secrets_scan.redact(serr.strip(), secrets=secrets_, prompt=prompt)[-300:]
   301	    except subprocess.TimeoutExpired:
   302	        err = f"timeout after {timeout}s"
   303	    except OSError as exc:
   304	        err = secrets_scan.redact(f"{type(exc).__name__}: {exc}", secrets=secrets_, prompt=prompt)[:300]
   305	    dur = round(time.monotonic() - t0, 3)
   306	    ok = err is None
   307	    row = h.model_call(
   308	        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
   309	        exit_code=rc, duration_s=dur, error=err,
   310	        data={"backend": backend,
   311	              "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "prompt_chars": len(prompt),
   312	              "output_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "output_chars": len(out)},
   313	    )
   314	    if own:
   315	        h.end("ok" if ok else "failed", error=err, exit_code=rc)
   316	    return ModelResult(ok, out, backend, model, be.host, rc, dur, h.run_id, err, row.get("id"), env_report)
   317	
   318	
   319	def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
   320	                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
   321	                         store: Store | None = None, handle: runlog.RunHandle | None = None,
   322	                         spend_usd: float | None = None, approved_ref: str | None = None,
   323	                         env_report: dict | None = None) -> dict:
   324	    """Log a call made outside this adapter (the Jev MCP tool, a browser-driven engine). The host must
   325	    be allow-listed and the model must not be banned, exactly as for a call made here. A call to a
   326	    metered host needs `spend_usd`, which is checked and recorded like any other spend."""
   327	    assert_host_ok(host)
   328	    assert_model_ok(model)
   329	    store = store or default_store()
   330	    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
   331	    if normalise_host(host) in METERED_HOSTS:
   332	        _reserve_spend(host, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
   333	                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
   334	    own = handle is None
   335	    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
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
/bin/zsh -lc "python3 -B -c 'import json,sys,pathlib,copy
from unittest.mock import patch
sys.path.insert(0,\"03-pipelines\")
from cut import run,edl,takes
from _lib.hashing import sha256_json
p=pathlib.Path(\"07-outputs/acceptance-01/day01/v2\")
mp=p/\"manifest.json\"
m=json.loads(mp.read_text())
m[\"outputs\"]=[]
m[\"content_digest\"]=sha256_json({k:v for k,v in m.items() if k"'!="content_digest"})
orig=pathlib.Path.read_text
def read(q,*args,**kwargs):
 return json.dumps(m) if q==mp else orig(q,*args,**kwargs)
with patch.object(pathlib.Path,"read_text",read):
 print("UNCHECKED_OUTPUTS_ACCEPTED",run.verify_pack(p))
e=json.loads((p/"edl.json").read_text())
try:run.resolve_restore(e,[12])
except Exception as ex:print("DEFAULT_RESTORE",type(ex).__name__,str(ex))
# Exact on-screen cue change clamping in the rendered project.
text="""data-composition-id="mb-word-caption" data-variable-values='"'\\''{\"cues\":\"[{\\\"w\\\":\\\"see\\\",\\\"s\\\":12.363,\\\"e\\\":12.58},{\\\"w\\\":\\\"is\\\",\\\"s\\\":12.583,\\\"e\\\":12.682,\\\"b\\\":true}]\"}'\\''\"\"\"
print(\"SAFE_ONLY_READS\",True)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 8ms:
UNCHECKED_OUTPUTS_ACCEPTED {'ok': True, 'checked': 2, 'problems': [], 'missing': []}
DEFAULT_RESTORE CutError the cut has no removed stretch to restore
SAFE_ONLY_READS True

codex
The final checks confirm that v2 uses an incomplete take, the default restore request fails on the saved EDL, and replaying a cut leaves the original player running through long discarded gaps. I’m consolidating the findings now; no media workers have run.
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
/bin/zsh -lc "nl -ba 03-pipelines/cut/pack.py | sed -n '50,66p'; nl -ba 03-pipelines/qc/checks.py | sed -n '334,410p'; nl -ba 03-pipelines/cut/run.py | sed -n '134,164p'; nl -ba 06-templates/review/review.template.html | sed -n '270,277p'; nl -ba 06-templates/review/review.template.html | sed -n '308,324p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    50	
    51	def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
    52	    rehearsal = source["kind"] == "internal_rehearsal"
    53	    if rehearsal:
    54	        return mf.rights_line(
    55	            inputs=[f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"],
    56	            source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
    57	            licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
    58	            scope="not postable: internal rehearsal, review and QC proof only",
    59	            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
    60	            internal_rehearsal=True)
    61	    return mf.rights_line(
    62	        inputs=[f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"],
    63	        source=source.get("consent_source", "team member phone footage"), licence="owned by ZeroSum Solutions; speaker consent on the ticket",
    64	        scope="our own accounts, one post per day", ai_disclosure="none")
    65	
    66	
   334	def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
   335	    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word
   336	    matches it and the audio under its cue is silent; it is MISHEARD when the sound is there but the transcript differs.
   337	    A lost negation is a hard failure; any other lost word needs an editor decision."""
   338	    voiced = [v for v in loud if v > -60.0]
   339	    ref = percentile(voiced, 0.99) if voiced else -20.0
   340	    pairs = align_cues(cues, hyp)
   341	    lost, misheard = [], []
   342	    for c, h in pairs:
   343	        if h is not None:
   344	            continue
   345	        under = voiced_window(loud, c["s"], c["e"] - 0.02, ref)        # dB relative to the loud end of the speech
   346	        item = {"word": c["w"], "s": c["s"], "e": c["e"], "relative_db": round(under, 1), "negation": squash(c["w"]) in NEGATIONS}
   347	        (misheard if under > -34.0 else lost).append(item)
   348	    decided = {(d["word"], round(d["s"], 2)) for d in (decisions or []) if d.get("decision")}
   349	    unresolved = [x for x in lost if (x["word"], round(x["s"], 2)) not in decided]
   350	    negs = [x for x in lost + misheard if x["negation"] and x in lost]
   351	    return {"lost": lost, "misheard": misheard, "lost_negations": negs, "unresolved": unresolved, "speech_ref_db": round(ref, 1)}
   352	
   353	
   354	def truth(cues, hyp, loud, *, decisions=None) -> tuple[list[dict], dict]:
   355	    q = quiet_words(cues, hyp, loud, decisions=decisions)
   356	    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
   357	               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
   358	           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
   359	               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
   360	    return out, q
   361	
   362	
   363	# ---- rules 2 to 8 ------------------------------------------------------------------------------
   364	def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   365	          sensitive: dict, rights: dict, ai_generated: bool, jev: dict | None) -> tuple[list[dict], list[dict]]:
   366	    """(checks, the nine rules with status). Regex over every text the viewer reads or hears, OCR over rendered frames."""
   367	    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   368	    import hg7
   369	    pol = hg7.load_policy(str(brand_path), str(claims_path))
   370	    found = []
   371	    for where, t in texts:
   372	        found += hg7.scan_text(t, pol, where)
   373	    txt_hit = bool(found)
   374	    price_hits = [f for f in found + frame_findings if "price" in f]
   375	    name_hits = [f for f in found + frame_findings if "name" in f]
   376	    promise = [f for f in found + frame_findings if "banned" in f]
   377	    table = [
   378	        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass", "how": "the engine has no publish call (gate scan); the pack ends at a handoff request"},
   379	        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   380	         "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames" + (f"; Jev promise check p={jev['promise']}" if jev and "promise" in jev else ""), "hits": promise},
   381	        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   382	        {"n": 4, "rule": "Alex's other business never appears", "status": "pass" if not txt_hit else "review", "how": "no such name in the lexicon or the transcript; a person ticks it for phone footage", "human": True},
   383	        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rights.get("internal_rehearsal") else "needs_person",
   384	         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rights.get("internal_rehearsal")},
   385	        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   386	        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": "pass_internal_only" if ai_generated else "pass",
   387	         "how": "no face or avatar in the cut; the rehearsal voice is synthetic, so the pack is marked internal only and not postable" if ai_generated else "no AI person in the cut"},
   388	        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
   389	         "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
   390	        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rights.get("internal_rehearsal") else "needs_person",
   391	         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": True},
   392	    ]
   393	    out = [chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   394	           chk("rules.price", "D6", "rule 3: no price shown", not price_hits, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   395	           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   396	    return out, table
   397	
   398	
   399	def sensitive(s: dict) -> list[dict]:
   400	    return [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
   401	                f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
   402	            chk("sensitive.jev", "D6", "Jev image check ran", s["jev_ok"], s.get("jev_note", ""), "ran", level="warn"),
   403	            chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private'", bool(s.get("human_tick")),
   404	                "pending" if not s.get("human_tick") else s["human_tick"], "ticked by a person", "HUMAN: a person ticks this on review.html and replies on the card", level="human")]
   405	
   406	
   407	def summarize(checks: list[dict]) -> dict:
   408	    req = [c for c in checks if c["level"] == "required"]
   409	    return {"passed": all(c["pass"] for c in req), "required": len(req), "required_passed": sum(c["pass"] for c in req),
   410	            "warnings": [c["id"] for c in checks if c["level"] == "warn" and not c["pass"]],
   134	def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
   135	            overrides: dict | None = None, ask: bool = True, qc_run: bool = True) -> dict:
   136	    from qc import runner as qcr
   137	    root = root or engine_root()
   138	    t0 = time.monotonic()
   139	    pack_dir, work = cm.pack_dir(day, version, root), cm.work_dir(day, version, root)
   140	    if done(pack_dir):
   141	        raise cm.CutError(f"{pack_dir} is a finished version and is never overwritten. Make the next one: engine cut revise --day {cm.day_tag(day)} --note ...")
   142	    pack_dir.mkdir(parents=True, exist_ok=True)
   143	    work.mkdir(parents=True, exist_ok=True)
   144	    script = json.loads((cm.raw_dir(day, root) / "script.json").read_text())
   145	    src_doc = json.loads((cm.raw_dir(day, root) / "source.json").read_text())
   146	    internal = src_doc["kind"] == "internal_rehearsal"
   147	    with runlog.run("cut", f"day{cm.day_tag(day)}-v{version}", rehearsal=internal) as h:
   148	        say(f"day {cm.day_tag(day)} v{version}: ingest")
   149	        i = ing.ingest(day, work, root)
   150	        samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   151	        lv = timing.loudness(samples16, sr16)
   152	        words = base["transcript"] if base else transcript(i, work)
   153	        ov = dict(overrides or {})
   154	        ov.setdefault("picks", {})
   155	        tks, new_picks, cand = take_choice(words, script, samples16, sr16, ask=(ask_opus(h, internal) if (ask and not base) else None))
   156	        picks = base["picks"] if base else new_picks
   157	        pick_ids = {ln: (ov["picks"].get(ln) or picks[ln]["pick"]) for ln in [l["id"] for l in script["lines"]]}
   158	        for ln, tid in ov["picks"].items():
   159	            if tid not in {t["id"] for t in tks}:
   160	                raise cm.CutError(f"no take {tid}: the footage has {sorted(t['id'] for t in tks if t['line'] == ln)} for {ln}")
   161	            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
   162	        line_order = [l["id"] for l in script["lines"]]
   163	        restore_src = list(ov.get("restore_src", []))
   164	        edl = edlmod.build_edl({t["id"]: t for t in tks}, pick_ids, line_order, lv, i["duration_s"], restore=tuple(restore_src))
   270	$("tc").onkeydown=function(e){if(e.key==="Enter")$("tcGo").click()};
   271	$("playBoth").onclick=function(){seekBoth(parseTc($("tc").value),true)};
   272	$("pauseBoth").onclick=function(){vC.pause();vO.pause()};
   273	function replayCut(c){var a=Math.max(0,c.out_t-2),b=Math.min(D.duration,c.out_t+2);
   274	 safe(vC,a);safe(vO,Math.max(0,c.src_before-2));stopAt={c:b,o:c.src_after+2};vC.play();vO.play();$("compare").scrollIntoView()}
   275	var rows=$("cutRows");
   276	D.cuts.forEach(function(c,i){var tr=el("tr",{},"<td>"+(i+1)+"</td><td class=v>"+mmss(c.out_t,2)+"</td><td class=v>"+mmss(c.src_before,2)+" to "+mmss(c.src_after,2)+"</td><td class=v>"+c.level_before_db+" / "+c.level_after_db+" dB</td><td>"+(c.in_silence?'<span class="pill ok">yes</span>':'<span class="pill bad">no</span>')+"</td><td></td>");
   277	 var b=el("button",{},"Replay -2 s to +2 s");b.onclick=function(){replayCut(c)};tr.lastChild.appendChild(b);rows.appendChild(tr)});
   308	// 7 privacy
   309	$("redText").textContent=D.redText;
   310	$("tickExport").onclick=function(){if(!$("tickBox").checked){$("tickMsg").textContent="Tick the box first.";return}
   311	 var doc={schema:"tick-v1",day:D.day,version:D.version,tick:"I looked for anything private",by:$("tickName").value||"",at:new Date().toISOString(),final_sha256:D.final_sha256};
   312	 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:"application/json"}));a.download="tick-day"+D.day2+"-v"+D.version+".json";document.body.appendChild(a);a.click();a.remove();$("tickMsg").textContent="Saved. Send it with your reply on the Slack card."};
   313	
   314	// 8 qc
   315	$("qcLead").innerHTML=D.qc.passed?"<span class=\"pill ok\">PASS</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass. The engine measured the shipped file, not the plan.":"<span class=\"pill bad\">FAIL</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass.";
   316	var qr=$("qcRows");
   317	D.qc.checks.forEach(function(c){var cls=c.pass?"ok":(c.level==="human"?"human":(c.level==="warn"?"warn":"bad"));var lab=c.pass?"pass":(c.level==="human"?"person":(c.level==="warn"?"warn":"FAIL"));
   318	 qr.appendChild(el("tr",{},"<td>"+esc(c.name)+"<br><span class=muted style=\"font-size:12px\">"+esc(c.id)+" - "+esc(c.rubric)+"</span></td><td><span class=\"pill "+cls+"\">"+lab+"</span></td><td class=v>"+esc(String(c.value).slice(0,120))+"</td><td class=v>"+esc(String(c.limit))+"</td>"))});
   319	var op=$("open");D.open.forEach(function(t){op.appendChild(el("li",{},esc(t)))});
   320	
   321	// 9 request
   322	function mk(){var n=$("note").value.replace(/"/g,"'").trim();$("cmd").textContent="bin/engine cut revise --day "+D.day2+" --note \""+n+"\""}
   323	$("mkCmd").onclick=mk;$("note").oninput=mk;mk();
   324	$("copyCmd").onclick=function(){var t=$("cmd").textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){$("copyMsg").textContent="Copied."},function(){var r=document.createRange();r.selectNodeContents($("cmd"));var s=getSelection();s.removeAllRanges();s.addRange(r);$("copyMsg").textContent="Selected. Copy it."})};

exec
/bin/zsh -lc 'gitleaks dir 03-pipelines/qc --no-banner --redact' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6:21AM INF scanned ~111158 bytes (111.16 KB) in 22.2ms
6:21AM INF no leaks found

exec
/bin/zsh -lc 'gitleaks dir 07-outputs/acceptance-01/day01 --no-banner --redact' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'gitleaks dir 03-pipelines/cut --no-banner --redact' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
6:21AM INF scanned ~439041 bytes (439.04 KB) in 51.8ms
6:21AM WRN leaks found: 2

 succeeded in 6391ms:
6:21AM INF scanned ~60368515 bytes (60.37 MB) in 6.48s
6:21AM INF no leaks found

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'gitleaks dir 03-pipelines/cut --no-banner --redact --verbose' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Finding:     ...ensitive.line_hits("STRIPE_SECRET: [1;3;mREDACTED[0m")} & {"secret_assign...
Secret:      [1;3;mREDACTED[0m
RuleID:      generic-api-key
Entropy:     4.000000
File:        03-pipelines/cut/tests/test_core.py
Line:        186
Fingerprint: 03-pipelines/cut/tests/test_core.py:generic-api-key:186

Finding:     ...yzOPENAI_API_KEY=zSTRIPE_SECRET: [1;3;mREDACTED[0m	  N)r�   rk   r	 ...
Secret:      [1;3;mREDACTED[0m
RuleID:      generic-api-key
Entropy:     4.087463
File:        03-pipelines/cut/tests/__pycache__/test_core.cpython-312.pyc
Line:        53
Fingerprint: 03-pipelines/cut/tests/__pycache__/test_core.cpython-312.pyc:generic-api-key:53

6:21AM INF scanned ~439041 bytes (439.04 KB) in 25.8ms
6:21AM WRN leaks found: 2

codex
- **BLOCK — [checks.py:334](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:334):** The quiet-word check never compares the source transcript with the cut. I reproduced an extra spoken “not” being removed as a filler while both truth checks passed. **Fix:** Protect negations during editing and reconcile every removed content word against the original chosen take, with explicit editor decisions.

- **BLOCK — [checks.py:403](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:403):** Any truthy `human_tick` value satisfies the privacy check. A model-written `{"by":"model"}` passed; no authenticated human identity or video binding is verified. **Fix:** Accept only a verified human decision from the approval carrier, bound to the final file’s hash.

- **BLOCK — [sensitive.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/sensitive.py:140):** Masks cover only ±0.26 seconds around sampled hits. The saved seeded test plants the secret through 8.0 seconds, but its final mask stops at 7.76 seconds and still reports success. **Fix:** Extend masks through confirmed clean boundaries and inspect every frame around mask edges in the seeded test.

- **BLOCK — [run.py:207](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:207):** The review pack includes an unmasked proxy of the entire original, including discarded footage and audio. `inputs.json` also preserves the complete transcript. Redacting the final therefore does not remove private material from the shipped pack. **Fix:** Scan and redact every distributed artifact; keep unrestricted originals and transcripts outside the transferable pack.

- **BLOCK — [runner.py:39](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/runner.py:39):** QC trusts an existing `redactions.json` without rescanning or verifying which video bytes it describes. A replacement video can inherit a clean privacy result. **Fix:** Bind scan evidence to the final SHA-256 and reject stale evidence, or rescan the actual final during QC.

- **BLOCK — [run.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:140):** Version allocation and the “finished” check have no exclusive lock. Concurrent revisions can select the same version, overwrite each other’s files, and delete each other’s staging directory. **Fix:** Lock allocation and production per day, use unique staging directories, and atomically install a complete version without replacement.

- **BLOCK — [timing.py:211](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/timing.py:211):** The CTC subprocess bypasses the cleaned environment and inherits any parent credentials, including `ANTHROPIC_API_KEY`. This violates HG4’s child-environment requirement. **Fix:** Launch it through `cm.sh` or explicitly supply `envsafe.tool_env()`; cover this with sentinel credential tests.

- **BLOCK — [run.py:253](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:253):** Every non-rehearsal source becomes `postable: true`, even when `swap_footage` recorded missing consent and `postable: false`. The rights writer also asserts speaker consent unconditionally. **Fix:** Preserve source restrictions and require verified consent before granting public-use rights or postability.

- **WARN — [run.py:158](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:158):** Take overrides validate only global existence, not line ownership or completeness. The saved v2 selects `L3-t2`, whose coverage is 0.818 and which omits “short” and “every,” yet QC remains 38/38. **Fix:** Validate overrides against that line’s complete candidates, or require explicit decisions for each missing word.

- **WARN — [run.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:152):** After replacing footage, revision still uses the previous version’s transcript and take timestamps against the new source. **Fix:** Verify source identity before reusing decisions; a changed source must receive fresh transcription and source-keyed caches.

- **WARN — [render.py:165](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/render.py:165):** Both saved proof shots visibly overlay consecutive caption phrases. The minimum cue duration can push the outgoing fade into the next phrase’s entrance. **Fix:** Enforce nonoverlapping visibility intervals independently of minimum cue length and verify rendered frames at every transition.

- **WARN — [runner.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/runner.py:43):** Caption WER and timing use cues regenerated from the EDL. They never establish when the burned-in words actually appear, and they do not read the shipped VTT. **Fix:** Validate the shipped VTT and measure rendered caption identity and appearance times against the audio.

- **WARN — [checks.py:252](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:252):** Caption frames with no detected box are discarded. A missing caption or one entirely outside the search crop can escape the safe-zone check whenever another sample contains text. **Fix:** Require detection at every expected caption sample and locate captions across the full frame before testing bounds.

- **WARN — [pixels.py:79](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/pixels.py:79):** Contrast always assumes white foreground, although the active word is violet. Using v2’s reported worst background, violet produces approximately 4.0:1 while QC reports 13.2:1. **Fix:** Measure contrast for every rendered foreground colour, including transition states.

- **WARN — [checks.py:399](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:399):** Zero scanned frames can pass the required sensitive check, and a failed Jev scan is only a warning. I reproduced `passed: true` with zero frames and `jev_ok: false`. **Fix:** Require duration-appropriate frame coverage, successful OCR, and successful Jev coverage.

- **WARN — [checks.py:377](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:377):** The nine-rule table is not a complete gate. Only promises, prices and names become checks; other rules assert success or request a person without entering `needs_person`. No per-line day-log trace is checked. **Fix:** Give every rule an evidenced check or authenticated human item, and verify each line’s event reference.

- **WARN — [checks.py:307](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:307):** The Day 01 regex accepts literal `DAY 61`. The saved v2 contains that OCR result, marks the check passed, and records no warning. **Fix:** Validate the exact day number; unresolved OCR ambiguity must remain a visible warning requiring confirmation.

- **WARN — [checks.py:57](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:57):** D1 validation omits the High-profile requirement, permits 13 Mbps despite a 12 Mbps limit, makes bitrate optional, and skips the proxy check when the file is absent. Metadata tags also cannot establish absence of a visual watermark. **Fix:** Enforce the stated constraints as required checks and use visual evidence for watermarks.

- **WARN — [checks.py:286](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:286):** D4 never checks whether the first frame shows a face or real object. Its begging regex also accepts endings such as “Follow me?” **Fix:** Add an evidenced first-frame check and reject follow requests across the actual spoken and displayed ending.

- **WARN — [review.template.html:273](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/review/review.template.html:273):** Cut replay plays continuously through discarded source footage. At v2’s first cut, the original traverses a 31.6-second gap while the proposed cut plays four seconds. **Fix:** Play separate before/after windows or synchronize the original through the EDL.

- **WARN — [run.py:98](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:98):** The shipped default “restore the word at 00:12” request fails because both acceptance EDLs have empty removal lists. The acceptance revision demonstrates only take swapping. **Fix:** Include a real removed-word restoration case, preserve its source/output mapping, and record successful revision evidence.

- **WARN — [review.template.html:322](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/review/review.template.html:322):** Generated shell commands place the note inside double quotes without escaping `$()` or backticks. Pasting a note containing these characters executes shell substitutions. **Fix:** Use proper shell argument quoting or export a structured change-request file.

- **WARN — [run.py:303](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:303):** `verify_pack` does not require manifest coverage of pack files. With an in-memory manifest whose `outputs` was emptied and digest recomputed, it returned `ok: true` after checking only two inputs. QC content and video binding are also unchecked. **Fix:** Require complete output coverage, validate QC structure and bindings, and seal the reviewed manifest digest through the trusted approval record.

- **WARN — [cli.py:17](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/cli.py:17):** The advertised QC rerun overwrites a finished version’s `qc.json`. Its new timestamp invalidates the manifest while leaving the embedded review results stale. **Fix:** Write rerun evidence outside immutable packs or create a new version with consistent review artifacts.

- **WARN — [ingest.py:47](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/ingest.py:47):** Phone normalization converts pixel format without inspecting HDR transfer characteristics or performing tone mapping. HDR footage can therefore become incorrect SDR output. **Fix:** Detect HDR, apply a supported tone-mapping path, or refuse it with capture instructions.

- **WARN — [test_checks.py:24](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_checks.py:24):** The 34 tests do not cover most QC rejection paths: container failures, WER/offset thresholds, loudness/peak limits, caption geometry/contrast/font, repeated takes, dead air, or malformed pack evidence. The seeded negation case silences audio without removing its caption, missing the demonstrated editing bypass. **Fix:** Add targeted negative cases and production-path seeded edits that challenge these controls.

- **WARN — [.gitignore:9](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/.gitignore:9):** The blanket MP4 exception admits roughly 60 MB of acceptance media, including full-resolution finals, contrary to the spec’s limited Git media policy. **Fix:** Allowlist the small review proxies and golden fixture; retain full-resolution media in shared storage with hashes and indexed references.
hook: Stop
hook: Stop Completed
tokens used
214,278
- **BLOCK — [checks.py:334](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:334):** The quiet-word check never compares the source transcript with the cut. I reproduced an extra spoken “not” being removed as a filler while both truth checks passed. **Fix:** Protect negations during editing and reconcile every removed content word against the original chosen take, with explicit editor decisions.

- **BLOCK — [checks.py:403](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:403):** Any truthy `human_tick` value satisfies the privacy check. A model-written `{"by":"model"}` passed; no authenticated human identity or video binding is verified. **Fix:** Accept only a verified human decision from the approval carrier, bound to the final file’s hash.

- **BLOCK — [sensitive.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/sensitive.py:140):** Masks cover only ±0.26 seconds around sampled hits. The saved seeded test plants the secret through 8.0 seconds, but its final mask stops at 7.76 seconds and still reports success. **Fix:** Extend masks through confirmed clean boundaries and inspect every frame around mask edges in the seeded test.

- **BLOCK — [run.py:207](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:207):** The review pack includes an unmasked proxy of the entire original, including discarded footage and audio. `inputs.json` also preserves the complete transcript. Redacting the final therefore does not remove private material from the shipped pack. **Fix:** Scan and redact every distributed artifact; keep unrestricted originals and transcripts outside the transferable pack.

- **BLOCK — [runner.py:39](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/runner.py:39):** QC trusts an existing `redactions.json` without rescanning or verifying which video bytes it describes. A replacement video can inherit a clean privacy result. **Fix:** Bind scan evidence to the final SHA-256 and reject stale evidence, or rescan the actual final during QC.

- **BLOCK — [run.py:140](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:140):** Version allocation and the “finished” check have no exclusive lock. Concurrent revisions can select the same version, overwrite each other’s files, and delete each other’s staging directory. **Fix:** Lock allocation and production per day, use unique staging directories, and atomically install a complete version without replacement.

- **BLOCK — [timing.py:211](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/timing.py:211):** The CTC subprocess bypasses the cleaned environment and inherits any parent credentials, including `ANTHROPIC_API_KEY`. This violates HG4’s child-environment requirement. **Fix:** Launch it through `cm.sh` or explicitly supply `envsafe.tool_env()`; cover this with sentinel credential tests.

- **BLOCK — [run.py:253](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:253):** Every non-rehearsal source becomes `postable: true`, even when `swap_footage` recorded missing consent and `postable: false`. The rights writer also asserts speaker consent unconditionally. **Fix:** Preserve source restrictions and require verified consent before granting public-use rights or postability.

- **WARN — [run.py:158](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:158):** Take overrides validate only global existence, not line ownership or completeness. The saved v2 selects `L3-t2`, whose coverage is 0.818 and which omits “short” and “every,” yet QC remains 38/38. **Fix:** Validate overrides against that line’s complete candidates, or require explicit decisions for each missing word.

- **WARN — [run.py:152](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:152):** After replacing footage, revision still uses the previous version’s transcript and take timestamps against the new source. **Fix:** Verify source identity before reusing decisions; a changed source must receive fresh transcription and source-keyed caches.

- **WARN — [render.py:165](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/render.py:165):** Both saved proof shots visibly overlay consecutive caption phrases. The minimum cue duration can push the outgoing fade into the next phrase’s entrance. **Fix:** Enforce nonoverlapping visibility intervals independently of minimum cue length and verify rendered frames at every transition.

- **WARN — [runner.py:43](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/runner.py:43):** Caption WER and timing use cues regenerated from the EDL. They never establish when the burned-in words actually appear, and they do not read the shipped VTT. **Fix:** Validate the shipped VTT and measure rendered caption identity and appearance times against the audio.

- **WARN — [checks.py:252](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:252):** Caption frames with no detected box are discarded. A missing caption or one entirely outside the search crop can escape the safe-zone check whenever another sample contains text. **Fix:** Require detection at every expected caption sample and locate captions across the full frame before testing bounds.

- **WARN — [pixels.py:79](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/pixels.py:79):** Contrast always assumes white foreground, although the active word is violet. Using v2’s reported worst background, violet produces approximately 4.0:1 while QC reports 13.2:1. **Fix:** Measure contrast for every rendered foreground colour, including transition states.

- **WARN — [checks.py:399](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:399):** Zero scanned frames can pass the required sensitive check, and a failed Jev scan is only a warning. I reproduced `passed: true` with zero frames and `jev_ok: false`. **Fix:** Require duration-appropriate frame coverage, successful OCR, and successful Jev coverage.

- **WARN — [checks.py:377](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:377):** The nine-rule table is not a complete gate. Only promises, prices and names become checks; other rules assert success or request a person without entering `needs_person`. No per-line day-log trace is checked. **Fix:** Give every rule an evidenced check or authenticated human item, and verify each line’s event reference.

- **WARN — [checks.py:307](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:307):** The Day 01 regex accepts literal `DAY 61`. The saved v2 contains that OCR result, marks the check passed, and records no warning. **Fix:** Validate the exact day number; unresolved OCR ambiguity must remain a visible warning requiring confirmation.

- **WARN — [checks.py:57](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:57):** D1 validation omits the High-profile requirement, permits 13 Mbps despite a 12 Mbps limit, makes bitrate optional, and skips the proxy check when the file is absent. Metadata tags also cannot establish absence of a visual watermark. **Fix:** Enforce the stated constraints as required checks and use visual evidence for watermarks.

- **WARN — [checks.py:286](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/checks.py:286):** D4 never checks whether the first frame shows a face or real object. Its begging regex also accepts endings such as “Follow me?” **Fix:** Add an evidenced first-frame check and reject follow requests across the actual spoken and displayed ending.

- **WARN — [review.template.html:273](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/review/review.template.html:273):** Cut replay plays continuously through discarded source footage. At v2’s first cut, the original traverses a 31.6-second gap while the proposed cut plays four seconds. **Fix:** Play separate before/after windows or synchronize the original through the EDL.

- **WARN — [run.py:98](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:98):** The shipped default “restore the word at 00:12” request fails because both acceptance EDLs have empty removal lists. The acceptance revision demonstrates only take swapping. **Fix:** Include a real removed-word restoration case, preserve its source/output mapping, and record successful revision evidence.

- **WARN — [review.template.html:322](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/review/review.template.html:322):** Generated shell commands place the note inside double quotes without escaping `$()` or backticks. Pasting a note containing these characters executes shell substitutions. **Fix:** Use proper shell argument quoting or export a structured change-request file.

- **WARN — [run.py:303](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/run.py:303):** `verify_pack` does not require manifest coverage of pack files. With an in-memory manifest whose `outputs` was emptied and digest recomputed, it returned `ok: true` after checking only two inputs. QC content and video binding are also unchecked. **Fix:** Require complete output coverage, validate QC structure and bindings, and seal the reviewed manifest digest through the trusted approval record.

- **WARN — [cli.py:17](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/cli.py:17):** The advertised QC rerun overwrites a finished version’s `qc.json`. Its new timestamp invalidates the manifest while leaving the embedded review results stale. **Fix:** Write rerun evidence outside immutable packs or create a new version with consistent review artifacts.

- **WARN — [ingest.py:47](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/cut/ingest.py:47):** Phone normalization converts pixel format without inspecting HDR transfer characteristics or performing tone mapping. HDR footage can therefore become incorrect SDR output. **Fix:** Detect HDR, apply a supported tone-mapping path, or refuse it with capture instructions.

- **WARN — [test_checks.py:24](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/qc/tests/test_checks.py:24):** The 34 tests do not cover most QC rejection paths: container failures, WER/offset thresholds, loudness/peak limits, caption geometry/contrast/font, repeated takes, dead air, or malformed pack evidence. The seeded negation case silences audio without removing its caption, missing the demonstrated editing bypass. **Fix:** Add targeted negative cases and production-path seeded edits that challenge these controls.

- **WARN — [.gitignore:9](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/.gitignore:9):** The blanket MP4 exception admits roughly 60 MB of acceptance media, including full-resolution finals, contrary to the spec’s limited Git media policy. **Fix:** Allowlist the small review proxies and golden fixture; retain full-resolution media in shared storage with hashes and indexed references.
