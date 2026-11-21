Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
model: deepseek-flash
provider: deepseek-v4-flash
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1f51b-b4c3-7802-83b1-38569b4de6b4
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/H1.py
- 08-audit/checks/H2.py
- 08-audit/checks/I1.py
- 08-audit/checks/I2.py
- 08-audit/checks/I3.py
- 08-audit/checks/I4.py
Context: 01-plan/RUBRIC.md is the rubric (rows H1, H2, I1, I2, I3, I4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’m using the independent review workflow because this is a release-gating code review, then I’ll verify each cited defect against the implementation.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '1,240p' /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; rg --files -g 'RUBRIC.md' -g 'H*.py' -g 'I*.py' -g 'runner.py' -g 'ctx.py' -g 'checklib.py' -g 'codegate.py' -g 'AGENTS.md' -g 'CLAUDE.md' | sort" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
01-plan/RUBRIC.md
03-pipelines/gate/runner.py
03-pipelines/intel/runner.py
03-pipelines/ops/runner.py
03-pipelines/qc/runner.py
03-pipelines/verify/checklib.py
03-pipelines/verify/codegate.py
03-pipelines/verify/ctx.py
03-pipelines/verify/runner.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'git status --short; git rev-parse --show-toplevel; git rev-parse HEAD' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 128 in 0ms:
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find . -maxdepth 3 -type f \\( -name 'AGENTS.md' -o -name 'CLAUDE.md' \\) -print" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for f in 08-audit/checks/H1.py 08-audit/checks/H2.py 08-audit/checks/I1.py 08-audit/checks/I2.py 08-audit/checks/I3.py 08-audit/checks/I4.py; do echo "===== $f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
===== 08-audit/checks/H1.py
     1	"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
     2	(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
     3	value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
     4	the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
     5	import json
     6	import re
     7	from collections import defaultdict
     8	from datetime import datetime, timezone
     9	from zoneinfo import ZoneInfo
    10	
    11	from verify import checklib
    12	
    13	R = "data/_rehearsal"
    14	START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
    15	TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
    16	VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")
    17	
    18	
    19	def ts(s):
    20	    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    21	
    22	
    23	def window_of(age):
    24	    for w, s in START.items():
    25	        if s <= age <= s + TOL[w]:
    26	            return w
    27	    return None
    28	
    29	
    30	def run(ctx):
    31	    parts = []
    32	    mets = ctx.jsonl(f"{R}/metrics.jsonl")
    33	    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
    34	    specs = ctx.jsonl(f"{R}/specs.jsonl")
    35	    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
    36	    reads = [m for m in mets if m.get("source") != "missed_window"]
    37	    missed = [m for m in mets if m.get("source") == "missed_window"]
    38	    by = defaultdict(set)
    39	    for m in mets:
    40	        if m.get("window"):
    41	            by[m["post_id"]].add(m["window"])
    42	    full = [p for p in posts if by[p] >= set(START)]
    43	    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
    44	    # window recomputed from age
    45	    wrong, late = [], []
    46	    for m in reads:
    47	        p = posts.get(m["post_id"])
    48	        if not p:
    49	            continue
    50	        age = (ts(m["captured_at"]) - ts(p["posted_at"])).total_seconds() / 3600
    51	        w = window_of(age)
    52	        if (m.get("window") or None) != w:
    53	            wrong.append(m["id"])
    54	        if m.get("window") is None:
    55	            late.append((m["post_id"], round(age, 1)))
    56	    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
    57	    # a late first read cannot fill a missed window
    58	    ok_late = True
    59	    for pid, age in late:
    60	        w = [m for m in mets if m["post_id"] == pid and m.get("window")]
    61	        first_missed = [m for m in w if m["source"] == "missed_window"]
    62	        ok_late = ok_late and bool(first_missed)
    63	    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
    64	    # provenance on every value
    65	    bad, nvals, zeros = [], 0, []
    66	    for m in reads:
    67	        meta = (m.get("data") or {}).get("metric_meta", {})
    68	        for k in VALUES:
    69	            mm = meta.get(k) or {}
    70	            if mm.get("status") == "unavailable":
    71	                if m.get(k) is not None or not mm.get("reason"):
    72	                    bad.append(f"{m['id']}.{k} unavailable but has a value or no reason")
    73	                continue
    74	            nvals += 1
    75	            v = m.get(k)
    76	            num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
    77	            try:
    78	                ZoneInfo(m.get("timezone") or "")
    79	                tz = True
    80	            except Exception:
    81	                tz = False
    82	            if v is None or num is None or not den or not mm.get("source") or not tz or not (mm.get("window") or m.get("window") is None) or not mm.get("field"):
    83	                bad.append(f"{m['id']}.{k}")
    84	            elif abs(num / den - v) > 0.01 * max(1.0, abs(v)):
    85	                bad.append(f"{m['id']}.{k} numerator/denominator {num}/{den} != {v}")
    86	            if v == 0 and not num:
    87	                zeros.append(f"{m['id']}.{k}")
    88	    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 200 and not bad, f"{nvals} values; problems {bad[:3]}"))
    89	    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
    90	    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 5 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
    91	    # hold only from a hold field
    92	    holdbad = []
    93	    for m in reads:
    94	        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
    95	        if m.get("three_sec_hold") is not None and not re.search(r"hold|skip|3s|past", str(mm.get("field", "")), re.I):
    96	            holdbad.append(m["id"])
    97	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics") and m.get("three_sec_hold") is not None:
    98	            holdbad.append(m["id"])
    99	    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
   100	    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", nh >= 10 and not holdbad, f"{nh} hold values; bad {holdbad[:3]}"))
   101	    # duplicates and conflicts
   102	    keys = [m.get("idempotency_key") for m in mets]
   103	    dups = len(keys) - len(set(keys))
   104	    grp = defaultdict(list)
   105	    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
   106	    for m in reads:
   107	        if m.get("window") and m["id"] not in superseded:
   108	            grp[(m["post_id"], m["window"], m["source"])].append(m)
   109	    conf = [g for g in grp.values() if len(g) > 1]
   110	    cflag = all(re.search(r"disput", json.dumps(x)) for g in conf for x in g)
   111	    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked {cflag}"))
   112	    # joins
   113	    spec_by_post = {s.get("post_id"): s for s in specs}
   114	    orph = [p for p in posts if p not in spec_by_post or spec_by_post[p].get("script_id") not in scripts]
   115	    orph_m = [m["id"] for m in mets if m["post_id"] not in posts]
   116	    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
   117	    # planted orphan: the same join logic, run on a copy with one spec removed
   118	    sp2 = [s for s in specs if s.get("post_id") != next(iter(posts))]
   119	    sb = {s.get("post_id"): s for s in sp2}
   120	    parts.append(("planted: remove one post's spec and this join check reports that post as an orphan", [p for p in posts if p not in sb] == [next(iter(posts))], ""))
   121	    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
   122	    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
   123	    return ctx.all_of(parts)
===== 08-audit/checks/H2.py
     1	"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
     2	no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
     3	spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
     4	rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
     5	import html
     6	import re
     7	import shutil
     8	import sqlite3
     9	
    10	from verify import checklib
    11	
    12	L = "07-outputs/acceptance-01/learning"
    13	SECS = ["business", "content", "rehearsal", "production", "checks"]
    14	
    15	
    16	def run(ctx):
    17	    parts = []
    18	    t = ctx.text(f"{L}/dashboard.html")
    19	    pos = {s: t.find(f'id="{s}"') for s in SECS}
    20	    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
    21	    biz = t[pos["business"]:pos["content"]] if pos["business"] > 0 else ""
    22	    want = ["Paid pilots", "Accepted work", "Cash collected", "Booked calls"]
    23	    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
    24	    reh_ids = [i for i in re.findall(r'data-figure="([^"]+)"', t) if i.startswith(("views7d:", "reh_"))]
    25	    rs, re_ = pos["rehearsal"], pos["production"]
    26	    outside = [i for i in reh_ids if not (rs < t.find(f'data-figure="{i}"') < re_)]
    27	    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
    28	    ext = re.findall(r"""(?:src|href|action)=["'](?!#|data:)[^"']+""", t) + re.findall(r"@import|url\((?!['\"]?data:)", t)
    29	    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    30	    # SQL on the page, run here
    31	    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    32	    vals = dict(re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"', t))
    33	    tmp = checklib.tempdir("h2-")
    34	    mism, nq = [], 0
    35	    try:
    36	        shutil.copy(ctx.path("data/engine.sqlite"), tmp / "e.sqlite")
    37	        con = sqlite3.connect(str(tmp / "e.sqlite"))
    38	        for fid, _, _, chk in rows:
    39	            m = re.search(r"<pre>(.*?)</pre>", chk, re.S)
    40	            if not m:
    41	                continue
    42	            nq += 1
    43	            try:
    44	                r = con.execute(html.unescape(m.group(1))).fetchall()
    45	                v = r[0][0] if r else None
    46	                ok = abs(float(vals.get(fid)) - float(v)) <= 1e-6 * max(1.0, abs(float(v)))
    47	            except Exception as e:
    48	                ok = False
    49	                v = f"error {str(e)[:40]}"
    50	            if not ok:
    51	                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
    52	        con.close()
    53	    finally:
    54	        checklib.rmtree(tmp)
    55	    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL run here on a copy of data/engine.sqlite", nq >= 40 and not mism, f"{nq} queries run; mismatches {mism[:3]}"))
    56	    # independent recompute from the JSONL rows
    57	    assets = len(ctx.jsonl("data/assets.jsonl"))
    58	    shown = vals.get("prod_assets")
    59	    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
    60	    bad_v = []
    61	    for fid, v in vals.items():
    62	        if fid.startswith("views7d:"):
    63	            pid = fid.split(":", 1)[1]
    64	            mm = [m for m in mets if m["post_id"] == pid and m.get("views") is not None]
    65	            if len(mm) != 1 or str(mm[0]["views"]) != str(v).replace(",", "").split(".")[0]:
    66	                bad_v.append(fid)
    67	    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    68	    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    69	    # monday.md
    70	    md = ctx.text(f"{L}/monday.md")
    71	    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    72	    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    73	    nw = len(re.findall(r"^\| pst_", win, re.M))
    74	    nl = len(re.findall(r"^\| pst_", los, re.M))
    75	    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    76	    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    77	    npost = len(ctx.jsonl("data/_rehearsal/posts.jsonl"))
    78	    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' because fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
    79	                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and "not tuned" in md and npost < 30,
    80	                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    81	    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    82	    rec = ctx.json(f"{L}/checks/H2.json", {}) or {}
    83	    parts.append(("the recorded learn verify result lists no failed check", rec.get("id") == "H2" and not rec.get("failed") and rec.get("ok") is not False, f"failed {rec.get('failed')}"))
    84	    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    85	    pend = []
    86	    hh = ctx.text(f"{L}/human-H2.md")
    87	    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
    88	        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    89	    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
    90	
    91	
    92	def json_disputed(m):
    93	    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True
===== 08-audit/checks/I1.py
     1	"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
     2	above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
     3	dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
     4	key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
     5	import json
     6	import re
     7	
     8	from verify import checklib
     9	
    10	J = "04-agents/judges"
    11	TYPES = ["video", "still", "script", "email", "aeo", "digest"]
    12	BANNED = re.compile(r"\b(?:opus|sonnet|haiku|claude|anthropic|gpt|chatgpt|openai|codex|gemini|carbon|grok|xai|deepseek|astra|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    18	    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    19	    for t in TYPES:
    20	        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
    21	        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
    22	        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
    23	        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
    24	        active, fam, why = [], set(), []
    25	        for j, v in (cal.get("judges") or {}).items():
    26	            am, sm = v.get("anchor_means") or {}, v.get("slop_means") or {}
    27	            ranks = len(am) >= 3 and len(sm) >= 3 and min(am.values()) > max(sm.values())
    28	            runs = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == {k: judges.get(j, {}).get(k) for k in ("backend", "family", "model")}][-3:]
    29	            stable = len(runs) == 3 and all(h.get("valid") for h in runs)
    30	            if ranks and stable and v.get("valid"):
    31	                active.append(j)
    32	                fam.add(judges[j]["family"])
    33	            else:
    34	                logged = any(d.get("judge") == j and d.get("type") == t for d in drop)
    35	                why.append(f"{j} {'ranks' if ranks else 'does not rank'}, last three runs {'valid' if stable else 'not all valid'}, {'dropped and logged' if logged else 'NOT logged'}")
    36	                if not logged and not (ranks and stable):
    37	                    active.append(None)
    38	        ok = len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active and sorted(x for x in active if x) == sorted(cal.get("active", []))
    39	        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives (every anchor mean above every slop mean, last three runs valid under the current model); at least three families; every dropped judge logged",
    40	                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; {'; '.join(why)}"))
    41	    mod = ctx.json(f"{J}/modality.json", {}) or {}
    42	    bad = []
    43	    for j, v in (mod.get("judges") or {}).items():
    44	        for m in ("text", "frames", "video"):
    45	            r = v.get(m) or {}
    46	            if not r.get("attempted") or (r.get("accepted") and (not r.get("expected") or r.get("expected") not in str(r.get("reply_excerpt", "")))):
    47	                bad.append(f"{j}/{m}")
    48	            if not r.get("accepted") and not r.get("error") and not r.get("saw_decoy_only"):
    49	                bad.append(f"{j}/{m} refused with no reason")
    50	    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
    51	    # blind pack lint, own scan
    52	    hits, nfiles = [], 0
    53	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack/judges")):
    54	        for f in pack.rglob("*"):
    55	            if f.is_file() and f.suffix in (".txt", ".md", ".vtt", ".json", ".html"):
    56	                nfiles += 1
    57	                m = BANNED.search(f.read_text(errors="ignore"))
    58	                if m:
    59	                    hits.append(f"{f.relative_to(ctx.root)} '{m.group(0)}'")
    60	    parts.append(("no judge folder of any blind pack holds a model, vendor, QC or prompt name (this check's own scan of every text file)", nfiles >= 20 and not hits, f"{nfiles} files scanned; hits {hits[:3]}"))
    61	    # sealed key
    62	    unsealed = []
    63	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack")):
    64	        led = [json.loads(l) for l in pack.joinpath("ledger.jsonl").read_text().splitlines() if l.strip()] if pack.joinpath("ledger.jsonl").exists() else []
    65	        locks = {r.get("data", {}).get("judge") for r in led if r.get("event") == "lock"}
    66	        exp = {e["judge"] for r in led if r.get("event") == "init" for e in r.get("data", {}).get("expected", [])}
    67	        if (pack / "sealed" / "key.opened.json").exists() and not (exp and exp <= locks):
    68	            unsealed.append(str(pack.relative_to(ctx.root)))
    69	    parts.append(("no pack's key was opened before every expected judge had a lock row in its ledger", not unsealed, f"opened early {unsealed[:2]}"))
    70	    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
    71	    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
    72	    return ctx.all_of(parts)
===== 08-audit/checks/I2.py
     1	"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
     2	that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
     3	slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	B = "08-audit/acceptance-01/blind"
    10	
    11	
    12	def verdict_ok(v):
    13	    bad, fam = [], set()
    14	    for jn, j in (v.get("judges") or {}).items():
    15	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
    16	        others = [x for r, x in roles.items() if r != "candidate"]
    17	        if m is not None and dims and len(dims) >= 6 and m >= 4.4 and all(x >= 4.0 for x in dims.values()) and others and len(others) >= 4 and roles.get("candidate") is not None and roles["candidate"] > max(others):
    18	            fam.add(j.get("family"))
    19	        else:
    20	            bad.append(f"{jn}")
    21	    return not bad and len(fam) >= 3, bad, fam
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {})
    27	    summ = ctx.json(f"{B}/summary.json", {}) or {}
    28	    for kind, ids in req.items():
    29	        for ex in ids:
    30	            vs = []
    31	            for p in ctx.path(f"{B}/{kind}").glob("*/verdict.json") if ctx.path(f"{B}/{kind}").is_dir() else []:
    32	                sub = p.parent.name
    33	                if re.fullmatch(re.escape(ex) + r"(?:-r\d+)?", sub):
    34	                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
    35	            vs.sort(key=lambda x: x[1].get("checked_at", ""))
    36	            if not vs:
    37	                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
    38	                continue
    39	            sub, v, p = vs[-1]
    40	            ok, bad, fam = verdict_ok(v)
    41	            ballots = list((p.parent / "pack" / "ballots").glob("*.json")) if (p.parent / "pack" / "ballots").is_dir() else []
    42	            cite_bad = []
    43	            for b in ballots:
    44	                bj = json.loads(b.read_text())
    45	                for lab, it in (bj.get("items") or {}).items():
    46	                    if not it.get("last_third") and not it.get("last_third_at"):
    47	                        cite_bad.append(f"{b.stem}/{lab} no last-third observation")
    48	                    for d, c in (it.get("cites") or {}).items():
    49	                        if not c.get("at") or not c.get("note"):
    50	                            cite_bad.append(f"{b.stem}/{lab}/{d}")
    51	            parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families) and every ballot cites each dimension plus one last-third observation",
    52	                          ok and not cite_bad and bool(ballots) and v.get("candidate_sha256"), f"{sub}: judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}"))
    53	    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    54	    return ctx.all_of(parts)
===== 08-audit/checks/I3.py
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
===== 08-audit/checks/I4.py
     1	"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
     2	its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
     3	that each of its eight sections was a complete read-only gpt-6-astra session that never touched a verifier output, then
     4	compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
     5	the comparison with a reason for every difference to checks/I4-comparison.md."""
     6	import json
     7	
     8	from verify import astra, index as idx, runner
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    root = ctx.root
    15	    data = astra.read(root)
    16	    parts.append(("08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block", bool(data) and data.get("schema") == "astra-v1" and data.get("model") == "gpt-6-astra", f"model {(data or {}).get('model')}"))
    17	    if not data:
    18	        return ctx.all_of(parts)
    19	    now_o = idx.digest_of_outputs(root)
    20	    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    21	    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
    22	                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
    23	    tx = data.get("transcripts", {})
    24	    bad = [k for k, t in tx.items() if not (t.get("model_ok") and t.get("read_only") and not t.get("touched_verifier_output") and t.get("exit") == 0)]
    25	    hashed = [k for k, t in tx.items() if not (root / t.get("path", "x")).is_file() or sha256_file(root / t["path"]) != t.get("sha256")]
    26	    parts.append(("all 8 Astra sections are complete sessions: model gpt-6-astra, read-only sandbox, exit 0, no command touched score.json, scorecard.md or the checks folder, and each transcript hashes as recorded",
    27	                  len(tx) == len(astra.SECTIONS) and not bad and not hashed and not data.get("missing") and not data.get("problems"), f"{len(tx)} sections; bad {bad}; changed {hashed}; missing rows {data.get('missing')}; problems {data.get('problems')}"))
    28	    rows = [r for r in getattr(ctx.shared, "rows", [])]
    29	    cmp = astra.compare(ctx.shared.results, data, rows)
    30	    gap = abs(cmp["code"] - cmp["astra"])
    31	    parts.append(("Astra's total is within 2 points of the code total over the same 98 points", cmp["rows"] >= 45 and gap <= 2, f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows"))
    32	    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
    33	    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
    34	    # the Astra total in the scorecard equals the sum of its own row statuses
    35	    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
    36	    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
    37	    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
    38	    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
    39	    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
    40	    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
    41	    # write the comparison
    42	    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
    43	             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
    44	    for d in cmp["differences"]:
    45	        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
    46	    if not cmp["differences"]:
    47	        lines.append("| none | | | | |")
    48	    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
    49	    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    50	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do echo "===== $f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
===== 03-pipelines/verify/runner.py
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
===== 03-pipelines/verify/ctx.py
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
===== 03-pipelines/verify/checklib.py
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
===== 03-pipelines/verify/codegate.py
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

codex
I’ve narrowed the review to the six checks and their actual dependencies. I’m now testing the high-risk paths: empty inputs, stale/self-produced evidence, quarantine handling, human-gate semantics, and command side effects.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/ctx.py | sed -n '99,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/checklib.py | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"def all_of|class Shared|def jsonl|def cmd|def sh|def engine|human\\(|recorded|def verify_row|RECORDS|CHANNEL|def digest_for\" 03-pipelines/verify 03-pipelines/gate | head -n 240" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/gate/envelope.py:134:def short(d: str) -> str:
03-pipelines/verify/astra.py:244:                why = "code: no blocker recorded"
03-pipelines/verify/astra.py:248:            if not why or not ar or why.endswith("no blocker recorded"):
03-pipelines/verify/ctx.py:83:class Shared:
03-pipelines/verify/ctx.py:125:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:158:    def jsonl(self, rel: str | Path) -> list[dict]:
03-pipelines/verify/ctx.py:200:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:230:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:255:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/checklib.py:133:def cmd_json(cmd):
03-pipelines/verify/checklib.py:153:def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
03-pipelines/verify/checklib.py:160:    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
03-pipelines/verify/checklib.py:235:    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
03-pipelines/verify/cli.py:104:        print("recorded: " + (", ".join(done) or "none"))
03-pipelines/verify/cli.py:107:        print(f"recorded {row['id']} by {row['person']}")
03-pipelines/gate/spend.py:4:    recorded with `budget.record` and counted by the spend sink.
03-pipelines/gate/spend.py:67:                    out["reasons"].append(f"job {job_id} is already recorded as {hit.get('amount')} {hit.get('unit')} "
03-pipelines/gate/spend.py:71:                           reasons=[f"job {job_id} is already recorded ({hit['id']}); nothing new was written"])
03-pipelines/gate/core.py:13:  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
03-pipelines/gate/core.py:50:    def short(self) -> str | None:
03-pipelines/gate/core.py:103:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:106:        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
03-pipelines/gate/core.py:111:            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
03-pipelines/gate/core.py:117:            why.append("no review card is recorded for this digest")
03-pipelines/gate/core.py:127:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:286:    def test_a_real_reply_is_recorded_and_reverified(self):
03-pipelines/verify/tests/test_verify.py:290:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:312:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:316:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:320:        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
03-pipelines/verify/decisions.py:6:  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
03-pipelines/verify/decisions.py:11:A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
03-pipelines/verify/decisions.py:16:  * has the same text hash it had when it was recorded, and
03-pipelines/verify/decisions.py:18:The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
03-pipelines/verify/decisions.py:36:CHANNEL = "C0CGC45FS2E"
03-pipelines/verify/decisions.py:48:RECORDS: list[dict] = [
03-pipelines/verify/decisions.py:78:     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
03-pipelines/verify/decisions.py:92:def digest_for(root: Path, rec: dict) -> str:
03-pipelines/verify/decisions.py:120:def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
03-pipelines/verify/decisions.py:121:    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
03-pipelines/verify/decisions.py:123:    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
03-pipelines/verify/decisions.py:132:        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
03-pipelines/verify/decisions.py:142:        return False, "the message author is not the recorded person"
03-pipelines/verify/decisions.py:147:    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
03-pipelines/verify/decisions.py:151:    for spec in RECORDS:
03-pipelines/verify/decisions.py:153:        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
03-pipelines/verify/decisions.py:155:            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
03-pipelines/verify/decisions.py:163:            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
03-pipelines/verify/decisions.py:171:    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
03-pipelines/verify/decisions.py:174:    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
03-pipelines/verify/decisions.py:192:    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
03-pipelines/verify/decisions.py:195:           "recorded_at": now()}
03-pipelines/verify/decisions.py:205:    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
03-pipelines/verify/decisions.py:220:    for spec in RECORDS:
03-pipelines/verify/decisions.py:221:        if st[spec["id"]]["state"] == "recorded":
03-pipelines/verify/decisions.py:272:    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
03-pipelines/verify/decisions.py:276:    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
03-pipelines/verify/decisions.py:279:    for spec in RECORDS:
03-pipelines/verify/decisions.py:281:        if s["state"] == "recorded":
03-pipelines/verify/decisions.py:299:    for spec in RECORDS:
03-pipelines/verify/decisions.py:300:        if st[spec["id"]]["state"] == "recorded":
03-pipelines/verify/decisions.py:315:    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
03-pipelines/verify/decisions.py:316:           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
03-pipelines/gate/ledger.py:13:  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
03-pipelines/gate/ledger.py:147:    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
03-pipelines/gate/ledger.py:181:    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
03-pipelines/gate/ledger.py:248:                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
03-pipelines/gate/ledger.py:254:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:258:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:263:                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:266:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:269:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:274:            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:286:            audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:289:        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}
03-pipelines/gate/ledger.py:323:    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
03-pipelines/gate/ledger.py:332:                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
03-pipelines/gate/ledger.py:339:                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
03-pipelines/gate/ledger.py:348:                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
03-pipelines/verify/codegate.py:6:  * the file's current bytes hash to the recorded SHA-256,
03-pipelines/verify/codegate.py:7:  * the transcript exists and hashes to the recorded transcript SHA-256,
03-pipelines/gate/PIPELINE.md:37:| 4 record | `engine gate ingest` | Slack thread replies | `approvals` row plus `approval.recorded` audit row | gate | none (refuses bots, edits, strangers) |
03-pipelines/verify/runner.py:8:     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
03-pipelines/verify/findings.py:40:# the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
03-pipelines/verify/findings.py:154:                     "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find 08-audit -maxdepth 4 -type f | sort | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/A1.py
08-audit/checks/A2.py
08-audit/checks/A3.py
08-audit/checks/A4.py
08-audit/checks/B1.py
08-audit/checks/B2.py
08-audit/checks/B3.py
08-audit/checks/B4.py
08-audit/checks/B5.py
08-audit/checks/C1.py
08-audit/checks/C2.py
08-audit/checks/C3.py
08-audit/checks/C4.py
08-audit/checks/D1.py
08-audit/checks/D2.py
08-audit/checks/D3.py
08-audit/checks/D4.py
08-audit/checks/D5.py
08-audit/checks/D6.py
08-audit/checks/D7.py
08-audit/checks/D8.py
08-audit/checks/E1.py
08-audit/checks/E2.py
08-audit/checks/E3.py
08-audit/checks/E4.py
08-audit/checks/F1.py
08-audit/checks/F2.py
08-audit/checks/G1.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py
08-audit/checks/J1.py
08-audit/checks/K1.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'rg -n "missed_window|idempotency_key|disputed-by|metric_meta|three_sec_hold|window_of|late first|conflicting" 03-pipelines 07-outputs 08-audit | head -n 300' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
rg: 07-outputs: No such file or directory (os error 2)
03-pipelines/aeo/tracker.py:265:        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
08-audit/checks/H1.py:3:value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
08-audit/checks/H1.py:16:VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")
08-audit/checks/H1.py:23:def window_of(age):
08-audit/checks/H1.py:36:    reads = [m for m in mets if m.get("source") != "missed_window"]
08-audit/checks/H1.py:37:    missed = [m for m in mets if m.get("source") == "missed_window"]
08-audit/checks/H1.py:51:        w = window_of(age)
08-audit/checks/H1.py:57:    # a late first read cannot fill a missed window
08-audit/checks/H1.py:61:        first_missed = [m for m in w if m["source"] == "missed_window"]
08-audit/checks/H1.py:63:    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
08-audit/checks/H1.py:67:        meta = (m.get("data") or {}).get("metric_meta", {})
08-audit/checks/H1.py:89:    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
08-audit/checks/H1.py:94:        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
08-audit/checks/H1.py:95:        if m.get("three_sec_hold") is not None and not re.search(r"hold|skip|3s|past", str(mm.get("field", "")), re.I):
08-audit/checks/H1.py:97:        if m["source"] in ("tiktok_studio_csv", "youtube_analytics") and m.get("three_sec_hold") is not None:
08-audit/checks/H1.py:99:    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
08-audit/checks/H1.py:102:    keys = [m.get("idempotency_key") for m in mets]
08-audit/checks/H1.py:105:    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
08-audit/checks/A2.py:53:        a = st.append("creators", dict(row), idempotency_key="same-key")
08-audit/checks/A2.py:54:        b = st.append("creators", dict(row), idempotency_key="same-key")
08-audit/checks/A2.py:61:        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
08-audit/checks/A2.py:66:        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
03-pipelines/qc/tests/test_tick.py:119:        forged = {k: v for k, v in real.items() if k not in ("id", "created_at", "idempotency_key", "supersedes")}
08-audit/checks/H2.py:59:    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
03-pipelines/email/sendflow.py:76:        done.append(store.append("emails", row, rehearsal=rehearsal, idempotency_key=f"sent:{r['commitment']}").row["id"])
03-pipelines/email/sendflow.py:177:    return store.append("emails", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/email/cli.py:190:                rehearsal=a.rehearsal, idempotency_key=f"draft:{m.sha256}")
03-pipelines/email/suppress.py:29:        rehearsal=rehearsal, idempotency_key=f"suppress:{tag}")
03-pipelines/learn/spotcheck.py:65:    for m in ("three_sec_hold", "avg_watch_s"):
03-pipelines/learn/spotcheck.py:79:        for m in ("three_sec_hold", "avg_watch_s"):
03-pipelines/learn/calibrate.py:56:def status(store, posts: list, lifts: dict, *, rehearsal: bool, metric: str = "three_sec_hold") -> dict:
03-pipelines/email/tests/test_email_review_fixes.py:213:                          idempotency_key="legacy-suppress")
03-pipelines/stills/broll.py:394:                return store.correct("spend", rid, {"job_id": job_id}, idempotency_key=real_key(job_id)).row
03-pipelines/learn/review.py:85:                for m in ("three_sec_hold", "avg_watch_s"):
03-pipelines/learn/review.py:182:        cells = [e["post_id"], e["platform"], e["label"], _views(e), _lift(e["lift"]["three_sec_hold"]), _lift(e["lift"]["avg_watch_s"]),
03-pipelines/learn/review.py:299:            rows["review"] = store.append("reviews", row, rehearsal=rehearsal, idempotency_key=key).row["id"]
03-pipelines/intel/approval.py:149:            idempotency_key=f"crt-approve:{r['id']}:{req['digest']}")
03-pipelines/intel/runner.py:371:    res = store.append(table, row, rehearsal=cfg.rehearsal, idempotency_key=key)
03-pipelines/intel/runner.py:385:           if (r.get("idempotency_key") or "") == base or (r.get("idempotency_key") or "").startswith((base + "@", base + ":"))]
03-pipelines/intel/runner.py:392:    changes = {k: v for k, v in row.items() if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
03-pipelines/intel/runner.py:394:    res = store.correct(table, old["id"], changes, rehearsal=cfg.rehearsal, idempotency_key=key)
03-pipelines/learn/experiments.py:12:METRIC_FOR = {"first_frame_type": "three_sec_hold", "hook_type": "three_sec_hold", "template": "three_sec_hold",
03-pipelines/learn/experiments.py:14:METRIC_LABEL = {"three_sec_hold": "3-second-hold lift", "avg_watch_s": "average-watch lift"}
03-pipelines/learn/experiments.py:68:    return store.append("experiments", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/script/pipeline.py:256:                rehearsal=ctx.rehearsal, idempotency_key="evt:" + sha(",".join(sorted(g["fact_ids"])) + g["summary"]))
03-pipelines/script/pipeline.py:369:                rehearsal=ctx.rehearsal, idempotency_key=f"ide:{it['day']}:{ev['event_id']}")
03-pipelines/script/pipeline.py:398:        rehearsal=ctx.rehearsal, idempotency_key=f"hok:{item['day']}:{sha(final['text'].lower())}")
03-pipelines/script/pipeline.py:696:            row = ctx.store.correct("scripts", prior[-1]["id"], changes, rehearsal=ctx.rehearsal, idempotency_key=key).row
03-pipelines/script/pipeline.py:699:            row = ctx.store.append("scripts", sx, rehearsal=ctx.rehearsal, idempotency_key=key).row
03-pipelines/intel/inbox.py:68:                             rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/intel/inbox.py:75:                             rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/intel/inbox.py:82:                             rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/intel/inbox.py:87:                             rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/learn/join.py:68:            meta = ((row.get("data") or {}).get("metric_meta") or {}).get(name) or {}
03-pipelines/stills/tests/test_stills.py:432:        self.assertEqual(rows[0]["idempotency_key"], f"higgsfield:{FakeHF.JID}")
03-pipelines/intel/tests/test_intel_approval.py:44:                                           "data": {"channel_id": cid(i), "name": h}}, idempotency_key=f"k{i}")
03-pipelines/intel/tests/test_intel_approval.py:47:                          idempotency_key="k9")
03-pipelines/intel/tests/test_intel_approval.py:136:        self.store.correct("creators", beta["id"], {"data": {"channel_id": cid(77), "name": "beta"}}, idempotency_key="swap")
03-pipelines/intel/tests/test_intel_approval.py:168:                 rehearsal=True, idempotency_key="act")
03-pipelines/learn/dashboard.py:178:    rc("reh_missed", "Windows closed with no read", sum(1 for r in reh_m if mstore.is_missed(r)), "m.source='missed_window'")
03-pipelines/learn/dashboard.py:181:    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
03-pipelines/learn/dashboard.py:182:       f"{OKROW} AND m.three_sec_hold IS NULL")
03-pipelines/learn/dashboard.py:192:    hv = [r["three_sec_hold"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
03-pipelines/learn/dashboard.py:193:          and r.get("window") == "7d" and r.get("three_sec_hold") is not None and plat.get(r["post_id"]) == "instagram"]
03-pipelines/learn/dashboard.py:195:                                 sql=CTE + f"SELECT AVG(m.three_sec_hold) FROM reh_m m JOIN reh_p p ON p.id=m.post_id WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='instagram'")
03-pipelines/learn/dashboard.py:268:        for m, klass in (("three_sec_hold", "hold"), ("avg_watch_s", "watch")):
03-pipelines/learn/tests/test_learn.py:74:        lifts = {f"p{i}": {"metrics": {"three_sec_hold": {"lift": 0.5 + i / 20}}} for i in range(30)}
03-pipelines/learn/tests/test_learn.py:87:        for var, metric in (("hook_type", "three_sec_hold"), ("ending_type", "avg_watch_s")):
03-pipelines/learn/tests/test_learn.py:93:            other = experiments.METRIC_LABEL["avg_watch_s" if metric == "three_sec_hold" else "three_sec_hold"]
03-pipelines/learn/tests/test_learn.py:123:        self.assertIsNone(e["lift"]["three_sec_hold"])
03-pipelines/learn/tests/test_learn.py:170:        e = dict(review.build_facts(st, rehearsal=True, now=NOW)["experiment"], hypothesis="changed", metric="three_sec_hold")
03-pipelines/learn/tests/test_learn.py:176:        st.append("experiments", {**{k: v for k, v in new.items() if k not in ("id", "created_at", "idempotency_key", "rehearsal")},
03-pipelines/learn/tests/test_learn.py:177:                                  "status": "running", "supersedes": new["id"]}, rehearsal=True, idempotency_key="decide")
03-pipelines/learn/tests/test_learn.py:184:               "lift": {"three_sec_hold": None, "avg_watch_s": None},
03-pipelines/intel/tests/test_intel_p03fixes.py:67:        old = self.store.append("keywords", self.row(5), idempotency_key=base).row
03-pipelines/intel/tests/test_intel_p03fixes.py:134:                         rehearsal=True, idempotency_key="c1")
03-pipelines/intel/tests/test_intel_p03fixes.py:137:                         rehearsal=True, idempotency_key="c2")
03-pipelines/ops/runner.py:128:    return store.append("runs", row, rehearsal=rehearsal, idempotency_key=f"{run_id}:{job.name}:{event}{key_extra}").row
03-pipelines/ops/runner.py:315:                 idempotency_key=f"{run_id}:{job.name}:step{idx}")
03-pipelines/ops/runner.py:422:                     idempotency_key=f"{run_id}:{job.name}:alert")
03-pipelines/_lib/schema.py:38:    _f("idempotency_key", "str"),
03-pipelines/_lib/schema.py:165:        I("views"), F("three_sec_hold"), F("avg_watch_s"), I("sends"), I("saves"), I("follows"),
03-pipelines/measure/verify.py:81:        meta, nums, dens = d.get("metric_meta") or {}, m.get("numerators") or {}, m.get("denominators") or {}
03-pipelines/measure/verify.py:122:        meta = (m.get("data") or {}).get("metric_meta") or {}
03-pipelines/measure/verify.py:167:    return _c("a late first read does not fill a missed window", not bad and (not demo or (strays >= 1 and missed >= 1)),
03-pipelines/measure/verify.py:193:    return _c("duplicate imports dedupe; conflicting readings both stay, both marked disputed",
03-pipelines/measure/verify.py:195:              f"exact repeats left in the store: {len(dups)}; conflicting groups: {conflicts}, all rows marked disputed: {not unflagged}",
03-pipelines/measure/verify.py:201:    ok_fields = set(METRICS["three_sec_hold"].fields)
03-pipelines/measure/verify.py:204:        if is_missed(m) or m.get("three_sec_hold") is None:
03-pipelines/measure/verify.py:207:        f = (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("field")
03-pipelines/_lib/builtin_cli.py:100:        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
03-pipelines/_lib/data.py:227:                    if row.get("idempotency_key") is not None:
03-pipelines/_lib/data.py:228:                        idx.idem.setdefault(row["idempotency_key"], row)
03-pipelines/_lib/data.py:234:               idempotency_key: str | None = None) -> AppendResult:
03-pipelines/_lib/data.py:245:        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
03-pipelines/_lib/data.py:247:            row["idempotency_key"] = idem
03-pipelines/_lib/data.py:294:                idempotency_key: str | None = None) -> AppendResult:
03-pipelines/_lib/data.py:301:            if idempotency_key is not None:
03-pipelines/_lib/data.py:302:                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
03-pipelines/_lib/data.py:312:                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
03-pipelines/_lib/data.py:315:            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
03-pipelines/judge/runs.py:313:        }, rehearsal=rehearsal, idempotency_key=f"cal:{doc['pack_id']}:{j}")
03-pipelines/judge/runs.py:404:        }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:{j}")
03-pipelines/judge/runs.py:410:    }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:panel")
03-pipelines/digest/tests/test_digest_build.py:64:                         idempotency_key=f"o{i}").row
03-pipelines/digest/tests/test_digest_build.py:66:                               "source_url": o["source_url"], "rights_note": RIGHTS}, idempotency_key=f"h{i}")
03-pipelines/digest/tests/test_digest_build.py:72:                         idempotency_key=f"s{t}{j}")
03-pipelines/digest/tests/test_digest_build.py:75:                                "data": {"independent": 3}}, idempotency_key=f"t{t}")
03-pipelines/digest/tests/test_digest_build.py:80:                                 "source_url": f"https://news{j}.com/x", "rights_note": RIGHTS}, idempotency_key=f"aeo{j}")
03-pipelines/digest/tests/test_digest_build.py:85:                     idempotency_key=f"k{i}")
03-pipelines/digest/tests/test_digest_build.py:88:                                "rights_note": RIGHTS, "data": {"http": 404}}, idempotency_key="chk1")
03-pipelines/digest/tests/test_digest_build.py:293:                row = {k: v for k, v in o.items() if k not in ("id", "created_at", "idempotency_key")}
03-pipelines/digest/tests/test_digest_build.py:294:                store.append("outliers", {**row, "scanned_at": f"2026-11-{day}T00:00:00Z"}, idempotency_key=f"snap{day}")
03-pipelines/digest/build.py:175:                           rehearsal=cfg.rehearsal, idempotency_key=f"idea:{week}:{sha(i['hook'].lower())}")
03-pipelines/_lib/budget.py:126:           idempotency_key: str | None = None) -> dict:
03-pipelines/_lib/budget.py:134:    key = idempotency_key or (f"{vendor}:{job_id}" if job_id else None)
03-pipelines/_lib/budget.py:148:        return store.append("spend", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/_lib/runlog.py:47:                          idempotency_key=f"{self.run_id}:{self.step}:start")
03-pipelines/_lib/runlog.py:59:        return self.store.append("runs", row, rehearsal=self.rehearsal, idempotency_key=key).row
03-pipelines/_lib/runlog.py:68:                                 idempotency_key=f"{self.run_id}:{self.step}:end").row
03-pipelines/_lib/assets.py:60:    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
03-pipelines/_lib/models.py:252:                      idempotency_key=f"{run_id}:{step}:spend")
03-pipelines/measure/replay.py:34:        r = store.append("scripts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:script:{s['key']}")
03-pipelines/measure/replay.py:43:        r = store.append("posts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:post:{p['key']}")
03-pipelines/measure/replay.py:53:        r2 = store.append("specs", spec, rehearsal=True, idempotency_key=f"rehearsal:p11:spec:{p['key']}")
03-pipelines/measure/store.py:6:  * a window whose time is over with no read gets a "missed" row: all metrics null, a reason, source `missed_window`;
03-pipelines/measure/store.py:21:MISSED_SOURCE = "missed_window"
03-pipelines/measure/store.py:58:    data = {"status": "ok" if window else "stray", "age_h": round(age_h, 3), "metric_meta": _meta(r, window),
03-pipelines/measure/store.py:120:        res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=key)
03-pipelines/measure/store.py:141:                              idempotency_key=f"{o['id']}:disputed-by:{res.row['id']}")
03-pipelines/measure/store.py:171:                            "metric_meta": {m: {"status": UNAVAILABLE, "reason": reason} for m in METRIC_NAMES},
03-pipelines/measure/store.py:177:            res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=f"met:{p['id']}:{w}:missed")
03-pipelines/_lib/tests/_worker.py:25:        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
03-pipelines/measure/tests/test_measure.py:25:        self.assertIsNone(c(41.0))                 # the late first read in the replay
03-pipelines/measure/tests/test_measure.py:47:        c = r.values["three_sec_hold"]
03-pipelines/measure/tests/test_measure.py:54:        self.assertNotIn("three_sec_hold", r.values)
03-pipelines/measure/tests/test_measure.py:56:        self.assertIn("three_sec_hold", r.unavailable)
03-pipelines/measure/tests/test_measure.py:92:        self.assertNotIn("three_sec_hold", r.values)
03-pipelines/measure/tests/test_measure.py:128:        self.assertNotIn("three_sec_hold", r.values)
03-pipelines/measure/tests/test_measure.py:129:        self.assertIn("three_sec_hold", r.unavailable)
03-pipelines/measure/tests/test_measure.py:273:            meta = (r.get("data") or {}).get("metric_meta") or {}
03-pipelines/measure/tests/test_measure.py:308:                           "data": {"native_id": "rehearsal-ig-orphan"}}, rehearsal=True, idempotency_key="test:orphan")
03-pipelines/_lib/tests/test_runlog_call_ids.py:37:        keys = [r["idempotency_key"] if "idempotency_key" in r else r.get("id") for r in (a, b)]
03-pipelines/measure/normalise.py:101:    for m in ("three_sec_hold", "avg_watch_s"):
03-pipelines/_lib/tests/test_review_fixes.py:263:    def test_same_idempotency_key_in_live_and_rehearsal_rebuilds(self):
03-pipelines/_lib/tests/test_review_fixes.py:264:        a = self.store.append("creators", creator("a"), idempotency_key="same-key")
03-pipelines/_lib/tests/test_review_fixes.py:265:        b = self.store.append("creators", creator("a"), idempotency_key="same-key", rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:396:        a = self.store.correct("creators", r["id"], {"status": "active"}, idempotency_key="k1")
03-pipelines/_lib/tests/test_review_fixes.py:397:        b = self.store.correct("creators", r["id"], {"status": "active"}, idempotency_key="k1")
03-pipelines/measure/definitions.py:5:timezone and a native window in `numerators`, `denominators` and `data.metric_meta`.
03-pipelines/measure/definitions.py:40:    Metric("three_sec_hold", "ratio", "share of plays", "3-second hold",
03-pipelines/measure/definitions.py:42:           ("reels_skip_rate", "three_sec_hold", "viewed_past_3s_rate")),
03-pipelines/measure/definitions.py:55:LIFT_METRICS: tuple[str, ...] = ("three_sec_hold", "avg_watch_s")
03-pipelines/measure/PIPELINE.md:29:- A late first read is stored as a stray (window empty). It never fills a missed window. The missed window gets its own "missed" row.
03-pipelines/measure/PIPELINE.md:32:- Each metric keeps `numerators`, `denominators` and `data.metric_meta[metric]` with source, timezone, window, native window and field. Counts use a denominator of 1.
03-pipelines/_lib/tests/test_data.py:44:    def test_shared_idempotency_keys_write_once_across_processes(self):
03-pipelines/_lib/tests/test_data.py:51:        keys = [r["idempotency_key"] for r in rows]
03-pipelines/_lib/tests/test_data.py:101:    def test_repeated_idempotency_key_writes_once(self):
03-pipelines/_lib/tests/test_data.py:102:        r1 = self.store.append("creators", creator("a"), idempotency_key="k-1")
03-pipelines/_lib/tests/test_data.py:103:        r2 = self.store.append("creators", creator("a"), idempotency_key="k-1")
03-pipelines/_lib/tests/test_data.py:104:        r3 = self.store.append("creators", creator("different"), idempotency_key="k-1")
03-pipelines/_lib/tests/test_data.py:113:        self.store.append("creators", creator("a"), idempotency_key="shared")
03-pipelines/_lib/tests/test_data.py:115:                                          "rights_note": "test"}, idempotency_key="shared")
03-pipelines/measure/parsers.py:70:                    r.values["three_sec_hold"] = cell
03-pipelines/measure/parsers.py:113:            r.unavailable["three_sec_hold"] = "YouTube Analytics has no 3-second field; average view duration is not a hold"
03-pipelines/measure/parsers.py:195:            r.unavailable["three_sec_hold"] = "TikTok Studio has no 3-second field; average watch time is not a hold"
03-pipelines/measure/parsers.py:229:            if f.get("three_sec_hold") is not None:
03-pipelines/measure/parsers.py:230:                cell = hold_cell(f["three_sec_hold"], views, "three_sec_hold", is_hold=True)
03-pipelines/measure/parsers.py:232:                    r.values["three_sec_hold"] = cell
03-pipelines/gate/ledger.py:44:    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/gate/ledger.py:156:                        idempotency_key=f"{status}:{row['id']}")
03-pipelines/gate/ledger.py:252:            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:261:            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:280:        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:306:                            rehearsal=rehearsal, idempotency_key=f"consume:{root}")
03-pipelines/gate/spend.py:125:                                    rehearsal=rehearsal, store=store, idempotency_key=f"spend:{dec.approval_id}")
03-pipelines/measure/replay/generate.py:6:4 YouTube) with three reads each, built to exercise every rule of H1 (a late first read, a duplicate file,
03-pipelines/measure/replay/generate.py:7:a conflicting re-check, a metric that is not available, a screenshot read). The structure of the 10 scripts

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find 03-pipelines -path '*measure*' -o -path '*learn*' -o -path '*judge*' | sort | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/intel/judge.py
03-pipelines/intel/tests/test_intel_judge.py
03-pipelines/judge
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/__init__.py
03-pipelines/judge/cli.py
03-pipelines/judge/core.py
03-pipelines/judge/matched.py
03-pipelines/judge/panel.py
03-pipelines/judge/pngmake.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/runs.py
03-pipelines/judge/tests
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/learn
03-pipelines/learn/PIPELINE.md
03-pipelines/learn/__init__.py
03-pipelines/learn/calibrate.py
03-pipelines/learn/cli.py
03-pipelines/learn/dashboard.py
03-pipelines/learn/experiments.py
03-pipelines/learn/join.py
03-pipelines/learn/lift.py
03-pipelines/learn/review.py
03-pipelines/learn/spotcheck.py
03-pipelines/learn/tests
03-pipelines/learn/tests/__init__.py
03-pipelines/learn/tests/test_learn.py
03-pipelines/learn/verify.py
03-pipelines/measure
03-pipelines/measure/PIPELINE.md
03-pipelines/measure/__init__.py
03-pipelines/measure/business.py
03-pipelines/measure/cli.py
03-pipelines/measure/definitions.py
03-pipelines/measure/normalise.py
03-pipelines/measure/parsers.py
03-pipelines/measure/replay
03-pipelines/measure/replay.py
03-pipelines/measure/replay/generate.py
03-pipelines/measure/replay/ig_insights.json
03-pipelines/measure/replay/ig_insights_dup.json
03-pipelines/measure/replay/ig_insights_recheck.json
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/replay/posts.json
03-pipelines/measure/replay/replay.json
03-pipelines/measure/replay/tiktok
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-7d.csv
03-pipelines/measure/replay/youtube_analytics.json
03-pipelines/measure/store.py
03-pipelines/measure/tests
03-pipelines/measure/tests/__init__.py
03-pipelines/measure/tests/test_measure.py
03-pipelines/measure/verify.py
03-pipelines/measure/windows.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find data 07-outputs 08-audit/acceptance-01 04-agents/judges -maxdepth 4 -type f 2>/dev/null | sort | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
04-agents/judges/aeo/anchors-private/cloudflare-cdn.md
04-agents/judges/aeo/anchors-private/cloudflare-ddos.md
04-agents/judges/aeo/anchors-private/cloudflare-dns.md
04-agents/judges/aeo/anchors.json
04-agents/judges/aeo/calibration-history.jsonl
04-agents/judges/aeo/calibration.json
04-agents/judges/aeo/rubric.json
04-agents/judges/aeo/slop/slop-1.md
04-agents/judges/aeo/slop/slop-2.md
04-agents/judges/aeo/slop/slop-3.md
04-agents/judges/aeo/slop/slop.json
04-agents/judges/digest/anchors-private/importai-474.md
04-agents/judges/digest/anchors-private/importai-477.md
04-agents/judges/digest/anchors-private/importai-481.md
04-agents/judges/digest/anchors.json
04-agents/judges/digest/calibration-history.jsonl
04-agents/judges/digest/calibration.json
04-agents/judges/digest/rubric.json
04-agents/judges/digest/slop/slop-1.md
04-agents/judges/digest/slop/slop-2.md
04-agents/judges/digest/slop/slop-3.md
04-agents/judges/digest/slop/slop.json
04-agents/judges/email/anchors-private/notesnook.txt
04-agents/judges/email/anchors-private/sila.txt
04-agents/judges/email/anchors-private/speechling.txt
04-agents/judges/email/anchors.json
04-agents/judges/email/calibration-history.jsonl
04-agents/judges/email/calibration.json
04-agents/judges/email/rubric.json
04-agents/judges/email/slop/slop-1.txt
04-agents/judges/email/slop/slop-2.txt
04-agents/judges/email/slop/slop-3.txt
04-agents/judges/email/slop/slop.json
04-agents/judges/judges.json
04-agents/judges/modality.json
04-agents/judges/required-examples.json
04-agents/judges/scale.json
04-agents/judges/script/anchors-private/founder-edit-take.txt
04-agents/judges/script/anchors-private/jobs-calligraphy.txt
04-agents/judges/script/anchors-private/sivers-movement.txt
04-agents/judges/script/anchors.json
04-agents/judges/script/calibration-history.jsonl
04-agents/judges/script/calibration.json
04-agents/judges/script/rubric.json
04-agents/judges/script/slop/slop-1.txt
04-agents/judges/script/slop/slop-2.txt
04-agents/judges/script/slop/slop-3.txt
04-agents/judges/script/slop/slop.json
04-agents/judges/still/anchors-private/linear.app.png
04-agents/judges/still/anchors-private/resend.com.png
04-agents/judges/still/anchors-private/stripe.com.png
04-agents/judges/still/anchors.json
04-agents/judges/still/calibration-history.jsonl
04-agents/judges/still/calibration.json
04-agents/judges/still/rubric.json
04-agents/judges/still/slop/slop-1.png
04-agents/judges/still/slop/slop-2.png
04-agents/judges/still/slop/slop-3.png
04-agents/judges/still/slop/slop.json
04-agents/judges/video/anchors-private/fireship-redis/f01.png
04-agents/judges/video/anchors-private/fireship-redis/f02.png
04-agents/judges/video/anchors-private/fireship-redis/f03.png
04-agents/judges/video/anchors-private/fireship-redis/f04.png
04-agents/judges/video/anchors-private/fireship-redis/f05.png
04-agents/judges/video/anchors-private/fireship-redis/f06.png
04-agents/judges/video/anchors-private/fireship-redis/f07.png
04-agents/judges/video/anchors-private/fireship-redis/timeline.json
04-agents/judges/video/anchors-private/fireship-redis/transcript.txt
04-agents/judges/video/anchors-private/sizzle-founder-take/f01.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f02.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f03.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f04.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f05.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f06.png
04-agents/judges/video/anchors-private/sizzle-founder-take/f07.png
04-agents/judges/video/anchors-private/sizzle-founder-take/timeline.json
04-agents/judges/video/anchors-private/sizzle-founder-take/transcript.txt
04-agents/judges/video/anchors-private/spline-intro/f01.png
04-agents/judges/video/anchors-private/spline-intro/f02.png
04-agents/judges/video/anchors-private/spline-intro/f03.png
04-agents/judges/video/anchors-private/spline-intro/f04.png
04-agents/judges/video/anchors-private/spline-intro/f05.png
04-agents/judges/video/anchors-private/spline-intro/f06.png
04-agents/judges/video/anchors-private/spline-intro/f07.png
04-agents/judges/video/anchors-private/spline-intro/timeline.json
04-agents/judges/video/anchors-private/spline-intro/transcript.txt
04-agents/judges/video/anchors.json
04-agents/judges/video/calibration-history.jsonl
04-agents/judges/video/calibration.json
04-agents/judges/video/rubric.json
04-agents/judges/video/slop/slop-1/f01.png
04-agents/judges/video/slop/slop-1/f02.png
04-agents/judges/video/slop/slop-1/f03.png
04-agents/judges/video/slop/slop-1/f04.png
04-agents/judges/video/slop/slop-1/f05.png
04-agents/judges/video/slop/slop-1/f06.png
04-agents/judges/video/slop/slop-1/f07.png
04-agents/judges/video/slop/slop-1/timeline.json
04-agents/judges/video/slop/slop-1/transcript.txt
04-agents/judges/video/slop/slop-2/f01.png
04-agents/judges/video/slop/slop-2/f02.png
04-agents/judges/video/slop/slop-2/f03.png
04-agents/judges/video/slop/slop-2/f04.png
04-agents/judges/video/slop/slop-2/f05.png
04-agents/judges/video/slop/slop-2/f06.png
04-agents/judges/video/slop/slop-2/f07.png
04-agents/judges/video/slop/slop-2/timeline.json
04-agents/judges/video/slop/slop-2/transcript.txt
04-agents/judges/video/slop/slop-3/f01.png
04-agents/judges/video/slop/slop-3/f02.png
04-agents/judges/video/slop/slop-3/f03.png
04-agents/judges/video/slop/slop-3/f04.png
04-agents/judges/video/slop/slop-3/f05.png
04-agents/judges/video/slop/slop-3/f06.png
04-agents/judges/video/slop/slop-3/f07.png
04-agents/judges/video/slop/slop-3/timeline.json
04-agents/judges/video/slop/slop-3/transcript.txt
04-agents/judges/video/slop/slop.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/judge/runs.py | sed -n '240,440p'; nl -ba 03-pipelines/judge/core.py | sed -n '1,260p'; nl -ba 03-pipelines/judge/panel.py | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   240	        fp = fingerprint(registry, j)
   241	        if j in verdicts:
   242	            v = verdicts[j]
   243	            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, **v}
   244	        else:
   245	            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, "valid": False,
   246	                                "reasons": [f"no usable ballot: {failed.get(j)}"]}
   247	        v = result_judges[j]
   248	        if not v["valid"]:
   249	            log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": fam, "pack": core.rel(pdir),
   250	                         "run": run_no, "why": v["reasons"]})
   251	        hist_rows.append({"schema": CAL_SCHEMA, "at": utc_now(), "type": type_, "judge": j, "fingerprint": fp,
   252	                          "valid": bool(v["valid"]), "reasons": v["reasons"], "pack_id": pub["pack_id"],
   253	                          "pack": core.rel(pdir), "anchor_means": v.get("anchor_means"),
   254	                          "slop_means": v.get("slop_means"), "rehearsal": bool(rehearsal)})
   255	    for j, why in no.items():
   256	        result_judges[j] = {"family": registry[j]["family"], "model": registry[j]["model"],
   257	                            "fingerprint": fingerprint(registry, j), "valid": False,
   258	                            "reasons": [why], "not_run": True}
   259	        log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": registry[j]["family"],
   260	                     "pack": None, "run": run_no, "why": [why]})
   261	    if not rehearsal:
   262	        append_history(type_, hist_rows)
   263	    state = compute_active(type_, registry) if not rehearsal else {
   264	        j: {"active": bool(v["valid"]), "recent": [bool(v["valid"])], "runs_under_fingerprint": 1,
   265	            "fingerprint": v["fingerprint"]} for j, v in result_judges.items()}
   266	    for j, st_ in state.items():
   267	        if j in result_judges:
   268	            result_judges[j]["active"] = st_["active"]
   269	            result_judges[j]["recent"] = st_["recent"]
   270	    active = sorted(j for j, st_ in state.items() if st_["active"])
   271	    fams = sorted({registry[j]["family"] for j in active})
   272	    doc = {
   273	        "schema": CAL_SCHEMA, "type": type_, "modality": modality, "calibrated_at": utc_now(),
   274	        "probe_id": probe_doc["probe_id"],
   275	        "pack": core.rel(pdir), "pack_id": pub["pack_id"], "key_commitment": pub["key_commitment"],
   276	        "anchors": [{"role": f"anchor-{n}", **{k: a[k] for k in ("id", "url")}} for n, a in enumerate(load_anchors(type_), 1)],
   277	        "slop_controls": [{"role": f"slop-{n}", **{k: s[k] for k in ("id", "recipe")}} for n, s in enumerate(load_slop(type_), 1)],
   278	        "judges": result_judges, "active": active, "active_families": fams,
   279	        "eligible": len(fams) >= core.PASS_RULE["min_families"],
   280	        "rule": f"a judge is active only when its last {CAL_RUNS_REQUIRED} calibration runs under its current "
   281	                "backend, model and family were all valid (every anchor mean strictly above every slop mean and "
   282	                "the forced ranking puts all anchors first); failed runs stay in the window; at least 3 active "
   283	                "families make the type eligible",
   284	    }
   285	    atomic_write_json(pdir / "calibration-result.json", doc)
   286	    if not rehearsal:
   287	        atomic_write_json(type_dir(type_) / "calibration.json", doc)
   288	        write_calibration_rows(doc, rehearsal=rehearsal)
   289	    say(f"calibrate {type_} run {run_no}: active {active} families {fams} eligible {doc['eligible']}")
   290	    return doc
   291	
   292	
   293	def _open_reduced(pdir: Path, expected: dict[str, str], returned: set[str]) -> dict | None:
   294	    """Calibration may decide with the judges that returned. The pack's expectation is narrowed by an
   295	    explicit, logged and authenticated ledger event, and only then does the key open."""
   296	    missing = sorted(set(expected) - returned)
   297	    core.narrow_pack(pdir, missing)
   298	    return core.open_key(pdir, allow_narrowed=True)
   299	
   300	
   301	def write_calibration_rows(doc: dict, *, rehearsal: bool = False) -> None:
   302	    st = datamod.default_store()
   303	    for j, v in doc["judges"].items():
   304	        st.append("judgements", {
   305	            "judge": j, "subject_id": f"calibration:{doc['type']}", "family": v["family"],
   306	            "modality": doc["modality"], "passed": bool(v["valid"]), "sealed": True,
   307	            "mean": None, "scores": {"anchor_means": v.get("anchor_means"), "slop_means": v.get("slop_means")},
   308	            "verdict": {"valid": v["valid"], "reasons": v["reasons"], "ranking": v.get("ranking"),
   309	                        "pack": doc["pack"]},
   310	            "blind_pack_sha256": doc["key_commitment"],
   311	            "rights_note": RIGHTS, "source_url": doc["anchors"][0]["url"],
   312	            "data": {"kind": "calibration", "type": doc["type"], "pack_id": doc["pack_id"]},
   313	        }, rehearsal=rehearsal, idempotency_key=f"cal:{doc['pack_id']}:{j}")
   314	
   315	
   316	# ---- real panel run ---------------------------------------------------------------------------------
   317	def active_judges(type_: str, registry: dict | None = None) -> tuple[dict[str, str], dict]:
   318	    """The judges allowed to score a real asset: recomputed from the calibration history and the *current*
   319	    registry, so a judge whose backend, model or family changed since it was calibrated is not active."""
   320	    p = type_dir(type_) / "calibration.json"
   321	    if not p.is_file():
   322	        raise core.JudgeError(f"{type_} is not calibrated: run `engine judge calibrate {type_}`")
   323	    cal = json.loads(p.read_text("utf-8"))
   324	    if cal.get("schema") != CAL_SCHEMA:
   325	        raise core.JudgeError(f"{type_}: the calibration was made under an older ballot format; run "
   326	                              f"`engine judge calibrate {type_}` again")
   327	    registry = registry or panel.load_registry()
   328	    state = compute_active(type_, registry)
   329	    active = {j: registry[j]["family"] for j, st_ in state.items() if st_["active"]}
   330	    fams = sorted(set(active.values()))
   331	    if len(fams) < core.PASS_RULE["min_families"]:
   332	        raise core.JudgeError(f"{type_} has only {len(fams)} active family(ies); "
   333	                              f"at least {core.PASS_RULE['min_families']} are needed")
   334	    return active, {**cal, "active": sorted(active), "active_families": fams}
   335	
   336	
   337	_REVISION = re.compile(r"-r(\d+)$")
   338	
   339	
   340	def example_of(subject_id: str) -> tuple[str, int]:
   341	    """(example id, revision) of a subject: `digest-2026-W47-r3` is revision 3 of `digest-2026-W47`."""
   342	    m = _REVISION.search(subject_id)
   343	    return (subject_id[:m.start()], int(m.group(1))) if m else (subject_id, 1)
   344	
   345	
   346	def judge_asset(type_: str, *, candidate: Path, comparison: Path, brief: str, slops: list[Path] | None = None,
   347	                subject_id: str, source_url: str, rights_note: str, out_dir: Path | None = None,
   348	                registry: dict | None = None, timeout: float = 900.0, caller: Callable[..., Any] | None = None,
   349	                rehearsal: bool = False, log: Callable[[str], None] | None = None, seed: str | None = None,
   350	                example_id: str | None = None) -> dict:
   351	    """Blind panel over one asset. Returns the verdict document (also written to `verdict.json`)."""
   352	    registry = registry or panel.load_registry()
   353	    say = log or (lambda s: None)
   354	    judges, cal = active_judges(type_, registry)
   355	    ex_id, revision = example_of(subject_id)
   356	    ex_id = example_id or ex_id
   357	    rubric = panel.load_rubric(type_)
   358	    slop_paths = slops or [type_dir(type_) / "slop" / s["file"] for s in load_slop(type_)]
   359	    if len(slop_paths) != core.SLOP_COUNT:
   360	        raise core.JudgeError("exactly three slop controls are required")
   361	    items = [core.ItemSpec("candidate", Path(candidate), note=subject_id),
   362	             core.ItemSpec("comparison", Path(comparison), note="matched comparison cut")]
   363	    items += [core.ItemSpec(f"slop-{n}", p, note="slop control") for n, p in enumerate(slop_paths, 1)]
   364	    out_dir = out_dir or (core.blind_dir() / type_ / subject_id.replace("/", "_"))
   365	    pdir = out_dir / "pack"
   366	    pub = core.build_pack(pack_dir=pdir, type_=type_, modality=rubric["modality"], brief=brief, items=items,
   367	                          judges=judges, kind="run", candidate_role="candidate", seed=seed,
   368	                          extra_public={"example_id": ex_id, "revision": revision, "subject_id": subject_id})
   369	    say(f"{type_} {subject_id}: judges {', '.join(judges)}")
   370	    panel.run_panel(pdir, registry=registry, timeout=timeout, caller=caller, rehearsal=rehearsal, log=say)
   371	    return finish_run(pdir, type_=type_, subject_id=subject_id, source_url=source_url, rights_note=rights_note,
   372	                      candidate=Path(candidate), judges=judges, calibration=cal, out=out_dir / "verdict.json",
   373	                      rehearsal=rehearsal, registry=registry, example_id=ex_id, revision=revision)
   374	
   375	
   376	def finish_run(pdir: Path, *, type_: str, subject_id: str, source_url: str, rights_note: str, candidate: Path,
   377	               judges: dict[str, str], calibration: dict, out: Path, rehearsal: bool = False,
   378	               registry: dict | None = None, example_id: str | None = None, revision: int | None = None) -> dict:
   379	    probe = modality_doc()
   380	    registry = registry or panel.load_registry()
   381	    if example_id is None:
   382	        example_id, revision = example_of(subject_id)
   383	    mod_ok = modality_ok_map(probe, registry)
   384	    res = core.check_pack(pdir, candidate_path=candidate, active={type_: calibration["active"]}, modality_ok=mod_ok,
   385	                          registry=registry)
   386	    res.update({"subject_id": subject_id, "example_id": example_id, "revision": revision or 1,
   387	                "checked_at": utc_now(), "pack": core.rel(pdir)})
   388	    atomic_write_json(out, res)
   389	    write_run_rows(res, source_url=source_url, rights_note=rights_note, rehearsal=rehearsal)
   390	    return res
   391	
   392	
   393	def write_run_rows(res: dict, *, source_url: str, rights_note: str, rehearsal: bool = False) -> None:
   394	    st = datamod.default_store()
   395	    pub_sha = res.get("candidate_sha256")
   396	    for j, jv in res.get("judges", {}).items():
   397	        st.append("judgements", {
   398	            "judge": j, "subject_id": res["subject_id"], "family": jv.get("family"),
   399	            "modality": res.get("modality"), "passed": bool(jv.get("passed")), "sealed": not res.get("sealed"),
   400	            "mean": jv.get("candidate_mean"), "scores": jv.get("candidate_dimensions"),
   401	            "verdict": {"failures": jv.get("failures"), "by_role": jv.get("scores_by_role")},
   402	            "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
   403	            "data": {"kind": "panel", "type": res.get("type"), "pack": res.get("pack")},
   404	        }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:{j}")
   405	    st.append("judgements", {
   406	        "judge": "panel", "subject_id": res["subject_id"], "modality": res.get("modality"),
   407	        "passed": bool(res["passed"]), "verdict": {"failures": res["failures"], "families": res.get("families_passed")},
   408	        "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
   409	        "data": {"kind": "panel-verdict", "type": res.get("type"), "pack": res.get("pack")},
   410	    }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:panel")
   411	
   412	
   413	# ---- summary of every example (review P10 BLOCK: a failed example must not be hidden by a later pass) -------
   414	def required_examples() -> dict[str, list[str]]:
   415	    """`04-agents/judges/required-examples.json`: the example ids each type must have passed (SPEC 6.2)."""
   416	    p = core.judges_dir() / "required-examples.json"
   417	    if not p.is_file():
   418	        return {}
   419	    return json.loads(p.read_text("utf-8")).get("required", {})
   420	
   421	
   422	def revalidate_verdict(v: dict, vpath: Path, registry: dict, mod_ok: dict[str, set[str]]) -> tuple[bool, list[str]]:
   423	    """Re-run the pass check on the pack a verdict came from, so a cached `passed: true` is never trusted and a
   424	    pack that was edited, lost its ballots or no longer verifies counts as a failure."""
   425	    rel_pack = v.get("pack")
   426	    pack = core.root() / rel_pack if rel_pack else None
   427	    if pack is None or not (pack / "pack.json").is_file():
   428	        return False, ["the pack behind this verdict is missing"]
   429	    try:
   430	        type_ = core.load_pack(pack)["type"]
   431	        active, _ = active_judges(type_, registry)
   432	    except core.JudgeError as exc:
   433	        return False, [f"cannot revalidate: {exc}"]
   434	    try:
   435	        res = core.check_pack(pack, active={type_: sorted(active)}, modality_ok=mod_ok, registry=registry)
   436	    except Exception as exc:                                     # a broken pack must fail, never raise past the summary
   437	        return False, [f"cannot revalidate: {type(exc).__name__}: {exc}"]
   438	    return bool(res["passed"]), list(res.get("failures", []))
   439	
   440	
     1	"""Judge panel core (SPEC 6.3, rubric I1 and I2): scale, blind packs, sealed key, locked ballots, pass rule.
     2	
     3	Design in one paragraph. A *pack* is a folder. `judges/<judge>/` holds exactly what that judge may see:
     4	the brief, the items under random labels (a different random order per judge), no model, prompt or QC
     5	names. `sealed/key.enc` holds the label-to-role key, encrypted with a secret kept outside the pack
     6	(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
     7	chain (`ledger.jsonl`). The key opens only when every expected judge has a locked ballot. The pass check
     8	re-derives everything from bytes: ballot hashes, the pack hash each ballot was given, the candidate hash.
     9	
    10	Standard library only.
    11	"""
    12	from __future__ import annotations
    13	
    14	import base64
    15	import contextlib
    16	import fcntl
    17	import hashlib
    18	import hmac
    19	import json
    20	import os
    21	import random
    22	import re
    23	import secrets
    24	import shutil
    25	import subprocess
    26	from dataclasses import dataclass
    27	from pathlib import Path
    28	from typing import Any
    29	
    30	from _lib import paths
    31	from _lib.atomic import atomic_write_bytes, atomic_write_json, atomic_write_text
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	# ---- the scale (SPEC 6.3) --------------------------------------------------------------------------
    35	DIMENSIONS: tuple[str, ...] = ("opening_clarity", "truthful_proof", "visual_continuity",
    36	                               "phone_readability", "pacing_structure", "voice")
    37	DIMENSION_LABELS = {
    38	    "opening_clarity": "Opening clarity",
    39	    "truthful_proof": "Truthful proof",
    40	    "visual_continuity": "Visual continuity",
    41	    "phone_readability": "Phone readability",
    42	    "pacing_structure": "Pacing and structure",
    43	    "voice": "Founder or editorial voice",
    44	}
    45	SCALE = {
    46	    1: "broken or misleading: a viewer would stop, or be misled",
    47	    2: "generic: it reads like stock output, with several specific defects",
    48	    3: "understandable, with one specific defect you can name",
    49	    4: "release-ready, with a minor note you can name",
    50	    5: "release-ready and names a moment worth keeping: you can point to one frame, line or beat "
    51	       "that you would use as a reference",
    52	}
    53	PASS_RULE = {
    54	    "judge_mean_min": 4.4,
    55	    "dimension_min": 4,
    56	    "min_families": 3,
    57	    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison "
    58	                     "and every slop control; a tie or a missing score fails",
    59	    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    60	}
    61	MODALITIES = ("text", "frames", "video")
    62	SLOP_COUNT = 3
    63	ANCHOR_COUNT = 3
    64	
    65	ROLES_PACK = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
    66	ROLES_CALIBRATION = ("anchor-1", "anchor-2", "anchor-3", "slop-1", "slop-2", "slop-3")
    67	LABELS = "ABCDEFGHJKLMN"       # no I: avoids confusion with 1 and l
    68	
    69	
    70	class JudgeError(RuntimeError):
    71	    """A pack, ballot or key operation was refused."""
    72	
    73	
    74	class KeySealed(JudgeError):
    75	    """The key was asked for before every expected verdict was locked."""
    76	
    77	
    78	# ---- paths ----------------------------------------------------------------------------------------
    79	def root() -> Path:
    80	    return paths.engine_root()
    81	
    82	
    83	def judges_dir() -> Path:
    84	    return root() / "04-agents" / "judges"
    85	
    86	
    87	def runs_dir() -> Path:
    88	    return root() / "08-audit" / "judge-runs"
    89	
    90	
    91	def escrow_dir() -> Path:
    92	    return runs_dir() / ".escrow"
    93	
    94	
    95	def blind_dir() -> Path:
    96	    return root() / "08-audit" / "acceptance-01" / "blind"
    97	
    98	
    99	def rel(path: str | Path) -> str:
   100	    return paths.rel_to_root(path)
   101	
   102	
   103	# ---- blind-pack lint ------------------------------------------------------------------------------
   104	# Hard terms: a vendor, a model, or one of our own pipeline file names. Case-insensitive. A judge that
   105	# sees one of these could guess which family or which build made an item.
   106	_VENDOR_TERMS = (
   107	    r"claude", r"anthropic", r"opus(?:[-\s]?\d(?:\.\d+)?)?", r"sonnet(?:[-\s]?\d(?:\.\d+)?)?", r"haiku(?:[-\s]?\d(?:\.\d+)?)?",
   108	    r"fable(?:[-\s]?\d(?:\.\d+)?)?",
   109	    r"openai", r"chat\s?gpt", r"gpt[-\s]image(?:[-\s]\d+)*", r"gpt[-\s]?\d(?:\.\d+)?(?:[-\s]?(?:sol|luna|terra|astra))?", r"codex",
   110	    r"gemini[-\s]?\d*(?:\.\d+)?", r"antigravity", r"grok(?:[-\s]?\d(?:\.\d+)?)?", r"xai", r"deepseek", r"kimi",
   111	    r"moonshot", r"mistral", r"llama", r"midjourney", r"dall[-\s]?e", r"stable\s+diffusion",
   112	    r"higgsfield", r"seedance", r"kling", r"nano[-\s]?banana", r"seed[-\s]?audio",
   113	    r"hyperframes", r"whisper", r"typesafe", r"jev", r"perplexity",
   114	)
   115	_META_TERMS = (
   116	    r"\bqc\.json\b", r"\bmanifest\.json\b", r"\bjudge\.json\b", r"\bedl\.json\b", r"\bcritique\.json\b",
   117	    r"\bcut-sheet\b",
   118	    r"internal_rehearsal", r"ai_generated", r"\bslop[-\s]control", r"\bcalibration\s+(?:anchor|run|pack)",
   119	    r"\bcomparison\s+cut\b", r"\bblind\s+pack\b", r"\bprompt[-_ ]version", r"\brun_[0-9a-f]{6,}",
   120	    r"\b[a-z][a-z-]*-v\d+\.\d+\.\d+\b",         # a versioned prompt or role id such as scriptwriter-v1.0.0
   121	    r"\bgenerated\s+(?:by|with|using)\b", r"\bas an ai\b", r"\blanguage model\b",
   122	)
   123	_LINT_RE = re.compile(r"\b(?:" + "|".join(_VENDOR_TERMS) + r")\b|" + "|".join(_META_TERMS), re.I)
   124	# Ambiguous bare words (a model name that is also a word) are caught only in model-name shape.
   125	_MODEL_SHAPE = re.compile(r"\b(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b(?=[\s-]*(?:\d|high|xhigh|low|medium)\b)", re.I)
   126	# Attribution metadata (review P10 WARN): a field such as `model: Sol` or `prompt: scriptwriter`, or a phrase such
   127	# as `made with Carbon`, names the maker even when the bare word is ambiguous. Matched structurally by field and
   128	# by phrase; the whole field line is replaced, because its value is the leak.
   129	_ATTR_KEYS = (r"model|llm|engine|prompt|system[ _-]?prompt|generator|made[ _-]?with|created[ _-]?with|"
   130	              r"generated[ _-]?(?:by|with)|written[ _-]?(?:by|with)|powered[ _-]?by|vendor|provider")
   131	_ATTRIBUTION = re.compile(
   132	    r"(?im)(?:^|[{,;])[ \t>*_#-]*[\"']?(?:" + _ATTR_KEYS + r")[\"']?\*{0,2}[ \t]*[:=][ \t]*\S[^\n]*"
   133	    r"|\b(?:made|built|written|drafted|generated|created|produced|rendered|powered|scored|judged)\s+"
   134	    r"(?:with|by|using)\s+(?:an?\s+|the\s+)?(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b")
   135	REDACTION = "[tool]"
   136	
   137	
   138	_UNDERSCORE_ID = re.compile(r"[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+")
   139	
   140	
   141	def _hyphenate(m: re.Match) -> str:
   142	    return m.group(0).replace("_", "-")
   143	
   144	
   145	def _underscore_hits(text: str) -> list[re.Match]:
   146	    """snake_case identifiers (gpt_image_2_6, claude_opus_5_5) whose hyphenated form is a banned name."""
   147	    out = []
   148	    for m in _UNDERSCORE_ID.finditer(text):
   149	        h = m.group(0).replace("_", "-")
   150	        if _LINT_RE.search(h) or _MODEL_SHAPE.search(h):
   151	            out.append(m)
   152	    return out
   153	
   154	
   155	def lint_text(text: str) -> list[str]:
   156	    """Names a blind pack must not contain. Empty list = clean."""
   157	    hits = sorted({m.group(0).strip().lower() for m in _LINT_RE.finditer(text)}
   158	                  | {m.group(0).strip().lower() for m in _MODEL_SHAPE.finditer(text)}
   159	                  | {m.group(0).lower() for m in _underscore_hits(text)}
   160	                  | {"attribution: " + m.group(0).strip().lower()[:40] for m in _ATTRIBUTION.finditer(text)})
   161	    return hits
   162	
   163	
   164	def redact_text(text: str) -> tuple[str, int]:
   165	    """Replace vendor, model and meta names by a neutral token. Returns (text, count)."""
   166	    n = 0
   167	
   168	    def sub(m: re.Match) -> str:
   169	        nonlocal n
   170	        n += 1
   171	        return REDACTION
   172	
   173	    def sub_us(m: re.Match) -> str:
   174	        nonlocal n
   175	        h = m.group(0).replace("_", "-")
   176	        if _LINT_RE.search(h) or _MODEL_SHAPE.search(h):
   177	            n += 1
   178	            return REDACTION
   179	        return m.group(0)
   180	
   181	    out = _ATTRIBUTION.sub(lambda m: (m.group(0)[:1] if m.group(0)[:1] in "{,;" else "") + sub(m), text)
   182	    out = _UNDERSCORE_ID.sub(sub_us, out)
   183	    out = _LINT_RE.sub(sub, out)
   184	    out = _MODEL_SHAPE.sub(sub, out)
   185	    return out, n
   186	
   187	
   188	def png_metadata_chunks(data: bytes) -> list[str]:
   189	    """Names of text or metadata chunks in a PNG (tEXt, iTXt, zTXt, eXIf, tIME). Empty = stripped."""
   190	    if data[:8] != b"\x89PNG\r\n\x1a\n":
   191	        return []
   192	    found, i = [], 8
   193	    while i + 8 <= len(data):
   194	        n = int.from_bytes(data[i:i + 4], "big")
   195	        kind = data[i + 4:i + 8].decode("latin-1")
   196	        if kind in ("tEXt", "iTXt", "zTXt", "eXIf", "tIME"):
   197	            found.append(kind)
   198	        if kind == "IEND":
   199	            break
   200	        i += 12 + n
   201	    return found
   202	
   203	
   204	def _strip_image(src: Path, dst: Path) -> None:
   205	    """Re-encode one image without metadata (ffmpeg), writing a PNG."""
   206	    dst.parent.mkdir(parents=True, exist_ok=True)
   207	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-frames:v", "1",
   208	           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
   209	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
   210	    if r.returncode != 0 or not dst.is_file():
   211	        raise JudgeError(f"cannot re-encode image {src.name}: {r.stderr.strip()[:200]}")
   212	
   213	
   214	def _strip_video(src: Path, dst: Path) -> None:
   215	    dst.parent.mkdir(parents=True, exist_ok=True)
   216	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-c", "copy",
   217	           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
   218	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)
   219	    if r.returncode != 0:
   220	        raise JudgeError(f"cannot strip video metadata: {r.stderr.strip()[:200]}")
   221	
   222	
   223	# ---- hashing items --------------------------------------------------------------------------------
   224	def tree_digest(folder: Path) -> str:
   225	    """sha256 over (relative path, file sha256) of every file under a folder, sorted."""
   226	    rows = [[p.relative_to(folder).as_posix(), sha256_file(p)] for p in sorted(folder.rglob("*")) if p.is_file()]
   227	    return sha256_json(rows)
   228	
   229	
   230	def source_digest(path: Path) -> str:
   231	    """Digest of a source asset: a file's sha256, or the tree digest of a folder."""
   232	    return tree_digest(path) if path.is_dir() else sha256_file(path)
   233	
   234	
   235	# ---- item building --------------------------------------------------------------------------------
   236	@dataclass
   237	class ItemSpec:
   238	    """One thing a judge sees. `source` is a text file, a folder of frames (+ timeline.json) or a video."""
   239	    role: str
   240	    source: Path
   241	    note: str = ""            # held in the sealed key only
   242	
   243	
   244	def _read_text(p: Path) -> str:
   245	    return p.read_text(encoding="utf-8")
   246	
   247	
   248	def _frame_files(folder: Path) -> list[Path]:
   249	    return sorted(p for p in folder.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
   250	
   251	
   252	def materialise_item(spec: ItemSpec, dest: Path, modality: str) -> dict:
   253	    """Write what a judge sees for one item into `dest` (a new folder). Returns the item record
   254	    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
   255	    dest.mkdir(parents=True, exist_ok=True)
   256	    src = spec.source
   257	    redactions = 0
   258	    files: list[dict] = []
   259	    if modality == "text":
   260	        if not src.is_file():
     1	"""Calling the judges: registry, per-judge runners, the scoring prompt and a tolerant JSON parser.
     2	
     3	Every call goes through `_lib.models.call_model` (host allow-list, banned model ids, env cleaning, run
     4	log). The adapter builds the argv; a judge runner only changes how the call is delivered:
     5	
     6	  openai    codex exec     prompt on stdin; stills and frames attached with `-i`
     7	  anthropic claude -p      prompt on stdin; runs inside the judge folder, Read tool only for images
     8	  google    agy            prompt inline as `-p=<prompt>`; runs inside the judge folder (text only on the
     9	                           :11458 proxy: frames and video are attended-only until the probe says otherwise)
    10	  xai       grok           prompt file; runs inside the judge folder with the Read tool only
    11	
    12	Standard library only.
    13	"""
    14	from __future__ import annotations
    15	
    16	import json
    17	import os
    18	import re
    19	import shutil
    20	import subprocess
    21	import tempfile
    22	from concurrent.futures import ThreadPoolExecutor
    23	from dataclasses import dataclass, field
    24	from pathlib import Path
    25	from typing import Any, Callable
    26	
    27	from _lib import models
    28	from _lib.atomic import atomic_write_json, atomic_write_text
    29	
    30	from judge import core
    31	
    32	PIPELINE = "judge"
    33	INLINE_LIMIT = 60_000          # characters of item text put into the prompt; above this the judge reads files
    34	
    35	DEFAULT_REGISTRY: dict[str, dict] = {
    36	    "sol": {"family": "openai", "backend": "codex", "model": "gpt-6.1-sol",
    37	            "note": "GPT-6.1 Sol through codex exec on the ChatGPT/Codex login"},
    38	    "opus": {"family": "anthropic", "backend": "claude", "model": "claude-opus-5-5",
    39	             "note": "a fresh Opus 5.5 with no memory of the build, through claude -p on Max OAuth"},
    40	    "carbon": {"family": "google", "backend": "agy", "model": "gemini-4-carbon-high",
    41	               "note": "Gemini 4 Carbon through agy on the Ultra subscription; the :11458 proxy is text-only"},
    42	    "grok": {"family": "xai", "backend": "grok", "model": "grok-4.7",
    43	             "note": "Grok through grok-subscription on SuperGrok"},
    44	}
    45	
    46	
    47	def load_registry() -> dict[str, dict]:
    48	    p = core.judges_dir() / "judges.json"
    49	    if p.is_file():
    50	        return json.loads(p.read_text("utf-8"))["judges"]
    51	    return json.loads(json.dumps(DEFAULT_REGISTRY))
    52	
    53	
    54	# ---- delivery runners -------------------------------------------------------------------------------
    55	ENV_TOOLS_OFF = "Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Task,Glob,Grep,TodoWrite"
    56	ENV_TEXT_OFF = ENV_TOOLS_OFF + ",Read"
    57	
    58	
    59	SANDBOX_EXEC = "/usr/bin/sandbox-exec"
    60	
    61	
    62	def sandbox_enabled() -> bool:
    63	    return os.environ.get("ZS_JUDGE_SANDBOX", "1") != "0" and Path(SANDBOX_EXEC).is_file()
    64	
    65	
    66	def sandbox_profile(deny: list[Path]) -> str:
    67	    """macOS sandbox profile for a judge process: everything the model CLIs need stays allowed, and the engine
    68	    tree (packs, sealed keys, the escrow secret, private anchors, ballots, the ledger) can be neither read nor
    69	    written. Review P10 WARN: the judge CLIs ran with the user's full file access, so a judge could open the
    70	    sealed key and its secret, or another judge's ballot, and score with the answer in hand."""
    71	    lines = ["(version 1)", "(allow default)"]
    72	    for d in deny:
    73	        q = str(d).replace("\\", "\\\\").replace('"', '\\"')
    74	        lines += [f'(deny file-read* (subpath "{q}"))', f'(deny file-write* (subpath "{q}"))']
    75	    return "\n".join(lines) + "\n"
    76	
    77	
    78	def _inside(child: Path, parent: Path) -> bool:
    79	    try:
    80	        child.resolve().relative_to(parent.resolve())
    81	        return True
    82	    except ValueError:
    83	        return False
    84	
    85	
    86	def sandbox_wrap(argv: list[str], scratch: Path, cwd: str | None) -> list[str]:
    87	    """Prefix argv with sandbox-exec when the sandbox is on and the judge folder is outside the engine tree."""
    88	    if not sandbox_enabled():
    89	        return argv
    90	    deny = [core.root()]
    91	    if cwd and _inside(Path(cwd), core.root()):
    92	        return argv                    # a judge folder inside the denied tree cannot work; only happens in tests
    93	    prof = scratch / "judge.sb"
    94	    atomic_write_text(prof, sandbox_profile(deny))
    95	    return [SANDBOX_EXEC, "-f", str(prof), *argv]
    96	
    97	
    98	def _run(argv: list[str], stdin_text: str | None, env: dict, timeout: float, cwd: str | None,
    99	         scratch: Path | None = None) -> tuple[int, str, str]:
   100	    if scratch is not None:
   101	        argv = sandbox_wrap(argv, scratch, cwd)
   102	    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=env, timeout=timeout,
   103	                       cwd=cwd, check=False)
   104	    return p.returncode, p.stdout, p.stderr
   105	
   106	
   107	def make_runner(backend: str, *, cwd: Path | None, images: list[Path], scratch: Path,
   108	                read_files: bool = True) -> models.Runner:
   109	    """A runner for `call_model` that delivers the call the way this judge needs. `scratch` holds the
   110	    Grok prompt file and sits outside `cwd`, so a judge cannot read anything but its own pack."""
   111	    cwd_s = str(cwd) if cwd else None
   112	
   113	    def run(argv: list[str], stdin_text: str, env: dict, timeout: float) -> tuple[int, str, str]:
   114	        a = list(argv)
   115	        if backend == "codex":
   116	            if images:
   117	                i = a.index("--sandbox")                      # `-i` is variadic: a flag must follow it
   118	                a = a[:i] + [x for im in images for x in ("-i", str(im))] + a[i:]
   119	            return _run(_codex_hardened(a), stdin_text, env, timeout, cwd_s, scratch)
   120	        if backend == "claude":
   121	            # an allow-list of tools (none, or Read only), no MCP servers, no skills or slash commands
   122	            a += ["--strict-mcp-config", "--disable-slash-commands", "--tools", "Read" if read_files else ""]
   123	            return _run(a, stdin_text, env, timeout, cwd_s, scratch)
   124	        if backend == "agy":
   125	            # the adapter builds [agy -p --model M]; agy needs the prompt attached to the flag
   126	            a = [x for x in a if x != "-p"] + ["-p=" + stdin_text]
   127	            return _run(a, None, env, timeout, cwd_s, scratch)
   128	        if backend == "grok":
   129	            pf = scratch / "prompt.txt"
   130	            atomic_write_text(pf, stdin_text)
   131	            a = ["grok-subscription", "--prompt-file", str(pf), "--output-format", "json", "--max-turns", "8",
   132	                 "--no-subagents", "--disable-web-search", "--allow", "Read"]
   133	            rc, out, err = _run(a, None, env, timeout, cwd_s, scratch)
   134	            if rc == 0:
   135	                try:
   136	                    doc = json.loads(out)
   137	                except json.JSONDecodeError:
   138	                    return 3, "", "grok output was not JSON"
   139	                if doc.get("stopReason") != "end_turn":
   140	                    return 3, "", f"grok stopped early: {doc.get('stopReason')}"
   141	                return 0, str(doc.get("text", "")), err
   142	            return rc, out, err
   143	        raise ValueError(f"no runner for backend {backend}")
   144	    return run
   145	
   146	
   147	def _codex_hardened(a: list[str]) -> list[str]:
   148	    """codex exec with no MCP servers (`-c mcp_servers={}`) placed before the final `-` stdin marker."""
   149	    i = len(a) - 1 if a and a[-1] == "-" else len(a)
   150	    return a[:i] + ["-c", "mcp_servers={}"] + a[i:]
   151	
   152	
   153	def extra_args_for(backend: str, modality: str) -> list[str]:
   154	    if backend == "codex":
   155	        return ["--sandbox", "read-only"]
   156	    if backend == "claude":
   157	        off = ENV_TEXT_OFF if modality == "text" else ENV_TOOLS_OFF
   158	        return ["--max-turns", "10", "--disallowedTools", off]
   159	    return []
   160	
   161	
   162	# ---- prompt -----------------------------------------------------------------------------------------
   163	def load_scale() -> dict:
   164	    p = core.judges_dir() / "scale.json"
   165	    return json.loads(p.read_text("utf-8")) if p.is_file() else {
   166	        "scale": {str(k): v for k, v in core.SCALE.items()}, "dimensions": core.DIMENSION_LABELS}
   167	
   168	
   169	def load_rubric(type_: str) -> dict:
   170	    p = core.judges_dir() / type_ / "rubric.json"
   171	    if not p.is_file():
   172	        raise core.JudgeError(f"no rubric for type {type_!r}: {p} is missing")
   173	    return json.loads(p.read_text("utf-8"))
   174	
   175	
   176	def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
   177	    """The scoring prompt for one judge. It names no model, prompt version or build step."""
   178	    rubric = load_rubric(type_)
   179	    labels = sorted(p.name for p in (judge_dir / "items").iterdir() if p.is_dir())
   180	    dims = rubric["dimensions"]
   181	    lines: list[str] = []
   182	    lines.append("You are one of several independent reviewers scoring finished marketing work for a small "
   183	                 "company. You are shown several items that answer the same brief. You do not know who or "
   184	                 "what made any of them, and you must not guess. Judge only what is in front of you.")
   185	    lines += ["", "BRIEF", brief.strip(), "", "WHAT AN ITEM IS", rubric["unit"].strip(), ""]
   186	    lines.append("SCORING SCALE, applied to each of six dimensions (integers only)")
   187	    for k in sorted(core.SCALE):
   188	        lines.append(f"  {k} = {core.SCALE[k]}")
   189	    lines.append("")
   190	    lines.append("Most competent work is a 3 or a 4. A 5 is rare: use it only when you can name one moment, "
   191	                 "line or frame in the item that you would keep as a reference. Generic, stock or "
   192	                 "template-like work is a 1 or a 2 however tidy it looks. Do not reward length, polish or "
   193	                 "confident tone on their own. A claim with no proof you can point to caps Truthful proof at 2.")
   194	    lines += ["", "DIMENSIONS AND WHAT EVIDENCE COUNTS"]
   195	    for d in core.DIMENSIONS:
   196	        lines.append(f"  {d} ({core.DIMENSION_LABELS[d]}): {dims[d]}")
   197	    lines += ["", "LAST THIRD: " + rubric["last_third"].strip(), ""]
   198	    if rubric.get("defects"):
   199	        lines.append("KNOWN DEFECTS: each of these caps the named dimension at 2 when present")
   200	        for dd in rubric["defects"]:
   201	            lines.append(f"  - {dd}")
   202	        lines.append("")
   203	    lines.append(f"ITEMS: {', '.join(labels)}")
   204	    if modality == "text" and inline:
   205	        for lab in labels:
   206	            body = (judge_dir / "items" / lab / "content.txt").read_text("utf-8").strip()
   207	            lines += ["", f"=== ITEM {lab} ===", body, f"=== END ITEM {lab} ==="]
   208	    elif modality == "text":
   209	        lines.append("Each item is a text file. Open and read every one in full:")
   210	        lines += [f"  items/{lab}/content.txt" for lab in labels]
   211	    else:
   212	        lines.append("Each item is a set of still frames in time order, with a timeline in seconds (null = a "
   213	                     "single still). Open and look at every image before you score. Frame files:")
   214	        for lab in labels:
   215	            if not (judge_dir / "items" / lab / "timeline.json").is_file():
   216	                lines.append(f"  item {lab}: the video file items/{lab}/video.mp4 (watch it to the end)")
   217	                continue
   218	            tl = json.loads((judge_dir / "items" / lab / "timeline.json").read_text("utf-8"))
   219	            lines.append(f"  item {lab}: " + ", ".join(
   220	                f"items/{lab}/{t['file']}" + (f" (t={t['t']}s)" if t.get("t") is not None else "") for t in tl))
   221	            for extra in sorted((judge_dir / "items" / lab).glob("*.txt")):
   222	                lines.append(f"  item {lab} also has text: items/{lab}/{extra.name}")
   223	    exts = core.extents_for_judge(judge_dir)
   224	    kinds = {e["kind"] for e in exts.values()}
   225	    lines += ["", "HOW TO CITE A POSITION (`at` and `last_third_at`)"]
   226	    if "text" in kinds:
   227	        lines.append("  Text: a line number (an integer, counting lines of the item from 1) or a quote of at least "
   228	                     "10 characters copied exactly from the item.")
   229	    if "frames" in kinds:
   230	        lines.append("  Frames: a frame number (an integer from 1, in time order), a frame file name such as 004.png, "
   231	                     "or a time in seconds such as \"t=12s\" when the item lists times. A single still has no time: "
   232	                     "name its region (top, middle, bottom, or a named element such as the headline or the button).")
   233	    if "video" in kinds:
   234	        lines.append("  Video: a time in seconds such as \"12.5s\" or \"0:12\", inside the clip.")
   235	    lines.append("  `at` must exist in the item. `last_third_at` must point into the final third of that item "
   236	                 "(by length, frames or time) and `last_third` must describe what is there. A position that does not "
   237	                 "exist or is not in the last third makes the whole reply invalid.")
   238	    ex_at = {"text": "<integer line number or an exact quote of 10+ characters>",
   239	             "frames": "<integer frame number, frame file, or t=<seconds>s>",
   240	             "video": "<seconds, e.g. 12.5s>"}
   241	    one = sorted(kinds)[0] if kinds else "text"
   242	    lines += ["", "ANSWER FORMAT", "Reply with one JSON object and nothing else, no code fence, in this shape:",
   243	              json.dumps({
   244	                  "items": {"<label>": {
   245	                      "saw": "one factual sentence on what this item literally contains",
   246	                      "scores": {d: "<integer 1-5>" for d in core.DIMENSIONS},
   247	                      "cites": {d: {"at": ex_at[one],
   248	                                    "note": "<what you saw there that justifies the score>"} for d in core.DIMENSIONS},
   249	                      "last_third": "<one observation about the last third of the item>",
   250	                      "last_third_at": ex_at[one] + " (in the last third)"}},
   251	                  "ranking": ["<label best first>", "..."]}, indent=1),
   252	              "Score every item. List every label once in `ranking`, best first. Every `at` must point to "
   253	              "something that exists in the item. Do not use any tool except to open the item files."]
   254	    return "\n".join(lines)
   255	
   256	
   257	# ---- parse ------------------------------------------------------------------------------------------
   258	_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.M)
   259	
   260	
   261	def parse_ballot(text: str) -> dict:
   262	    """Pull the one JSON object with `items` out of a reply. Tolerates prose and code fences around it."""
   263	    text = _FENCE.sub("", text.strip())
   264	    dec = json.JSONDecoder()
   265	    best = None
   266	    for m in re.finditer(r"\{", text):
   267	        try:
   268	            obj, _ = dec.raw_decode(text[m.start():])
   269	        except json.JSONDecodeError:
   270	            continue
   271	        if isinstance(obj, dict) and isinstance(obj.get("items"), dict):
   272	            best = obj
   273	            if "ranking" in obj:
   274	                break
   275	    if best is None:
   276	        raise core.JudgeError("no JSON object with `items` in the reply")
   277	    for it in best["items"].values():
   278	        sc = it.get("scores") if isinstance(it, dict) else None
   279	        if isinstance(sc, dict):
   280	            for d, v in list(sc.items()):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "printf '%s\\n' '--- judges.json'; sed -n '1,240p' 04-agents/judges/judges.json; printf '%s\\n' '--- video calibration'; sed -n '1,240p' 04-agents/judges/video/calibration.json; printf '%s\\n' '--- history'; sed -n '1,40p' 04-agents/judges/video/calibration-history.jsonl; printf '%s\\n' '--- anchors'; sed -n '1,200p' 04-agents/judges/video/anchors.json; printf '%s\\n' '--- slop'; sed -n '1,160p' 04-agents/judges/video/slop/slop.json" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
--- judges.json
{
 "judges": {
  "sol": {
   "family": "openai",
   "backend": "codex",
   "model": "gpt-6.1-sol",
   "note": "GPT-6.1 Sol through codex exec on the ChatGPT/Codex login"
  },
  "opus": {
   "family": "anthropic",
   "backend": "claude",
   "model": "claude-opus-5-5",
   "note": "a fresh Opus 5.5 with no memory of the build, in an empty folder, through claude -p on Max OAuth"
  },
  "carbon": {
   "family": "google",
   "backend": "agy",
   "model": "gemini-4-carbon-high",
   "note": "Gemini 4 Carbon through agy on the Ultra subscription"
  },
  "grok": {
   "family": "xai",
   "backend": "grok",
   "model": "grok-4.7",
   "note": "Grok through grok-subscription on SuperGrok"
  }
 }
}
--- video calibration
{
  "active": [
    "carbon",
    "grok",
    "opus",
    "sol"
  ],
  "active_families": [
    "anthropic",
    "google",
    "openai",
    "xai"
  ],
  "anchors": [
    {
      "id": "sizzle-founder-take",
      "role": "anchor-1",
      "url": "https://www.youtube.com/watch?v=5tFsjosgu6o"
    },
    {
      "id": "spline-intro",
      "role": "anchor-2",
      "url": "https://www.youtube.com/watch?v=sIfP9h-H23s"
    },
    {
      "id": "fireship-redis",
      "role": "anchor-3",
      "url": "https://www.youtube.com/watch?v=G1rOthIU-uo"
    }
  ],
  "calibrated_at": "2026-11-19T13:14:44.015Z",
  "eligible": true,
  "judges": {
    "carbon": {
      "active": true,
      "anchor_means": {
        "anchor-1": 3.0,
        "anchor-2": 2.8333,
        "anchor-3": 3.6667
      },
      "family": "google",
      "fingerprint": {
        "backend": "agy",
        "family": "google",
        "model": "gemini-4-carbon-high"
      },
      "margin": 1.0,
      "model": "gemini-4-carbon-high",
      "ranking": [
        "anchor-3",
        "anchor-1",
        "anchor-2",
        "slop-1",
        "slop-2",
        "slop-3"
      ],
      "reasons": [],
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 1.8333,
        "slop-2": 1.3333,
        "slop-3": 1.3333
      },
      "valid": true
    },
    "grok": {
      "active": true,
      "anchor_means": {
        "anchor-1": 4.0,
        "anchor-2": 3.5,
        "anchor-3": 2.8333
      },
      "family": "xai",
      "fingerprint": {
        "backend": "grok",
        "family": "xai",
        "model": "grok-4.7"
      },
      "margin": 0.1666,
      "model": "grok-4.7",
      "ranking": [
        "anchor-1",
        "anchor-2",
        "anchor-3",
        "slop-1",
        "slop-3",
        "slop-2"
      ],
      "reasons": [],
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 2.6667,
        "slop-2": 2.1667,
        "slop-3": 2.3333
      },
      "valid": true
    },
    "opus": {
      "active": true,
      "anchor_means": {
        "anchor-1": 3.5,
        "anchor-2": 3.1667,
        "anchor-3": 4.0
      },
      "family": "anthropic",
      "fingerprint": {
        "backend": "claude",
        "family": "anthropic",
        "model": "claude-opus-5-5"
      },
      "margin": 1.8334,
      "model": "claude-opus-5-5",
      "ranking": [
        "anchor-3",
        "anchor-1",
        "anchor-2",
        "slop-1",
        "slop-3",
        "slop-2"
      ],
      "reasons": [],
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 1.3333,
        "slop-2": 1.3333,
        "slop-3": 1.3333
      },
      "valid": true
    },
    "sol": {
      "active": true,
      "anchor_means": {
        "anchor-1": 3.1667,
        "anchor-2": 3.0,
        "anchor-3": 3.0
      },
      "family": "openai",
      "fingerprint": {
        "backend": "codex",
        "family": "openai",
        "model": "gpt-6.1-sol"
      },
      "margin": 0.8333,
      "model": "gpt-6.1-sol",
      "ranking": [
        "anchor-1",
        "anchor-3",
        "anchor-2",
        "slop-1",
        "slop-3",
        "slop-2"
      ],
      "reasons": [],
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 2.1667,
        "slop-2": 1.8333,
        "slop-3": 1.8333
      },
      "valid": true
    }
  },
  "key_commitment": "7fc5189707a85c42960004f02d9fc091b1908d19dd8f41fdb6c08681bf82495c",
  "modality": "frames",
  "pack": "08-audit/judge-runs/calibration-video-20261119T130418-3",
  "pack_id": "calibration-video-9e5aa671",
  "probe_id": "probe-20261119T111535",
  "rule": "a judge is active only when its last 3 calibration runs under its current backend, model and family were all valid (every anchor mean strictly above every slop mean and the forced ranking puts all anchors first); failed runs stay in the window; at least 3 active families make the type eligible",
  "schema": 2,
  "slop_controls": [
    {
      "id": "video-slop-1-stock-hook",
      "recipe": "stock-hook: gradient title cards with a generic motivational hook and emoji, no real proof; spoken line is generic advice",
      "role": "slop-1"
    },
    {
      "id": "video-slop-2-vague-claim",
      "recipe": "vague-claim: all-caps superlative text cards, no product on screen, unverifiable claims",
      "role": "slop-2"
    },
    {
      "id": "video-slop-3-default-template",
      "recipe": "default-template: default corporate slideshow (company name, mission, values, thank you); no real content",
      "role": "slop-3"
    }
  ],
  "type": "video"
}
--- history
{"anchor_means": {"anchor-1": 2.6667, "anchor-2": 2.8333, "anchor-3": 2.8333}, "at": "2026-11-19T12:54:28.272Z", "fingerprint": {"backend": "codex", "family": "openai", "model": "gpt-6.1-sol"}, "judge": "sol", "pack": "08-audit/judge-runs/calibration-video-20261119T124550-1", "pack_id": "calibration-video-cd04f75c", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.1667, "slop-2": 2.0, "slop-3": 2.0}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.1667, "anchor-2": 2.6667, "anchor-3": 3.3333}, "at": "2026-11-19T12:54:28.272Z", "fingerprint": {"backend": "claude", "family": "anthropic", "model": "claude-opus-5-5"}, "judge": "opus", "pack": "08-audit/judge-runs/calibration-video-20261119T124550-1", "pack_id": "calibration-video-cd04f75c", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.6667, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 2.8333, "anchor-2": 2.6667, "anchor-3": 3.3333}, "at": "2026-11-19T12:54:28.272Z", "fingerprint": {"backend": "agy", "family": "google", "model": "gemini-4-carbon-high"}, "judge": "carbon", "pack": "08-audit/judge-runs/calibration-video-20261119T124550-1", "pack_id": "calibration-video-cd04f75c", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.8333, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.5, "anchor-2": 3.8333, "anchor-3": 2.8333}, "at": "2026-11-19T12:54:28.272Z", "fingerprint": {"backend": "grok", "family": "xai", "model": "grok-4.7"}, "judge": "grok", "pack": "08-audit/judge-runs/calibration-video-20261119T124550-1", "pack_id": "calibration-video-cd04f75c", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.5, "slop-2": 2.1667, "slop-3": 2.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.1667, "anchor-2": 2.8333, "anchor-3": 3.0}, "at": "2026-11-19T13:04:18.308Z", "fingerprint": {"backend": "codex", "family": "openai", "model": "gpt-6.1-sol"}, "judge": "sol", "pack": "08-audit/judge-runs/calibration-video-20261119T125428-2", "pack_id": "calibration-video-69ec6bc3", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.1667, "slop-2": 1.6667, "slop-3": 1.8333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.0, "anchor-2": 3.0, "anchor-3": 3.1667}, "at": "2026-11-19T13:04:18.308Z", "fingerprint": {"backend": "claude", "family": "anthropic", "model": "claude-opus-5-5"}, "judge": "opus", "pack": "08-audit/judge-runs/calibration-video-20261119T125428-2", "pack_id": "calibration-video-69ec6bc3", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.3333, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 2.8333, "anchor-2": 2.5, "anchor-3": 3.0}, "at": "2026-11-19T13:04:18.309Z", "fingerprint": {"backend": "agy", "family": "google", "model": "gemini-4-carbon-high"}, "judge": "carbon", "pack": "08-audit/judge-runs/calibration-video-20261119T125428-2", "pack_id": "calibration-video-69ec6bc3", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.6667, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.6667, "anchor-2": 3.1667, "anchor-3": 2.5}, "at": "2026-11-19T13:04:18.309Z", "fingerprint": {"backend": "grok", "family": "xai", "model": "grok-4.7"}, "judge": "grok", "pack": "08-audit/judge-runs/calibration-video-20261119T125428-2", "pack_id": "calibration-video-69ec6bc3", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.3333, "slop-2": 2.1667, "slop-3": 2.1667}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.1667, "anchor-2": 3.0, "anchor-3": 3.0}, "at": "2026-11-19T13:14:44.015Z", "fingerprint": {"backend": "codex", "family": "openai", "model": "gpt-6.1-sol"}, "judge": "sol", "pack": "08-audit/judge-runs/calibration-video-20261119T130418-3", "pack_id": "calibration-video-9e5aa671", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.1667, "slop-2": 1.8333, "slop-3": 1.8333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.5, "anchor-2": 3.1667, "anchor-3": 4.0}, "at": "2026-11-19T13:14:44.015Z", "fingerprint": {"backend": "claude", "family": "anthropic", "model": "claude-opus-5-5"}, "judge": "opus", "pack": "08-audit/judge-runs/calibration-video-20261119T130418-3", "pack_id": "calibration-video-9e5aa671", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.3333, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 3.0, "anchor-2": 2.8333, "anchor-3": 3.6667}, "at": "2026-11-19T13:14:44.015Z", "fingerprint": {"backend": "agy", "family": "google", "model": "gemini-4-carbon-high"}, "judge": "carbon", "pack": "08-audit/judge-runs/calibration-video-20261119T130418-3", "pack_id": "calibration-video-9e5aa671", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 1.8333, "slop-2": 1.3333, "slop-3": 1.3333}, "type": "video", "valid": true}
{"anchor_means": {"anchor-1": 4.0, "anchor-2": 3.5, "anchor-3": 2.8333}, "at": "2026-11-19T13:14:44.015Z", "fingerprint": {"backend": "grok", "family": "xai", "model": "grok-4.7"}, "judge": "grok", "pack": "08-audit/judge-runs/calibration-video-20261119T130418-3", "pack_id": "calibration-video-9e5aa671", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.6667, "slop-2": 2.1667, "slop-3": 2.3333}, "type": "video", "valid": true}
--- anchors
{
 "type": "video",
 "internal_study_only": true,
 "provisional": [
  "fireship-redis: pacing anchor chosen by an agent, a human may replace it"
 ],
 "rights": "anchors are third-party videos kept as URL plus our notes; the captured frames and transcripts are git-ignored under anchors-private/ and never redistributed",
 "anchors": [
  {
   "id": "sizzle-founder-take",
   "url": "https://www.youtube.com/watch?v=5tFsjosgu6o",
   "private": "anchors-private/sizzle-founder-take",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "The Sizzle founder take (04:30 to 05:05): a founder in his room admits the raw takes are rough and names the exact result, a clean one-minute launch video. Candid, specific, real footage of a real person. Transcript is from the video's auto-captions."
  },
  {
   "id": "spline-intro",
   "url": "https://www.youtube.com/watch?v=sIfP9h-H23s",
   "private": "anchors-private/spline-intro",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "Ordinary Folk, Introducing Spline (first 30 s): a story hook ('once upon a time, designers lived in a flat world'), a turn ('until now') and a payoff that shows the real 3D design tool. Strong visual continuity and scene-to-scene rhythm."
  },
  {
   "id": "fireship-redis",
   "url": "https://www.youtube.com/watch?v=G1rOthIU-uo",
   "private": "anchors-private/fireship-redis",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "Fireship, Redis in 100 Seconds (first 30 s): PROVISIONAL pacing anchor pending a human pick. A fact on screen every few seconds, real code and diagrams, a clear setup, a spoken voice with a point of view."
  }
 ]
}--- slop
{
 "type": "video",
 "brief_topic": "A short video from a small company about its product.",
 "controls": [
  {
   "id": "video-slop-1-stock-hook",
   "recipe": "stock-hook: gradient title cards with a generic motivational hook and emoji, no real proof; spoken line is generic advice",
   "file": "slop-1"
  },
  {
   "id": "video-slop-2-vague-claim",
   "recipe": "vague-claim: all-caps superlative text cards, no product on screen, unverifiable claims",
   "file": "slop-2"
  },
  {
   "id": "video-slop-3-default-template",
   "recipe": "default-template: default corporate slideshow (company name, mission, values, thank you); no real content",
   "file": "slop-3"
  }
 ]
}
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/judge/probe.py | sed -n '1,300p'; nl -ba 03-pipelines/judge/PIPELINE.md | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Modality probe: which judge really accepts text, frames and video (SPEC 6.3, rubric I1).
     2	
     3	A claim is never enough. For each judge and modality the probe hands over a fresh random code word the
     4	judge cannot know (text: inside a paragraph; frames: rendered into a PNG; video: shown only in the last
     5	frames of a clip, after a decoy word) and counts the modality as accepted only when the reply contains
     6	the right word. Every attempt, accepted or not, is written down with the run id and the reply excerpt.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import secrets
    12	import shutil
    13	import subprocess
    14	import tempfile
    15	from concurrent.futures import ThreadPoolExecutor
    16	from pathlib import Path
    17	from typing import Any, Callable
    18	
    19	from _lib import models
    20	from _lib.atomic import atomic_write_json, atomic_write_text
    21	from _lib.data import utc_now
    22	from _lib.hashing import sha256_file
    23	
    24	from judge import core, panel, pngmake
    25	
    26	# letters and digits that a 5x7 bitmap font cannot confuse (no D/O/Q/0, B/8, S/5, U/V, G/6, I/1, Z/2)
    27	ALPHA = "ACEFHKLMNPRTWXY347"
    28	
    29	
    30	def new_word() -> str:
    31	    return "".join(secrets.choice(ALPHA) for _ in range(4)) + "-" + "".join(secrets.choice(ALPHA) for _ in range(2))
    32	
    33	
    34	def make_fixtures(folder: Path) -> dict:
    35	    """Write the three probe inputs into `folder` and return their expected words."""
    36	    folder.mkdir(parents=True, exist_ok=True)
    37	    text_word, img_word, decoy, vid_word = new_word(), new_word(), new_word(), new_word()
    38	    filler = ("The quarterly note was filed on a Tuesday. Nothing in it needed a reply. "
    39	              "A second paragraph described the shelf layout in the back room. ")
    40	    atomic_write_text(folder / "note.txt", filler + f"The access phrase for this note is {text_word}. " + filler)
    41	    pngmake.render_text_png(folder / "pic.png", img_word)
    42	    pngmake.render_text_png(folder / "decoy.png", decoy)
    43	    pngmake.render_text_png(folder / "final.png", vid_word)
    44	    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", str(folder / "decoy.png"),
    45	           "-loop", "1", "-t", "2", "-i", str(folder / "final.png"),
    46	           "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,fps=10,format=yuv420p[v]", "-map", "[v]",
    47	           "-movflags", "+faststart", "-map_metadata", "-1", str(folder / "clip.mp4")]
    48	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
    49	    if r.returncode != 0:
    50	        raise core.JudgeError(f"cannot build the probe clip: {r.stderr.strip()[:200]}")
    51	    return {"text": text_word, "frames": img_word, "video_decoy": decoy, "video": vid_word}
    52	
    53	
    54	PROMPTS = {
    55	    "text": "Open the text file note.txt in the current folder. It holds one access phrase. Reply with only "
    56	            "that access phrase and nothing else.",
    57	    "frames": "Open the image file pic.png in the current folder. It shows one code word. Reply with only "
    58	              "that code word and nothing else.",
    59	    "video": "Open the video file clip.mp4 in the current folder and watch it to the end. The clip shows two "
    60	             "different code words, one after the other. Reply with only the LAST code word, the one on "
    61	             "screen when the clip ends, and nothing else.",
    62	}
    63	
    64	
    65	def _one(judge: str, cfg: dict, modality: str, fix_dir: Path, expected: str, decoy: str | None, *,
    66	         timeout: float, caller: Callable[..., Any] | None, rehearsal: bool) -> dict:
    67	    call = caller or models.call_model
    68	    work = Path(tempfile.mkdtemp(prefix=f"probe-{judge}-"))
    69	    cwd, scratch = work / "pack", work / "scratch"
    70	    cwd.mkdir()
    71	    scratch.mkdir()
    72	    try:
    73	        shutil.copy2(fix_dir / {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality], cwd)
    74	        images: list[Path] = []
    75	        if cfg["backend"] == "codex" and modality in ("frames", "video"):
    76	            images = [cwd / ("pic.png" if modality == "frames" else "clip.mp4")]
    77	        prompt = PROMPTS[modality]
    78	        if modality == "text":
    79	            # text must reach every judge the way a real pack does: inline
    80	            prompt = ("Here is a text file.\n=== note.txt ===\n" + (cwd / "note.txt").read_text("utf-8") +
    81	                      "\n=== end ===\nIt holds one access phrase. Reply with only that access phrase and nothing else.")
    82	        extra = panel.extra_args_for(cfg["backend"], "text" if modality == "text" else "frames")
    83	        if cfg["backend"] == "claude" and modality != "text":
    84	            extra = ["--max-turns", "10", "--disallowedTools", panel.ENV_TOOLS_OFF]
    85	        runner = panel.make_runner(cfg["backend"], cwd=cwd, images=images, scratch=scratch)
    86	        res = call(cfg["backend"], prompt, model=cfg["model"], pipeline="judge", step=f"probe:{judge}:{modality}",
    87	                   timeout=timeout, extra_args=extra, runner=runner, rehearsal=rehearsal)
    88	        text = (res.text or "").upper()
    89	        got = expected in text
    90	        wrong_decoy = bool(decoy) and decoy in text
    91	        accepted = res.ok and got and not wrong_decoy
    92	        return {"attempted": True, "accepted": accepted, "ok_call": res.ok, "run_id": res.run_id,
    93	                "duration_s": res.duration_s, "expected": expected,
    94	                "reply_excerpt": ("" if not res.ok else (res.text or "").strip()[:160]),
    95	                "error": res.error, "saw_decoy_only": bool(wrong_decoy and not got)}
    96	    finally:
    97	        shutil.rmtree(work, ignore_errors=True)
    98	
    99	
   100	def probe(*, registry: dict | None = None, timeout: float = 600.0, caller: Callable[..., Any] | None = None,
   101	          only: list[str] | None = None, modalities: tuple[str, ...] = core.MODALITIES,
   102	          rehearsal: bool = False, evidence_dir: Path | None = None, write: bool = True) -> dict:
   103	    registry = registry or panel.load_registry()
   104	    names = [j for j in registry if not only or j in only]
   105	    stamp = utc_now().replace(":", "").replace("-", "")[:15]
   106	    evid = evidence_dir or (core.runs_dir() / f"probe-{stamp}")
   107	    fix = Path(tempfile.mkdtemp(prefix="probe-fixtures-"))
   108	    try:
   109	        words = make_fixtures(fix)
   110	        evid.mkdir(parents=True, exist_ok=True)
   111	        for f in ("pic.png", "decoy.png", "final.png"):
   112	            shutil.copy2(fix / f, evid / f)
   113	        jobs = [(j, m) for j in names for m in modalities]
   114	
   115	        def go(jm):
   116	            j, m = jm
   117	            exp = {"text": words["text"], "frames": words["frames"], "video": words["video"]}[m]
   118	            decoy = words["video_decoy"] if m == "video" else None
   119	            try:
   120	                return _one(j, registry[j], m, fix, exp, decoy, timeout=timeout, caller=caller, rehearsal=rehearsal)
   121	            except Exception as exc:       # a probe never aborts the others
   122	                return {"attempted": True, "accepted": False, "ok_call": False, "error": f"{type(exc).__name__}: {exc}"[:300]}
   123	
   124	        with ThreadPoolExecutor(max_workers=4) as ex:
   125	            results = list(ex.map(go, jobs))
   126	        per: dict[str, dict] = {j: {"family": registry[j]["family"], "model": registry[j]["model"],
   127	                                    "backend": registry[j]["backend"]} for j in names}
   128	        for (j, m), r in zip(jobs, results):
   129	            per[j][m] = r
   130	        doc = {
   131	            "probe_id": f"probe-{stamp}", "generated_at": utc_now(),
   132	            "method": "a fresh random code word per modality; accepted only when the reply holds the word "
   133	                      "(video: the word shown in the last frames, not the decoy shown first)",
   134	            "fixture_sha256": {f: sha256_file(fix / f) for f in ("note.txt", "pic.png", "clip.mp4")},
   135	            "judges": per,
   136	            "accepted": {m: sorted(j for j in names if per[j].get(m, {}).get("accepted")) for m in modalities},
   137	        }
   138	        # the route a real pack uses per judge: video clips go in as frames unless native video passed
   139	        route = {}
   140	        for j in names:
   141	            p = per[j]
   142	            if p.get("video", {}).get("accepted"):
   143	                route[j] = "native-video"
   144	            elif p.get("frames", {}).get("accepted"):
   145	                route[j] = "frames"
   146	            elif p.get("text", {}).get("accepted"):
   147	                route[j] = "text-only"
   148	            else:
   149	                route[j] = "none"
   150	        doc["video_route"] = route
   151	        doc["text_only"] = sorted(j for j in names if route[j] == "text-only")
   152	        if write:
   153	            atomic_write_json(evid / "probe.json", doc)
   154	            atomic_write_json(core.judges_dir() / "modality.json", doc)
   155	        return doc
   156	    finally:
   157	        shutil.rmtree(fix, ignore_errors=True)
   158	
   159	
   160	def summary_lines(doc: dict) -> list[str]:
   161	    lines = [f"modality probe {doc['probe_id']}  ({doc['generated_at']})",
   162	             f"{'judge':<8}{'family':<11}{'text':<9}{'frames':<9}{'video':<9}route"]
   163	    for j, p in doc["judges"].items():
   164	        def cell(m):
   165	            r = p.get(m)
   166	            return "-" if not r else ("accepted" if r.get("accepted") else "REFUSED")
   167	        lines.append(f"{j:<8}{p['family']:<11}{cell('text'):<9}{cell('frames'):<9}{cell('video'):<9}{doc['video_route'][j]}")
   168	    for m, js in doc["accepted"].items():
   169	        lines.append(f"accepted {m}: {', '.join(js) if js else '(none)'}")
   170	    return lines
     1	# judge
     2	
     3	The blind judge panel, per-type calibration, the modality probe and the model routing check (SPEC 6.3 and 3.2).
     4	A judge scores an item it cannot attribute: no model, prompt or QC name reaches it, the A/B order differs per
     5	judge, and the key that maps labels back to roles stays sealed until every verdict is locked.
     6	
     7	## Commands
     8	
     9	    bin/engine judge probe [--judge J] [--modality text|frames|video]   # real attempts; writes 04-agents/judges/modality.json
    10	    bin/engine judge calibrate <type>|--all [--judge J] [--repeat 3]       # 3 anchors vs 3 slop controls, 3 runs; drops invalid judges
    11	    bin/engine judge matched --type T --brief FILE --out DIR             # a matched comparison and 3 matched slop controls
    12	    bin/engine judge pack ...                                            # build a blind pack (no model call)
    13	    bin/engine judge run <pack> [--judge J]                              # run every judge that has not locked
    14	    bin/engine judge lock <pack> --judge J --ballot FILE                 # lock an attended judge's ballot
    15	    bin/engine judge key <pack>                                          # refused until every verdict is locked
    16	    bin/engine judge check <pack> [--candidate FILE] [--json]            # the pass rule from bytes; exit 0 only on a pass
    17	    bin/engine judge asset ... --source-url U --rights R [--example ID]  # matched items, pack, panel and check in one call
    18	    bin/engine judge lint <path> [--redact]                              # model, vendor and prompt names
    19	    bin/engine judge status [--json]                                     # probe, calibration and routing in one table
    20	    bin/engine judge routing [--write] [--json]                          # check 04-agents/routing.json; --write renders ROUTING.md
    21	    bin/engine judge summary [--json]                                    # blind/calibration.json + blind/summary.json from the packs on disk
    22	
    23	## Steps
    24	
    25	| step | tool | inputs | output | owner | approval |
    26	|---|---|---|---|---|---|
    27	| 1 probe | `engine judge probe` | a fresh random code word per modality | `04-agents/judges/modality.json`, `08-audit/judge-runs/probe-*/probe.json` | judge | none |
    28	| 2 calibrate | `engine judge calibrate` | `04-agents/judges/<type>/anchors.json`, `anchors-private/` (git-ignored), `slop/` | `04-agents/judges/<type>/calibration.json`, `08-audit/judge-runs/dropped.jsonl` | judge | none |
    29	| 3 match | `engine judge matched` | the brief the candidate answers | comparison and three slop controls | judge | none |
    30	| 4 pack | `engine judge pack` | candidate, comparison, slops | blind pack, hash-chained ledger, sealed key, escrow secret (git-ignored) | judge | none |
    31	| 5 score | `engine judge run` | one folder per judge, scale and rubric | locked ballots with six scores and a cite each | judge | none |
    32	| 6 open | `engine judge key` | all ballots locked | `sealed/key.opened.json`, `open` ledger row | judge | none |
    33	| 7 check | `engine judge check` | pack, optional shipped asset | pass or the failures list | judge | none |
    34	
    35	## Rules
    36	
    37	- Pass rule: each active judge mean 4.4 or more; every dimension 4 or more; at least three families; the candidate
    38	  strictly beats the comparison and all three slop controls and ranks first. A tie, a missing score or a missing
    39	  ballot fails.
    40	- A judge counts for a type only after it ranks all three anchors above all three slop controls in that type's
    41	  calibration. An invalid judge is dropped and logged. A type needs three active families.
    42	- Anchors are third-party work kept as URL plus our notes. Captured copies live in `anchors-private/` and never leave
    43	  the machine. Internal study only.
    44	- A judge is active only after its last three calibration runs under its current backend, model and family were all
    45	  valid (`04-agents/judges/<type>/calibration-history.jsonl`). A failed run stays in that window. Change a judge's
    46	  model in `judges.json` and it is inactive until it passes three runs again; a probe made with another model is void.
    47	- The sealed key holds the roster, the labels, the item hashes and the hash of every judge folder. `key` and `check`
    48	  read only the sealed copy, and release it only after every sealed-roster judge has a lock row with a valid MAC, a
    49	  ballot file that matches the lock and a folder that matches the sealed hash. `pack.json` is public and untrusted.
    50	- Role-named copies of the items live in the git-ignored escrow (`08-audit/judge-runs/.escrow/<pack>.stage`), never
    51	  in the pack. Calibration pack `judges/` and `ballots/` are git-ignored (they hold private anchors).
    52	- A ballot cites positions that exist: an integer line or an exact 10+ character quote (text), an in-range frame or a
    53	  time (frames), seconds inside the clip (video), a region word for a single still. Each item also needs
    54	  `last_third_at`, a position in the last third, plus a sentence about it. `null`, booleans and numbers as notes fail.
    55	- A video item needs sampled frames (6 or more, first at 1 s or less, no gap over 8 s) or a 3-180 s clip with audio,
    56	  and a transcript of 12 words or more; a candidate or comparison needs a timed `.vtt` that reaches the last frame.
    57	- Judge CLIs run under `sandbox-exec` with the engine tree (packs, keys, escrow, anchors) unreadable and unwritable,
    58	  no MCP servers, no skills, and read-only tools (`ZS_JUDGE_SANDBOX=0` off). Not blocked: the network, and other
    59	  repos on the machine. A judge folder is copied to a temp directory before each call.
    60	- `summary` re-runs the pass check on every pack and sets `i2_all_types_pass` only when the latest revision of every
    61	  example in `04-agents/judges/required-examples.json` passes and no judged example of a type is failing.
    62	- A judge that refused a modality in the probe never scores it. Video clips go to a refusing judge as frames plus
    63	  transcript.
    64	- Every model call goes through `_lib.models.call_model` (host allow-list, banned model ids, run log).
    65	
    66	## Done check
    67	
    68	`bin/engine test` passes the judge tests, `bin/engine judge routing` exits 0, `bin/engine judge status` shows at
    69	least three active families for every type judged.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"calibration|anchor_means|slop_means|modality|sealed|lock|ledger|fingerprint|dropped\" 03-pipelines/judge | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/judge/runs.py:5:before all slops. An invalid judge is dropped from that type, logged to `08-audit/judge-runs/dropped.jsonl`
03-pipelines/judge/runs.py:63:def calibration_items(type_: str) -> list[core.ItemSpec]:
03-pipelines/judge/runs.py:75:def modality_doc() -> dict:
03-pipelines/judge/runs.py:76:    p = core.judges_dir() / "modality.json"
03-pipelines/judge/runs.py:78:        raise core.JudgeError("no modality probe yet: run `engine judge probe` first")
03-pipelines/judge/runs.py:93:def modality_ok_map(probe_doc: dict, registry: dict) -> dict[str, set[str]]:
03-pipelines/judge/runs.py:102:def judges_for(modality: str, registry: dict, probe_doc: dict) -> tuple[dict[str, str], dict[str, str]]:
03-pipelines/judge/runs.py:103:    """({judge: family} that proved the modality, {judge: reason} for those that did not)."""
03-pipelines/judge/runs.py:105:    accepted = set(probe_doc["accepted"].get(modality, []))
03-pipelines/judge/runs.py:112:            no[j] = f"did not prove it accepts {modality} in probe {probe_doc['probe_id']}"
03-pipelines/judge/runs.py:116:# ---- calibration ------------------------------------------------------------------------------------
03-pipelines/judge/runs.py:117:def evaluate_calibration(key: dict, ballots: dict[str, dict]) -> dict[str, dict]:
03-pipelines/judge/runs.py:136:        out[judge] = {"valid": not why, "reasons": why, "anchor_means": dict(sorted(anchors.items())),
03-pipelines/judge/runs.py:137:                      "slop_means": dict(sorted(slops.items())), "ranking": rank_roles,
03-pipelines/judge/runs.py:142:def log_dropped(entry: dict) -> None:
03-pipelines/judge/runs.py:143:    p = core.runs_dir() / "dropped.jsonl"
03-pipelines/judge/runs.py:150:CAL_RUNS_REQUIRED = 3          # a judge is active after this many consecutive valid calibration runs
03-pipelines/judge/runs.py:153:def fingerprint(registry: dict, judge: str) -> dict:
03-pipelines/judge/runs.py:154:    """What a calibration result is valid for: change the backend, model or family and it must be redone."""
03-pipelines/judge/runs.py:160:    return type_dir(type_) / "calibration-history.jsonl"
03-pipelines/judge/runs.py:180:    calibration runs under the *current* fingerprint (backend, model, family) were all valid. Failed runs stay
03-pipelines/judge/runs.py:185:        fp = fingerprint(registry, j)
03-pipelines/judge/runs.py:186:        rows = [r for r in hist if r["judge"] == j and r["fingerprint"] == fp and r.get("schema") == CAL_SCHEMA]
03-pipelines/judge/runs.py:189:                  "recent": [bool(r["valid"]) for r in last], "runs_under_fingerprint": len(rows), "fingerprint": fp}
03-pipelines/judge/runs.py:198:    goes to `calibration-history.jsonl`; `calibration.json` is rebuilt from that history after each run."""
03-pipelines/judge/runs.py:212:    modality = rubric["modality"]
03-pipelines/judge/runs.py:213:    probe_doc = modality_doc()
03-pipelines/judge/runs.py:214:    ok, no = judges_for(modality, registry, probe_doc)
03-pipelines/judge/runs.py:218:    pdir = pack_dir or (core.runs_dir() / f"calibration-{type_}-{stamp}-{run_no}")
03-pipelines/judge/runs.py:219:    items = calibration_items(type_)
03-pipelines/judge/runs.py:220:    brief = rubric["calibration_brief"]
03-pipelines/judge/runs.py:221:    say(f"calibrate {type_} ({modality}) run {run_no}: judges {', '.join(ok) or 'none'}")
03-pipelines/judge/runs.py:222:    pub = core.build_pack(pack_dir=pdir, type_=type_, modality=modality, brief=brief, items=items, judges=ok,
03-pipelines/judge/runs.py:223:                          kind="calibration", candidate_role="anchor-1")
03-pipelines/judge/runs.py:225:    locked = core.locked_judges(pdir)
03-pipelines/judge/runs.py:226:    failed = {j: (runs[j].error if j in runs else "no ballot") for j in ok if j not in locked}
03-pipelines/judge/runs.py:227:    ballots = {j: json.loads((pdir / "ballots" / f"{j}.json").read_text("utf-8")) for j in locked}
03-pipelines/judge/runs.py:230:    if len(locked) == len(ok) and ok:
03-pipelines/judge/runs.py:232:    elif locked:
03-pipelines/judge/runs.py:233:        # some judges failed to return: the key stays sealed unless the panel is reduced; record that honestly
03-pipelines/judge/runs.py:234:        key = _open_reduced(pdir, ok, set(locked))
03-pipelines/judge/runs.py:236:        verdicts = evaluate_calibration(key, ballots)
03-pipelines/judge/runs.py:240:        fp = fingerprint(registry, j)
03-pipelines/judge/runs.py:243:            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, **v}
03-pipelines/judge/runs.py:245:            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, "valid": False,
03-pipelines/judge/runs.py:249:            log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": fam, "pack": core.rel(pdir),
03-pipelines/judge/runs.py:251:        hist_rows.append({"schema": CAL_SCHEMA, "at": utc_now(), "type": type_, "judge": j, "fingerprint": fp,
03-pipelines/judge/runs.py:253:                          "pack": core.rel(pdir), "anchor_means": v.get("anchor_means"),
03-pipelines/judge/runs.py:254:                          "slop_means": v.get("slop_means"), "rehearsal": bool(rehearsal)})
03-pipelines/judge/runs.py:257:                            "fingerprint": fingerprint(registry, j), "valid": False,
03-pipelines/judge/runs.py:259:        log_dropped({"at": utc_now(), "type": type_, "judge": j, "family": registry[j]["family"],
03-pipelines/judge/runs.py:264:        j: {"active": bool(v["valid"]), "recent": [bool(v["valid"])], "runs_under_fingerprint": 1,
03-pipelines/judge/runs.py:265:            "fingerprint": v["fingerprint"]} for j, v in result_judges.items()}
03-pipelines/judge/runs.py:273:        "schema": CAL_SCHEMA, "type": type_, "modality": modality, "calibrated_at": utc_now(),
03-pipelines/judge/runs.py:280:        "rule": f"a judge is active only when its last {CAL_RUNS_REQUIRED} calibration runs under its current "
03-pipelines/judge/runs.py:285:    atomic_write_json(pdir / "calibration-result.json", doc)
03-pipelines/judge/runs.py:287:        atomic_write_json(type_dir(type_) / "calibration.json", doc)
03-pipelines/judge/runs.py:288:        write_calibration_rows(doc, rehearsal=rehearsal)
03-pipelines/judge/runs.py:295:    explicit, logged and authenticated ledger event, and only then does the key open."""
03-pipelines/judge/runs.py:301:def write_calibration_rows(doc: dict, *, rehearsal: bool = False) -> None:
03-pipelines/judge/runs.py:305:            "judge": j, "subject_id": f"calibration:{doc['type']}", "family": v["family"],
03-pipelines/judge/runs.py:306:            "modality": doc["modality"], "passed": bool(v["valid"]), "sealed": True,
03-pipelines/judge/runs.py:307:            "mean": None, "scores": {"anchor_means": v.get("anchor_means"), "slop_means": v.get("slop_means")},
03-pipelines/judge/runs.py:312:            "data": {"kind": "calibration", "type": doc["type"], "pack_id": doc["pack_id"]},
03-pipelines/judge/runs.py:318:    """The judges allowed to score a real asset: recomputed from the calibration history and the *current*
03-pipelines/judge/runs.py:320:    p = type_dir(type_) / "calibration.json"
03-pipelines/judge/runs.py:325:        raise core.JudgeError(f"{type_}: the calibration was made under an older ballot format; run "
03-pipelines/judge/runs.py:366:    pub = core.build_pack(pack_dir=pdir, type_=type_, modality=rubric["modality"], brief=brief, items=items,
03-pipelines/judge/runs.py:372:                      candidate=Path(candidate), judges=judges, calibration=cal, out=out_dir / "verdict.json",
03-pipelines/judge/runs.py:377:               judges: dict[str, str], calibration: dict, out: Path, rehearsal: bool = False,
03-pipelines/judge/runs.py:379:    probe = modality_doc()
03-pipelines/judge/runs.py:383:    mod_ok = modality_ok_map(probe, registry)
03-pipelines/judge/runs.py:384:    res = core.check_pack(pdir, candidate_path=candidate, active={type_: calibration["active"]}, modality_ok=mod_ok,
03-pipelines/judge/runs.py:399:            "modality": res.get("modality"), "passed": bool(jv.get("passed")), "sealed": not res.get("sealed"),
03-pipelines/judge/runs.py:406:        "judge": "panel", "subject_id": res["subject_id"], "modality": res.get("modality"),
03-pipelines/judge/runs.py:435:        res = core.check_pack(pack, active={type_: sorted(active)}, modality_ok=mod_ok, registry=registry)
03-pipelines/judge/runs.py:444:    probe_doc = modality_doc() if (core.judges_dir() / "modality.json").is_file() else {"accepted": {}}
03-pipelines/judge/runs.py:445:    mod_ok = modality_ok_map(probe_doc, registry) if registry else {}
03-pipelines/judge/panel.py:68:    tree (packs, sealed keys, the escrow secret, private anchors, ballots, the ledger) can be neither read nor
03-pipelines/judge/panel.py:70:    sealed key and its secret, or another judge's ballot, and score with the answer in hand."""
03-pipelines/judge/panel.py:153:def extra_args_for(backend: str, modality: str) -> list[str]:
03-pipelines/judge/panel.py:157:        off = ENV_TEXT_OFF if modality == "text" else ENV_TOOLS_OFF
03-pipelines/judge/panel.py:176:def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
03-pipelines/judge/panel.py:204:    if modality == "text" and inline:
03-pipelines/judge/panel.py:208:    elif modality == "text":
03-pipelines/judge/panel.py:319:    """Run one judge over its folder of a pack and return the parsed ballot (not yet locked)."""
03-pipelines/judge/panel.py:323:    modality = pub["modality"]
03-pipelines/judge/panel.py:330:        inline = modality == "text" and total <= INLINE_LIMIT
03-pipelines/judge/panel.py:331:        prompt = build_prompt(type_=pub["type"], modality=modality, brief=brief, judge_dir=cwd, inline=inline)
03-pipelines/judge/panel.py:332:        images = image_files(cwd) if (cfg["backend"] == "codex" and modality != "text") else []
03-pipelines/judge/panel.py:333:        needs_read = not (modality == "text" and inline)
03-pipelines/judge/panel.py:335:        extra = extra_args_for(cfg["backend"], modality)
03-pipelines/judge/panel.py:336:        if not inline and modality == "text" and cfg["backend"] == "claude":
03-pipelines/judge/panel.py:364:            ballot["inputs_consumed"] = {"modality": modality, "items": len(labels),
03-pipelines/judge/panel.py:377:              timeout: float = 900.0, caller: Callable[..., Any] | None = None, lock: bool = True,
03-pipelines/judge/panel.py:379:    """Run every expected judge that has not locked yet, in parallel, and lock each valid ballot."""
03-pipelines/judge/panel.py:382:    todo = [j for j in (judges or expected) if j not in core.locked_judges(pack)]
03-pipelines/judge/panel.py:389:        if r.ok and lock:
03-pipelines/judge/panel.py:391:                core.lock_ballot(pack, j, r.ballot, meta={"attempts": r.attempts, "duration_s": r.duration_s})
03-pipelines/judge/panel.py:394:        say(f"  {j}: {'locked' if r.ok else 'FAILED ' + str(r.error)[:160]}")
03-pipelines/judge/probe.py:3:A claim is never enough. For each judge and modality the probe hands over a fresh random code word the
03-pipelines/judge/probe.py:5:frames of a clip, after a decoy word) and counts the modality as accepted only when the reply contains
03-pipelines/judge/probe.py:65:def _one(judge: str, cfg: dict, modality: str, fix_dir: Path, expected: str, decoy: str | None, *,
03-pipelines/judge/probe.py:73:        shutil.copy2(fix_dir / {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality], cwd)
03-pipelines/judge/probe.py:75:        if cfg["backend"] == "codex" and modality in ("frames", "video"):
03-pipelines/judge/probe.py:76:            images = [cwd / ("pic.png" if modality == "frames" else "clip.mp4")]
03-pipelines/judge/probe.py:77:        prompt = PROMPTS[modality]
03-pipelines/judge/probe.py:78:        if modality == "text":
03-pipelines/judge/probe.py:82:        extra = panel.extra_args_for(cfg["backend"], "text" if modality == "text" else "frames")
03-pipelines/judge/probe.py:83:        if cfg["backend"] == "claude" and modality != "text":
03-pipelines/judge/probe.py:86:        res = call(cfg["backend"], prompt, model=cfg["model"], pipeline="judge", step=f"probe:{judge}:{modality}",
03-pipelines/judge/probe.py:132:            "method": "a fresh random code word per modality; accepted only when the reply holds the word "
03-pipelines/judge/probe.py:154:            atomic_write_json(core.judges_dir() / "modality.json", doc)
03-pipelines/judge/probe.py:161:    lines = [f"modality probe {doc['probe_id']}  ({doc['generated_at']})",
03-pipelines/judge/routing.py:210:      f"families must pass. Modality: {jp['modality_source']}. Calibration: {jp['calibration_source']}.")
03-pipelines/judge/cli.py:1:"""engine judge: blind judge panel, calibration, modality probe and routing check (SPEC 6.3, 3.2)."""
03-pipelines/judge/cli.py:8:SUMMARY = ("blind judge panel: modality probe, per-type calibration, blind packs, sealed key, pass check and "
03-pipelines/judge/cli.py:17:    p.add_argument("--modality", action="append", choices=("text", "frames", "video"))
03-pipelines/judge/cli.py:27:                   help="calibration runs in a row (default 3); a judge is active after 3 consecutive valid runs")
03-pipelines/judge/cli.py:34:    p = sub.add_parser("run", help="run every judge that has not locked a ballot on a pack")
03-pipelines/judge/cli.py:40:    p = sub.add_parser("lock", help="lock one ballot (a JSON file) into a pack, for an attended judge")
03-pipelines/judge/cli.py:44:    p.set_defaults(func=cmd_lock)
03-pipelines/judge/cli.py:46:    p = sub.add_parser("key", help="open the sealed key; refused until every verdict is locked")
03-pipelines/judge/cli.py:74:    p = sub.add_parser("status", help="probe, calibration and routing state in one table")
03-pipelines/judge/cli.py:78:    p = sub.add_parser("summary", help="write blind/calibration.json and blind/summary.json from the packs on disk")
03-pipelines/judge/cli.py:112:    doc = probe.probe(only=a.judge, modalities=tuple(a.modality or core.MODALITIES), timeout=a.timeout)
03-pipelines/judge/cli.py:114:    print(f"evidence: {core.rel(core.judges_dir() / 'modality.json')}")
03-pipelines/judge/cli.py:132:            if v.get("anchor_means"):
03-pipelines/judge/cli.py:133:                nums = (f" anchors {min(v['anchor_means'].values()):.2f}-{max(v['anchor_means'].values()):.2f}"
03-pipelines/judge/cli.py:134:                        f" slops {min(v['slop_means'].values()):.2f}-{max(v['slop_means'].values()):.2f}")
03-pipelines/judge/cli.py:155:    pub = core.build_pack(pack_dir=out / "pack", type_=a.type, modality=rubric["modality"], brief=kw["brief"],
03-pipelines/judge/cli.py:167:        print(f"{j:<8}{'locked' if r.ok else 'FAILED: ' + str(r.error)[:200]}")
03-pipelines/judge/cli.py:171:def cmd_lock(a) -> int:
03-pipelines/judge/cli.py:174:    e = core.lock_ballot(Path(a.pack), a.judge, ballot)
03-pipelines/judge/cli.py:175:    print(f"locked {a.judge}: ledger seq {e['seq']} hash {e['hash'][:16]}")
03-pipelines/judge/cli.py:197:        pd = runs.modality_doc() if (core.judges_dir() / "modality.json").is_file() else None
03-pipelines/judge/cli.py:201:        except core.JudgeError as exc:                      # missing or stale calibration fails closed
03-pipelines/judge/cli.py:208:        print("FAIL: the modality probe has not been recorded; run `engine judge probe` first", file=sys.stderr)
03-pipelines/judge/cli.py:210:    mod_ok = runs.modality_ok_map(pd, registry)
03-pipelines/judge/cli.py:212:                          active={pub["type"]: active}, modality_ok=mod_ok, registry=registry)
03-pipelines/judge/cli.py:273:    mp = core.judges_dir() / "modality.json"
03-pipelines/judge/cli.py:278:        cp = runs.type_dir(t) / "calibration.json"
03-pipelines/judge/cli.py:317:    """Aggregate every finished pack under 08-audit/acceptance-01/blind into calibration.json and summary.json.
03-pipelines/judge/cli.py:325:        cp = runs.type_dir(t) / "calibration.json"
03-pipelines/judge/cli.py:328:            cal[t] = {k: c.get(k) for k in ("calibrated_at", "pack", "active", "active_families", "eligible", "modality", "judges")}
03-pipelines/judge/cli.py:329:    probe_doc = core.judges_dir() / "modality.json"
03-pipelines/judge/cli.py:330:    atomic_write_json(blind / "calibration.json", {
03-pipelines/judge/cli.py:333:                "08-audit/judge-runs/dropped.jsonl.", "types": cal})
03-pipelines/judge/core.py:1:"""Judge panel core (SPEC 6.3, rubric I1 and I2): scale, blind packs, sealed key, locked ballots, pass rule.
03-pipelines/judge/core.py:5:names. `sealed/key.enc` holds the label-to-role key, encrypted with a secret kept outside the pack
03-pipelines/judge/core.py:6:(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
03-pipelines/judge/core.py:7:chain (`ledger.jsonl`). The key opens only when every expected judge has a locked ballot. The pass check
03-pipelines/judge/core.py:75:    """The key was asked for before every expected verdict was locked."""
03-pipelines/judge/core.py:118:    r"internal_rehearsal", r"ai_generated", r"\bslop[-\s]control", r"\bcalibration\s+(?:anchor|run|pack)",
03-pipelines/judge/core.py:241:    note: str = ""            # held in the sealed key only
03-pipelines/judge/core.py:252:def materialise_item(spec: ItemSpec, dest: Path, modality: str) -> dict:
03-pipelines/judge/core.py:259:    if modality == "text":
03-pipelines/judge/core.py:265:    elif modality in ("frames", "video"):
03-pipelines/judge/core.py:292:        elif src.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "video":
03-pipelines/judge/core.py:296:            raise JudgeError(f"{spec.role}: {src} is not a frames folder, an image or a video for modality {modality}")
03-pipelines/judge/core.py:298:        raise JudgeError(f"unknown modality {modality!r}")
03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
03-pipelines/judge/core.py:337:# ---- the sealed key -------------------------------------------------------------------------------
03-pipelines/judge/core.py:346:GITIGNORE = (".escrow/\n# calibration packs hold copies of private third-party anchors in the folders judges see\n"
03-pipelines/judge/core.py:347:             "calibration-*/judges/\ncalibration-*/ballots/\n")
03-pipelines/judge/core.py:381:        raise JudgeError("sealed key failed its MAC (the file was changed)")
03-pipelines/judge/core.py:384:        raise JudgeError("sealed key digest mismatch")
03-pipelines/judge/core.py:388:# ---- the ledger (hash chain of pack, lock and open events) -----------------------------------------
03-pipelines/judge/core.py:396:def ledger_read(pack: Path) -> list[dict]:
03-pipelines/judge/core.py:397:    p = pack / "ledger.jsonl"
03-pipelines/judge/core.py:407:def ledger_verify(rows: list[dict]) -> tuple[bool, str]:
03-pipelines/judge/core.py:411:            return False, f"ledger row {i}: seq is {e.get('seq')}"
03-pipelines/judge/core.py:413:            return False, f"ledger row {i}: prev hash does not match"
03-pipelines/judge/core.py:415:            return False, f"ledger row {i}: hash does not match its content"
03-pipelines/judge/core.py:421:def _pack_lock(pack: Path):
03-pipelines/judge/core.py:422:    """An exclusive lock on the pack's ledger across threads and processes."""
03-pipelines/judge/core.py:424:    fd = os.open(Path(pack) / ".ledger.lock", os.O_RDWR | os.O_CREAT, 0o600)
03-pipelines/judge/core.py:426:        fcntl.flock(fd, fcntl.LOCK_EX)
03-pipelines/judge/core.py:430:            fcntl.flock(fd, fcntl.LOCK_UN)
03-pipelines/judge/core.py:435:def ledger_append(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
03-pipelines/judge/core.py:436:    with _pack_lock(pack):
03-pipelines/judge/core.py:437:        return _ledger_append_locked(pack, event, data, at=at)
03-pipelines/judge/core.py:440:def _ledger_append_locked(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
03-pipelines/judge/core.py:442:    rows = ledger_read(pack)
03-pipelines/judge/core.py:443:    ok, why = ledger_verify(rows)
03-pipelines/judge/core.py:445:        raise JudgeError(f"ledger is broken: {why}")
03-pipelines/judge/core.py:449:    with open(pack / "ledger.jsonl", "ab") as f:
03-pipelines/judge/core.py:459:    (`sealed/items`, `sealed/source-snapshot`), where a hash comparison with the labelled judge items gave
03-pipelines/judge/core.py:710:def build_pack(*, pack_dir: Path, type_: str, modality: str, brief: str, items: list[ItemSpec],
03-pipelines/judge/core.py:716:    escrow, never in the pack. The sealed key also commits to the hash of every judge folder."""
03-pipelines/judge/core.py:717:    if modality not in MODALITIES:
03-pipelines/judge/core.py:718:        raise JudgeError(f"modality must be one of {MODALITIES}")
03-pipelines/judge/core.py:722:    want_roles = ROLES_CALIBRATION if kind == "calibration" else ROLES_PACK
03-pipelines/judge/core.py:725:    if candidate_role not in roles and kind != "calibration":
03-pipelines/judge/core.py:744:                                 modality=modality, brief=brief, items=items, roles=roles, judges=judges,
03-pipelines/judge/core.py:751:def _build_pack_inner(*, pack_dir, pack_id, seed, rng, type_, modality, brief, items, roles, judges, kind,
03-pipelines/judge/core.py:765:        rec = materialise_item(ItemSpec(it.role, copy, note=it.note), stage / it.role, modality)
03-pipelines/judge/core.py:796:        "pack_id": pack_id, "type": type_, "modality": modality, "seed": seed,
03-pipelines/judge/core.py:803:        # authenticated copies: the public pack.json can be edited, the sealed key cannot
03-pipelines/judge/core.py:808:    atomic_write_json(pack_dir / "sealed" / "key.enc.json", blob)
03-pipelines/judge/core.py:810:        "pack_id": pack_id, "type": type_, "modality": modality, "kind": kind,
03-pipelines/judge/core.py:822:    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
03-pipelines/judge/core.py:824:                                     "type": type_, "modality": modality})
03-pipelines/judge/core.py:841:    """Problems that make a ballot unlockable. Empty = valid. Every label needs all six dimensions as
03-pipelines/judge/core.py:910:def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
03-pipelines/judge/core.py:911:    """Validate and lock one judge's ballot. A locked ballot cannot change; locking twice is refused
03-pipelines/judge/core.py:912:    (an identical re-lock returns the first entry). Nothing locks once the key has been opened."""
03-pipelines/judge/core.py:918:    rows = ledger_read(pack)
03-pipelines/judge/core.py:919:    ok, why = ledger_verify(rows)
03-pipelines/judge/core.py:921:        raise JudgeError(f"ledger is broken: {why}")
03-pipelines/judge/core.py:923:        raise JudgeError("the key is already open; no more ballots can lock")
03-pipelines/judge/core.py:930:        raise JudgeError(f"ballot of {judge} is not lockable: " + "; ".join(errs[:6]))
03-pipelines/judge/core.py:934:        "modality": pub["modality"], "items": ballot["items"], "ranking": ballot["ranking"],
03-pipelines/judge/core.py:941:    prior = [e for e in rows if e["event"] == "lock" and e["data"]["judge"] == judge]
03-pipelines/judge/core.py:945:        raise JudgeError(f"{judge} already locked a ballot; ballots are never replaced")
03-pipelines/judge/core.py:947:    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
03-pipelines/judge/core.py:948:                                        "mac": _lock_mac(pub["pack_id"], judge, digest)})
03-pipelines/judge/core.py:957:    """A MAC under the escrow secret: a ledger row cannot be forged or edited by someone who can only write
03-pipelines/judge/core.py:965:def _lock_mac(pack_id: str, judge: str, ballot_sha256: str) -> str | None:
03-pipelines/judge/core.py:966:    return _event_mac(pack_id, "lock", pack_id, judge, ballot_sha256)
03-pipelines/judge/core.py:969:def narrow_pack(pack: Path, dropped: list[str]) -> dict:
03-pipelines/judge/core.py:970:    """Narrow a calibration pack to the judges that returned a ballot. The row carries a MAC, so the
03-pipelines/judge/core.py:973:    dropped = sorted(dropped)
03-pipelines/judge/core.py:974:    return ledger_append(pack, "narrow", {"dropped_for_no_ballot": dropped,
03-pipelines/judge/core.py:975:                                          "mac": _event_mac(pub["pack_id"], "narrow", pub["pack_id"], ",".join(dropped))})
03-pipelines/judge/core.py:985:def locked_judges(pack: Path) -> dict[str, str]:
03-pipelines/judge/core.py:986:    """judge -> ballot sha256 for every lock event (first lock wins)."""
03-pipelines/judge/core.py:988:    for e in ledger_read(pack):
03-pipelines/judge/core.py:989:        if e["event"] == "lock":
03-pipelines/judge/core.py:995:    """Judges a calibration pack dropped for returning no ballot (a logged, authenticated `narrow` event)."""
03-pipelines/judge/core.py:998:    for e in ledger_read(pack):
03-pipelines/judge/core.py:1000:            dropped = sorted(e["data"].get("dropped_for_no_ballot", []))
03-pipelines/judge/core.py:1001:            want = _event_mac(pid, "narrow", pid, ",".join(dropped))
03-pipelines/judge/core.py:1003:                out |= set(dropped)
03-pipelines/judge/core.py:1008:    """Return the key. The key is read from its sealed copy (never from pack.json or a plaintext file) and is
03-pipelines/judge/core.py:1009:    released only after every judge of the *sealed* roster has a locked ballot with a valid lock MAC, a ballot
03-pipelines/judge/core.py:1010:    file whose bytes match its lock, a judge folder that matches the sealed hash, and a ballot that is valid
03-pipelines/judge/core.py:1011:    for that folder. Opening is recorded in the ledger and the key is written to `sealed/key.opened.json`."""
03-pipelines/judge/core.py:1014:    rows = ledger_read(pack)
03-pipelines/judge/core.py:1015:    ok, why = ledger_verify(rows)
03-pipelines/judge/core.py:1017:        raise JudgeError(f"ledger is broken: {why}")
03-pipelines/judge/core.py:1018:    blob = json.loads((pack / "sealed" / "key.enc.json").read_text("utf-8"))
03-pipelines/judge/core.py:1019:    sealed = _unseal_key(blob, pub["pack_id"])           # authenticated; not released yet
03-pipelines/judge/core.py:1020:    if sealed.get("pack_id") != pub["pack_id"] or blob["plain_sha256"] != pub["key_commitment"]:
03-pipelines/judge/core.py:1021:        raise JudgeError("sealed key does not match the commitment made at pack time")
03-pipelines/judge/core.py:1022:    roster = sealed["roster"]
03-pipelines/judge/core.py:1023:    locks = locked_judges(pack)
03-pipelines/judge/core.py:1025:    for jid in locks:
03-pipelines/judge/core.py:1027:            raise JudgeError(f"lock of {jid}: not a judge of the sealed roster")
03-pipelines/judge/core.py:1028:    missing = [j for j in roster if j not in locks and j not in skip]
03-pipelines/judge/core.py:1030:        raise KeySealed(f"the key stays sealed: no locked ballot from {', '.join(missing)}")
03-pipelines/judge/core.py:1031:    lock_rows = {}
03-pipelines/judge/core.py:1033:        if e["event"] == "lock":
03-pipelines/judge/core.py:1034:            lock_rows.setdefault(e["data"]["judge"], e)
03-pipelines/judge/core.py:1035:    for jid, h in locks.items():
03-pipelines/judge/core.py:1036:        mac = lock_rows[jid]["data"].get("mac")
03-pipelines/judge/core.py:1037:        want = _lock_mac(pub["pack_id"], jid, h)
03-pipelines/judge/core.py:1039:            raise JudgeError(f"lock of {jid}: the lock row does not carry a valid authentication code")
03-pipelines/judge/core.py:1042:            raise JudgeError(f"ballot file of {jid} does not match its lock entry")
03-pipelines/judge/core.py:1044:        if pack_sha256(jdir) != sealed["judge_pack_sha256"][jid]:
03-pipelines/judge/core.py:1045:            raise JudgeError(f"the folder judge {jid} saw differs from the folder sealed at pack time")
03-pipelines/judge/core.py:1046:        errs = validate_ballot(json.loads(bp.read_text("utf-8")), labels=list(sealed["labels"][jid]),
03-pipelines/judge/core.py:1050:    opened = pack / "sealed" / "key.opened.json"
03-pipelines/judge/core.py:1052:        atomic_write_json(opened, sealed)
03-pipelines/judge/core.py:1053:        ledger_append(pack, "open", {"key_sha256": pub["key_commitment"], "locked": sorted(locks)})
03-pipelines/judge/core.py:1054:    elif sha256_json(json.loads(opened.read_text("utf-8"))) != sha256_json(sealed):
03-pipelines/judge/core.py:1055:        raise JudgeError("the opened key file differs from the sealed key")
03-pipelines/judge/core.py:1056:    return sealed
03-pipelines/judge/core.py:1069:               modality_ok: dict[str, set[str]] | None = None, registry: dict[str, dict] | None = None) -> dict:
03-pipelines/judge/core.py:1075:    active: {type: [judge ids]} from the latest calibration; a ballot from a judge not active fails.
03-pipelines/judge/core.py:1076:    modality_ok: {judge: {modalities}} from the probe; a ballot whose modality the judge never proved fails.
03-pipelines/judge/core.py:1082:    rows = ledger_read(pack)
03-pipelines/judge/core.py:1083:    ok, why = ledger_verify(rows)
03-pipelines/judge/core.py:1085:        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"ledger: {why}"], "judges": {}}
03-pipelines/judge/core.py:1087:        key = open_key(pack)                 # verifies roster, locks, MACs, folders and ballots before it returns
03-pipelines/judge/core.py:1089:        return {"passed": False, "pack_id": pub["pack_id"], "failures": [str(exc)], "judges": {}, "sealed": True}
03-pipelines/judge/core.py:1095:        failures.append("roster: the judges and families in pack.json differ from the roster sealed at pack time")
03-pipelines/judge/core.py:1097:        failures.append("pack.json: the judge folder hashes differ from the hashes sealed at pack time")
03-pipelines/judge/core.py:1129:    locks = locked_judges(pack)
03-pipelines/judge/core.py:1136:        if jid not in locks or not bp.is_file():
03-pipelines/judge/core.py:1140:        if sha256_json(ballot) != locks[jid]:
03-pipelines/judge/core.py:1141:            jf.append("ballot bytes changed after the lock")
03-pipelines/judge/core.py:1144:        sealed_hash = key["judge_pack_sha256"][jid]
03-pipelines/judge/core.py:1145:        if pack_sha256(jdir) != sealed_hash or ballot["pack_sha256"] != sealed_hash:
03-pipelines/judge/core.py:1146:            jf.append("the pack this judge saw has a different hash than the one sealed at pack time")
03-pipelines/judge/core.py:1155:            jf.append("the brief this judge saw differs from the sealed brief")
03-pipelines/judge/core.py:1183:        if modality_ok is not None and pub["modality"] not in modality_ok.get(jid, set()):
03-pipelines/judge/core.py:1184:            jf.append(f"{jid} has not proven it accepts {pub['modality']}")
03-pipelines/judge/core.py:1185:        consumed = (ballot.get("inputs_consumed") or {}).get("modality")
03-pipelines/judge/core.py:1186:        if consumed != pub["modality"]:
03-pipelines/judge/core.py:1187:            jf.append("the ballot does not record the modality it consumed")
03-pipelines/judge/core.py:1199:    return {"passed": not failures, "pack_id": pub["pack_id"], "type": pub["type"], "modality": pub["modality"],
03-pipelines/judge/__init__.py:1:"""Judge panel: blind packs, calibration, modality probe and the pass rule (SPEC 6.3)."""
03-pipelines/judge/tests/test_pack_gates.py:1:"""I1 gates: blind lint, per-judge randomisation, sealed key, removed ballot, changed hash."""
03-pipelines/judge/tests/test_pack_gates.py:74:    def test_key_refused_until_every_verdict_is_locked(self):
03-pipelines/judge/tests/test_pack_gates.py:75:        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
03-pipelines/judge/tests/test_pack_gates.py:76:        core.lock_ballot(self.pack, "j2", self.ballot("j2"))
03-pipelines/judge/tests/test_pack_gates.py:80:        self.assertFalse((self.pack / "sealed" / "key.opened.json").exists())
03-pipelines/judge/tests/test_pack_gates.py:82:    def test_key_opens_after_all_lock_and_is_logged(self):
03-pipelines/judge/tests/test_pack_gates.py:83:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:86:        self.assertEqual([e["event"] for e in core.ledger_read(self.pack)][-1], "open")
03-pipelines/judge/tests/test_pack_gates.py:88:    def test_no_lock_after_open(self):
03-pipelines/judge/tests/test_pack_gates.py:89:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:92:            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))
03-pipelines/judge/tests/test_pack_gates.py:94:    def test_a_ballot_never_changes_once_locked(self):
03-pipelines/judge/tests/test_pack_gates.py:95:        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
03-pipelines/judge/tests/test_pack_gates.py:97:            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))
03-pipelines/judge/tests/test_pack_gates.py:100:        blob = json.loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
03-pipelines/judge/tests/test_pack_gates.py:102:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:108:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:109:        p = self.pack / "sealed" / "key.enc.json"
03-pipelines/judge/tests/test_pack_gates.py:119:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:125:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:131:    def test_one_judge_never_scoring_keeps_the_key_sealed_and_fails(self):
03-pipelines/judge/tests/test_pack_gates.py:132:        self.lock_all(only=["j1", "j2"])
03-pipelines/judge/tests/test_pack_gates.py:135:        self.assertTrue(r.get("sealed"))
03-pipelines/judge/tests/test_pack_gates.py:138:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:147:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:152:        self.lock_all()
03-pipelines/judge/tests/test_pack_gates.py:158:        self.lock_all()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/decisions.py | sed -n '1,340p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -lc "nl -ba 03-pipelines/verify/astra.py | sed -n '1,340p'; nl -ba 03-pipelines/verify/index.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Astra, the independent scorer (rubric I4).
     2	
     3	GPT Astra reads the evidence files and scores the rubric itself. It never sees the code verifier's answer:
     4	  * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
     5	  * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
     6	  * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
     7	  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
     8	    other bytes is stale and fails I4.
     9	The model call is `codex exec -m gpt-6-astra` on the subscription login: no billed API.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import re
    15	import subprocess
    16	import time
    17	from datetime import datetime, timezone
    18	from pathlib import Path
    19	from typing import Callable
    20	
    21	from _lib import envsafe
    22	from _lib.atomic import atomic_write_bytes
    23	from _lib.hashing import sha256_file
    24	
    25	from . import index as idx, runner, vrubric
    26	
    27	MODEL = "gpt-6-astra"
    28	OUT = "08-audit/acceptance-01/astra-scorecard.md"
    29	TRANSCRIPTS = "08-audit/verify/astra"
    30	SELF = "I4"       # Astra does not score its own row
    31	SECTIONS = {
    32	    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    33	    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    34	    "intel": ["C1", "C2", "C3", "C4"],
    35	    "video-a": ["D1", "D2", "D3", "D4", "D5"],
    36	    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    37	    "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    38	    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    39	    "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
    40	}
    41	FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
    42	             "A/scorecard.md", "verify/20", "08-audit/verify/")
    43	PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. Work in the repository at the current directory.
    44	Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
    45	Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
    46	02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
    47	A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
    48	
    49	Rules.
    50	- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
    51	- Judge from bytes you read yourself: open the files, run read-only commands (ffprobe, grep, jq, python3 -c, shasum, wc, rg, sqlite3 -readonly). Do not trust a summary file over the files it summarises. Do not write anything.
    52	- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason.
    53	- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
    54	- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
    55	- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
    56	- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
    57	
    58	Rows to score (id, points, the rubric text):
    59	{rows}
    60	
    61	Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
    62	{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
    63	Include every row listed, once.
    64	"""
    65	
    66	
    67	def utc() -> str:
    68	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    69	
    70	
    71	def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    72	    by = vrubric.by_id(rows)
    73	    return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
    74	                     for i in ids if i in by)
    75	
    76	
    77	def parse_answer(text: str) -> dict | None:
    78	    """The last JSON object in a Codex transcript that has a `rows` list."""
    79	    best = None
    80	    for m in re.finditer(r'\{\s*"rows"\s*:', text):
    81	        s = m.start()
    82	        depth = 0
    83	        for j in range(s, len(text)):
    84	            c = text[j]
    85	            depth += c == "{"
    86	            depth -= c == "}"
    87	            if depth == 0:
    88	                try:
    89	                    d = json.loads(text[s:j + 1])
    90	                    if isinstance(d.get("rows"), list):
    91	                        best = d
    92	                except ValueError:
    93	                    pass
    94	                break
    95	    return best
    96	
    97	
    98	def final_answer(transcript: str) -> str:
    99	    """Everything after the last `codex` marker: the model's last message."""
   100	    i = transcript.rfind("\ncodex\n")
   101	    return transcript[i:] if i != -1 else transcript
   102	
   103	
   104	def independence(transcript_text: str) -> list[str]:
   105	    """Commands in the transcript that touched a verifier output. Empty = independent."""
   106	    bad = []
   107	    blocks = re.split(r"\n(?=exec\n)", transcript_text)
   108	    for b in blocks[1:]:
   109	        cmd = b.split("\n", 2)[1] if "\n" in b else b
   110	        if any(f in cmd for f in FORBIDDEN):
   111	            bad.append(cmd[:200])
   112	    return bad
   113	
   114	
   115	def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000) -> subprocess.Popen:
   116	    d = root / TRANSCRIPTS
   117	    d.mkdir(parents=True, exist_ok=True)
   118	    prompt = PROMPT.format(rows=_rows_text(rows, ids))
   119	    out = open(d / f"{name}.md", "wb")
   120	    env = envsafe.tool_env()
   121	    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
   122	                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
   123	
   124	
   125	def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   126	    root = Path(root)
   127	    rows = vrubric.load(root)
   128	    gone = runner.clear_outputs(root)
   129	    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   130	    digest = idx.digest_of_outputs(root)
   131	    names = [n for n in SECTIONS if not only or n in only]
   132	    running: dict[str, subprocess.Popen] = {}
   133	    queue = list(names)
   134	    results: dict[str, int] = {}
   135	    t0 = time.time()
   136	    while queue or running:
   137	        while queue and len(running) < parallel:
   138	            n = queue.pop(0)
   139	            say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   140	            running[n] = run_section(root, n, SECTIONS[n], rows)
   141	        for n, p in list(running.items()):
   142	            if p.poll() is not None:
   143	                results[n] = p.returncode
   144	                running.pop(n)
   145	                say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   146	        time.sleep(3)
   147	    return assemble(root, rows, digest, results)
   148	
   149	
   150	def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   151	    by = vrubric.by_id(rows)
   152	    got: dict[str, dict] = {}
   153	    tx: dict[str, dict] = {}
   154	    problems: list[str] = []
   155	    for name, ids in SECTIONS.items():
   156	        p = root / TRANSCRIPTS / f"{name}.md"
   157	        if not p.is_file():
   158	            problems.append(f"{name}: no transcript")
   159	            continue
   160	        text = p.read_text(encoding="utf-8", errors="replace")
   161	        bad = independence(text)
   162	        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   163	                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": (exits or {}).get(name)}
   164	        ans = parse_answer(final_answer(text))
   165	        if not ans:
   166	            problems.append(f"{name}: no JSON answer")
   167	            continue
   168	        for r in ans["rows"]:
   169	            if r.get("id") in ids and r.get("id") not in got:
   170	                got[r["id"]] = {"status": str(r.get("status", "")).lower(), "evidence": [str(e) for e in r.get("evidence", [])][:8],
   171	                                "reason": str(r.get("reason", ""))[:700], "section": name}
   172	    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   173	    earned = 0
   174	    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   175	    for r in rows:
   176	        if r.id == SELF:
   177	            lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
   178	            continue
   179	        g = got.get(r.id)
   180	        if not g:
   181	            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
   182	            continue
   183	        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
   184	        earned += pts
   185	        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {g['reason'].replace('|', '/')} | "
   186	                     f"{', '.join('`' + e + '`' for e in g['evidence'][:4])} |")
   187	    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
   188	            "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "rows": got, "transcripts": tx, "missing": missing,
   189	            "problems": problems, "earned_excluding_I4": earned}
   190	    md = [f"# Astra scorecard", "",
   191	          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
   192	          f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
   193	          f"and the transcripts were scanned for any command that touched them: "
   194	          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
   195	          f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
   196	         ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
   197	    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
   198	    return 0 if not missing and not problems else 1
   199	
   200	
   201	def read(root: Path) -> dict | None:
   202	    p = Path(root) / OUT
   203	    if not p.is_file():
   204	        return None
   205	    m = re.search(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S)
   206	    try:
   207	        return json.loads(m.group(1)) if m else None
   208	    except ValueError:
   209	        return None
   210	
   211	
   212	def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
   213	    """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.
   214	
   215	    A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
   216	    earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
   217	    record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
   218	    got = (data or {}).get("rows", {})
   219	    out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
   220	    for r in rows:
   221	        if r.id == SELF:
   222	            continue
   223	        rec = results.get(r.id) or {}
   224	        a = got.get(r.id) or {}
   225	        a_pass = a.get("status") == "pass"
   226	        a_pts = r.weight if a_pass and r.kind == "row" else 0
   227	        c_pass = bool(rec.get("passed"))
   228	        c_pts = int(rec.get("points") or 0)
   229	        out["rows"] += 1
   230	        out["code"] += c_pts
   231	        out["astra"] += a_pts
   232	        if c_pass and not a_pass:
   233	            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
   234	        if c_pass != a_pass or c_pts != a_pts:
   235	            if rec.get("waiting_on_person"):
   236	                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
   237	            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
   238	                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
   239	            elif rec.get("blocker"):
   240	                why = f"code: {str(rec.get('blocker'))[:200]}"
   241	            elif not rec:
   242	                why = ""
   243	            else:
   244	                why = "code: no blocker recorded"
   245	            ar = str(a.get("reason") or "").strip()
   246	            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
   247	            out["differences"].append(d)
   248	            if not why or not ar or why.endswith("no blocker recorded"):
   249	                out["unexplained"].append(r.id)
   250	    return out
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/measure/store.py | sed -n '1,230p'; nl -ba 03-pipelines/measure/verify.py | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -lc "nl -ba 03-pipelines/learn/dashboard.py | sed -n '130,310p'; nl -ba 03-pipelines/learn/review.py | sed -n '1,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py | sed -n '200,360p'; nl -ba 03-pipelines/_lib/data.py | sed -n '1,200p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   200	
   201	    # ---- index ----------------------------------------------------------------------------
   202	    def _index(self, path: Path) -> _Index:
   203	        key = str(path)
   204	        idx = self._indexes.get(key)
   205	        if idx is None:
   206	            idx = self._indexes[key] = _Index()
   207	        try:
   208	            st = path.stat()
   209	        except FileNotFoundError:
   210	            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
   211	            return idx
   212	        if st.st_ino != idx.inode or st.st_size < idx.offset:
   213	            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
   214	        if st.st_size > idx.offset:
   215	            with open(path, "rb") as f:
   216	                f.seek(idx.offset)
   217	                chunk = f.read()
   218	            end = chunk.rfind(b"\n") + 1            # only complete lines
   219	            for line in chunk[:end].splitlines():
   220	                try:
   221	                    row = json.loads(line)
   222	                except json.JSONDecodeError:
   223	                    continue
   224	                if isinstance(row, dict):
   225	                    if "id" in row:
   226	                        idx.ids.add(row["id"])
   227	                    if row.get("idempotency_key") is not None:
   228	                        idx.idem.setdefault(row["idempotency_key"], row)
   229	            idx.offset += end
   230	        return idx
   231	
   232	    # ---- append ---------------------------------------------------------------------------
   233	    def append(self, table: str, row: dict, *, rehearsal: bool = False,
   234	               idempotency_key: str | None = None) -> AppendResult:
   235	        t = schema.TABLES.get(table)
   236	        if t is None:
   237	            raise KeyError(f"unknown table {table!r}")
   238	        row = dict(row)
   239	        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
   240	            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
   241	        if row.get("rehearsal") is False and rehearsal:
   242	            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
   243	        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
   244	        row.pop("rehearsal", None)
   245	        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
   246	        if idem is not None:
   247	            row["idempotency_key"] = idem
   248	        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
   249	        row.setdefault("created_at", utc_now())
   250	        if t.internal:
   251	            row.setdefault("source_url", schema.INTERNAL_SOURCE)
   252	            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
   253	        if rehearsal:
   254	            row["rehearsal"] = True
   255	        if table == "audit":                       # real values are computed under the lock below
   256	            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
   257	        errs = schema.validate(table, row)
   258	        if errs:
   259	            raise schema.ValidationError(table, errs)
   260	        path = self.table_path(table, rehearsal)
   261	        path.parent.mkdir(parents=True, exist_ok=True)
   262	        with self.writer_lock():
   263	            repaired = self._repair_tail(table, path)
   264	            idx = self._index(path)
   265	            if idem is not None and idem in idx.idem:
   266	                return AppendResult(idx.idem[idem], False, repaired)
   267	            if row["id"] in idx.ids:
   268	                raise ValueError(f"{table}: id {row['id']!r} already exists")
   269	            if table == "audit":
   270	                row["prev_hash"] = self._last_audit_hash(path)
   271	                row["hash"] = audit_hash(row)
   272	            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
   273	            new_file = not path.exists()
   274	            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
   275	            try:
   276	                n = os.write(fd, line)
   277	                while n < len(line):                       # a short write must not leave a torn row
   278	                    n += os.write(fd, line[n:])
   279	                os.fsync(fd)
   280	            finally:
   281	                os.close(fd)
   282	            if new_file:
   283	                fsync_dir(path.parent)
   284	            return AppendResult(row, True, repaired)
   285	
   286	    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
   287	        """The row already written under this idempotency key in this store, or None."""
   288	        path = self.table_path(table, rehearsal)
   289	        with self.writer_lock():
   290	            self._repair_tail(table, path)
   291	            return self._index(path).idem.get(key)
   292	
   293	    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
   294	                idempotency_key: str | None = None) -> AppendResult:
   295	        """Append a superseding row: the old row's fields with `changes` applied.
   296	
   297	        Runs under the writer lock: the old row must still be current in its own store (live or
   298	        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
   299	        the newest row instead. A repeated idempotency key returns the first result."""
   300	        with self.writer_lock():
   301	            if idempotency_key is not None:
   302	                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
   303	                if hit is not None:
   304	                    return AppendResult(hit, False)
   305	            old = self.get(table, old_id, rehearsal=rehearsal)
   306	            if old is None:
   307	                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
   308	            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
   309	            if newer:
   310	                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
   311	            new = {k: v for k, v in old.items()
   312	                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
   313	            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
   314	            new["supersedes"] = old_id
   315	            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
   316	
   317	    # ---- audit chain ----------------------------------------------------------------------
   318	    def _last_audit_hash(self, path: Path) -> str:
   319	        last = None
   320	        if path.exists():
   321	            with open(path, "rb") as f:
   322	                for line in f:
   323	                    if line.strip():
   324	                        last = line
   325	        if last is None:
   326	            return GENESIS_HASH
   327	        return json.loads(last)["hash"]
   328	
   329	    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
   330	        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
   331	        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
   332	        path = self.table_path("audit", rehearsal)
   333	        if not path.exists():
   334	            return True, "chain intact (no audit file)"
   335	        data = path.read_bytes()
   336	        if data and not data.endswith(b"\n"):
   337	            return False, "audit file ends with an unterminated line"
   338	        prev = GENESIS_HASH
   339	        seen: set[str] = set()
   340	        n = 0
   341	        for raw in data.split(b"\n")[:-1]:
   342	            n += 1
   343	            if not raw.strip():
   344	                return False, f"line {n}: blank line inside the audit chain"
   345	            try:
   346	                row = json.loads(raw.decode("utf-8"))
   347	            except (UnicodeDecodeError, json.JSONDecodeError):
   348	                return False, f"line {n}: not valid JSON"
   349	            if not isinstance(row, dict):
   350	                return False, f"line {n}: not a JSON object"
   351	            errs = schema.validate("audit", row) or self._placement_errors(row, path)
   352	            if errs:
   353	                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
   354	            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
   355	                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
   356	            if row["id"] in seen:
   357	                return False, f"line {n} ({row['id']}): duplicate id"
   358	            seen.add(row["id"])
   359	            if row["prev_hash"] != prev:
   360	                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
     1	"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.
     2	
     3	Guarantees
     4	  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
     5	  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
     6	    one unterminated tail.
     7	  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
     8	    complete valid row, only the missing newline is repaired.
     9	  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
    10	  * Rehearsal rows go to data/_rehearsal/ and never count as live.
    11	  * Corrections append a superseding row. Rows are never edited in place.
    12	  * `audit` rows form a hash chain computed under the same lock.
    13	"""
    14	from __future__ import annotations
    15	
    16	import base64
    17	import fcntl
    18	import json
    19	import os
    20	import secrets
    21	import time
    22	from contextlib import contextmanager
    23	from dataclasses import dataclass
    24	from datetime import datetime, timezone
    25	from pathlib import Path
    26	from typing import Any, Iterator
    27	
    28	from . import paths, schema
    29	from .atomic import atomic_write_bytes, fsync_dir
    30	from .hashing import sha256_bytes, sha256_json
    31	
    32	LOCK_TIMEOUT_S = 60.0
    33	GENESIS_HASH = "0" * 64
    34	
    35	
    36	class LockTimeout(RuntimeError):
    37	    pass
    38	
    39	
    40	class StaleCorrection(RuntimeError):
    41	    """The row to correct was already superseded (two writers corrected the same predecessor)."""
    42	
    43	
    44	def utc_now() -> str:
    45	    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    46	
    47	
    48	def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    49	    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    50	    written to both stores gives two different ids."""
    51	    if idem is not None:
    52	        ns = table + (":rehearsal" if rehearsal else "")
    53	        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    54	    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"
    55	
    56	
    57	@dataclass
    58	class AppendResult:
    59	    row: dict
    60	    written: bool            # False when an idempotency key already existed
    61	    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled
    62	
    63	
    64	@dataclass
    65	class ScanReport:
    66	    table: str
    67	    path: str
    68	    rows: int
    69	    bad_lines: list[tuple[int, str]]      # (line number, reason)
    70	    torn_tail: bool
    71	
    72	    @property
    73	    def ok(self) -> bool:
    74	        return not self.bad_lines and not self.torn_tail
    75	
    76	
    77	class _Index:
    78	    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    79	    __slots__ = ("inode", "offset", "ids", "idem")
    80	
    81	    def __init__(self) -> None:
    82	        self.inode = -1
    83	        self.offset = 0
    84	        self.ids: set[str] = set()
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
   151	            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
   152	            "raw_b64": base64.b64encode(raw).decode("ascii"),
   153	            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
   154	        }
   155	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   156	        with open(qp, "ab") as f:
   157	            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
   158	            f.flush()
   159	            os.fsync(f.fileno())
   160	        fsync_dir(self.quarantine_dir)
   161	
   162	    def quarantined(self, table: str) -> list[dict]:
   163	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   164	        if not qp.exists():
   165	            return []
   166	        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]
   167	
   168	    def _repair_tail(self, table: str, path: Path) -> str | None:
   169	        """Under the lock: handle bytes after the last newline. Returns what was done."""
   170	        if not path.exists() or path.stat().st_size == 0:
   171	            return None
   172	        with open(path, "rb") as f:
   173	            data = f.read()
   174	        if data.endswith(b"\n"):
   175	            return None
   176	        cut = data.rfind(b"\n") + 1
   177	        tail = data[cut:]
   178	        ok = False
   179	        try:
   180	            row = json.loads(tail.decode("utf-8"))
   181	            ok = isinstance(row, dict) and not schema.validate(table, row)
   182	        except (UnicodeDecodeError, json.JSONDecodeError):
   183	            ok = False
   184	        if ok:
   185	            with open(path, "ab") as f:
   186	                f.write(b"\n")
   187	                f.flush()
   188	                os.fsync(f.fileno())
   189	            self._indexes.pop(str(path), None)
   190	            return "newline_added"
   191	        self._quarantine(table, tail, "torn_tail", path)
   192	        fd = os.open(path, os.O_RDWR)
   193	        try:
   194	            os.ftruncate(fd, cut)
   195	            os.fsync(fd)
   196	        finally:
   197	            os.close(fd)
   198	        self._indexes.pop(str(path), None)
   199	        return "quarantined"
   200	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '1,220p' 04-agents/judges/required-examples.json; nl -ba 03-pipelines/judge/core.py | sed -n '1080,1210p'; nl -ba 03-pipelines/judge/runs.py | sed -n '413,520p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{
  "note": "Example ids each type must have passed blind (SPEC 6.2, RUBRIC I2). `bin/engine judge summary` sets i2_all_types_pass only when the latest revision of every id listed here passes and no judged example of the type is failing. An example id is the subject without a -rN tail; add an id here before its asset exists so a missing example reads as a failure, not as nothing to judge.",
  "required": {
    "script": ["day1-who-we-are"],
    "email": ["email-warm", "email-cold"],
    "aeo": ["aeo-page"],
    "digest": ["digest-2026-W47"],
    "still": ["carousel", "covers"],
    "video": ["day01-video", "product-film"]
  }
}
  1080	    pub = load_pack(pack)
  1081	    failures: list[str] = []
  1082	    rows = ledger_read(pack)
  1083	    ok, why = ledger_verify(rows)
  1084	    if not ok:
  1085	        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"ledger: {why}"], "judges": {}}
  1086	    try:
  1087	        key = open_key(pack)                 # verifies roster, locks, MACs, folders and ballots before it returns
  1088	    except KeySealed as exc:
  1089	        return {"passed": False, "pack_id": pub["pack_id"], "failures": [str(exc)], "judges": {}, "sealed": True}
  1090	    except (JudgeError, OSError, ValueError, KeyError) as exc:
  1091	        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"key: {exc}"], "judges": {}}
  1092	
  1093	    roster = key.get("roster")
  1094	    if roster != {e["judge"]: e["family"] for e in pub["expected_judges"]}:
  1095	        failures.append("roster: the judges and families in pack.json differ from the roster sealed at pack time")
  1096	    if pub.get("judge_pack_sha256") != key.get("judge_pack_sha256"):
  1097	        failures.append("pack.json: the judge folder hashes differ from the hashes sealed at pack time")
  1098	    if registry is not None:
  1099	        for jid, fam in (roster or {}).items():
  1100	            if jid not in registry or registry[jid]["family"] != fam:
  1101	                failures.append(f"roster: {jid} is in family {fam!r} in the pack but {registry.get(jid, {}).get('family')!r} "
  1102	                                "in the registry now")
  1103	    if sorted(key["items"]) != sorted(ROLES_PACK):
  1104	        failures.append(f"roles: a pack needs exactly {list(ROLES_PACK)}, found {sorted(key['items'])}")
  1105	    cand_role = key["candidate_role"]
  1106	    cand = key["items"][cand_role]
  1107	    # the candidate bytes: key, staged copy in the escrow, real file
  1108	    staged = stage_dir(pub["pack_id"]) / "items" / cand_role
  1109	    src_rel = cand.get("source_path")
  1110	    if candidate_path is not None:
  1111	        cp = Path(candidate_path)
  1112	        if not cp.exists():
  1113	            failures.append(f"candidate: {cp} does not exist")
  1114	        elif source_digest(cp) != cand["source_sha256"]:
  1115	            failures.append("candidate: the shipped asset's hash differs from the hash that was judged")
  1116	    elif src_rel:
  1117	        sp = root() / src_rel
  1118	        if not sp.exists():
  1119	            failures.append(f"candidate: the source {src_rel} no longer exists; pass --candidate with the shipped asset")
  1120	        elif source_digest(sp) != cand["source_sha256"]:
  1121	            failures.append("candidate: the source file changed after it was judged (hash differs)")
  1122	    else:
  1123	        failures.append("candidate: no source path recorded; pass --candidate with the shipped asset")
  1124	    if staged.is_dir() and tree_files(staged) != cand["shown"]:
  1125	        failures.append("candidate: the staged candidate copy differs from the hash recorded at pack time")
  1126	
  1127	    families = set()
  1128	    verdicts: dict[str, Any] = {}
  1129	    locks = locked_judges(pack)
  1130	    for e in key_roster_rows(key):
  1131	        jid, fam = e["judge"], e["family"]
  1132	        jv: dict[str, Any] = {"family": fam, "failures": []}
  1133	        verdicts[jid] = jv
  1134	        jf = jv["failures"]
  1135	        bp = pack / "ballots" / f"{jid}.json"
  1136	        if jid not in locks or not bp.is_file():
  1137	            jf.append("no ballot (missing data fails)")
  1138	            continue
  1139	        ballot = json.loads(bp.read_text("utf-8"))
  1140	        if sha256_json(ballot) != locks[jid]:
  1141	            jf.append("ballot bytes changed after the lock")
  1142	            continue
  1143	        jdir = pack / "judges" / jid
  1144	        sealed_hash = key["judge_pack_sha256"][jid]
  1145	        if pack_sha256(jdir) != sealed_hash or ballot["pack_sha256"] != sealed_hash:
  1146	            jf.append("the pack this judge saw has a different hash than the one sealed at pack time")
  1147	        labels = key["labels"][jid]                     # label -> role
  1148	        # every labelled item must be the very bytes the key commits to for that role (the candidate in
  1149	        # particular): a judge folder edited together with its public hash fails here
  1150	        for lab, role in labels.items():
  1151	            if tree_files(jdir / "items" / lab) != key["items"][role]["shown"]:
  1152	                jf.append(f"item {lab} is not the item the key commits to for its role")
  1153	                break
  1154	        if sha256_bytes((jdir / "brief.md").read_bytes()) != key["brief_sha256"]:
  1155	            jf.append("the brief this judge saw differs from the sealed brief")
  1156	        role_label = {r: l for l, r in labels.items()}
  1157	        errs = validate_ballot(ballot, labels=list(labels), extents=extents_for_judge(jdir))
  1158	        if errs:
  1159	            jf.append("ballot invalid: " + errs[0])
  1160	            continue
  1161	        means = ballot_means(ballot)
  1162	        by_role = {labels[l]: m for l, m in means.items()}
  1163	        cl = role_label[cand_role]
  1164	        cs = ballot["items"][cl]["scores"]
  1165	        jv["candidate_mean"] = means[cl]
  1166	        jv["scores_by_role"] = {r: m for r, m in sorted(by_role.items())}
  1167	        jv["candidate_dimensions"] = cs
  1168	        if means[cl] < PASS_RULE["judge_mean_min"]:
  1169	            jf.append(f"mean {means[cl]} is below {PASS_RULE['judge_mean_min']}")
  1170	        low = [d for d in DIMENSIONS if cs[d] < PASS_RULE["dimension_min"]]
  1171	        if low:
  1172	            jf.append("dimension below 4: " + ", ".join(low))
  1173	        others = [r for r in labels.values() if r != cand_role]
  1174	        for r in others:
  1175	            if not means[cl] > by_role[r]:
  1176	                jf.append(f"candidate does not strictly beat {r} ({means[cl]} vs {by_role[r]})")
  1177	        if ballot["ranking"][0] != cl:
  1178	            jf.append("candidate is not ranked first in the forced choice")
  1179	        elif any(ballot["ranking"].index(role_label[r]) < ballot["ranking"].index(cl) for r in others):
  1180	            jf.append("candidate is not ranked above every other item")
  1181	        if active is not None and jid not in set(active.get(pub["type"], [])):
  1182	            jf.append(f"{jid} is not an active (calibrated) judge for {pub['type']}")
  1183	        if modality_ok is not None and pub["modality"] not in modality_ok.get(jid, set()):
  1184	            jf.append(f"{jid} has not proven it accepts {pub['modality']}")
  1185	        consumed = (ballot.get("inputs_consumed") or {}).get("modality")
  1186	        if consumed != pub["modality"]:
  1187	            jf.append("the ballot does not record the modality it consumed")
  1188	        if not jf:
  1189	            families.add(fam)
  1190	        jv["passed"] = not jf
  1191	    for jid, jv in verdicts.items():
  1192	        jv.setdefault("passed", False)
  1193	        if jv["failures"]:
  1194	            jv["passed"] = False
  1195	        for f in jv["failures"]:
  1196	            failures.append(f"{jid}: {f}")
  1197	    if len(families) < PASS_RULE["min_families"]:
  1198	        failures.append(f"only {len(families)} family(ies) passed; at least {PASS_RULE['min_families']} are needed")
  1199	    return {"passed": not failures, "pack_id": pub["pack_id"], "type": pub["type"], "modality": pub["modality"],
  1200	            "families_passed": sorted(families), "judges": verdicts, "failures": failures,
  1201	            "candidate_sha256": cand["source_sha256"], "rule": PASS_RULE}
   413	# ---- summary of every example (review P10 BLOCK: a failed example must not be hidden by a later pass) -------
   414	def required_examples() -> dict[str, list[str]]:
   415	    """`04-agents/judges/required-examples.json`: the example ids each type must have passed (SPEC 6.2)."""
   416	    p = core.judges_dir() / "required-examples.json"
   417	    if not p.is_file():
   418	        return {}
   419	    return json.loads(p.read_text("utf-8")).get("required", {})
   420	
   421	
   422	def revalidate_verdict(v: dict, vpath: Path, registry: dict, mod_ok: dict[str, set[str]]) -> tuple[bool, list[str]]:
   423	    """Re-run the pass check on the pack a verdict came from, so a cached `passed: true` is never trusted and a
   424	    pack that was edited, lost its ballots or no longer verifies counts as a failure."""
   425	    rel_pack = v.get("pack")
   426	    pack = core.root() / rel_pack if rel_pack else None
   427	    if pack is None or not (pack / "pack.json").is_file():
   428	        return False, ["the pack behind this verdict is missing"]
   429	    try:
   430	        type_ = core.load_pack(pack)["type"]
   431	        active, _ = active_judges(type_, registry)
   432	    except core.JudgeError as exc:
   433	        return False, [f"cannot revalidate: {exc}"]
   434	    try:
   435	        res = core.check_pack(pack, active={type_: sorted(active)}, modality_ok=mod_ok, registry=registry)
   436	    except Exception as exc:                                     # a broken pack must fail, never raise past the summary
   437	        return False, [f"cannot revalidate: {type(exc).__name__}: {exc}"]
   438	    return bool(res["passed"]), list(res.get("failures", []))
   439	
   440	
   441	def summarize_types(registry: dict | None = None) -> dict:
   442	    registry = registry or panel.load_registry()
   443	    blind = core.blind_dir()
   444	    probe_doc = modality_doc() if (core.judges_dir() / "modality.json").is_file() else {"accepted": {}}
   445	    mod_ok = modality_ok_map(probe_doc, registry) if registry else {}
   446	    required = required_examples()
   447	    types: dict = {}
   448	    for t in TYPES:
   449	        rows = []
   450	        for vf in sorted((blind / t).glob("*/verdict.json")) if (blind / t).is_dir() else []:
   451	            v = json.loads(vf.read_text("utf-8"))
   452	            ex, rev = example_of(v.get("subject_id") or vf.parent.name)
   453	            ex, rev = v.get("example_id", ex), v.get("revision", rev)
   454	            ok, why = revalidate_verdict(v, vf, registry, mod_ok)
   455	            rows.append({"subject": v.get("subject_id"), "example_id": ex, "revision": rev, "passed": bool(ok),
   456	                         "recorded_passed": bool(v.get("passed")), "checked_at": v.get("checked_at"),
   457	                         "families_passed": v.get("families_passed"), "verdict": str(vf.relative_to(core.root())),
   458	                         "failures": len(v.get("failures", [])), "revalidation": "ok" if ok else why[:3]})
   459	        rows.sort(key=lambda r: (r["checked_at"] or ""))
   460	        latest: dict[str, dict] = {}
   461	        for r in rows:
   462	            cur = latest.get(r["example_id"])
   463	            if cur is None or (r["revision"], r["checked_at"] or "") > (cur["revision"], cur["checked_at"] or ""):
   464	                latest[r["example_id"]] = r
   465	        need = required.get(t, [])
   466	        missing = [e for e in need if e not in latest]
   467	        failing = sorted(e for e, r in latest.items() if not r["passed"])
   468	        all_pass = bool(latest) and not failing and not missing and bool(need)
   469	        types[t] = {"status": "judged" if rows else "waiting", "runs": rows,
   470	                    "examples": {e: {"latest": r["subject"], "revision": r["revision"], "passed": r["passed"]}
   471	                                 for e, r in sorted(latest.items())},
   472	                    "required": need, "missing_required": missing, "failing_examples": failing,
   473	                    **({} if rows else {"waiting_for": "a finished " + t + " asset and a matched comparison; run "
   474	                                        "`bin/engine judge asset --type " + t + " ...`"}),
   475	                    "latest_passed": all_pass, "any_passed": any(r["passed"] for r in rows)}
   476	    return types

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"08-audit/checks/(H1|H2|I1|I2|I3|I4)|H1.py|H2.py|I1.py|I2.py|I3.py|I4.py\" 08-audit 03-pipelines/verify 03-pipelines -g '*.json' -g '*.jsonl' -g '*.md' -g '*.py' | head -n 400" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'find 08-audit/acceptance-01 07-outputs/acceptance-01 data/_rehearsal -maxdepth 3 -type f 2>/dev/null | wc -l; find 08-audit/checks/reviews -maxdepth 1 -type f 2>/dev/null | sort | tail -n 20' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
       0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/learn/dashboard.py | sed -n '1,130p'; nl -ba 03-pipelines/learn/dashboard.py | sed -n '309,430p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'ledger_append\\(["'^'"\\n]*\"(pack|init|lock|open)' 03-pipelines/judge -g '*.py'; nl -ba 03-pipelines/judge/core.py | sed -n '810,835p'; rg -n '\"event\"\\s*:\\s*\"(init|pack|lock|open)' 08-audit -g 'ledger.jsonl' -g '*.jsonl' | head -n 80" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/judge/core.py:822:    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
03-pipelines/judge/core.py:947:    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
03-pipelines/judge/core.py:1053:        ledger_append(pack, "open", {"key_sha256": pub["key_commitment"], "locked": sorted(locks)})
   810	        "pack_id": pack_id, "type": type_, "modality": modality, "kind": kind,
   811	        "expected_judges": [{"judge": j, "family": f} for j, f in sorted(judges.items())],
   812	        "judge_pack_sha256": pack_hashes, "item_count": len(items),
   813	        "brief_sha256": key["brief_sha256"],
   814	        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
   815	        "lint": {"ok": True, "findings": 0, "terms_checked": len(_VENDOR_TERMS) + len(_META_TERMS)},
   816	        "key_commitment": blob["plain_sha256"],
   817	        **(extra_public or {}),
   818	    }
   819	    from _lib.data import utc_now
   820	    public["created_at"] = utc_now()
   821	    atomic_write_json(pack_dir / "pack.json", public)
   822	    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
   823	                                     "judge_pack_sha256": pack_hashes, "key_commitment": blob["plain_sha256"],
   824	                                     "type": type_, "modality": modality})
   825	    return public
   826	
   827	
   828	def load_pack(pack: Path) -> dict:
   829	    p = Path(pack) / "pack.json"
   830	    if not p.is_file():
   831	        raise JudgeError(f"{pack} has no pack.json")
   832	    return json.loads(p.read_text("utf-8"))
   833	
   834	
   835	# ---- ballots --------------------------------------------------------------------------------------

codex
The strongest defects are now confirmed in control flow rather than inferred from naming: several checks accept forged summary fields, one always misreads the judge ledger’s event name, and one executes page-supplied SQL without a read-only boundary. I’m doing one focused reproduction pass before ranking the final findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/03-pipelines python3 -c 'import importlib.util,json,re,sqlite3,tempfile; from pathlib import Path; from types import SimpleNamespace; root=Path(\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap\"); s=importlib.util.spec_from_file_location(\"I2\",root/\"08-audit/checks/I2.py\"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); v={\"judges\":{f\"j{i}\":{\"family\":f\"fam{i}\",\"candidate_mean\":4.4,\"candidate_dimensions\":{f\"d{k}\":4.0 for k in range(6)},\"scores_by_role\":{\"candidate\":5.0,**{f\"x{k}\":1.0 for k in range(4)}}} for i in range(3)}}; print(\"I2 inconsistency accepted:\",m.verdict_ok(v)[0]); p=\"<script src = \\\"https://evil.example/x.js\\\"></script>\"; print(\"H2 spaced src match:\",re.findall(r\"(?:src|href|action)=[\\\"'\\x27](?"'!#|data:)[''^'"\\\"'\\x27]+\",p)); td=tempfile.TemporaryDirectory(prefix=\"review-\"); db=Path(td.name)/\"e.sqlite\"; out=Path(td.name)/\"vacuum.out\"; c=sqlite3.connect(str(db)); c.execute(\"create table t(x)\"); c.commit(); c.close(); c=sqlite3.connect(str(db)); r=c.execute(f\"VACUUM INTO \\x27{out}\\x27\").fetchall(); c.close(); print(\"VACUUM accepted:\",r,out.is_file()); td.cleanup(); ledger=\"{\\\"event\\\":\\\"pack\\\",\\\"data\\\":{\\\"expected\\\":[{\\\"judge\\\":\\\"sol\\\",\\\"family\\\":\\\"openai\\\"}]}}\\n{\\\"event\\\":\\\"lock\\\",\\\"data\\\":{\\\"judge\\\":\\\"sol\\\"}}\\n\"; exp={e[\"judge\"] for x in map(json.loads,ledger.splitlines()) if x.get(\"event\")==\"init\" for e in x.get(\"data\",{}).get(\"expected\",[])}; print(\"I1 expected judges from real ledger:\",exp); from verify import checklib; C=type(\"C\",(),{\"all_of\":lambda self,parts:{\"passed\":all(ok for _,ok,_ in parts)},\"shared\":SimpleNamespace(dec={\"REC\":{\"state\":\"recorded\"}})}); print(\"checklib.human recorded passed:\",checklib.human(C(),[(\"x\",True,\"\")],record_ids=(\"REC\",)).get(\"passed\"))'" in /tmp
 exited 1 in 0ms:
zsh:1: bad pattern: import importlib.util,json,re,sqlite3,tempfile; from pathlib import Path; from types import SimpleNamespace; root=Path("/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap"); s=importlib.util.spec_from_file_location("I2",root/"08-audit/checks/I2.py"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); v={"judges":{f"j{i}":{"family":f"fam{i}","candidate_mean":4.4,"candidate_dimensions":{f"d{k}":4.0 for k in range(6)},"scores_by_role":{"candidate":5.0,**{f"x{k}":1.0 for k in range(4)}}} for i in range(3)}}; print("I2 inconsistency accepted:",m.verdict_ok(v)[0]); p="<script src = \"https://evil.example/x.js\"></script>"; print("H2 spaced src match:",re.findall(r"(?:src|href|action)=[\"x27](?!#|data:)[^"\x27]+",p)); td=tempfile.TemporaryDirectory(prefix="review-"); db=Path(td.name)/"e.sqlite"; out=Path(td.name)/"vacuum.out"; c=sqlite3.connect(str(db)); c.execute("create table t(x)"); c.commit(); c.close(); c=sqlite3.connect(str(db)); r=c.execute(f"VACUUM INTO \x27{out}\x27").fetchall(); c.close(); print("VACUUM accepted:",r,out.is_file()); td.cleanup(); ledger="{\"event\":\"pack\",\"data\":{\"expected\":[{\"judge\":\"sol\",\"family\":\"openai\"}]}}\n{\"event\":\"lock\",\"data\":{\"judge\":\"sol\"}}\n"; exp={e["judge"] for x in map(json.loads,ledger.splitlines()) if x.get("event")=="init" for e in x.get("data",{}).get("expected",[])}; print("I1 expected judges from real ledger:",exp); from verify import checklib; C=type("C",(),{"all_of":lambda self,parts:{"passed":all(ok for _,ok,_ in parts)},"shared":SimpleNamespace(dec={"REC":{"state":"recorded"}})}); print("checklib.human recorded passed:",checklib.human(C(),[("x",True,"")],record_ids=("REC",)).get("passed"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/03-pipelines python3 -c 'import importlib.util,json,re,sqlite3,tempfile; from pathlib import Path; from types import SimpleNamespace; root=Path(\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap\"); s=importlib.util.spec_from_file_location(\"I2\",root/\"08-audit/checks/I2.py\"); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); v={\"judges\":{f\"j{i}\":{\"family\":f\"fam{i}\",\"candidate_mean\":4.4,\"candidate_dimensions\":{f\"d{k}\":4.0 for k in range(6)},\"scores_by_role\":{\"candidate\":5.0,**{f\"x{k}\":1.0 for k in range(4)}}} for i in range(3)}}; print(\"I2 inconsistency accepted:\",m.verdict_ok(v)[0]); p=\"<script src = \\\"https://evil.example/x.js\\\"></script>\"; print(\"H2 spaced src match:\",re.findall(r\"(?:src|href|action)=[\\\"\\x27](?"'!#|data:)[''^'"\\\"\\x27]+\",p)); td=tempfile.TemporaryDirectory(prefix=\"review-\"); db=Path(td.name)/\"e.sqlite\"; out=Path(td.name)/\"vacuum.out\"; c=sqlite3.connect(str(db)); c.execute(\"create table t(x)\"); c.commit(); c.close(); c=sqlite3.connect(str(db)); r=c.execute(\"VACUUM INTO \"+chr(39)+str(out)+chr(39)).fetchall(); c.close(); print(\"VACUUM accepted:\",r,out.is_file()); td.cleanup(); ledger=\"{\\\"event\\\":\\\"pack\\\",\\\"data\\\":{\\\"expected\\\":[{\\\"judge\\\":\\\"sol\\\",\\\"family\\\":\\\"openai\\\"}]}}\\n{\\\"event\\\":\\\"lock\\\",\\\"data\\\":{\\\"judge\\\":\\\"sol\\\"}}\\n\"; exp={e[\"judge\"] for x in map(json.loads,ledger.splitlines()) if x.get(\"event\")==\"init\" for e in x.get(\"data\",{}).get(\"expected\",[])}; print(\"I1 expected judges from real ledger:\",exp); from verify import checklib; C=type(\"C\",(),{\"all_of\":lambda self,parts:{\"passed\":all(ok for _,ok,_ in parts)},\"shared\":SimpleNamespace(dec={\"REC\":{\"state\":\"recorded\"}})}); print(\"checklib.human recorded passed:\",checklib.human(C(),[(\"x\",True,\"\")],record_ids=(\"REC\",)).get(\"passed\"))'" in /tmp
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 315, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 308, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/private/tmp']
I2 inconsistency accepted: True
H2 spaced src match: []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/03-pipelines python3 -c 'import json; from types import SimpleNamespace; ledger=\"{\\\"event\\\":\\\"pack\\\",\\\"data\\\":{\\\"expected\\\":[{\\\"judge\\\":\\\"sol\\\",\\\"family\\\":\\\"openai\\\"}]}}\\n{\\\"event\\\":\\\"lock\\\",\\\"data\\\":{\\\"judge\\\":\\\"sol\\\"}}\\n\"; exp={e[\"judge\"] for x in map(json.loads,ledger.splitlines()) if x.get(\"event\")==\"init\" for e in x.get(\"data\",{}).get(\"expected\",[])}; print(\"I1 expected judges from real ledger:\",exp); from verify import checklib; C=type(\"C\",(),{\"all_of\":lambda self,parts:{\"passed\":all(ok for _,ok,_ in parts)},\"shared\":SimpleNamespace(dec={\"REC\":{\"state\":\"recorded\"}})}); print(\"checklib.human recorded passed:\",checklib.human(C(),[(\"x\",True,\"\")],record_ids=(\"REC\",)).get(\"passed\"))'" in /tmp
 succeeded in 0ms:
I1 expected judges from real ledger: set()
checklib.human recorded passed: True

codex
- BLOCK [08-audit/checks/I2.py:17]: A verdict with `candidate_mean: 4.4`, six dimension scores all `4.0`, and four arbitrary role names passes because the recorded mean and role set are trusted instead of recomputed. Fix: revalidate each pack with `judge.core.check_pack`, deriving means and expected roles from the locked ballots and sealed key.
- BLOCK [08-audit/checks/I2.py:52]: Replacing the candidate after its verdict still passes because only `bool(candidate_sha256)` is checked. Fix: compare the shipped candidate bytes and source digest with the sealed candidate record.
- BLOCK [08-audit/checks/I1.py:27]: A hand-authored `calibration.json` with fake anchor IDs scoring 5, fake slop IDs scoring 1, `valid: true`, and three fabricated history rows passes without checking the calibration pack. Fix: re-evaluate the sealed calibration pack from its locked ballots and require the declared anchor and control IDs.
- BLOCK [08-audit/checks/H1.py:36]: A `missed_window` row with `window: "7d"`, `views: 999`, and no missed reason passes because every missed row is excluded from value and provenance validation. Fix: require missed rows to have missed status, all metric values null, an unavailable reason per metric, and a plausible capture time.
- BLOCK [08-audit/checks/I4.py:24]: A scorecard can claim `model_ok`, `read_only`, and `touched_verifier_output: false` for a transcript whose current contents say otherwise because those flags are trusted rather than re-derived. Fix: parse every current transcript and recompute the model header, sandbox mode, and forbidden-command scan.
- BLOCK [08-audit/checks/H2.py:44]: Page-supplied SQL runs on a writable SQLite connection, so a `<pre>VACUUM INTO '/Users/zero-suminc./x'</pre>` entry can write outside the temp copy. Fix: open the copy with SQLite read-only mode and an authorizer that permits only read queries.
- WARN [08-audit/checks/I1.py:66]: Every opened judge pack is reported as unsealed because the producer writes an `init` event as `"pack"`, making `exp` empty for valid ledgers. Fix: read `event == "pack"` and extract each expected entry’s `judge` field.
- BLOCK [08-audit/checks/H2.py:82]: A stale or forged `learning/checks/H2.json` containing `{"id":"H2","failed":[]}` passes without rerunning the current learn verifier. Fix: execute `engine learn verify` in this check and inspect its fresh output and exit code.
- BLOCK [08-audit/checks/I2.py:48]: A ballot item with `cites: {}` and any `last_third` value passes because the loop validates only citations that happen to exist. Fix: require the exact six rubric dimensions and a nonempty `at` and `note` for every dimension.
- BLOCK [08-audit/checks/I1.py:12]: The blind-pack scan misses model names such as `Fable 5.2` and metadata terms such as `manifest.json`, so a pack containing them passes. Fix: reuse the judge pipeline’s full vendor and metadata lint terms and scan every judge-visible file.
- BLOCK [08-audit/checks/I1.py:36]: An invalid judge whose means rank correctly and whose last three history rows are valid but whose `valid` flag is false requires no dropped-log entry. Fix: require an authenticated dropped record for every current judge omitted from the recomputed active set.
- BLOCK [08-audit/checks/H2.py:89]: Once `H2-monday-read` is recorded, `checklib.human` returns `passed: true`, so the HUMAN row can pass instead of remaining waiting. Fix: always return `ctx.waiting` for H2 while reporting the record state separately.
- BLOCK [08-audit/checks/I3.py:49]: Once all four human records exist, `checklib.human` returns `passed: true`, violating the requirement that the HUMAN row never pass. Fix: always return `ctx.waiting` for I3 regardless of recorded decisions.
- WARN [08-audit/checks/H1.py:86]: A legitimate measured zero such as zero sends with numerator `0` and denominator `100` is rejected because every zero with a zero numerator is treated as missing. Fix: distinguish measured zero from unavailable using the metric status and require only unavailable cells to have null values.
- BLOCK [08-audit/checks/I1.py:71]: Forty skipped judge tests satisfy `tests_part` because it accepts exit 0 plus the reported test count without checking skips or named cases. Fix: run the tamper-test node IDs explicitly and fail on skips or missing named tests.
hook: Stop
hook: Stop Completed
tokens used
179,879
- BLOCK [08-audit/checks/I2.py:17]: A verdict with `candidate_mean: 4.4`, six dimension scores all `4.0`, and four arbitrary role names passes because the recorded mean and role set are trusted instead of recomputed. Fix: revalidate each pack with `judge.core.check_pack`, deriving means and expected roles from the locked ballots and sealed key.
- BLOCK [08-audit/checks/I2.py:52]: Replacing the candidate after its verdict still passes because only `bool(candidate_sha256)` is checked. Fix: compare the shipped candidate bytes and source digest with the sealed candidate record.
- BLOCK [08-audit/checks/I1.py:27]: A hand-authored `calibration.json` with fake anchor IDs scoring 5, fake slop IDs scoring 1, `valid: true`, and three fabricated history rows passes without checking the calibration pack. Fix: re-evaluate the sealed calibration pack from its locked ballots and require the declared anchor and control IDs.
- BLOCK [08-audit/checks/H1.py:36]: A `missed_window` row with `window: "7d"`, `views: 999`, and no missed reason passes because every missed row is excluded from value and provenance validation. Fix: require missed rows to have missed status, all metric values null, an unavailable reason per metric, and a plausible capture time.
- BLOCK [08-audit/checks/I4.py:24]: A scorecard can claim `model_ok`, `read_only`, and `touched_verifier_output: false` for a transcript whose current contents say otherwise because those flags are trusted rather than re-derived. Fix: parse every current transcript and recompute the model header, sandbox mode, and forbidden-command scan.
- BLOCK [08-audit/checks/H2.py:44]: Page-supplied SQL runs on a writable SQLite connection, so a `<pre>VACUUM INTO '/Users/zero-suminc./x'</pre>` entry can write outside the temp copy. Fix: open the copy with SQLite read-only mode and an authorizer that permits only read queries.
- WARN [08-audit/checks/I1.py:66]: Every opened judge pack is reported as unsealed because the producer writes an `init` event as `"pack"`, making `exp` empty for valid ledgers. Fix: read `event == "pack"` and extract each expected entry’s `judge` field.
- BLOCK [08-audit/checks/H2.py:82]: A stale or forged `learning/checks/H2.json` containing `{"id":"H2","failed":[]}` passes without rerunning the current learn verifier. Fix: execute `engine learn verify` in this check and inspect its fresh output and exit code.
- BLOCK [08-audit/checks/I2.py:48]: A ballot item with `cites: {}` and any `last_third` value passes because the loop validates only citations that happen to exist. Fix: require the exact six rubric dimensions and a nonempty `at` and `note` for every dimension.
- BLOCK [08-audit/checks/I1.py:12]: The blind-pack scan misses model names such as `Fable 5.2` and metadata terms such as `manifest.json`, so a pack containing them passes. Fix: reuse the judge pipeline’s full vendor and metadata lint terms and scan every judge-visible file.
- BLOCK [08-audit/checks/I1.py:36]: An invalid judge whose means rank correctly and whose last three history rows are valid but whose `valid` flag is false requires no dropped-log entry. Fix: require an authenticated dropped record for every current judge omitted from the recomputed active set.
- BLOCK [08-audit/checks/H2.py:89]: Once `H2-monday-read` is recorded, `checklib.human` returns `passed: true`, so the HUMAN row can pass instead of remaining waiting. Fix: always return `ctx.waiting` for H2 while reporting the record state separately.
- BLOCK [08-audit/checks/I3.py:49]: Once all four human records exist, `checklib.human` returns `passed: true`, violating the requirement that the HUMAN row never pass. Fix: always return `ctx.waiting` for I3 regardless of recorded decisions.
- WARN [08-audit/checks/H1.py:86]: A legitimate measured zero such as zero sends with numerator `0` and denominator `100` is rejected because every zero with a zero numerator is treated as missing. Fix: distinguish measured zero from unavailable using the metric status and require only unavailable cells to have null values.
- BLOCK [08-audit/checks/I1.py:71]: Forty skipped judge tests satisfy `tests_part` because it accepts exit 0 plus the reported test count without checking skips or named cases. Fix: run the tamper-test node IDs explicitly and fail on skips or missing named tests.
