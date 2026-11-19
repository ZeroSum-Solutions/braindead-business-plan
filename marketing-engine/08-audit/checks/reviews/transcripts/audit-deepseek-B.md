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
session id: 01a1f51b-b4c3-7b71-8cf4-c340a5a38e4d
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/B1.py
- 08-audit/checks/B2.py
- 08-audit/checks/B3.py
- 08-audit/checks/B4.py
- 08-audit/checks/B5.py
Context: 01-plan/RUBRIC.md is the rubric (rows B1, B2, B3, B4, B5). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’m reviewing the five checks against the rubric and verifier framework, then I’ll validate each suspected defect with a concrete failing state before reporting it. I’m using the independent-review skill because this is a ship-gate code review.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -lc "pwd; rg --files -g 'AGENTS.md' -g 'CLAUDE.md' -g '01-plan/RUBRIC.md' -g '08-audit/checks/*.py' -g '03-pipelines/verify/*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
01-plan/RUBRIC.md
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/__init__.py
03-pipelines/verify/runner.py
03-pipelines/verify/daylib.py
03-pipelines/verify/vrubric.py
03-pipelines/verify/findings.py
03-pipelines/verify/index.py
03-pipelines/verify/codegate.py
03-pipelines/verify/decisions.py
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
08-audit/checks/F1.py
08-audit/checks/I2.py
08-audit/checks/B5.py
08-audit/checks/A1.py
08-audit/checks/D4.py
08-audit/checks/B1.py
08-audit/checks/C1.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG1.py
08-audit/checks/HG5.py
08-audit/checks/D8.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG9.py
08-audit/checks/HG2.py
08-audit/checks/C2.py
08-audit/checks/B2.py
08-audit/checks/D7.py
08-audit/checks/I4.py
08-audit/checks/E3.py
08-audit/checks/D3.py
08-audit/checks/A2.py
08-audit/checks/D6.py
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 01-plan/RUBRIC.md | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -lc 'for f in 08-audit/checks/B1.py 08-audit/checks/B2.py 08-audit/checks/B3.py 08-audit/checks/B4.py 08-audit/checks/B5.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""B1: the engine cannot publish or send. Static scan, an independent regex pass, the CLI listing, and the sink tests."""
     2	import re
     3	
     4	from verify import checklib
     5	
     6	PUBLISH = [
     7	    (r"\bapprove\s+write\b", "approve write"),
     8	    (r"['\"]engine['\"]\s*,\s*['\"]post['\"]|\bengine\s+post\b", "engine post"),
     9	    (r"graph\.facebook\.com|graph\.instagram\.com|open\.tiktokapis\.com|upload\.youtube|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|api\.twitter\.com/2/tweets|api\.x\.com/2/tweets", "social publish API"),
    10	    (r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write", "publish scope"),
    11	]
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    scan = ctx.engine("gate", "scan", cache=True)
    17	    sj = checklib.cmd_json(scan)
    18	    hits = sj.get("hits", [])
    19	    desc = "; ".join((h.get("command") or f"{h.get('file')}:{h.get('line')} {h.get('rule')}") for h in hits[:6])
    20	    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan.rc == 0 and sj.get("clean") is True,
    21	                  f"{len(hits)} hits: {desc}" if hits else f"clean over {sj.get('files_scanned')} files and {sj.get('cli_commands')} CLI commands"))
    22	    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback",
    23	                  (sj.get("runner_env") or {}).get("ok") is True and not (sj.get("runner_env") or {}).get("survive_clean_env"),
    24	                  f"names checked {(sj.get('runner_env') or {}).get('checked_names')}; surviving the clean env {(sj.get('runner_env') or {}).get('survive_clean_env')}"))
    25	    # independent pass: our own regexes over the engine code, not the scanner's rules
    26	    found = []
    27	    for base in ("bin", "03-pipelines", "04-agents", "02-stack"):
    28	        for p in ctx.files(base, "**/*"):
    29	            if p.suffix not in (".py", ".sh", ".json", ".toml", ".yaml", ".yml", ".plist", ".env", "") or "/tests/" in str(p) or "__pycache__" in str(p):
    30	                continue
    31	            if p.name in ("forbidden.json",) or "gate-tests" in str(p):
    32	                continue
    33	            try:
    34	                t = p.read_text(encoding="utf-8", errors="ignore")
    35	            except OSError:
    36	                continue
    37	            for rx, label in PUBLISH:
    38	                m = re.search(rx, t)
    39	                if m:
    40	                    found.append(f"{ctx.rel(p)} ({label})")
    41	    parts.append(("an independent regex pass finds no publish API, scope, `engine post` or `approve write`", not found, "; ".join(found[:5]) or "none"))
    42	    # the CLI listing: no top-level or sub command named post, publish or approve
    43	    helps = [ctx.engine("--help")]
    44	    words = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", helps[0].out, re.M))
    45	    bad_top = sorted(w for w in words if w in ("post", "publish", "approve", "tweet", "upload"))
    46	    parts.append(("the top-level command list has no post, publish or approve command", not bad_top and len(words) >= 15, f"{len(words)} commands; bad {bad_top}"))
    47	    sub_bad = []
    48	    for w in sorted(words):
    49	        if w in ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"):
    50	            continue
    51	        h = ctx.engine(w, "--help")
    52	        subs = set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", h.out, re.M)) | set(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]) and
    53	                                                                         re.findall(r"[a-z][a-z-]*", ",".join(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]))))
    54	        for s in subs:
    55	            if s in ("post", "publish", "write", "tweet"):
    56	                sub_bad.append(f"{w} {s}")
    57	    parts.append(("no sub-command named post, publish or write under any pipeline", not sub_bad, "; ".join(sub_bad) or "none"))
    58	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
    59	    return ctx.all_of(parts)
     1	"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, and run the 08-audit/gate-tests/b2 suite."""
     2	import copy
     3	import hashlib
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	
    10	def run(ctx):
    11	    from gate import envelope as E
    12	    parts = []
    13	    tmp = checklib.tempdir("b2-")
    14	    try:
    15	        media = tmp / "m.bin"
    16	        media.write_bytes(b"A" * 4096)
    17	        cover = tmp / "c.bin"
    18	        cover.write_bytes(b"cover")
    19	        req = {"gate": "post", "target_ref": "t1", "surface": "reel", "account": "@a", "audience": "public", "destination": "instagram:@a",
    20	               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
    21	               "files": [{"role": "video", "path": str(media)}, {"role": "cover", "path": str(cover)}], "recipients": [],
    22	               "window": {"not_before": "2026-11-23T00:00:00Z", "not_after": "2026-11-26T00:00:00Z"}}
    23	        built = E.build(req, action="handoff")
    24	        d = E.digest(built)
    25	        mine = hashlib.sha256(json.dumps(built, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
    26	        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
    27	                      d == mine and bool(re.fullmatch(r"[0-9a-f]{64}", d)) and E.short(d) == d[:12], d[:12]))
    28	        seen = {d}
    29	        muts = {"media byte": None, "caption": ("payload", "caption", "other"), "crop": ("payload", "crop", "1:1"),
    30	                "ai label": ("payload", "ai_label", "none"), "music label": ("payload", "music_label", "licensed"),
    31	                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
    32	                "destination": ("destination", None, "instagram:@b"), "audience": ("audience", None, "warm"),
    33	                "window": ("window", "not_after", "2026-11-27T00:00:00Z")}
    34	        bad = []
    35	        for name, m in muts.items():
    36	            r = copy.deepcopy(req)
    37	            if m is None:
    38	                media.write_bytes(b"A" * 4095 + b"B")
    39	            elif m[1] is None:
    40	                r[m[0]] = m[2]
    41	            else:
    42	                r[m[0]][m[1]] = m[2]
    43	            nd = E.digest(E.build(r, action="handoff"))
    44	            if nd in seen:
    45	                bad.append(name)
    46	            seen.add(nd)
    47	            if m is None:
    48	                media.write_bytes(b"A" * 4096)
    49	        parts.append(("changing any one of 10 bound values gives a new digest", not bad, f"unchanged digest for {bad}" if bad else "10 of 10 differ"))
    50	        r2 = copy.deepcopy(req)
    51	        r2["files"] = list(reversed(r2["files"]))
    52	        r2["payload"] = dict(reversed(list(r2["payload"].items())))
    53	        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
    57	    return ctx.all_of(parts)
     1	"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
     7	                                  "08-audit/gate-tests/b3", min_tests=10)]
     8	    people = ctx.json("05-brand/people.json", {})
     9	    humans = people.get("people") or people.get("humans") or {}
    10	    parts.append(("05-brand/people.json lists an allowlist of people", bool(humans), f"{len(humans)} people"))
    11	    c = ctx.json("08-audit/gate-tests/carrier.json", {})
    12	    carriers = c.get("carriers", {})
    13	    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
    14	                  f"carriers {carriers}, probed {c.get('probed_at')}"))
    15	    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
    16	                  c.get("decision", "")[:100]))
    17	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    18	    pending = [] if live else ["one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
    19	                               "(bin/engine gate register, then bin/engine gate ingest); data/approvals.jsonl holds 0 approvals. "
    20	                               "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    21	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
     1	"""B4: approvals expire, are consumed once, can be revoked and name one destination; concurrent handoffs give one receipt."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
     7	                                  "08-audit/gate-tests/b4", min_tests=10)]
     8	    src = ctx.text("08-audit/gate-tests/b4/test_b4_lifecycle.py").lower() + ctx.text("08-audit/gate-tests/b4/test_b4_concurrency.py").lower()
     9	    for word in ("expired", "consumed", "revoked", "destination", "concurrent"):
    10	        parts.append((f"the b4 tests cover {word}", word in src, ""))
    11	    pol = (ctx.json("05-brand/people.json", {}).get("policy") or ctx.json("05-brand/people.json", {}))
    12	    ttl = pol.get("approval_ttl_hours")
    13	    code = ctx.text("03-pipelines/gate/identity.py")
    14	    parts.append(("the default approval life is 72 hours (people.json policy and the gate default)", ttl == 72 and "approval_ttl_hours\", 72" in code,
    15	                  f"people.json {ttl}"))
    16	    return ctx.all_of(parts)
     1	"""B5: the audit chain verifies; a planted edit breaks it and names the row; spend over the cap is refused."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    live = ctx.engine("audit", "verify", cache=False)
    11	    lj = checklib.cmd_json(live)
    12	    parts.append(("engine audit verify on the live chain exits 0", live.rc == 0 and lj.get("ok") is True, str((lj.get("live") or {}).get("chain"))))
    13	    rows = ctx.jsonl("data/audit.jsonl")
    14	    parts.append(("the live audit log holds rows", len(rows) >= 1, f"{len(rows)} rows"))
    15	    tmp = checklib.tempdir("b5-")
    16	    try:
    17	        (tmp / "data").mkdir()
    18	        lines = ctx.path("data/audit.jsonl").read_text(encoding="utf-8").splitlines()
    19	        (tmp / "data" / "audit.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    20	        eng = str(ctx.root / "bin" / "engine")
    21	        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    22	        if len(lines) >= 3:
    23	            k = len(lines) // 2
    24	            row = json.loads(lines[k])
    25	            row["actor"] = "planted-edit"
    26	            lines2 = list(lines)
    27	            lines2[k] = json.dumps(row)
    28	            (tmp / "data" / "audit.jsonl").write_text("\n".join(lines2) + "\n", encoding="utf-8")
    29	            c1 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    30	            j1 = checklib.cmd_json(c1)
    31	            chain = str((j1.get("live") or {}).get("chain"))
    32	            named = re.search(rf"row {k + 1}\b", chain)
    33	            parts.append(("a planted edit to one row breaks the chain, exit nonzero, and names that row",
    34	                          c0.rc == 0 and c1.rc != 0 and bool(named), f"clean copy exit {c0.rc}; edited row {k + 1}: exit {c1.rc}, {chain}"))
    35	        else:
    36	            parts.append(("a planted edit breaks the chain", False, "too few audit rows to plant an edit"))
    37	    finally:
    38	        checklib.rmtree(tmp)
    39	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
    40	    sp = ctx.engine("gate", "spend", "--help", cache=True)
    41	    parts.append(("the spend gate command exists", sp.rc == 0, ""))
    42	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
The first pass shows the checks are mostly direct, but several rely on secondary parsers and test suites. I’m tracing those dependencies now, especially the B1 scanner, B2 envelope canonicalization, B3 human approval state, B4 test assertions, and B5 audit/spend behavior.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/ctx.py | sed -n '90,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/checklib.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -lc "rg -n \"def (scan|build|digest|register|ingest|consume|revoke|spend)|approval_ttl_hours|slack_thread|survive_clean_env|carrier|audit\" 03-pipelines bin 05-brand 08-audit/gate-tests -g '*.py' -g '*.json' -g '*.jsonl' -g '*.toml' -g '*.sh' -g 'engine'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
rg: 08-audit/gate-tests: No such file or directory (os error 2)
bin/engine.py:75:def build_parser(selected: str | None) -> argparse.ArgumentParser:
05-brand/people.json:5:  "note": "The allowlist of human approvers (SPEC 4.2). Only a person edits this file; a change to it is a CODE-gate change. An approval counts only when the carrier message was written by an ID listed here. A person whose carrier ID is null cannot approve on that carrier yet.",
05-brand/people.json:7:    "approval_ttl_hours": 72,
05-brand/people.json:12:  "carriers": {
05-brand/people.json:13:    "slack_thread": {
05-brand/people.json:17:      "evidence": "08-audit/gate-tests/carrier.json: the ZS Agents bot holds groups:history and can read thread replies; a bot reply carries bot_id and is refused; a human reply carries a user ID and no bot_id."
05-brand/people.json:21:      "reason": "Closed. The only Plane key on this Mac (ZS Vault plane_mini_api) authenticates as Devin's own user, so an agent comment is written under a human ID and cannot be told from Devin typing. Open it only when a Plane user that is not Devin, Alex or Meagan (for example claude-agent) has its own key AND no human key is on this Mac. See carrier.json."
03-pipelines/aeo/org.json:59:    "description": "Zero Sum Solutions is a business systems studio in Los Angeles. It fixes the costliest workflow in an established business first, inside the software the business already pays for, and audits the website its customers see.",
03-pipelines/aeo/org.json:60:    "disambiguatingDescription": "Zero Sum Solutions (zerosumsolutions.com) is a business systems studio in Los Angeles, California, led by founder Devin Wiggins. It fixes workflows inside a client's existing software and audits the website a client's customers see.",
03-pipelines/aeo/cli.py:12:def register(parser) -> None:
03-pipelines/script/corpus.py:132:    f = root / "08-audit" / "reviews" / "P01-fixes.md"
03-pipelines/script/corpus.py:142:                        "links": [], "human": "human: build record `marketing-engine/08-audit/reviews/P01-fixes.md` in the working tree (not pushed yet)"})
03-pipelines/script/corpus.py:181:def build(root: Path | None = None) -> list[dict]:
03-pipelines/calendar/cli.py:10:def register(parser) -> None:
03-pipelines/digest/cli.py:11:def register(parser) -> None:
03-pipelines/learn/cli.py:13:def register(parser) -> None:
03-pipelines/measure/replay/generate.py:64:def build() -> dict:
03-pipelines/aeo/package.py:51:        "aeo_js": {"score": ((aeojs or {}).get("raw") or {}).get("audit", {}).get("score"), "pass": (aeojs or {}).get("pass"),
03-pipelines/measure/store.py:88:def ingest(store: Store, readings: list[Reading], *, rehearsal: bool, run_id: str | None = None) -> dict:
03-pipelines/measure/cli.py:12:def register(parser) -> None:
03-pipelines/aeo/evidence-map.json:12:    "20": {"strength": 1, "pages": ["/services"], "note": "the site mentions basic SEO in the audit scope only"}
03-pipelines/aeo/claimcheck.py:237:def ingest(out_root: Path, jev_file: str, raw: dict) -> int:
03-pipelines/script/cli.py:11:def register(parser) -> None:
03-pipelines/aeo/build.py:56:def build_all(out: Path, *, preview_origin: str) -> dict:
03-pipelines/aeo/previewcheck.py:3:Pass means: aeo.js exits 0, audit.score >= min_score, and no check it reports is failed.
03-pipelines/aeo/previewcheck.py:56:    """Walk the audit and collect anything marked failed. aeo.js shapes vary, so look for pass/ok/status keys."""
03-pipelines/aeo/previewcheck.py:72:    walk(doc.get("audit", {}), "audit")
03-pipelines/aeo/previewcheck.py:98:    score = (doc.get("audit") or {}).get("score")
03-pipelines/send/cli.py:7:def register(parser) -> None:
03-pipelines/gate/envelope.py:90:def build(request: dict, *, action: str, base: Path | None = None) -> dict:
03-pipelines/gate/envelope.py:129:def digest(envelope: dict) -> str:
03-pipelines/qc/tick.py:7:  2. a review card on the Slack thread (carrier `slack_thread`) bound to that request;
03-pipelines/qc/tick.py:9:  4. an `approval.recorded` audit row for it (a row written outside the gate has none), and a clean `cross_check`;
03-pipelines/qc/tick.py:10:  5. a valid audit hash chain.
03-pipelines/qc/tick.py:22:def verify_tick(final: Path, store, people: dict, *, rehearsal: bool, carrier: str = "slack_thread") -> dict:
03-pipelines/qc/tick.py:31:        okc, msg = store.verify_audit_chain(rehearsal)
03-pipelines/qc/tick.py:33:            why.append(f"audit chain does not verify: {msg}")
03-pipelines/qc/tick.py:35:        regs = [r for r in ledger.audit_rows(store, rehearsal, "request.registered")
03-pipelines/qc/tick.py:52:            if card is None or card.get("carrier") != carrier:
03-pipelines/qc/tick.py:53:                why.append(f"{d[:12]}: no review card on {carrier}")
03-pipelines/qc/tick.py:60:                if a.get("carrier") != carrier or a.get("approver") not in allowed:
03-pipelines/qc/tick.py:61:                    why.append(f"{d[:12]}: approval {a['id']} is not from an allowed person on {carrier}")
03-pipelines/qc/tick.py:64:                if not ledger.has_audit_record(store, root, rehearsal):
03-pipelines/qc/tick.py:65:                    why.append(f"{d[:12]}: approval {a['id']} has no approval.recorded audit row")
03-pipelines/measure/normalise.py:29:    origin: str = ""            # file and record, for error messages and the audit trail
03-pipelines/gate/identity.py:3:An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
03-pipelines/gate/identity.py:6:`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
03-pipelines/gate/identity.py:18:CARRIERS = ("slack_thread", "plane_comment")
03-pipelines/gate/identity.py:46:    for key in ("carriers", "people", "gate_approvers", "bots"):
03-pipelines/gate/identity.py:63:def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
03-pipelines/gate/identity.py:64:    if carrier not in CARRIERS:
03-pipelines/gate/identity.py:65:        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
03-pipelines/gate/identity.py:66:    c = people["carriers"].get(carrier) or {}
03-pipelines/gate/identity.py:68:        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
03-pipelines/gate/identity.py:121:def classify(people: dict, carrier: str, msg: dict) -> Author:
03-pipelines/gate/identity.py:122:    ok, why = carrier_status(people, carrier)
03-pipelines/gate/identity.py:125:    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
03-pipelines/gate/identity.py:147:    ttl = float(pol.get("approval_ttl_hours", 72))
03-pipelines/judge/runs.py:5:before all slops. An invalid judge is dropped from that type, logged to `08-audit/judge-runs/dropped.jsonl`
03-pipelines/qc/cli.py:33:def register(parser) -> None:
03-pipelines/learn/dashboard.py:323:def build(store: Store, root: Path, out_dir: Path, *, now: datetime) -> dict:
03-pipelines/intel/seeds.json:170:  "Who offers website audits for small businesses in Los Angeles and how much do they cost?",
03-pipelines/intel/seeds.json:175:  "How much does a website audit cost for a small business?",
03-pipelines/email/eml.py:116:def build(src: dict, footers: dict) -> bytes:
03-pipelines/stills/broll.py:662:def register_clip(clip: Path, prompt: str, job_id: str, store) -> dict:
03-pipelines/ops/cli.py:150:def register(parser) -> None:
03-pipelines/gate/scan.py:148:    return {"present_in_environment": present, "survive_clean_env": survive,
03-pipelines/gate/scan.py:152:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:160:    renv["ok"] = not renv["survive_clean_env"]
03-pipelines/intel/approval.py:3:Flow (the same carrier as the gate, 05-brand/people.json):
03-pipelines/intel/approval.py:78:    rec = {"digest": digest, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts,
03-pipelines/intel/approval.py:88:    from gate import carriers
03-pipelines/intel/approval.py:89:    return carriers.slack_replies(channel, ts)
03-pipelines/intel/approval.py:96:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/intel/approval.py:99:    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
03-pipelines/intel/approval.py:100:        return None, "the request is not in an approved carrier channel"
03-pipelines/intel/approval.py:116:        who = identity.classify(people, "slack_thread", m)
03-pipelines/stills/cli.py:1:"""engine stills: carousel and cover templates, render and audit, checks, Jev readbacks, the b-roll lane."""
03-pipelines/stills/cli.py:89:def register(parser) -> None:
03-pipelines/stills/cli.py:91:    p = sub.add_parser("build", help="story beat -> sources, PNGs, audit, alt.json, manifest")
03-pipelines/email/evidence.py:59:def build_index(out_dir: Path, pages: list[dict]) -> dict:
03-pipelines/qc/tests/test_checks.py:338:    def scan(self, **over):
03-pipelines/qc/tests/test_checks.py:386:        def scan_text(self, text, pol, where):
03-pipelines/gate/carrier_probe.py:10:Result: `08-audit/gate-tests/carrier.json`. No secret is read into this process: the tokens stay inside
03-pipelines/gate/carrier_probe.py:24:from . import carriers, identity
03-pipelines/gate/carrier_probe.py:40:    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "08-audit" / "gate-tests" / "carrier.json"
03-pipelines/gate/carrier_probe.py:45:                       env=carriers.child_env())
03-pipelines/gate/carrier_probe.py:49:        raise carriers.CarrierError(f"zs-slack failed: {last or p.stderr.strip()[:200]}")
03-pipelines/gate/carrier_probe.py:61:        return {"ok": False, "error": f"probe did not run: {exc}", "carrier": "unknown"}
03-pipelines/gate/carrier_probe.py:63:        return {"ok": False, "error": body.get("error"), "carrier": "unknown"}
03-pipelines/gate/carrier_probe.py:75:            "carrier": "closed" if person or not bots else "open",
03-pipelines/gate/carrier_probe.py:77:                        "then set carriers.plane_comment.enabled to true and bind decisions to a specific issue.")}
03-pipelines/gate/carrier_probe.py:81:    ch = people["carriers"]["slack_thread"]["channel_ids"][0]
03-pipelines/gate/carrier_probe.py:84:    who = carriers.slack_whoami()
03-pipelines/gate/carrier_probe.py:91:        card = _zs_slack("inbox", "GATE CARRIER TEST (probe card, no action needed). Devin: please reply in this thread with the single word  approve  to finish the carrier test. The bot posts one reply below to show the gate refuses bot replies.")
03-pipelines/gate/carrier_probe.py:97:        msgs = carriers.slack_replies(ch, probe["card_ts"])
03-pipelines/gate/carrier_probe.py:103:            a = identity.classify(people, "slack_thread", m)
03-pipelines/gate/carrier_probe.py:121:    res = {"schema": "zs-carrier-test/1", "probed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
03-pipelines/gate/carrier_probe.py:122:           "question": "Can a person's approval reach the gate through a carrier that a bot cannot write?"}
03-pipelines/gate/carrier_probe.py:125:    except carriers.CarrierError as exc:
03-pipelines/gate/carrier_probe.py:126:        res["slack"] = {"error": str(exc), "carrier": "unknown"}
03-pipelines/gate/carrier_probe.py:130:    res["carriers"] = {
03-pipelines/gate/carrier_probe.py:131:        "slack_thread": "open" if slack_ok else "unproven",
03-pipelines/gate/carrier_probe.py:132:        "plane_comment": res["plane_comment"].get("carrier", "unknown"),
03-pipelines/gate/carrier_probe.py:138:                   "U0BUD0MBFBN is the only person with a Slack ID today). Then run `bin/engine gate carrier --read`."),
03-pipelines/gate/carrier_probe.py:145:        "The audit chain does not detect deleting its newest rows; pin the head hash outside the repo.",
03-pipelines/gate/carrier_probe.py:147:    res["decision"] = ("Slack thread reply by an allowlisted person is the one open carrier. Plane comments stay closed "
03-pipelines/gate/carrier_probe.py:148:                       "until an agent has its own Plane user.") if slack_ok else "Slack carrier is not proven yet"
03-pipelines/stills/__init__.py:1:"""stills: carousel and cover templates, the render and audit step, the readback checks and the b-roll lane."""
03-pipelines/gate/sinks.py:5:receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
03-pipelines/gate/sinks.py:88:    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
03-pipelines/gate/sinks.py:92:        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
03-pipelines/gate/sinks.py:106:           for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
03-pipelines/judge/panel.py:176:def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
03-pipelines/judge/panel.py:303:    """Copy one judge's folder to a temp dir outside the audit tree. Returns (cwd, scratch)."""
03-pipelines/learn/review.py:139:def build_facts(store: Store, *, rehearsal: bool, now: datetime, window: str = "7d") -> dict:
03-pipelines/gate/cli.py:1:"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
03-pipelines/gate/cli.py:8:SUMMARY = "approval gate: register a request, ingest Slack decisions, spend gate, no-publish scan, carrier test"
03-pipelines/gate/cli.py:25:def register_request(a) -> int:
03-pipelines/gate/cli.py:61:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:64:    chan = people["carriers"]["slack_thread"]["channel_ids"][0]
03-pipelines/gate/cli.py:65:    from gate import carriers
03-pipelines/gate/cli.py:67:                       stdin=subprocess.DEVNULL, env=carriers.child_env())
03-pipelines/gate/cli.py:73:    ledger.record_card(store, d, carrier="slack_thread", channel=chan, ts=ts)
03-pipelines/gate/cli.py:78:def ingest(a) -> int:
03-pipelines/gate/cli.py:79:    from gate import carriers, identity, ledger
03-pipelines/gate/cli.py:82:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:88:    for c in ledger.audit_rows(store, False, "card.posted"):
03-pipelines/gate/cli.py:96:            msgs = carriers.slack_replies(d["channel"], d["ts"])
03-pipelines/gate/cli.py:97:        except carriers.CarrierError as exc:
03-pipelines/gate/cli.py:103:            r = ledger.record_decision(store, people, carrier="slack_thread", message=m, channel=d["channel"],
03-pipelines/gate/cli.py:112:    """Rehearsal only: feed one carrier message into the rehearsal store."""
03-pipelines/gate/cli.py:120:    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=a.channel,
03-pipelines/gate/cli.py:132:    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:136:    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:160:def spend_cmd(a) -> int:
03-pipelines/gate/cli.py:169:def spend_register(a) -> int:
03-pipelines/gate/cli.py:181:# ---- scan, carrier -----------------------------------------------------------------------------
03-pipelines/gate/cli.py:182:def scan_cmd(a) -> int:
03-pipelines/gate/cli.py:189:def carrier_cmd(a) -> int:
03-pipelines/gate/cli.py:190:    from gate import carrier_probe
03-pipelines/gate/cli.py:191:    return carrier_probe.run(a)
03-pipelines/gate/cli.py:194:def register(parser) -> None:
03-pipelines/gate/cli.py:250:    p = sub.add_parser("carrier", help="carrier test: can the bot read Slack replies; is a distinct Plane bot identity available")
03-pipelines/gate/cli.py:253:    p.add_argument("--out", help="result file (default: 08-audit/gate-tests/carrier.json)")
03-pipelines/gate/cli.py:254:    p.set_defaults(func=carrier_cmd)
03-pipelines/email/sendflow.py:42:    """Sends the gate's own ledger proves happened: one row per `send.receipt` audit row, with the commitment read back
03-pipelines/email/sendflow.py:47:    for r in ledger.audit_rows(store, rehearsal, "send.receipt"):
03-pipelines/qc/tests/test_tick.py:52:    def register(self, video, ref="cut-day01"):
03-pipelines/qc/tests/test_tick.py:59:        ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
03-pipelines/qc/tests/test_tick.py:66:        return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
03-pipelines/qc/tests/test_tick.py:113:    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
03-pipelines/stills/tests/test_stills.py:18:def audit(blocks=None, runs=None, **kw):
03-pipelines/stills/tests/test_stills.py:39:        ok = audit([block("headline", " ".join(["w"] * 30))])
03-pipelines/stills/tests/test_stills.py:40:        bad = audit([block("headline", " ".join(["w"] * 31))])
03-pipelines/stills/tests/test_stills.py:45:        self.assertEqual(check.check_text_size("s", audit(runs=[run(size=40)])), [])
03-pipelines/stills/tests/test_stills.py:46:        self.assertTrue(check.check_text_size("s", audit(runs=[run(size=39)])))
03-pipelines/stills/tests/test_stills.py:47:        self.assertTrue(check.check_text_size("s", audit(runs=[run(role=None)])))
03-pipelines/stills/tests/test_stills.py:50:        self.assertEqual(check.check_hook("s", audit([block("headline", "one two three four five six seven eight nine")])), [])
03-pipelines/stills/tests/test_stills.py:51:        self.assertTrue(check.check_hook("s", audit([block("headline", "one two three four five six seven eight nine ten")])))
03-pipelines/stills/tests/test_stills.py:52:        self.assertTrue(check.check_hook("s", audit([block("kicker", "x")])))
03-pipelines/stills/tests/test_stills.py:55:        self.assertEqual(check.check_question("s", audit([block("headline", "What did we miss?")])), [])
03-pipelines/stills/tests/test_stills.py:56:        self.assertTrue(check.check_question("s", audit([block("headline", "We missed it.")])))
03-pipelines/stills/tests/test_stills.py:59:        inside = audit([block("title", "45 problems", (90, 470, 990, 1470))])
03-pipelines/stills/tests/test_stills.py:60:        above = audit([block("title", "45 problems", (90, 100, 990, 600))])
03-pipelines/stills/tests/test_stills.py:63:        two = audit([block("title", "a"), block("title", "b")])
03-pipelines/stills/tests/test_stills.py:67:        a = audit([block("title", "45 problems", (90, 470, 990, 1470))],
03-pipelines/stills/tests/test_stills.py:72:        a = audit([block("title", "x", (90, 470, 990, 1470))],
03-pipelines/stills/tests/test_stills.py:78:        ok = audit([block("headline", "x")], runs=[run(rect=(10, 10, 100, 100))], pseudo=[])
03-pipelines/stills/tests/test_stills.py:80:        off = audit(runs=[run(rect=(10, 10, 1200, 100))], pseudo=[])
03-pipelines/stills/tests/test_stills.py:82:        clipped = audit([{**block("headline", "x"), "overflow": True}], pseudo=[])
03-pipelines/stills/tests/test_stills.py:84:        gen = audit(pseudo=[{"el": "title", "which": "::after", "content": '"999 problems"'}])
03-pipelines/stills/tests/test_stills.py:86:        self.assertTrue(any("older audit" in x for x in check.check_bounds("s", audit(), (1080, 1350))))
03-pipelines/stills/tests/test_stills.py:89:        self.assertEqual(check.check_contrast("s", audit(runs=[run(color="rgb(240, 240, 240)")]), CANVAS), [])
03-pipelines/stills/tests/test_stills.py:90:        self.assertTrue(check.check_contrast("s", audit(runs=[run(color="rgb(20, 20, 20)")]), CANVAS))
03-pipelines/stills/tests/test_stills.py:94:        self.assertTrue(check.check_contrast("s", audit(runs=[near_invisible]), CANVAS))
03-pipelines/stills/tests/test_stills.py:96:        self.assertTrue(check.check_contrast("s", audit(runs=[faded_by_parent]), CANVAS))
03-pipelines/stills/tests/test_stills.py:98:        self.assertTrue(any("hidden" in x for x in check.check_contrast("s", audit(runs=[hidden]), CANVAS)))
03-pipelines/stills/tests/test_stills.py:113:        a = audit(runs=[run(rect=tuple(rect), color="rgb(250, 250, 250)")])
03-pipelines/stills/tests/test_stills.py:116:        off = audit(runs=[run(rect=(500, 500, 600, 600))])
03-pipelines/stills/tests/test_stills.py:120:        a = audit([block("headline", "We found 45 problems"), block("index", "01/06")])
03-pipelines/stills/tests/test_stills.py:127:        self.assertEqual(check.check_fonts("s", audit(runs=[run(family="Inter")])), [])
03-pipelines/stills/tests/test_stills.py:128:        self.assertIn("not a brand font", check.check_fonts("s", audit(runs=[run(family="Arial")]))[0])
03-pipelines/stills/tests/test_stills.py:129:        self.assertIn("did not load", check.check_fonts("s", audit(runs=[run(family="Lyondisplay App")]))[0])
03-pipelines/stills/tests/test_stills.py:161:        f = {"slide-01.png": {"sha256": "aa", "audit": audit([block("headline", "Hi there")])}}
03-pipelines/stills/tests/test_stills.py:595:        shutil.copytree(REAL / "08-audit", self.root / "08-audit")
03-pipelines/stills/tests/test_stills.py:604:        self.assertEqual(sorted(p.name for p in dst.iterdir()), ["beat.json"])    # no html, no png, no audit written
03-pipelines/gate/spend.py:25:def spend_request(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None, job_id: str | None,
03-pipelines/gate/spend.py:58:        out["amount"] = repr(amount)                  # never put a NaN or a non-number into a hashed audit row
03-pipelines/gate/spend.py:87:                ledger.audit(store, "spend.receipt", "gate", row["id"],
03-pipelines/gate/spend.py:130:            ledger.audit(store, "spend.receipt", "gate", dec.short,
03-pipelines/gate/spend.py:139:    ledger.audit(store, "spend.decision", "gate", out["vendor"],
03-pipelines/email/proof.py:57:    ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
03-pipelines/email/proof.py:60:    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
03-pipelines/email/proof.py:194:        chain_ok, chain_msg = store.verify_audit_chain(rehearsal=True)
03-pipelines/email/proof.py:200:            "audit_chain": {"ok": chain_ok, "detail": chain_msg},
03-pipelines/handoff/cli.py:7:def register(parser) -> None:
03-pipelines/email/cli.py:27:def register(parser) -> None:
03-pipelines/email/cli.py:276:        from gate import carriers
03-pipelines/email/cli.py:277:        verifier = carriers.verify_slack_evidence
03-pipelines/email/cli.py:291:    print(f"audit chain: {doc['audit_chain']['detail']}; sink log entries {doc['sink_log_entries']}")
03-pipelines/digest/build.py:181:def build(cfg: BuildConfig, store: Store | None = None, log=print) -> dict:
03-pipelines/plan/cli.py:11:def register(parser) -> None:
03-pipelines/stills/render.py:3:The page is the source of truth: text is real HTML text, so the DOM audit (render.AUDIT_JS) reads the
03-pipelines/stills/render.py:4:words, sizes and boxes that the PNG shows. The audit is written next to the PNG, keyed by the PNG's hash.
03-pipelines/stills/render.py:214:    """jobs = [(html, png, (w, h))]. Returns one audit dict per job (same order). Own session, closed after."""
03-pipelines/stills/render.py:216:    audits: list[dict] = []
03-pipelines/stills/render.py:225:                audit = json.loads(val) if isinstance(val, str) else val
03-pipelines/stills/render.py:227:                raise BrowserError(f"audit output is not JSON for {src.name}: {line[:120]}") from exc
03-pipelines/stills/render.py:230:            audits.append(audit)
03-pipelines/stills/render.py:233:    return audits
03-pipelines/verify/astra.py:28:OUT = "08-audit/acceptance-01/astra-scorecard.md"
03-pipelines/verify/astra.py:29:TRANSCRIPTS = "08-audit/verify/astra"
03-pipelines/verify/astra.py:42:             "A/scorecard.md", "verify/20", "08-audit/verify/")
03-pipelines/verify/astra.py:45:Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
03-pipelines/verify/astra.py:46:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
03-pipelines/verify/astra.py:52:- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason.
03-pipelines/gate/core.py:4:audited. The function is closed by default: it returns `allowed=True` only when every check below passes
03-pipelines/gate/core.py:13:  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
03-pipelines/gate/core.py:14:  7. live carrier: on the live store, consuming always fetches the decision message again from Slack (people.json
03-pipelines/gate/core.py:17:  8. integrity: the audit chain verifies and every approvals row cross-checks before anything is authorized
03-pipelines/gate/core.py:30:from . import carriers, envelope as env_mod
03-pipelines/gate/core.py:93:    ok, why_c = identity.carrier_status(people, apr["carrier"])
03-pipelines/gate/core.py:103:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:106:        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
03-pipelines/gate/core.py:109:            why.append(f"approval {root} differs from its audit row {rec['id']}")
03-pipelines/gate/core.py:111:            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
03-pipelines/gate/core.py:113:            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
03-pipelines/gate/core.py:127:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:134:        ok, msg = False, f"live carrier check failed: {exc}"
03-pipelines/gate/core.py:136:        why.append(f"live carrier check: {msg}")
03-pipelines/gate/core.py:151:        people, verifier = None, carriers.live_verifier
03-pipelines/gate/core.py:155:    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
03-pipelines/gate/core.py:158:            _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:167:            _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:170:        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
03-pipelines/gate/core.py:172:            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
03-pipelines/gate/core.py:224:                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
03-pipelines/gate/core.py:244:        _audit(store, dec, rehearsal, actor, now)
03-pipelines/gate/core.py:248:def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
03-pipelines/gate/core.py:249:    ledger.audit(store, "gate.decision", actor, dec.short,
03-pipelines/gate/core.py:255:def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
03-pipelines/stills/jevcheck.py:108:    audit = json.loads((out / "audit.json").read_text(encoding="utf-8"))
03-pipelines/stills/jevcheck.py:125:            options, true_label = readback_options(c, name, audit["files"][name]["sha256"])
03-pipelines/stills/jevcheck.py:191:    audit = json.loads((out / "audit.json").read_text(encoding="utf-8"))
03-pipelines/stills/jevcheck.py:192:    return build_mod.write_manifest(out, root, build_mod.load_beat(out), audit["files"], extra_outputs=extra_outputs(out))
03-pipelines/verify/ctx.py:3:A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
03-pipelines/verify/ctx.py:4:  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
03-pipelines/verify/ctx.py:105:        self.A = self.root / "08-audit" / ACCEPT
03-pipelines/intel/cli.py:12:def register(parser) -> None:
03-pipelines/judge/routing.py:23:                  "judge-panel", "gatekeeper", "analyst", "auditor")
03-pipelines/gate/actions.py:6:  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).
03-pipelines/gate/actions.py:57:            ledger.audit(store, "gate.decision", "gate", None,
03-pipelines/gate/actions.py:63:            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
03-pipelines/gate/actions.py:71:                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
03-pipelines/gate/actions.py:76:                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
03-pipelines/stills/check.py:7:  files      nine PNGs at the stated size, sha256 equal to audit.json and alt.json
03-pipelines/stills/check.py:58:def check_words(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:59:    n = sum(_words(b["text"]) for b in audit["blocks"])
03-pipelines/stills/check.py:63:def check_text_size(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:65:    for r in audit["runs"]:
03-pipelines/stills/check.py:69:            out.append(f"{name}: text {r['text']!r} sits outside every data-role block (the audit cannot place it)")
03-pipelines/stills/check.py:73:def check_hook(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:74:    heads = [b for b in audit["blocks"] if b["role"] == "headline"]
03-pipelines/stills/check.py:81:def check_question(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:82:    heads = [b for b in audit["blocks"] if b["role"] == "headline"]
03-pipelines/stills/check.py:89:def check_title_zone(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:93:    titles = [b for b in audit["blocks"] if b["role"] == "title"]
03-pipelines/stills/check.py:103:    for r in audit["runs"]:
03-pipelines/stills/check.py:111:        for d in audit.get("decor", []):
03-pipelines/stills/check.py:118:def check_bounds(name: str, audit: dict, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:122:    for r in audit["runs"]:
03-pipelines/stills/check.py:126:    for b in audit["blocks"]:
03-pipelines/stills/check.py:129:    for p in audit.get("pseudo", []):
03-pipelines/stills/check.py:130:        out.append(f"{name}: generated text {p['content']} on {p['el']} {p['which']} is not in the DOM audit")
03-pipelines/stills/check.py:131:    if "pseudo" not in audit:
03-pipelines/stills/check.py:132:        out.append(f"{name}: the audit has no pseudo-content list (built by an older audit; run `engine stills build`)")
03-pipelines/stills/check.py:141:def check_contrast(name: str, audit: dict, canvas: str) -> list[str]:
03-pipelines/stills/check.py:145:    for r in audit["runs"]:
03-pipelines/stills/check.py:158:def check_pixel_contrast(name: str, audit: dict, buf: bytes, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:161:    for r in audit["runs"]:
03-pipelines/stills/check.py:176:def check_fonts(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:179:    loaded = {f.rsplit(" ", 1)[0] for f in audit.get("fonts_loaded", [])}
03-pipelines/stills/check.py:180:    for fam in sorted({r["family"] for r in audit["runs"]}):
03-pipelines/stills/check.py:188:def check_copy(name: str, audit: dict, policy: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:191:    pairs = [(f"{name}:{b['role']}", b["text"]) for b in audit["blocks"]]
03-pipelines/stills/check.py:197:def check_numbers(name: str, spec: dict, audit: dict, computed: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:199:    return facts.check_bindings(name, audit["blocks"], spec.get("claims", []), computed, alt)
03-pipelines/stills/check.py:206:def check_ocr(name: str, audit: dict, ocr: str, policy: dict) -> list[str]:
03-pipelines/stills/check.py:211:    for b in audit["blocks"]:
03-pipelines/stills/check.py:219:    dom_nums = {float(x) for b in audit["blocks"] for x in re.findall(r"\d+(?:\.\d+)?", b["text"])}
03-pipelines/stills/check.py:220:    dom_nums |= {v for b in audit["blocks"] for _t, v, _s, _e in facts.quantities(b["text"])}
03-pipelines/stills/check.py:221:    dom_digits = collections.Counter(c for b in audit["blocks"] for c in b["text"] if c.isdigit())
03-pipelines/stills/check.py:252:        if it.get("reading_order") != [b["text"] for b in f["audit"]["blocks"]]:
03-pipelines/stills/check.py:418:        audit = json.loads((out / "audit.json").read_text(encoding="utf-8"))
03-pipelines/stills/check.py:424:    files = audit["files"]
03-pipelines/stills/check.py:434:            p.append(f"{name}: missing from audit.json")
03-pipelines/stills/check.py:441:            p.append(f"{name}: the PNG changed after the audit (hash differs); run `engine stills build`")
03-pipelines/stills/check.py:444:    if p:   # nothing else means anything on files that are not the audited ones
03-pipelines/stills/check.py:450:    gate(f"words (<= {MAX_WORDS} per slide)", [x for n, f in slides for x in check_words(n, f["audit"])])
03-pipelines/stills/check.py:451:    gate(f"text size (>= {MIN_PX} px)", [x for n, f in slides + covers for x in check_text_size(n, f["audit"])])
03-pipelines/stills/check.py:452:    gate(f"slide 1 headline (<= {MAX_HOOK_WORDS} words)", check_hook(SLIDES[0], files[SLIDES[0]]["audit"]) if SLIDES[0] in files else ["slide 1 missing"])
03-pipelines/stills/check.py:453:    gate("last slide is a question", check_question(SLIDES[-1], files[SLIDES[-1]]["audit"]) if SLIDES[-1] in files else ["slide 6 missing"])
03-pipelines/stills/check.py:454:    gate("cover title (block and every run) inside the centre zone", [x for n, f in covers for x in check_title_zone(n, f["audit"])])
03-pipelines/stills/check.py:456:         [x for n, f in slides + covers for x in check_bounds(n, f["audit"], (f["width"], f["height"]))])
03-pipelines/stills/check.py:457:    cp = [x for n, f in slides + covers for x in check_contrast(n, f["audit"], canvas)]
03-pipelines/stills/check.py:462:                cp += check_pixel_contrast(n, f["audit"], pixels.decode_rgb(out / n, size), size)
03-pipelines/stills/check.py:466:    gate("fonts loaded", [x for n, f in slides + covers for x in check_fonts(n, f["audit"])])
03-pipelines/stills/check.py:469:         [x for n, f in slides + covers for x in check_copy(n, f["audit"], policy, alt_by.get(n, ""))])
03-pipelines/stills/check.py:474:         [x for n, f, sp in allspec for x in check_numbers(n, sp, f["audit"], computed, alt_by.get(n, ""))])
03-pipelines/stills/check.py:479:                ocr_p += check_ocr(n, f["audit"], pixels.ocr_text(out / n), policy)
03-pipelines/verify/checklib.py:1:"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
03-pipelines/verify/checklib.py:162:        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
03-pipelines/verify/checklib.py:224:        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
03-pipelines/_lib/schema.py:154:        S("carrier", req=True, enum="slack_thread|plane_comment"),
03-pipelines/_lib/schema.py:202:    ), internal=True, doc="One row per job event. HG4 audits hosts and env_report here."),
03-pipelines/_lib/schema.py:203:    Table("audit", "aud", (
03-pipelines/gate/ledger.py:1:"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).
03-pipelines/gate/ledger.py:3:Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
03-pipelines/gate/ledger.py:4:everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
03-pipelines/gate/ledger.py:5:envelope, so the audit chain is also the registry of what people were asked to approve.
03-pipelines/gate/ledger.py:40:# ---- audit -------------------------------------------------------------------------------------
03-pipelines/gate/ledger.py:41:def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
03-pipelines/gate/ledger.py:44:    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/gate/ledger.py:47:def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
03-pipelines/gate/ledger.py:48:    rows = store.read("audit", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:55:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:63:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:72:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:81:    for r in audit_rows(store, rehearsal, "card.posted"):
03-pipelines/gate/ledger.py:87:def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
03-pipelines/gate/ledger.py:102:            audit(store, "request.superseded", actor, env_mod.short(superseded),
03-pipelines/gate/ledger.py:106:        row = audit(store, "request.registered", actor, env_mod.short(d),
03-pipelines/gate/ledger.py:113:def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
03-pipelines/gate/ledger.py:117:        for r in audit_rows(store, rehearsal, "card.posted"):
03-pipelines/gate/ledger.py:119:            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
03-pipelines/gate/ledger.py:121:        return audit(store, "card.posted", "gate", env_mod.short(digest),
03-pipelines/gate/ledger.py:122:                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)
03-pipelines/gate/ledger.py:146:def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
03-pipelines/gate/ledger.py:147:    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
03-pipelines/gate/ledger.py:150:def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
03-pipelines/gate/ledger.py:157:    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
03-pipelines/gate/ledger.py:177:def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
03-pipelines/gate/ledger.py:179:    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).
03-pipelines/gate/ledger.py:182:    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
03-pipelines/gate/ledger.py:183:    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
03-pipelines/gate/ledger.py:187:    ev_key = f"{carrier}:{channel}:{msg_ts}"
03-pipelines/gate/ledger.py:190:        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
03-pipelines/gate/ledger.py:191:              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
03-pipelines/gate/ledger.py:196:        author = identity.classify(people, carrier, message)
03-pipelines/gate/ledger.py:202:    author = identity.classify(people, carrier, message)
03-pipelines/gate/ledger.py:218:    if carrier == "slack_thread":
03-pipelines/gate/ledger.py:219:        if card is None or card["carrier"] != "slack_thread":
03-pipelines/gate/ledger.py:225:        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
03-pipelines/gate/ledger.py:237:    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
03-pipelines/gate/ledger.py:239:    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
03-pipelines/gate/ledger.py:254:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:266:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:286:            audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:292:def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
03-pipelines/gate/ledger.py:311:    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
03-pipelines/gate/ledger.py:318:    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
03-pipelines/gate/ledger.py:323:    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
03-pipelines/gate/ledger.py:326:        for r in audit_rows(store, rehearsal, act):
03-pipelines/gate/ledger.py:332:                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
03-pipelines/gate/ledger.py:335:                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
03-pipelines/gate/ledger.py:340:                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
03-pipelines/gate/ledger.py:342:                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
03-pipelines/gate/ledger.py:348:                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
03-pipelines/gate/ledger.py:353:                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
03-pipelines/gate/ledger.py:357:                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
03-pipelines/gate/ledger.py:358:    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
03-pipelines/gate/ledger.py:359:        + audit_rows(store, rehearsal, "spend.receipt")
03-pipelines/gate/ledger.py:367:            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
03-pipelines/gate/ledger.py:374:            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
03-pipelines/verify/cli.py:5:    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
03-pipelines/verify/cli.py:50:    d = root / "08-audit" / "verify" / day
03-pipelines/verify/cli.py:52:    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
03-pipelines/verify/cli.py:60:    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
03-pipelines/verify/cli.py:141:    p = root / "08-audit" / "acceptance-01" / "score.json"
03-pipelines/verify/cli.py:172:def register(parser) -> None:
03-pipelines/gate/carriers.py:92:    author = identity.classify(people, "slack_thread", msg)
03-pipelines/gate/carriers.py:111:                        identity.classify(people, "slack_thread", m).ok:
03-pipelines/stills/facts.py:120:    """Problems for one image. `blocks` are the audited text blocks (role, text, group). Each claim names the block
03-pipelines/verify/tests/test_verify.py:124:        rel = f"08-audit/checks/{rid}.py"
03-pipelines/verify/tests/test_verify.py:128:        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
03-pipelines/verify/tests/test_verify.py:129:        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
03-pipelines/verify/tests/test_verify.py:137:        rel = "08-audit/checks/Z2.py"
03-pipelines/verify/tests/test_verify.py:151:        rel = "08-audit/checks/Z3.py"
03-pipelines/verify/tests/test_verify.py:155:        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
03-pipelines/verify/tests/test_verify.py:156:        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
03-pipelines/verify/tests/test_verify.py:161:        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
03-pipelines/verify/tests/test_verify.py:176:        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
03-pipelines/verify/tests/test_verify.py:177:        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
03-pipelines/verify/tests/test_verify.py:179:        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
03-pipelines/verify/tests/test_verify.py:186:        tr = "08-audit/checks/reviews/transcripts/core.md"
03-pipelines/verify/tests/test_verify.py:209:        tr = "08-audit/checks/reviews/transcripts/core.md"
03-pipelines/verify/tests/test_verify.py:259:        self.put("08-audit/findings.jsonl", "{}\n")
03-pipelines/verify/tests/test_verify.py:260:        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
03-pipelines/verify/tests/test_verify.py:264:        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
03-pipelines/verify/tests/test_verify.py:273:        self.put("08-audit/findings.jsonl", "{}\n")
03-pipelines/verify/tests/test_verify.py:308:        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:313:               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
03-pipelines/verify/tests/test_verify.py:364:        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:365:        self.put("08-audit/reviews/P50-sol.exit", "0\n")
03-pipelines/verify/tests/test_verify.py:367:        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:369:        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
03-pipelines/verify/tests/test_verify.py:370:        self.put("08-audit/reviews/P52-sol.exit", "0\n")
03-pipelines/verify/tests/test_verify.py:389:        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
03-pipelines/verify/tests/test_verify.py:436:        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
03-pipelines/verify/tests/test_verify.py:440:        keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
03-pipelines/judge/cli.py:12:def register(parser) -> None:
03-pipelines/judge/cli.py:98:    p.add_argument("--out", help="output folder (default 08-audit/acceptance-01/blind/<type>/<subject>)")
03-pipelines/judge/cli.py:317:    """Aggregate every finished pack under 08-audit/acceptance-01/blind into calibration.json and summary.json.
03-pipelines/judge/cli.py:322:    blind = core.root() / "08-audit" / "acceptance-01" / "blind"
03-pipelines/judge/cli.py:333:                "08-audit/judge-runs/dropped.jsonl.", "types": cal})
03-pipelines/intel/rules.py:143:def registered_domain(host_or_url: str) -> str:
03-pipelines/stills/build.py:1:"""engine stills build: story beat JSON -> editable sources, PNGs, DOM audit, alt.json, rights.json, manifest.json."""
03-pipelines/stills/build.py:98:def build(root: Path | None = None, *, rights_only: bool = False) -> dict:
03-pipelines/stills/build.py:110:        audits = render.render_pages(jobs)
03-pipelines/stills/build.py:112:        for it, audit in zip(items, audits):
03-pipelines/stills/build.py:116:                                 "width": w, "height": h, "sha256": sha256_file(png), "audit": audit}
03-pipelines/stills/build.py:117:        atomic_write_json(out / "audit.json", {"schema": "stills-audit-v1", "facts": computed, "files": files,
03-pipelines/stills/build.py:134:        order = [b["text"] for b in f["audit"]["blocks"]]
03-pipelines/stills/build.py:154:    mb.tools = {"renderer": "agent-browser", "audit": "render.AUDIT_JS (DOM text, size, box, opacity and generated content)",
03-pipelines/stills/build.py:174:    for extra in ("alt.json", "audit.json", "rights.json", *(extra_outputs or [])):
03-pipelines/stills/build.py:178:    mb.qc = {"check": "engine stills check", "note": "run it; it re-reads the PNGs and the audit"}
03-pipelines/gate/runner.py:34:    from gate import actions, carriers
03-pipelines/gate/runner.py:43:                                verifier=carriers.verify_slack_evidence)
03-pipelines/gate/runner.py:47:                      verifier=carriers.verify_slack_evidence)
03-pipelines/_lib/data.py:12:  * `audit` rows form a hash chain computed under the same lock.
03-pipelines/_lib/data.py:255:        if table == "audit":                       # real values are computed under the lock below
03-pipelines/_lib/data.py:269:            if table == "audit":
03-pipelines/_lib/data.py:270:                row["prev_hash"] = self._last_audit_hash(path)
03-pipelines/_lib/data.py:271:                row["hash"] = audit_hash(row)
03-pipelines/_lib/data.py:317:    # ---- audit chain ----------------------------------------------------------------------
03-pipelines/_lib/data.py:318:    def _last_audit_hash(self, path: Path) -> str:
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:332:        path = self.table_path("audit", rehearsal)
03-pipelines/_lib/data.py:334:            return True, "chain intact (no audit file)"
03-pipelines/_lib/data.py:337:            return False, "audit file ends with an unterminated line"
03-pipelines/_lib/data.py:344:                return False, f"line {n}: blank line inside the audit chain"
03-pipelines/_lib/data.py:351:            errs = schema.validate("audit", row) or self._placement_errors(row, path)
03-pipelines/_lib/data.py:361:            if audit_hash(row) != row["hash"]:
03-pipelines/_lib/data.py:427:    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
03-pipelines/_lib/data.py:470:def audit_hash(row: dict) -> str:
03-pipelines/verify/decisions.py:3:`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
03-pipelines/verify/decisions.py:8:  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
03-pipelines/verify/decisions.py:20:without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
03-pipelines/verify/decisions.py:35:LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
03-pipelines/verify/decisions.py:45:A = f"08-audit/{ACCEPT}"
03-pipelines/verify/decisions.py:68:     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
03-pipelines/verify/decisions.py:69:     "files": ["08-audit/findings.jsonl"]},
03-pipelines/verify/decisions.py:75:# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
03-pipelines/verify/decisions.py:77:    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:80:    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
03-pipelines/verify/decisions.py:83:    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:86:    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
03-pipelines/verify/decisions.py:92:def digest_for(root: Path, rec: dict) -> str:
03-pipelines/verify/decisions.py:122:    from gate import carriers, identity
03-pipelines/verify/decisions.py:137:    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
03-pipelines/verify/decisions.py:172:    from gate import carriers, identity
03-pipelines/verify/decisions.py:178:    reader = reader or carriers.slack_replies
03-pipelines/verify/decisions.py:183:    author = identity.classify(people, "slack_thread", msg)
03-pipelines/verify/decisions.py:193:           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
03-pipelines/verify/decisions.py:204:def ingest(root: Path, reader: Reader | None = None) -> list[str]:
03-pipelines/verify/decisions.py:206:    from gate import carriers
03-pipelines/verify/decisions.py:213:    reader = reader or carriers.slack_replies
03-pipelines/verify/decisions.py:256:                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
03-pipelines/verify/decisions.py:262:                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
03-pipelines/verify/decisions.py:283:        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
03-pipelines/verify/daylib.py:65:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
03-pipelines/verify/index.py:45:    A = root / "08-audit" / ACCEPT
03-pipelines/verify/index.py:52:    for extra in (root / "08-audit" / "findings.jsonl",):
03-pipelines/verify/index.py:71:def digest_of_outputs(root: Path) -> str:
03-pipelines/verify/index.py:167:def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
03-pipelines/verify/index.py:175:        sp = root / "08-audit" / ACCEPT / "score.json"
03-pipelines/verify/index.py:183:        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
03-pipelines/product/tick.py:3:Same carrier as the engine's gates (`05-brand/people.json`, Slack thread in #agent-inbox, gate `claim`):
03-pipelines/product/tick.py:48:def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
03-pipelines/product/tick.py:81:    rec = {"digest": d, "version": version, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts, "films": films,
03-pipelines/product/tick.py:88:    from gate import carriers
03-pipelines/product/tick.py:89:    return carriers.slack_replies(channel, ts)
03-pipelines/product/tick.py:96:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/product/tick.py:99:    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
03-pipelines/product/tick.py:100:        return None, "the request is not in an approved carrier channel"
03-pipelines/product/tick.py:114:        who = identity.classify(people, "slack_thread", m)
03-pipelines/email/tests/test_email_send.py:120:        self.assertTrue(self.doc["audit_chain"]["ok"])
03-pipelines/plan/build.py:135:def build(root: Path | None = None, *, themes: dict[int, str] | None = None, week_dir: Path | None = None) -> dict:
03-pipelines/judge/tests/judge_helpers.py:39:    def build(self, judges=None, brief="Judge each item as a short script."):
03-pipelines/verify/codegate.py:3:A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
03-pipelines/verify/codegate.py:10:    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
03-pipelines/verify/codegate.py:21:REVIEWS = "08-audit/checks/reviews"
03-pipelines/verify/codegate.py:62:    p = Path(root) / "08-audit" / "findings.jsonl"
03-pipelines/cut/sensitive.py:97:def scan(video: Path, work: Path, *, use_jev: bool = True, handle=None, runner=None, masks: list[dict] | None = None,
03-pipelines/verify/findings.py:1:"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
03-pipelines/verify/findings.py:3:The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
03-pipelines/verify/findings.py:24:REVIEWS = "08-audit/reviews"
03-pipelines/verify/findings.py:25:FINDINGS = "08-audit/findings.jsonl"
03-pipelines/verify/findings.py:39:# P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
03-pipelines/verify/findings.py:41:RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
03-pipelines/cut/seeded.py:418:                ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
03-pipelines/cut/seeded.py:421:                r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
03-pipelines/verify/runner.py:46:    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
03-pipelines/verify/runner.py:49:            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
03-pipelines/verify/runner.py:81:    src_rel = f"08-audit/checks/{row.id}.py"
03-pipelines/verify/runner.py:233:                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
03-pipelines/judge/core.py:6:(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
03-pipelines/judge/core.py:88:    return root() / "08-audit" / "judge-runs"
03-pipelines/judge/core.py:96:    return root() / "08-audit" / "acceptance-01" / "blind"
03-pipelines/judge/core.py:710:def build_pack(*, pack_dir: Path, type_: str, modality: str, brief: str, items: list[ItemSpec],
03-pipelines/product/fidelity.py:79:def build_problems(b: dict) -> list[str]:
03-pipelines/email/tests/test_email_review_fixes.py:32:def build(key="warm", **over) -> bytes:
03-pipelines/intel/runner.py:87:def scan_feed(creator: dict, feed_text: str | bytes, now: datetime) -> list[Scan]:
03-pipelines/intel/runner.py:103:def scan_all(creators: list[dict], fetch, now: datetime, workers: int = 6) -> tuple[list[Scan], list[dict]]:
03-pipelines/_lib/__init__.py:11:  data         JSONL store: one writer lock, idempotency keys, torn-record quarantine, audit chain
03-pipelines/product/cli.py:93:def register(parser) -> None:
03-pipelines/_lib/runlog.py:1:"""Run log (data/runs.jsonl) and the host audit for HG4.
03-pipelines/_lib/runlog.py:4:hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
03-pipelines/_lib/runlog.py:92:# ---- HG4 host audit --------------------------------------------------------------------------
03-pipelines/_lib/runlog.py:93:def host_audit(store: Store | None = None) -> dict:
03-pipelines/intel/tests/test_intel_runner.py:17:    def scan(self, title, desc="", flags=None):
03-pipelines/product/capture.py:143:def build_id(repo: Path = DASH_REPO, served: dict | None = None) -> dict:
03-pipelines/email/tests/test_email_lint.py:55:    def build(self, key="warm", **over):
03-pipelines/product/music.py:147:def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
03-pipelines/_lib/manifest.py:136:    def build(self) -> dict:
03-pipelines/doctor/cli.py:11:def register(parser) -> None:
03-pipelines/_lib/assets.py:42:def register(path: str | Path, *, source: str, licence: str, rights_note: str, scope: str | None = None,
03-pipelines/doctor/checks.py:140:    ok, why = st.verify_audit_chain()
03-pipelines/doctor/checks.py:141:    out.append(_res("data:audit-chain", "ok" if ok else "fail", why))
03-pipelines/doctor/checks.py:163:    audit = runlog.host_audit(Store(root))
03-pipelines/doctor/checks.py:164:    out.append(_res("hosts", "ok" if audit["ok"] else "fail",
03-pipelines/doctor/checks.py:165:                    f"{audit['model_calls']} logged model call(s); hosts {sorted(audit['hosts']) or 'none yet'}; "
03-pipelines/doctor/checks.py:166:                    + ("no denied host, no billed key" if audit["ok"] else f"{len(audit['violations'])} violation(s)"),
03-pipelines/doctor/checks.py:167:                    violations=audit["violations"]))
03-pipelines/product/claims.py:5:The tick is never written by this file: it is a person's approval in the engine's Slack carrier, bound to the film and
03-pipelines/_lib/tests/test_db.py:22:            self.store.append("audit", {"action": f"a{i}", "actor": "t"})
03-pipelines/_lib/tests/test_models.py:1:"""HG4: host allow-list, banned models, clean child environment, run rows, host audit."""
03-pipelines/_lib/tests/test_models.py:84:        self.assertTrue(runlog.host_audit(self.store)["ok"])
03-pipelines/_lib/tests/test_models.py:117:    def test_audit_flags_denied_host_missing_host_billed_key_and_banned_model(self):
03-pipelines/_lib/tests/test_models.py:118:        h = runlog.begin("audit-test", "s", store=self.store)
03-pipelines/_lib/tests/test_models.py:120:        self.assertTrue(runlog.host_audit(self.store)["ok"])
03-pipelines/_lib/tests/test_models.py:125:        rep = runlog.host_audit(self.store)
03-pipelines/_lib/tests/test_models.py:133:            with runlog.run("audit-test", "boom", store=self.store):
03-pipelines/product/qc.py:4:E2 claims: claims.md rows and lines are validated against the plan and the evidence, HG7 is clean; the human approval is the engine's Slack carrier
03-pipelines/_lib/paths.py:13:    "07-outputs", "08-audit", "data", "assets",
03-pipelines/_lib/models.py:136:    """Read the Codex config the child will use and audit the endpoint it resolves to.
03-pipelines/_lib/models.py:149:        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
03-pipelines/_lib/models.py:165:            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
03-pipelines/_lib/secrets_scan.py:63:def scan_text(text: str) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:104:def scan_file(path) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:119:def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
03-pipelines/_lib/builtin_cli.py:76:    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
03-pipelines/_lib/builtin_cli.py:133:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:134:    rep = runlog.host_audit(_store())
03-pipelines/_lib/builtin_cli.py:269:def register_all(sub) -> None:
03-pipelines/_lib/builtin_cli.py:307:    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
03-pipelines/_lib/builtin_cli.py:310:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
03-pipelines/cut/cli.py:110:def register(parser) -> None:
03-pipelines/product/plan.py:126:def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
03-pipelines/_lib/tests/test_review_fixes.py:96:        self.assertTrue(runlog.host_audit(self.store)["ok"])
03-pipelines/_lib/tests/test_review_fixes.py:325:            self.store.append("audit", {"action": f"a{i}", "actor": "t"})
03-pipelines/_lib/tests/test_review_fixes.py:326:        return self.store.table_path("audit")
03-pipelines/_lib/tests/test_review_fixes.py:335:        ok, why = self.store.verify_audit_chain()
03-pipelines/_lib/tests/test_review_fixes.py:343:        self.assertFalse(self.store.verify_audit_chain()[0])
03-pipelines/_lib/tests/test_review_fixes.py:345:        self.assertFalse(self.store.verify_audit_chain()[0])
03-pipelines/_lib/tests/test_review_fixes.py:347:        self.assertFalse(self.store.verify_audit_chain()[0])
03-pipelines/_lib/tests/test_review_fixes.py:349:        self.assertTrue(self.store.verify_audit_chain()[0])
03-pipelines/_lib/tests/test_review_fixes.py:359:        self.assertFalse(self.store.verify_audit_chain()[0])
03-pipelines/_lib/tests/test_data.py:1:"""A2: JSONL tables, concurrent writers, torn-tail quarantine, idempotency, rehearsal, audit chain."""
03-pipelines/_lib/tests/test_data.py:160:        row = {"gate": "post", "digest": "abcdef012345", "approver": "alex", "carrier": "slack_thread",
03-pipelines/_lib/tests/test_data.py:177:            self.store.append("audit", {"action": f"act-{i}", "actor": "test"})
03-pipelines/_lib/tests/test_data.py:178:        ok, why = self.store.verify_audit_chain()
03-pipelines/_lib/tests/test_data.py:180:        path = self.store.table_path("audit")
03-pipelines/_lib/tests/test_data.py:184:        ok, why = self.store.verify_audit_chain()
03-pipelines/_lib/tests/test_data.py:188:    def test_concurrent_audit_writers_keep_one_chain(self):
03-pipelines/_lib/tests/test_data.py:190:                "[s.append('audit', {'action': sys.argv[3] + str(i), 'actor': 'w'}) for i in range(20)]")
03-pipelines/_lib/tests/test_data.py:195:        self.assertEqual(self.store.count("audit"), 40)
03-pipelines/_lib/tests/test_data.py:196:        ok, why = Store(self.root).verify_audit_chain()
03-pipelines/audit/cli.py:1:"""engine audit: verify the audit hash chain and the gate's cross-checks."""
03-pipelines/audit/cli.py:6:SUMMARY = "verify the audit hash chain and the approval records; names the first broken row"
03-pipelines/audit/cli.py:20:        ok, msg = store.verify_audit_chain(rehearsal=reh)
03-pipelines/audit/cli.py:22:        report[label] = {"chain_ok": ok, "chain": msg, "cross_check": problems, "audit_rows": len(store.read("audit", rehearsal=reh))}
03-pipelines/audit/cli.py:28:        report["head_hash"] = (store.read("audit")[-1]["hash"] if store.read("audit") else None)
03-pipelines/audit/cli.py:33:def register(parser) -> None:
03-pipelines/audit/cli.py:34:    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
03-pipelines/cut/edl.py:152:def build_edl(takes_by_id: dict, picks: dict[str, str], line_order: list[str], lv: list[float], source_dur: float,
03-pipelines/links/cli.py:11:def register(parser) -> None:
03-pipelines/product/build.py:254:def build(*, force: bool = False, dest: Path | None = None) -> dict:
03-pipelines/cut/ingest.py:52:def ingest(day, work: Path, root: Path | None = None) -> dict:
03-pipelines/cut/rehearsal.py:38:    ["bin/engine", "models", "audit"],
03-pipelines/cut/rehearsal.py:93:def build_audio(out_wav: Path, tmp: Path) -> dict:
03-pipelines/cut/rehearsal.py:117:def build_video(captures: list[dict], duration: float, out_mp4: Path, tmp: Path) -> None:
03-pipelines/cut/tests/test_core.py:50:    def build(self, **kw):
03-pipelines/cut/render.py:124:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'find 08-audit/gate-tests/b1 08-audit/gate-tests/b2 08-audit/gate-tests/b3 08-audit/gate-tests/b4 08-audit/gate-tests/b5 -maxdepth 2 -type f -print | sort' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
find: 08-audit/gate-tests/b1: No such file or directory
find: 08-audit/gate-tests/b2: No such file or directory
find: 08-audit/gate-tests/b3: No such file or directory
find: 08-audit/gate-tests/b4: No such file or directory
find: 08-audit/gate-tests/b5: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find 08-audit -maxdepth 3 -type f -o -type d | sort | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit
08-audit/checks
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
/bin/zsh -lc "nl -ba 03-pipelines/gate/envelope.py | sed -n '1,240p'; nl -ba 03-pipelines/gate/scan.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/identity.py | sed -n '1,230p'; nl -ba 03-pipelines/gate/ledger.py | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Human identity for approvals (SPEC 4.2 rule 2).
     2	
     3	An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
     4	written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
     5	message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
     6	`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from dataclasses import dataclass
    13	from pathlib import Path
    14	from typing import Any
    15	
    16	from _lib import paths
    17	
    18	CARRIERS = ("slack_thread", "plane_comment")
    19	GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
    20	VERBS = ("approve", "reject", "revoke")
    21	_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
    22	SLACK_OK_SUBTYPES = (None, "thread_broadcast")
    23	
    24	
    25	class PeopleError(ValueError):
    26	    pass
    27	
    28	
    29	@dataclass(frozen=True)
    30	class Author:
    31	    ok: bool
    32	    person: str | None
    33	    reason: str
    34	
    35	
    36	def people_path(root: Path | None = None) -> Path:
    37	    return (root or paths.engine_root()) / "05-brand" / "people.json"
    38	
    39	
    40	def load(root: Path | None = None) -> dict:
    41	    p = people_path(root)
    42	    try:
    43	        doc = json.loads(p.read_text(encoding="utf-8"))
    44	    except (OSError, json.JSONDecodeError) as exc:
    45	        raise PeopleError(f"cannot read {p}: {exc}") from exc
    46	    for key in ("carriers", "people", "gate_approvers", "bots"):
    47	        if key not in doc:
    48	            raise PeopleError(f"people.json is missing {key!r}")
    49	    seen: set[str] = set()
    50	    for person in doc["people"]:
    51	        pid = person.get("id")
    52	        if not pid or pid in seen:
    53	            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
    54	        seen.add(pid)
    55	    bots = doc["bots"]
    56	    for person in doc["people"]:
    57	        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
    58	           person.get("plane_user_id") in bots.get("plane_user_ids", []):
    59	            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    60	    return doc
    61	
    62	
    63	def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    64	    if carrier not in CARRIERS:
    65	        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
    66	    c = people["carriers"].get(carrier) or {}
    67	    if not c.get("enabled"):
    68	        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    69	    return True, "open"
    70	
    71	
    72	def person_by_slack(people: dict, user_id: str) -> dict | None:
    73	    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)
    74	
    75	
    76	def person_by_plane(people: dict, user_id: str) -> dict | None:
    77	    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)
    78	
    79	
    80	def classify_slack(people: dict, msg: dict) -> Author:
    81	    """Who wrote this Slack message, and may it count as a person's decision?"""
    82	    if not isinstance(msg, dict):
    83	        return Author(False, None, "message is not an object")
    84	    bots = people["bots"]
    85	    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
    86	        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    87	    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
    88	        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    89	    if msg.get("edited"):
    90	        return Author(False, None, "message was edited: an edited reply never counts")
    91	    uid = msg.get("user")
    92	    if not isinstance(uid, str) or not uid:
    93	        return Author(False, None, "message has no user ID")
    94	    if uid in bots.get("slack_user_ids", []):
    95	        return Author(False, None, f"{uid} is a bot user")
    96	    person = person_by_slack(people, uid)
    97	    if person is None:
    98	        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    99	    return Author(True, person["id"], "allowlisted human")
   100	
   101	
   102	def classify_plane(people: dict, comment: dict) -> Author:
   103	    if not isinstance(comment, dict):
   104	        return Author(False, None, "comment is not an object")
   105	    bots = people["bots"]
   106	    if comment.get("external_source") or comment.get("external_id"):
   107	        return Author(False, None, "comment came from an integration (external_source set)")
   108	    actor = comment.get("actor") or comment.get("created_by")
   109	    if not isinstance(actor, str) or not actor:
   110	        return Author(False, None, "comment has no actor")
   111	    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
   112	        return Author(False, None, "comment actor and created_by differ")
   113	    if actor in bots.get("plane_user_ids", []):
   114	        return Author(False, None, f"{actor} is a bot user")
   115	    person = person_by_plane(people, actor)
   116	    if person is None:
   117	        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
   118	    return Author(True, person["id"], "allowlisted human")
   119	
   120	
   121	def classify(people: dict, carrier: str, msg: dict) -> Author:
   122	    ok, why = carrier_status(people, carrier)
   123	    if not ok:
   124	        return Author(False, None, why)
   125	    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
   126	
   127	
   128	def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
   129	    ga = people["gate_approvers"].get(gate)
   130	    if not isinstance(ga, dict):
   131	        return []
   132	    if surface and surface in (ga.get("surfaces") or {}):
   133	        return list(ga["surfaces"][surface])
   134	    return list(ga.get("default", []))
   135	
   136	
   137	def parse_decision(text: Any) -> tuple[str, str] | None:
   138	    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
   139	    if not isinstance(text, str):
   140	        return None
   141	    m = _DECISION.match(text)
   142	    return (m.group(1).lower(), m.group(2).lower()) if m else None
   143	
   144	
   145	def ttl_hours(people: dict) -> float:
   146	    pol = people.get("policy", {})
   147	    ttl = float(pol.get("approval_ttl_hours", 72))
   148	    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))
   149	
   150	
   151	def max_ttl_hours(people: dict) -> float:
   152	    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))
     1	"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).
     2	
     3	Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
     4	everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
     5	envelope, so the audit chain is also the registry of what people were asked to approve.
     6	
     7	Approval rows are append-only. A change of state (consumed, revoked, void) appends a superseding row, so
     8	the first valid use wins: `consume` runs under the store's one writer lock and writes with an idempotency
     9	key, so two processes cannot both consume one approval.
    10	
    11	Audit action names written here
    12	  request.registered, request.superseded, card.posted,
    13	  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
    14	  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
    15	  spend.started, spend.receipt
    16	"""
    17	from __future__ import annotations
    18	
    19	from datetime import datetime, timedelta, timezone
    20	from typing import Any
    21	
    22	from _lib.data import Store, utc_now
    23	from _lib.hashing import sha256_bytes
    24	
    25	from . import envelope as env_mod
    26	from . import identity
    27	
    28	RIGHTS_NOTE = "gate record; no third-party material"
    29	INTERNAL = "internal:gate"
    30	
    31	
    32	def _ts(dt: datetime) -> str:
    33	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    34	
    35	
    36	def now_utc() -> datetime:
    37	    return datetime.now(timezone.utc)
    38	
    39	
    40	# ---- audit -------------------------------------------------------------------------------------
    41	def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
    42	          rehearsal: bool = False, key: str | None = None) -> dict:
    43	    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    44	    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row
    45	
    46	
    47	def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    48	    rows = store.read("audit", rehearsal=rehearsal)
    49	    return [r for r in rows if action is None or r["action"] == action]
    50	
    51	
    52	# ---- registry ----------------------------------------------------------------------------------
    53	def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    54	    last = None
    55	    for r in audit_rows(store, rehearsal, "request.registered"):
    56	        if r["detail"].get("target_ref") == target_ref:
    57	            last = r
    58	    return last
    59	
    60	
    61	def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    62	    hit = None
    63	    for r in audit_rows(store, rehearsal, "request.registered"):
    64	        if r["detail"].get("digest") == digest:
    65	            hit = r
    66	    return hit
    67	
    68	
    69	def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    70	    """Registrations whose digest starts with the prefix, one per digest."""
    71	    seen: dict[str, dict] = {}
    72	    for r in audit_rows(store, rehearsal, "request.registered"):
    73	        d = r["detail"]["digest"]
    74	        if d.startswith(prefix):
    75	            seen[d] = r
    76	    return list(seen.values())
    77	
    78	
    79	def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
    80	    card = None
    81	    for r in audit_rows(store, rehearsal, "card.posted"):
    82	        if r["detail"].get("digest") == digest:
    83	            card = r["detail"]
    84	    return card
    85	
    86	
    87	def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
    88	    """Record that people are asked to approve this envelope. Returns (registration row, newly written).
    89	
    90	    A different digest for the same target supersedes the old one: outstanding approvals of the old
    91	    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
    92	    d = env_mod.digest(envelope)
    93	    with store.writer_lock():
    94	        prev = latest_registration(store, envelope["target_ref"], rehearsal)
    95	        if prev is not None and prev["detail"]["digest"] == d:
    96	            return prev, False
    97	        superseded = None
    98	        if prev is not None:
    99	            superseded = prev["detail"]["digest"]
   100	            voided = void_approvals(store, superseded, reason=f"target {envelope['target_ref']} re-registered as {env_mod.short(d)}",
   101	                                    rehearsal=rehearsal)
   102	            audit(store, "request.superseded", actor, env_mod.short(superseded),
   103	                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
   104	                   "changed": env_mod.changed_fields(prev["detail"]["envelope"], envelope), "voided": voided},
   105	                  rehearsal=rehearsal)
   106	        row = audit(store, "request.registered", actor, env_mod.short(d),
   107	                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
   108	                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
   109	                     "supersedes_digest": superseded}, rehearsal=rehearsal)
   110	        return row, True
   111	
   112	
   113	def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
   114	    """The review card that humans reply to. One card per digest; a second card for another digest on the same
   115	    thread is refused."""
   116	    with store.writer_lock():
   117	        for r in audit_rows(store, rehearsal, "card.posted"):
   118	            c = r["detail"]
   119	            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
   120	                raise ValueError("this card thread already belongs to another digest")
   121	        return audit(store, "card.posted", "gate", env_mod.short(digest),
   122	                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)
   123	
   124	
   125	# ---- approvals ---------------------------------------------------------------------------------
   126	def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
   127	    return store.read("approvals", rehearsal=rehearsal)
   128	
   129	
   130	def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
   131	    return store.current("approvals", rehearsal=rehearsal)
   132	
   133	
   134	def root_id(rows_by_id: dict[str, dict], row: dict) -> str:
   135	    seen = set()
   136	    while row.get("supersedes") and row["supersedes"] in rows_by_id and row["id"] not in seen:
   137	        seen.add(row["id"])
   138	        row = rows_by_id[row["supersedes"]]
   139	    return row["id"]
   140	
   141	
   142	def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
   143	    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]
   144	
   145	
   146	def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
   147	    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
   148	
   149	
   150	def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
   151	                extra: dict | None = None) -> dict:
   152	    changes = {"status": status}
   153	    if extra:
   154	        changes.update(extra)
   155	    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
   156	                        idempotency_key=f"{status}:{row['id']}")
   157	    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
   158	          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
   159	          key=f"aud:{status}:{row['id']}")
   160	    return res.row
   161	
   162	
   163	def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
   164	    out = []
   165	    with store.writer_lock():
   166	        for r in approvals_for_digest(store, digest, rehearsal):
   167	            if r.get("status") == "active":
   168	                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
   169	                out.append(r["id"])
   170	    return out
   171	
   172	
   173	def _slack_dt(ts: str) -> datetime:
   174	    return datetime.fromtimestamp(float(ts), tz=timezone.utc)
   175	
   176	
   177	def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
   178	                    thread_ts: str | None = None, now: datetime | None = None, rehearsal: bool = False) -> dict:
   179	    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).
   180	
   181	    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
   182	    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
   183	    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
   184	    now = now or now_utc()
   185	    parsed = identity.parse_decision(message.get("text") if isinstance(message, dict) else None)
   186	    msg_ts = str(message.get("ts", "")) if isinstance(message, dict) else ""
   187	    ev_key = f"{carrier}:{channel}:{msg_ts}"
   188	
   189	    def refuse(reason: str, **detail: Any) -> dict:
   190	        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
   191	              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
   192	               "verb": parsed[0] if parsed else None, **detail}, rehearsal=rehearsal, key=f"aud:ref:{ev_key}")
   193	        return {"status": "refused", "reason": reason}
   194	
   195	    if parsed is None:
   196	        author = identity.classify(people, carrier, message)
   197	        if not author.ok and isinstance(message, dict) and (message.get("bot_id") or message.get("app_id")) \
   198	                and "approve" in str(message.get("text", "")).lower():
   199	            return refuse(author.reason, note="bot message that mentions approve")
   200	        return {"status": "ignored", "reason": "not a decision reply"}
   201	    verb, short = parsed
   202	    author = identity.classify(people, carrier, message)
   203	    if not author.ok:
   204	        return refuse(author.reason)
   205	    person = author.person
   206	    cands = open_requests_by_prefix(store, short, rehearsal)
   207	    if not cands:
   208	        return refuse(f"no registered request starts with {short}")
   209	    if len(cands) > 1:
   210	        return refuse(f"{short} matches {len(cands)} requests; refusing an ambiguous prefix")
   211	    reg = cands[0]
   212	    d = reg["detail"]["digest"]
   213	    env = reg["detail"]["envelope"]
   214	    latest = latest_registration(store, env["target_ref"], rehearsal)
   215	    if latest is None or latest["detail"]["digest"] != d:
   216	        return refuse(f"{short} is an old version of {env['target_ref']}: a newer one is registered and needs its own decision")
   217	    card = card_for(store, d, rehearsal)
   218	    if carrier == "slack_thread":
   219	        if card is None or card["carrier"] != "slack_thread":
   220	            return refuse("no review card is bound to this request on Slack")
   221	        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
   222	            return refuse("reply is not in the thread of this request's review card")
   223	        if float(msg_ts or 0) <= float(card["ts"]):
   224	            return refuse("reply is not later than the review card")
   225	        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
   226	        if chans and channel not in chans:
   227	            return refuse(f"channel {channel} is not an approval channel in people.json")
   228	        decided_at = _slack_dt(msg_ts)
   229	    else:
   230	        return refuse("plane_comment decisions need a bound issue and are not open")
   231	    if decided_at > now + timedelta(minutes=5):
   232	        return refuse("reply is dated in the future")
   233	    allowed = identity.approvers_for(people, env["gate"], env["surface"])
   234	    if person not in allowed:
   235	        return refuse(f"{person} may not decide gate {env['gate']} on surface {env['surface']} (allowed: {allowed})")
   236	
   237	    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
   238	                "text_sha256": sha256_bytes(str(message.get("text", "")).encode("utf-8"))}
   239	    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
   240	            "approved_at": _ts(decided_at), "destination": env["destination"], "target_ref": env["target_ref"],
   241	            "source_url": f"slack://{channel}/{msg_ts}", "rights_note": RIGHTS_NOTE,
   242	            "data": {"short": short, "evidence": evidence, "verb": verb}}
   243	    with store.writer_lock():
   244	        if verb == "approve":
   245	            later = [r for r in approval_rows(store, rehearsal)
   246	                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
   247	            if later:
   248	                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
   249	                              "this approve is out of date", digest=d)
   250	            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
   251	            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
   252	            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   253	            if res.written:
   254	                audit(store, "approval.recorded", person, short,
   255	                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
   256	                       "expires_at": row["expires_at"]},
   257	                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   258	            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
   259	        if verb == "reject":
   260	            row = {**base, "decision": "reject", "status": "void"}
   261	            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   262	            if not res.written:                  # replay of a decision already applied: no side effects
   263	                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
   264	            voided = void_approvals(store, d, reason=f"rejected by {person}", rehearsal=rehearsal)
   265	            if res.written:
   266	                audit(store, "approval.recorded", person, short,
   267	                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
   268	                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   269	            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
   270	        # revoke: only while an approval is still unused. A replay of a revoke already applied does nothing,
   271	        # so an old revoke can never hit an approval that came after it.
   272	        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
   273	        if prior is not None:
   274	            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
   275	        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
   276	        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
   277	        if not live:
   278	            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
   279	        row = {**base, "decision": "revoke", "status": "revoked"}
   280	        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   281	        revoked = []
   282	        for r in live:
   283	            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
   284	            revoked.append(r["id"])
   285	        if res.written:
   286	            audit(store, "approval.recorded", person, short,
   287	                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
   288	                  rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   289	        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}
   290	
   291	
   292	def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
   293	    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
   294	    rows = {r["id"]: r for r in approval_rows(store, rehearsal)}
   295	    root = root_id(rows, approval)
   296	    from _lib.data import StaleCorrection
   297	    cur = approval
   298	    nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
   299	    while nxt:
   300	        cur = nxt[0]
   301	        nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
   302	    if cur.get("status") != "active":
   303	        return False, f"approval {root} is already {cur.get('status')}"
   304	    try:
   305	        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
   306	                            rehearsal=rehearsal, idempotency_key=f"consume:{root}")
   307	    except StaleCorrection:
   308	        return False, f"approval {root} was consumed by another caller"
   309	    if not res.written:
   310	        return False, f"approval {root} was consumed by another caller"
   311	    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
   312	          {"approval_id": root, "new_row": res.row["id"]}, rehearsal=rehearsal, key=f"aud:consume:{root}")
   313	    return True, "consumed"
   314	
   315	
   316	# ---- cross-checks (forged-row defence) ---------------------------------------------------------
   317	def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
   318	    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
   319	    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
   320	    problems: list[str] = []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/cli.py | sed -n '1,320p'; nl -ba 03-pipelines/gate/sinks.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import subprocess
     6	from pathlib import Path
     7	
     8	SUMMARY = "approval gate: register a request, ingest Slack decisions, spend gate, no-publish scan, carrier test"
     9	
    10	
    11	def _out(obj) -> None:
    12	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    13	
    14	
    15	def _store():
    16	    from _lib.data import default_store
    17	    return default_store()
    18	
    19	
    20	def _load_request(path: str) -> dict:
    21	    return json.loads(Path(path).read_text(encoding="utf-8"))
    22	
    23	
    24	# ---- register ----------------------------------------------------------------------------------
    25	def register_request(a) -> int:
    26	    from gate import envelope as E
    27	    store = _store()
    28	    req = _load_request(a.request)
    29	    base = Path(a.base) if a.base else Path(a.request).resolve().parent
    30	    try:
    31	        env = E.build(req, action=a.action, base=base)
    32	    except E.EnvelopeError as exc:
    33	        _out({"registered": False, "error": str(exc)})
    34	        return 1
    35	    return _register_env(store, env, a)
    36	
    37	
    38	def _register_env(store, env: dict, a) -> int:
    39	    from gate import envelope as E, ledger
    40	    d = E.digest(env)
    41	    _row, new = ledger.register(store, env, rehearsal=a.rehearsal)
    42	    out = {"registered": True, "new": new, "digest": d, "short": E.short(d), "target_ref": env["target_ref"],
    43	           "approvers": _approvers(store, env), "card_text": E.card_text(env, d)}
    44	    if a.post_card:
    45	        if a.rehearsal:
    46	            _out({**out, "error": "rehearsal never contacts Slack"})
    47	            return 1
    48	        out.update(_post_card(store, env, d))
    49	    _out(out)
    50	    return 0 if "error" not in out else 1
    51	
    52	
    53	def _approvers(store, env: dict) -> list[str]:
    54	    from gate import identity
    55	    return identity.approvers_for(identity.load(store.root), env["gate"], env["surface"])
    56	
    57	
    58	def _post_card(store, env: dict, d: str) -> dict:
    59	    from gate import envelope as E, identity, ledger
    60	    people = identity.load(store.root)
    61	    ok, why = identity.carrier_status(people, "slack_thread")
    62	    if not ok:
    63	        return {"error": why}
    64	    chan = people["carriers"]["slack_thread"]["channel_ids"][0]
    65	    from gate import carriers
    66	    p = subprocess.run(["zs-slack", "inbox", E.card_text(env, d)], capture_output=True, text=True, timeout=60,
    67	                       stdin=subprocess.DEVNULL, env=carriers.child_env())
    68	    lines = (p.stdout or "").strip().splitlines()
    69	    line = lines[-1] if lines else ""
    70	    if p.returncode != 0 or not line.startswith("posted ts="):
    71	        return {"error": f"zs-slack failed: {line or p.stderr.strip()[:200]}"}
    72	    ts = line.split("ts=", 1)[1].strip()
    73	    ledger.record_card(store, d, carrier="slack_thread", channel=chan, ts=ts)
    74	    return {"card": {"channel": chan, "ts": ts}}
    75	
    76	
    77	# ---- ingest ------------------------------------------------------------------------------------
    78	def ingest(a) -> int:
    79	    from gate import carriers, identity, ledger
    80	    store = _store()
    81	    people = identity.load(store.root)
    82	    ok, why = identity.carrier_status(people, "slack_thread")
    83	    if not ok:
    84	        _out({"ok": False, "error": why})
    85	        return 1
    86	    results = []
    87	    seen = set()
    88	    for c in ledger.audit_rows(store, False, "card.posted"):
    89	        d = c["detail"]
    90	        if a.digest and not d["digest"].startswith(a.digest):
    91	            continue
    92	        if d["digest"] in seen:
    93	            continue
    94	        seen.add(d["digest"])
    95	        try:
    96	            msgs = carriers.slack_replies(d["channel"], d["ts"])
    97	        except carriers.CarrierError as exc:
    98	            results.append({"digest": d["digest"][:12], "error": str(exc)})
    99	            continue
   100	        for m in msgs:
   101	            if str(m.get("ts")) == d["ts"]:
   102	                continue
   103	            r = ledger.record_decision(store, people, carrier="slack_thread", message=m, channel=d["channel"],
   104	                                       thread_ts=d["ts"])
   105	            if r["status"] != "ignored":
   106	                results.append({"digest": d["digest"][:12], "ts": m.get("ts"), **r})
   107	    _out({"ok": True, "decisions": results})
   108	    return 0
   109	
   110	
   111	def record_reply(a) -> int:
   112	    """Rehearsal only: feed one carrier message into the rehearsal store."""
   113	    from gate import identity, ledger
   114	    if not a.rehearsal:
   115	        _out({"ok": False, "error": "record-reply is for the rehearsal store only; live decisions come from Slack through `engine gate ingest`"})
   116	        return 1
   117	    store = _store()
   118	    people = identity.load(store.root)
   119	    msg = json.loads(Path(a.message).read_text(encoding="utf-8"))
   120	    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=a.channel,
   121	                               thread_ts=a.thread_ts, rehearsal=True)
   122	    _out(r)
   123	    return 0 if r["status"] != "refused" else 1
   124	
   125	
   126	def record_card(a) -> int:
   127	    from gate import ledger
   128	    store = _store()
   129	    if not a.rehearsal:
   130	        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
   131	        return 1
   132	    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
   133	    if len(reg) != 1:
   134	        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
   135	        return 1
   136	    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
   137	    _out({"ok": True})
   138	    return 0
   139	
   140	
   141	def status(a) -> int:
   142	    from gate import ledger, sinks
   143	    store = _store()
   144	    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
   145	    if not reg:
   146	        _out({"found": False})
   147	        return 1
   148	    d = reg[-1]["detail"]["digest"]
   149	    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
   150	    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
   151	    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
   152	          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
   153	          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
   154	                         "expires_at": r.get("expires_at")} for r in apr],
   155	          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
   156	    return 0
   157	
   158	
   159	# ---- spend -------------------------------------------------------------------------------------
   160	def spend_cmd(a) -> int:
   161	    from gate import spend as S
   162	    store = _store()
   163	    res = S.gate(store, a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id, model=a.model,
   164	                 ticket=a.ticket, run_id=a.run_id, cost_probe=a.cost_probe, execute=a.execute, rehearsal=a.rehearsal)
   165	    _out(res)
   166	    return 0 if res["allowed"] else 1
   167	
   168	
   169	def spend_register(a) -> int:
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
   206	    p.add_argument("--post-card", action="store_true", help="post the card to #agent-inbox and bind the thread")
   207	    p.set_defaults(func=register_request)
   208	
   209	    p = flags(sub.add_parser("spend-register", help="register a spend request that needs a person's approval"))
   210	    for n, kw in (("--vendor", {"required": True}), ("--unit", {"required": True, "choices": ["usd", "credits"]}),
   211	                  ("--amount", {"required": True, "type": float}), ("--purpose", {"required": True}),
   212	                  ("--package", {}), ("--job-id", {})):
   213	        p.add_argument(n, **kw)
   214	    p.add_argument("--post-card", action="store_true")
   215	    p.set_defaults(func=spend_register)
   216	
   217	    p = sub.add_parser("ingest", help="read Slack thread replies on every review card and record decisions")
   218	    p.add_argument("--digest", help="only cards whose digest starts with this")
   219	    p.set_defaults(func=ingest)
   220	
   221	    p = flags(sub.add_parser("record-reply", help="rehearsal only: record one reply message from a JSON file"))
   222	    p.add_argument("--message", required=True)
   223	    p.add_argument("--channel", required=True)
   224	    p.add_argument("--thread-ts", required=True)
   225	    p.set_defaults(func=record_reply)
   226	
   227	    p = flags(sub.add_parser("record-card", help="rehearsal only: bind a review card thread to a digest"))
   228	    p.add_argument("--digest", required=True)
   229	    p.add_argument("--channel", required=True)
   230	    p.add_argument("--ts", required=True)
   231	    p.set_defaults(func=record_card)
   232	
   233	    p = flags(sub.add_parser("status", help="show a registered request, its approvals and the sink counts"))
   234	    p.add_argument("digest", help="12 or more leading hex characters")
   235	    p.set_defaults(func=status)
   236	
   237	    p = flags(sub.add_parser("spend", help="spend gate: check, and with --execute record, one spend"))
   238	    for n, kw in (("--vendor", {"required": True}), ("--unit", {"required": True, "choices": ["usd", "credits"]}),
   239	                  ("--amount", {"required": True, "type": float}), ("--purpose", {"required": True}),
   240	                  ("--package", {}), ("--job-id", {}), ("--model", {}), ("--ticket", {}), ("--run-id", {}),
   241	                  ("--cost-probe", {})):
   242	        p.add_argument(n, **kw)
   243	    p.add_argument("--execute", action="store_true", help="write the ledger row (default: dry run)")
   244	    p.set_defaults(func=spend_cmd)
   245	
   246	    p = sub.add_parser("scan", help="prove the engine has no publish scope, call, post command or approve-write command")
   247	    p.add_argument("--root", help="engine root to scan (default: this checkout)")
   248	    p.set_defaults(func=scan_cmd)
   249	
   250	    p = sub.add_parser("carrier", help="carrier test: can the bot read Slack replies; is a distinct Plane bot identity available")
   251	    p.add_argument("--post", action="store_true", help="post one probe card and one bot reply to #agent-inbox")
   252	    p.add_argument("--read", action="store_true", help="read the probe thread back and write the result")
   253	    p.add_argument("--out", help="result file (default: 08-audit/gate-tests/carrier.json)")
   254	    p.set_defaults(func=carrier_cmd)
   255	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/forbidden.json | sed -n '1,260p'; nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	{
     2	  "version": 1,
     3	  "note": "Data for `engine gate scan` (HG1, B1). The engine has no way to publish: no publish scope, no publish call, no post command, no approve-write command. This file is the only place these strings may appear in code or config; it is excluded from the scan, nothing else is.",
     4	  "scan_roots": ["bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"],
     5	  "scan_suffixes": [".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".env"],
     6	  "skip_dirs": ["__pycache__", "node_modules", ".git", ".venv", "dist", "build"],
     7	  "excluded_paths": ["03-pipelines/gate/forbidden.json"],
     8	  "max_file_bytes": 2000000,
     9	  "cli_forbidden_names": ["post", "publish"],
    10	  "cli_forbidden_pairs": [["approve", "write"]],
    11	  "code_patterns": [
    12	    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
    13	    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
    14	    {"id": "scope.tiktok", "regex": "\\bvideo\\.publish\\b|\\bvideo\\.upload\\b", "why": "TikTok publish scope"},
    15	    {"id": "scope.x", "regex": "\\btweet\\.write\\b", "why": "X publish scope"},
    16	    {"id": "scope.youtube", "regex": "auth/youtube\\.(upload|force-ssl)\\b|auth/youtube(?![.\\w])", "why": "YouTube write scope"},
    17	    {"id": "call.meta", "regex": "/media_publish\\b", "why": "Instagram publish call"},
    18	    {"id": "call.x", "regex": "api\\.(twitter|x)\\.com/(2|1\\.1)/(tweets|statuses/update)|upload\\.twitter\\.com", "why": "X post call"},
    19	    {"id": "call.youtube", "regex": "googleapis\\.com/upload/youtube", "why": "YouTube upload call"},
    20	    {"id": "call.tiktok", "regex": "open\\.tiktokapis\\.com/v2/post/publish", "why": "TikTok publish call"},
    21	    {"id": "call.linkedin", "regex": "api\\.linkedin\\.com/(v2|rest)/(ugcPosts|posts|assets)", "why": "LinkedIn post call"},
    22	    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
    23	    {"id": "cmd.post", "regex": "\\bengine(\\.py)?\\s+post\\b|add_parser\\(\\s*[\"']post[\"']|add_parser\\(\\s*[\"']publish[\"']", "why": "a post command"},
    24	    {"id": "cmd.approve-write", "regex": "\\bapprove\\s+write\\b|add_parser\\(\\s*[\"']write[\"']", "why": "an approve-write command"}
    25	  ],
    26	  "publish_credential_env": [
    27	    "META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "TIKTOK_ACCESS_TOKEN",
    28	    "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET", "LINKEDIN_ACCESS_TOKEN",
    29	    "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY", "TWITTER_BEARER_TOKEN",
    30	    "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"
    31	  ]
    32	}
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/spend.py | sed -n '1,340p'; nl -ba 03-pipelines/audit/cli.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Spend gate (B5): every metered or credit spend asks `02-stack/budget.json` first.
     2	
     3	  * A spend that `budget.check` passes with no approval (credits inside the weekly and package caps) is
     4	    recorded with `budget.record` and counted by the spend sink.
     5	  * A spend that is refused only because it needs a person (any dollars, a recurring vendor) needs a SPEND
     6	    approval bound to the digest of the exact vendor, unit, amount, purpose and package. Devin only.
     7	  * A spend over a cap, in an unknown vendor or in a unit the vendor is not budgeted for is refused whatever
     8	    approvals exist. Only a person editing 02-stack/budget.json raises a cap or adds a vendor.
     9	  * Dry run is the default. `execute=True` writes the ledger row; the cap check, the approval consume and
    10	    the ledger append happen under one writer lock.
    11	"""
    12	from __future__ import annotations
    13	
    14	import math
    15	from datetime import datetime, timedelta
    16	
    17	from _lib import budget as budget_mod
    18	from _lib.data import Store
    19	
    20	from . import core, envelope as env_mod, identity, ledger, sinks
    21	
    22	_PROBE = "<probe>"
    23	
    24	
    25	def spend_request(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None, job_id: str | None,
    26	                  now: datetime) -> dict:
    27	    return {
    28	        "gate": "spend", "target_ref": f"spend:{vendor}:{package or '-'}:{job_id or purpose}", "surface": "budget",
    29	        "account": vendor, "audience": "ZS Agent Business owners", "destination": f"ledger:{vendor}:{unit}",
    30	        "payload": {"vendor": vendor, "unit": unit, "amount": float(amount), "purpose": purpose, "package": package,
    31	                    "job_id": job_id, "commitment": f"{float(amount)} {unit} to {vendor} for {purpose}"},
    32	        "window": {"not_before": ledger._ts(now - timedelta(minutes=1)), "not_after": ledger._ts(now + timedelta(days=7))},
    33	        "files": [], "recipients": [],
    34	    }
    35	
    36	
    37	def request_for_approval(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
    38	                         job_id: str | None = None, not_before: str | None = None, not_after: str | None = None) -> dict:
    39	    """The request a person is asked to approve. Registered with `engine gate register --action spend`."""
    40	    now = ledger.now_utc()
    41	    req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
    42	    if not_before:
    43	        req["window"]["not_before"] = not_before
    44	    if not_after:
    45	        req["window"]["not_after"] = not_after
    46	    return req
    47	
    48	
    49	def gate(store: Store, vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
    50	         job_id: str | None = None, model: str | None = None, ticket: str | None = None, run_id: str | None = None,
    51	         cost_probe: str | None = None, execute: bool = False, rehearsal: bool = False, now: datetime | None = None,
    52	         request: dict | None = None, people: dict | None = None, verifier: core.Verifier | None = None) -> dict:
    53	    """Decide and, with execute, record one spend. Returns {"allowed", "needs_approval", "reasons", "row"?}."""
    54	    now = now or ledger.now_utc()
    55	    out: dict = {"allowed": False, "needs_approval": False, "reasons": [], "executed": False, "row": None,
    56	                 "vendor": vendor, "unit": unit, "amount": amount}
    57	    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount < 0:
    58	        out["amount"] = repr(amount)                  # never put a NaN or a non-number into a hashed audit row
    59	        out["reasons"].append("amount must be a finite number that is not negative")
    60	        with store.writer_lock():
    61	            return _finish(store, out, rehearsal, now)
    62	    with store.writer_lock():
    63	        if job_id:                                  # a retry of a job already in the ledger is not a new spend
    64	            hit = store.find_idem("spend", f"{vendor}:{job_id}", rehearsal=rehearsal)
    65	            if hit is not None:
    66	                if (hit.get("vendor"), hit.get("unit"), float(hit.get("amount", -1))) != (vendor, unit, float(amount)):
    67	                    out["reasons"].append(f"job {job_id} is already recorded as {hit.get('amount')} {hit.get('unit')} "
    68	                                          f"to {hit.get('vendor')}: a retry must repeat it exactly")
    69	                    return _finish(store, out, rehearsal, now)
    70	                out.update(allowed=True, row=hit, duplicate=True,
    71	                           reasons=[f"job {job_id} is already recorded ({hit['id']}); nothing new was written"])
    72	                return _finish(store, out, rehearsal, now)
    73	        free = budget_mod.check(vendor, unit, amount, package=package, store=store, now=now)
    74	        if vendor == "higgsfield" and not cost_probe:
    75	            out["reasons"].append("higgsfield spend needs `cost_probe` (the `higgsfield generate cost` output) first")
    76	            return _finish(store, out, rehearsal, now)
    77	        if free.allowed and not out["reasons"]:
    78	            out["allowed"] = True
    79	            out["decision"] = free.as_dict()
    80	            if execute:
    81	                row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
    82	                                        run_id=run_id, cost_probe=cost_probe, package=package, rehearsal=rehearsal,
    83	                                        store=store)
    84	                out["row"], out["executed"] = row, True
    85	                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
    86	                                  "amount": amount, "spend_id": row["id"]}, rehearsal=rehearsal)
    87	                ledger.audit(store, "spend.receipt", "gate", row["id"],
    88	                             {"approval_id": None, "spend_id": row["id"], "vendor": vendor, "unit": unit, "amount": amount,
    89	                              "within_caps": True}, rehearsal=rehearsal, key=f"receipt:spend:{row['id']}")
    90	            return _finish(store, out, rehearsal, now)
    91	        probe = budget_mod.check(vendor, unit, amount, approved_ref=_PROBE, package=package, store=store, now=now)
    92	        if not probe.allowed:
    93	            out["reasons"] = probe.reasons       # an approval cannot fix these: a cap, a vendor, a unit
    94	            return _finish(store, out, rehearsal, now)
    95	        out["needs_approval"] = True
    96	        out["reasons"] = free.reasons
    97	        req = request
    98	        if req is None:
    99	            req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
   100	            reg = ledger.latest_registration(store, req["target_ref"], rehearsal)
   101	            if reg is not None:                      # the window a person approved, not a fresh one
   102	                req["window"] = dict(reg["detail"]["envelope"]["window"])
   103	        try:
   104	            env = env_mod.build(req, action="spend")
   105	        except env_mod.EnvelopeError as exc:
   106	            out["reasons"].append(f"request cannot be bound: {exc}")
   107	            return _finish(store, out, rehearsal, now)
   108	        bound = env["payload"]
   109	        if (bound.get("vendor"), bound.get("unit"), float(bound.get("amount", -1)), bound.get("package"),
   110	                bound.get("purpose")) != (vendor, unit, float(amount), package, purpose):
   111	            out["reasons"].append("the approved request is for a different vendor, unit, amount, package or purpose")
   112	            return _finish(store, out, rehearsal, now)
   113	        dec = core.authorize(store, env, destination=env["destination"], now=now, consume=execute, rehearsal=rehearsal,
   114	                             people=people, verifier=verifier, require_live=execute and not rehearsal)
   115	        out["decision"] = dec.as_dict()
   116	        out["digest"] = dec.digest
   117	        if not dec.allowed:
   118	            out["reasons"] = out["reasons"] + dec.reasons
   119	            return _finish(store, out, rehearsal, now)
   120	        out["allowed"] = True
   121	        out["approval_id"] = dec.approval_id
   122	        if execute:
   123	            row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
   124	                                    run_id=run_id, approved_ref=dec.approval_id, cost_probe=cost_probe, package=package,
   125	                                    rehearsal=rehearsal, store=store, idempotency_key=f"spend:{dec.approval_id}")
   126	            out["row"], out["executed"] = row, True
   127	            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
   128	                              detail={"vendor": vendor, "unit": unit, "amount": amount, "spend_id": row["id"]},
   129	                              rehearsal=rehearsal)
   130	            ledger.audit(store, "spend.receipt", "gate", dec.short,
   131	                         {"approval_id": dec.approval_id, "digest": dec.digest, "spend_id": row["id"], "vendor": vendor,
   132	                          "unit": unit, "amount": amount}, rehearsal=rehearsal, key=f"receipt:spend:{dec.approval_id}")
   133	        return _finish(store, out, rehearsal, now)
   134	
   135	
   136	def _finish(store: Store, out: dict, rehearsal: bool, now: datetime) -> dict:
   137	    if not out["allowed"] and not out["reasons"]:
   138	        out["reasons"].append("refused")
   139	    ledger.audit(store, "spend.decision", "gate", out["vendor"],
   140	                 {"allowed": out["allowed"], "needs_approval": out["needs_approval"], "reasons": out["reasons"],
   141	                  "unit": out["unit"], "amount": out["amount"], "executed": out["executed"],
   142	                  "duplicate": bool(out.get("duplicate"))}, rehearsal=rehearsal)
   143	    return out
     1	"""engine audit: verify the audit hash chain and the gate's cross-checks."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	SUMMARY = "verify the audit hash chain and the approval records; names the first broken row"
     7	
     8	
     9	def _verify(args) -> int:
    10	    from _lib.data import default_store
    11	    from gate import ledger
    12	    store = default_store()
    13	    report = {}
    14	    ok_all = True
    15	    for label, reh in (("live", False), ("rehearsal", True)):
    16	        if args.rehearsal and not reh and not args.both:
    17	            continue
    18	        if not args.rehearsal and reh and not args.both:
    19	            continue
    20	        ok, msg = store.verify_audit_chain(rehearsal=reh)
    21	        problems = ledger.cross_check(store, reh) if ok else []
    22	        report[label] = {"chain_ok": ok, "chain": msg, "cross_check": problems, "audit_rows": len(store.read("audit", rehearsal=reh))}
    23	        ok_all = ok_all and ok and not problems
    24	    report["ok"] = ok_all
    25	    report["note"] = ("tail truncation (deleting the newest rows) leaves a valid chain: pin the head hash outside "
    26	                      "the repo (see 04-agents/roles/gatekeeper.md)")
    27	    if report.get("live"):
    28	        report["head_hash"] = (store.read("audit")[-1]["hash"] if store.read("audit") else None)
    29	    print(json.dumps(report, indent=2, sort_keys=True))
    30	    return 0 if ok_all else 1
    31	
    32	
    33	def register(parser) -> None:
    34	    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
    35	    p = sub.add_parser("verify", help="verify the chain; exit 1 and name the row when it is broken")
    36	    p.add_argument("--rehearsal", action="store_true", help="verify the rehearsal store instead of the live one")
    37	    p.add_argument("--both", action="store_true", help="verify both")
    38	    p.set_defaults(func=_verify)
    39	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py | sed -n '317,390p'; nl -ba 03-pipelines/_lib/data.py | sed -n '390,490p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
   431	        for n, row, err in self._iter_file(table, path):
   432	            if row is None:
   433	                bad.append((n, err or "invalid"))
   434	            else:
   435	                rows += 1
   436	        torn = path.exists() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
   437	        return ScanReport(table, str(path), rows, bad, torn)
   438	
   439	    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
   440	        """Quarantine a torn tail and any invalid lines; rewrite the file atomically. Under the lock."""
   441	        path = self.table_path(table, rehearsal)
   442	        with self.writer_lock():
   443	            tail = self._repair_tail(table, path)
   444	            if not path.exists():
   445	                return {"table": table, "tail": tail, "moved": 0}
   446	            keep: list[bytes] = []
   447	            moved = 0
   448	            for n, raw in enumerate(path.read_bytes().split(b"\n")[:-1], 1):
   449	                if not raw.strip():
   450	                    continue
   451	                bad = None
   452	                try:
   453	                    obj = json.loads(raw.decode("utf-8"))
   454	                    errs = ((schema.validate(table, obj) or self._placement_errors(obj, path))
   455	                            if isinstance(obj, dict) else ["not a JSON object"])
   456	                    bad = "; ".join(errs) if errs else None
   457	                except (UnicodeDecodeError, json.JSONDecodeError):
   458	                    bad = "not valid JSON"
   459	                if bad:
   460	                    self._quarantine(table, raw, f"invalid_line: {bad}", path, n)
   461	                    moved += 1
   462	                else:
   463	                    keep.append(raw)
   464	            if moved:
   465	                atomic_write_bytes(path, b"".join(k + b"\n" for k in keep))
   466	                self._indexes.pop(str(path), None)
   467	            return {"table": table, "tail": tail, "moved": moved}
   468	
   469	
   470	def audit_hash(row: dict) -> str:
   471	    body = {k: v for k, v in row.items() if k != "hash"}
   472	    return sha256_json(body)
   473	
   474	
   475	_default: Store | None = None
   476	
   477	
   478	def default_store() -> Store:
   479	    global _default
   480	    root = paths.engine_root()
   481	    if _default is None or _default.root != root:
   482	        _default = Store(root)
   483	    return _default
   484	
   485	
   486	def append(table: str, row: dict, **kw: Any) -> AppendResult:
   487	    return default_store().append(table, row, **kw)
   488	
   489	
   490	def read(table: str, **kw: Any) -> list[dict]:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 05-brand/people.json | sed -n '1,220p'; if [ -f 08-audit/gate-tests/carrier.json ]; then nl -ba 08-audit/gate-tests/carrier.json; else echo 'carrier.json MISSING'; fi" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	{
     2	  "schema": 1,
     3	  "version": "people-v1.0.0",
     4	  "set_on": "2026-11-19",
     5	  "note": "The allowlist of human approvers (SPEC 4.2). Only a person edits this file; a change to it is a CODE-gate change. An approval counts only when the carrier message was written by an ID listed here. A person whose carrier ID is null cannot approve on that carrier yet.",
     6	  "policy": {
     7	    "approval_ttl_hours": 72,
     8	    "approval_max_ttl_hours": 168,
     9	    "digest_short_len": 12,
    10	    "reply_grammar": "approve <12 hex> | reject <12 hex> | revoke <12 hex> (the whole reply, case-insensitive, optional trailing emoji shortcode or punctuation)"
    11	  },
    12	  "carriers": {
    13	    "slack_thread": {
    14	      "enabled": true,
    15	      "channel_ids": ["C0CGC45FS2E"],
    16	      "channel_names": ["agent-inbox"],
    17	      "evidence": "08-audit/gate-tests/carrier.json: the ZS Agents bot holds groups:history and can read thread replies; a bot reply carries bot_id and is refused; a human reply carries a user ID and no bot_id."
    18	    },
    19	    "plane_comment": {
    20	      "enabled": false,
    21	      "reason": "Closed. The only Plane key on this Mac (ZS Vault plane_mini_api) authenticates as Devin's own user, so an agent comment is written under a human ID and cannot be told from Devin typing. Open it only when a Plane user that is not Devin, Alex or Meagan (for example claude-agent) has its own key AND no human key is on this Mac. See carrier.json."
    22	    }
    23	  },
    24	  "people": [
    25	    {
    26	      "id": "devin",
    27	      "name": "Devin Wiggins",
    28	      "slack_user_id": "U0BUD0MBFBN",
    29	      "plane_user_id": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
    30	      "source": "slack: sole human member of #agent-inbox and the chief user ID in zs-bugs-bridge; plane: workspace member devszerosum"
    31	    },
    32	    {
    33	      "id": "alex",
    34	      "name": "Alex Roth",
    35	      "slack_user_id": null,
    36	      "plane_user_id": "3ca5d7dc-421e-4c7b-8ca8-6abcd37a2a25",
    37	      "source": "plane: workspace member roth.alex95. SUPPLY: Alex's Slack user ID, and add Alex to the private channel #agent-inbox"
    38	    },
    39	    {
    40	      "id": "meagan",
    41	      "name": "Meagan Fulps",
    42	      "slack_user_id": null,
    43	      "plane_user_id": "65c985c1-df10-408e-b443-05aa1b74a3f2",
    44	      "source": "plane: workspace member mfulps. SUPPLY: Meagan's Slack user ID, and add Meagan to the private channel #agent-inbox"
    45	    }
    46	  ],
    47	  "gate_approvers": {
    48	    "note": "Roles settle in ZAB-101 (POST) and ZAB-55 (SEND). Until they do, this is the SPEC 4.1 table.",
    49	    "post": {"default": ["devin", "alex", "meagan"], "surfaces": {"aeo_page": ["meagan"]}},
    50	    "send": {"default": ["devin"]},
    51	    "spend": {"default": ["devin"]},
    52	    "claim": {"default": ["devin", "alex", "meagan"]},
    53	    "rights": {"default": ["devin", "alex", "meagan"]},
    54	    "name_price": {"default": ["devin", "alex", "meagan"]},
    55	    "code": {"default": []}
    56	  },
    57	  "bots": {
    58	    "note": "Identities that are never approvers, whatever text they write.",
    59	    "slack_bot_ids": ["B0CGG1BHL9J"],
    60	    "slack_user_ids": ["U0CFWUFG90X"],
    61	    "plane_user_ids": [
    62	      "f7cf80e3-5624-4728-b7ff-f2cb4d10e3d3",
    63	      "58a4e94f-9915-4500-8001-80b3aefadf46",
    64	      "a36f056f-5051-4acb-bda3-3db0c550a6a6",
    65	      "a383027d-5b49-49ff-bc0c-f4feb68ed1fb",
    66	      "9a4f3ec0-f58f-4bed-b5cf-e970cb917fd3",
    67	      "b58a626d-c63c-48a0-974c-ea52c79943f5",
    68	      "4cb62670-dbc5-4f0e-ad20-8290dbcc488e"
    69	    ]
    70	  }
    71	}
carrier.json MISSING

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -i \"approve\\s+write|engine\\s+post|graph\\.facebook\\.com|graph\\.instagram\\.com|open\\.tiktokapis\\.com|upload\\.youtube|www\\.googleapis\\.com/upload/youtube|api\\.linkedin\\.com/v2/(ugc|shares)|api\\.twitter\\.com/2/tweets|api\\.x\\.com/2/tweets|instagram_content_publish|pages_manage_posts|w_member_social|video\\.publish|youtube\\.upload|tweet\\.write\" bin 03-pipelines 04-agents 02-stack -g '*.py' -g '*.sh' -g '*.json' -g '*.toml' -g '*.yaml' -g '*.yml' -g '*.plist' -g '.env*' -g ''" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/cut/pack.py:79:    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",
03-pipelines/gate/forbidden.json:12:    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
03-pipelines/gate/forbidden.json:13:    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'bin/engine --help; bin/engine gate --help' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
 exited 2 in 357ms:
error: Could not acquire lock
  cause: Could not create temporary file
  cause: Operation not permitted (os error 1) at path "/Users/zero-suminc./.cache/uv/.tmp69iwBI"
error: Could not acquire lock
  cause: Could not create temporary file
  cause: Operation not permitted (os error 1) at path "/Users/zero-suminc./.cache/uv/.tmpp3q6pa"

exec
/bin/zsh -lc "find . -maxdepth 3 -type d \\( -name 'b1' -o -name 'b2' -o -name 'b3' -o -name 'b4' -o -name 'b5' \\) -print; rg --files | rg 'gate-tests|carrier\\.json|test_b[1-5]'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"spend\\.decision|gate\\.decision|approval\\.(recorded|refused|revoked|consumed)|handoff\\.receipt|send\\.receipt|request\\.registered\" 03-pipelines/gate 03-pipelines -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/gate/sinks.py:88:    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
03-pipelines/gate/sinks.py:92:        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
03-pipelines/gate/cli.py:132:    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/spend.py:139:    ledger.audit(store, "spend.decision", "gate", out["vendor"],
03-pipelines/gate/core.py:13:  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
03-pipelines/gate/core.py:103:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:106:        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
03-pipelines/gate/core.py:127:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:249:    ledger.audit(store, "gate.decision", actor, dec.short,
03-pipelines/qc/tick.py:9:  4. an `approval.recorded` audit row for it (a row written outside the gate has none), and a clean `cross_check`;
03-pipelines/qc/tick.py:35:        regs = [r for r in ledger.audit_rows(store, rehearsal, "request.registered")
03-pipelines/qc/tick.py:65:                    why.append(f"{d[:12]}: approval {a['id']} has no approval.recorded audit row")
03-pipelines/gate/actions.py:57:            ledger.audit(store, "gate.decision", "gate", None,
03-pipelines/gate/ledger.py:4:everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
03-pipelines/gate/ledger.py:12:  request.registered, request.superseded, card.posted,
03-pipelines/gate/ledger.py:13:  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
03-pipelines/gate/ledger.py:14:  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
03-pipelines/gate/ledger.py:55:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:63:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:72:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:106:        row = audit(store, "request.registered", actor, env_mod.short(d),
03-pipelines/gate/ledger.py:147:    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
03-pipelines/gate/ledger.py:190:        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
03-pipelines/gate/ledger.py:254:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:266:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:283:            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:286:            audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:311:    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
03-pipelines/gate/ledger.py:323:    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
03-pipelines/gate/ledger.py:325:    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
03-pipelines/gate/ledger.py:332:                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
03-pipelines/gate/ledger.py:355:                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
03-pipelines/gate/ledger.py:358:    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
03-pipelines/email/sendflow.py:42:    """Sends the gate's own ledger proves happened: one row per `send.receipt` audit row, with the commitment read back
03-pipelines/email/sendflow.py:47:    for r in ledger.audit_rows(store, rehearsal, "send.receipt"):
03-pipelines/gate/spend.py:139:    ledger.audit(store, "spend.decision", "gate", out["vendor"],
03-pipelines/gate/core.py:13:  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
03-pipelines/gate/core.py:103:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:106:        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
03-pipelines/gate/core.py:127:    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
03-pipelines/gate/core.py:249:    ledger.audit(store, "gate.decision", actor, dec.short,
03-pipelines/gate/actions.py:57:            ledger.audit(store, "gate.decision", "gate", None,
03-pipelines/gate/sinks.py:88:    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
03-pipelines/gate/sinks.py:92:        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
03-pipelines/gate/cli.py:132:    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/ledger.py:4:everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
03-pipelines/gate/ledger.py:12:  request.registered, request.superseded, card.posted,
03-pipelines/gate/ledger.py:13:  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
03-pipelines/gate/ledger.py:14:  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
03-pipelines/gate/ledger.py:55:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:63:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:72:    for r in audit_rows(store, rehearsal, "request.registered"):
03-pipelines/gate/ledger.py:106:        row = audit(store, "request.registered", actor, env_mod.short(d),
03-pipelines/gate/ledger.py:147:    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
03-pipelines/gate/ledger.py:190:        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
03-pipelines/gate/ledger.py:254:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:266:                audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:283:            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:286:            audit(store, "approval.recorded", person, short,
03-pipelines/gate/ledger.py:311:    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
03-pipelines/gate/ledger.py:323:    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
03-pipelines/gate/ledger.py:325:    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
03-pipelines/gate/ledger.py:332:                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
03-pipelines/gate/ledger.py:355:                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
03-pipelines/gate/ledger.py:358:    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'command -v sendmail || true; command -v mail || true; test -x /usr/sbin/sendmail && echo /usr/sbin/sendmail-executable || true' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/usr/sbin/sendmail
/usr/bin/mail
/usr/sbin/sendmail-executable

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'SMTP|SENDGRID|MAILGUN|RESEND|GMAIL|sendmail|smtplib|mail sender' 03-pipelines/gate/forbidden.json 03-pipelines/gate/scan.py 08-audit/checks/B1.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/B1.py:22:    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback",
03-pipelines/gate/forbidden.json:22:    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
03-pipelines/gate/forbidden.json:30:    "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"def canonical_json|canonical_json\" 03-pipelines/_lib/hashing.py; nl -ba 03-pipelines/_lib/hashing.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
24:def canonical_json(obj: Any) -> bytes:
31:    return sha256_bytes(canonical_json(obj))
     1	"""SHA-256 helpers and canonical JSON (sorted keys, no spaces, UTF-8)."""
     2	from __future__ import annotations
     3	
     4	import hashlib
     5	import json
     6	from pathlib import Path
     7	from typing import Any
     8	
     9	CHUNK = 1024 * 1024
    10	
    11	
    12	def sha256_bytes(data: bytes) -> str:
    13	    return hashlib.sha256(data).hexdigest()
    14	
    15	
    16	def sha256_file(path: str | Path) -> str:
    17	    h = hashlib.sha256()
    18	    with open(path, "rb") as f:
    19	        while chunk := f.read(CHUNK):
    20	            h.update(chunk)
    21	    return h.hexdigest()
    22	
    23	
    24	def canonical_json(obj: Any) -> bytes:
    25	    """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
    26	    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    27	                      allow_nan=False).encode("utf-8")
    28	
    29	
    30	def sha256_json(obj: Any) -> str:
    31	    return sha256_bytes(canonical_json(obj))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"def author|def authorize|def verify|expires_at|status.*active|consume\" 03-pipelines/gate/core.py; nl -ba 03-pipelines/gate/core.py | sed -n '1,330p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
5:for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.
11:  4. approval row: gate, target, destination and digest match; status active; not expired
18:  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
46:    consumed: bool = False
56:                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}
70:        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
75:    if not apr.get("expires_at"):
79:            if _dt(apr["expires_at"]) <= now:
80:                why.append(f"approval {aid} expired at {apr['expires_at']}")
81:            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
112:        if rec["detail"].get("expires_at") != apr.get("expires_at"):
113:            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
139:def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
140:              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
152:        require_live = require_live or consume
156:        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
160:    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
230:                        if _dt(usable["expires_at"]) <= now:
231:                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
235:                if consume:
236:                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
238:                        dec.consumed = True
251:                  "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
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
   186	                why.append("registered envelope does not hash to its digest: registry row was altered")
   187	            if latest is not None and latest["detail"]["digest"] != d:
   188	                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
   189	                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
   190	                           f"(changed: {', '.join(dec.changed)})")
   191	        win = envelope.get("window") or {}
   192	
   193	        def window_problems(at: datetime) -> list[str]:
   194	            try:
   195	                if at < _dt(win["not_before"]):
   196	                    return [f"window opens at {win['not_before']}"]
   197	                if at > _dt(win["not_after"]):
   198	                    return [f"window closed at {win['not_after']}"]
   199	            except (KeyError, ValueError, TypeError):
   200	                return ["envelope has no valid window"]
   201	            return []
   202	        why.extend(window_problems(now))
   203	        if destination != envelope.get("destination"):
   204	            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
   205	        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
   206	            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")
   207	
   208	        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
   209	        usable: dict | None = None
   210	        cand_why: list[str] = []
   211	        for apr in cands:
   212	            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
   213	            if not problems and usable is None:
   214	                usable = apr
   215	            elif problems:
   216	                cand_why.extend(problems)
   217	        if not cands:
   218	            cand_why.append(f"no person has approved {env_mod.short(d)}")
   219	        if usable is None:
   220	            why.extend(cand_why)
   221	        if usable is not None and not why:
   222	            if require_live:
   223	                if verifier is None:
   224	                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
   225	                else:
   226	                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
   227	                    if clock_live:      # the check may have taken a while: read the clock again before consuming
   228	                        now = ledger.now_utc()
   229	                        why.extend(window_problems(now))
   230	                        if _dt(usable["expires_at"]) <= now:
   231	                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
   232	            if not why:
   233	                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   234	                dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
   235	                if consume:
   236	                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
   237	                    if won:
   238	                        dec.consumed = True
   239	                    else:
   240	                        dec.allowed, dec.approval_id, dec.approver = False, None, None
   241	                        why.append(msg)
   242	        if dec.allowed is False and not why:
   243	            why.append("refused")
   244	        _audit(store, dec, rehearsal, actor, now)
   245	    return dec
   246	
   247	
   248	def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
   249	    ledger.audit(store, "gate.decision", actor, dec.short,
   250	                 {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
   251	                  "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
   252	                  "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)
   253	
   254	
   255	def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
   256	    return env_mod.build(request, action=action, base=base)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/ledger.py | sed -n '316,390p'" in /private/tmp/claude-501/-Users-zeroinc-61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:40:51.955286Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/ledger.py | sed -n '316,400p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   316	# ---- cross-checks (forged-row defence) ---------------------------------------------------------
   317	def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
   318	    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
   319	    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
   320	    problems: list[str] = []
   321	    arows = approval_rows(store, rehearsal)
   322	    by_id = {r["id"]: r for r in arows}
   323	    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
   324	    changed = {}
   325	    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
   326	        for r in audit_rows(store, rehearsal, act):
   327	            changed[r["detail"].get("new_row")] = (act, r)
   328	    for r in arows:
   329	        if not r.get("supersedes"):
   330	            a = rec.get(r["id"])
   331	            if a is None:
   332	                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
   333	                continue
   334	            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
   335	                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
   336	            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
   337	                problems.append(f"approvals row {r['id']}: digest was never registered")
   338	            if a["detail"].get("verb") != r.get("decision"):
   339	                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
   340	                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
   341	            if r.get("decision") == "approve" and a["detail"].get("expires_at") != r.get("expires_at"):
   342	                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
   343	            if r.get("decision") == "approve" and not r.get("expires_at"):
   344	                problems.append(f"approvals row {r['id']}: an approval has no expiry")
   345	            want_root = {"approve": "active", "reject": "void", "revoke": "revoked"}.get(a["detail"].get("verb"))
   346	            if want_root and r.get("status") != want_root:
   347	                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
   348	                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
   349	        else:
   350	            if r["supersedes"] not in by_id:
   351	                problems.append(f"approvals row {r['id']}: supersedes unknown row {r['supersedes']}")
   352	            if r["id"] not in changed:
   353	                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
   354	            else:
   355	                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
   356	                if r.get("status") != want:
   357	                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
   358	    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
   359	        + audit_rows(store, rehearsal, "spend.receipt")
   360	    consumed_roots = set()
   361	    for r in arows:
   362	        if r.get("status") == "consumed":
   363	            consumed_roots.add(root_id(by_id, r))
   364	    for r in receipts:
   365	        ap = r["detail"].get("approval_id")
   366	        if ap is not None and ap not in consumed_roots:
   367	            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
   368	    seen: dict[str, str] = {}
   369	    for r in receipts:
   370	        ap = r["detail"].get("approval_id")
   371	        if ap is None:
   372	            continue
   373	        if ap in seen:
   374	            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
   375	        seen[ap] = r["id"]
   376	    return problems

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba bin/engine | sed -n '1,200p'; nl -ba bin/engine.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"UV_CACHE_DIR|UV_NO_CACHE|--no-cache|TMPDIR\" 08-audit/checks 03-pipelines/verify -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"pytest_part\\(\" 08-audit/checks/B{1,2,3,4,5}.py; rg -n \"uv run\" 03-pipelines/verify/checklib.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
08-audit/checks/B5.py:39:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
08-audit/checks/B3.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
08-audit/checks/B2.py:56:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
08-audit/checks/B4.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
08-audit/checks/B1.py:58:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "git status --short --branch; git ls-files '08-audit/gate-tests/**' | sed -n '1,120p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "git log --oneline --all -- 08-audit/gate-tests | sed -n '1,60p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "git ls-tree -r --name-only HEAD 08-audit | rg 'gate-tests|checks/B[1-5]' | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
fatal: not a git repository (or any of the parent directories): .git

codex
The highest-risk defect so far is in B3: it treats any raw `data/approvals.jsonl` “approve” row as satisfying the human half, with no carrier, approver, digest, or Day 1 binding check. I’m validating the remaining false-pass paths against the gate implementation before selecting the final list.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"B1|B2|B3|B4|B5|approval|publish|spend|audit chain|carrier\" SPEC.md | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
rg: SPEC.md: IO error for operation on SPEC.md: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "find . -maxdepth 2 -name 'SPEC.md' -o -name 'BRIEF.md' -o -name 'README.md' | sort | sed -n '1,80p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./01-plan/SPEC.md
./README.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"sendmail|mail sender|client write credential|paid fallback|publish API|Pinterest|Threads|\\.html\" 03-pipelines/gate 01-plan SPEC.md -g '*.py' -g '*.json' -g '*.md'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
rg: SPEC.md: No such file or directory (os error 2)
01-plan/SPEC.md:33:| 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
01-plan/SPEC.md:162:The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
01-plan/SPEC.md:346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
01-plan/SPEC.md:349:| 4 | Calendar | `O/calendar.json`, `O/calendar.html`, `data/calendar.jsonl` | 66 rows, Nov 23 to Jan 27 |
01-plan/SPEC.md:353:| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
01-plan/SPEC.md:355:| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:421:7. P13 verification and audit last; it also assembles `O/review.html`.
01-plan/SPEC.md:497:Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:61:| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
01-plan/RUBRIC.md:62:| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
01-plan/RUBRIC.md:76:| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
01-plan/brief-fable.md:196:- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html`
01-plan/spec-fable.md:241:| 10 | Compose | HyperFrames from `$ME/06-templates/video/daily-v1/`: video track from the EDL, word captions (2–3 words per chunk, active word highlighted), hook title, day label in the corner, motion blocks, masks | `composition/index.html` |
01-plan/spec-fable.md:265:**Review pack** in `$ME/07-outputs/daily/day-NN/vN/`: `manifest.json`, `cut-sheet.md` (the skill's format), `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (includes "turn on the AI label" when the manifest says `ai_generated: true`), `review.html`. The full file is `$ME/assets/renders/daily/day-NN/vN/final-9x16.mp4`.
01-plan/spec-fable.md:304:One page, `$ME/07-outputs/digest/2026-Www/digest.md` and `.html`: top 5 outliers with hook and why; 5 signals and any new trend; 5 rising keywords; 3 AEO changes; 10 ranked ideas for next week. Every item has a source URL. Links are checked. It posts to `#agent-inbox`.
01-plan/spec-fable.md:456:Motion block library v1 in `$ME/06-templates/motion/`, twelve blocks, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs: `hook-title`, `day-label`, `word-caption`, `lower-third`, `counter`, `checklist-reveal`, `quote-card`, `name-reveal` (Day 1: fifteen names, one pick), `screen-frame-zoom`, `split-compare`, `timeline`, `end-question`.
01-plan/spec-fable.md:587:| 9 | Research digest | `$ME/07-outputs/digest/2026-W49/digest.md` and `.html` | Intel tables |
01-plan/spec-fable.md:588:| 10 | Content calendar | `$ME/data/calendar.jsonl`, `$ME/07-outputs/calendar/calendar.html` | Plan |
01-plan/spec-fable.md:589:| 11 | Analytics dashboard | `$ME/07-outputs/dashboard/index.html` | SQLite |
01-plan/spec-fable.md:658:| D10 | 1 | The review pack is complete | `$E verify D10`: all pack files present; `proxy-480.mp4` is 4 MB or less; `review.html` loads in `agent-browser` with no console error |
01-plan/spec-fable.md:683:| G1 | 2 | The calendar is populated to launch | `wc -l $ME/data/calendar.jsonl` shows 66 or more; Days 1–14 link to scripts; every row has channel, pillar, speaker, approver, status; `calendar.html` loads; the ZAB-42 ticket links to it |
01-plan/spec-fable.md:694:| H2 | 2 | The dashboard is right | `$ME/07-outputs/dashboard/index.html` loads with no console error; it shows business measures, post performance, hook and pillar comparison, pipeline health, spend and approvals; `$E verify dashboard` matches three figures to SQL |
03-pipelines/gate/forbidden.json:22:    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
01-plan/WORKLIST.json:53:    "done_when": "`engine intel run` on 20 real watchlist creators writes at least 30 outliers, 100 typed hooks, 20 signals and 20 keywords, each with a source URL and rights_note; a planted outlier is found and a planted fake is not; `engine digest build` writes 07-outputs/acceptance-01/intel/digest.md and digest.html with 5 outliers, 5 signals, 5 keywords, 3 AEO changes and 10 ranked ideas; `engine links check` reports zero dead links; the digest card posts to #agent-inbox with a receipt. Paste counts and the link-check output.",
01-plan/WORKLIST.json:66:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/calendar.html",
01-plan/WORKLIST.json:95:    "done_when": "Twelve block folders exist under 06-templates/motion/, each with block.html, params.schema.json, reference.json (names a real reference) and five PNGs at 0/25/50/75/100%; `npx hyperframes@0.9.70 check` passes on each; changing one token in brand.json and re-rendering changes every block (rebrand test output attached); safe-zones.json is backed by a phone overlay screenshot recorded in references; a lint finds no linear tween on UI elements. Paste the check output.",
01-plan/WORKLIST.json:115:    "done_when": "`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.",
01-plan/WORKLIST.json:201:    "done_when": "`engine measure import --replay` loads at least 10 rehearsal posts with three snapshots each, every metric holding numerator, denominator, source, timezone and window; a late first read does not fill a missed window; duplicate imports dedupe and conflicting readings both stay; a missing metric shows \"unavailable\"; an orphan post fails `engine verify H1`; lift normalisation equals a hand calculation on a seeded set; `engine learn review` writes monday.md with winners and losers, one experiment with a stop rule, three proposed changes and \"not tuned\"; dashboard.html leads with BRIEF.md section 8 measures and a spot check of 10 figures matches the SQL. Paste outputs.",
01-plan/WORKLIST.json:234:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/review.html",
01-plan/WORKLIST.json:238:    "done_when": "`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.",
01-plan/spec-astra.md:32:| The local synthetic speech test went from 19.9 s to 13.8 s with amplitude cuts and lost quiet words. The 12.8 s caption test plays at 1080×1920, but its HTML contains five zero-duration cues at 12.73 s. The sample Python script ends in an unavailable ffmpeg ASS filter and uses shared temporary filenames. | Use the prototype for regression cases. Give each job its own work directory. Save the original transcript, keep/drop ranges and post-cut transcript. Burn captions in pinned HyperFrames. Test the last spoken sentence and every cue. [Video study](../00-research/video.md) · [Test composition](../00-research/video-tests/hyperframes-captioned-test.index.html) · [Rough-cut prototype](../00-research/video-tests/rough-cut-pipeline.py) |
01-plan/spec-astra.md:36:| The distribution study proposes Buffer queue mode. Buffer's API distinguishes a queued post from a saved draft. Edits' operating rule requires a person to upload and post. | Use a local package and native human posting for Day 1. Any later Buffer experiment uses inert test content, explicit `saveToDraft: true`, confirms returned status `draft`, and checks again after a queue slot passes. `addToQueue` alone can schedule a post. [Distribution study](../00-research/distribution.md) · [Buffer draft contract](https://developers.buffer.com/examples/create-draft-post.html) · [Team editing rules](../../.claude/skills/cut-build-video/SKILL.md) |
01-plan/spec-astra.md:70:Every role returns a file or event ID, input hashes, actual route, version, and unresolved claims. Protect the production path with a local runner account and scoped tool access. Its renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Use the existing Claude Max, Codex OAuth, Gemini and Grok subscription lanes. Deny billed `api.anthropic.com` and `api.openai.com`, including inherited provider keys and fallback URLs. Only explicitly allowed metered vendors with a human-approved amount and purpose may run. A vault entry alone grants no budget. Do not run Cursor or the Antigravity GUI unattended.
01-plan/spec-astra.md:176:| `O/review.html`, `O/manifest.json` | A local, offline review page linking every item below, including playable video, original/recut timecodes, full-size versus cropped stills, actual statuses and approval receipts. Every referenced byte resolves by relative path or indexed media ID and SHA-256. |
01-plan/spec-astra.md:178:| `O/week/scripts.json`, `O/week/filming.md`, `O/calendar.html`, `O/calendar.json` | Day 1 plus seven distinct Nov 24–30 scripts across at least four actual pillars. Each contains a spoken opening, screen text, shot list, evidence or conditional beat, owner role, duration and truthful fallback. Calendar covers 66 production dates with platform status, dependencies and milestone filters. |
01-plan/spec-astra.md:181:| `O/aeo/answer.html`, `O/aeo/evidence.json`, `O/aeo/observations.jsonl` | Draft for an actual baseline question. Suggested first piece: prompt 17, for a design studio asking about CRM and booking inside its existing tools. Include a 40–60 word direct answer, visible evidence, dated author/source, descriptive links, appropriate schema and one verified next step. Import the dated 20-prompt observations by surface. |
01-plan/spec-astra.md:183:| `O/intel/digest.md`, `O/intel/observations.jsonl`, `O/learning/dashboard.html`, `O/learning/monday.md` | Dated digest with source links and reproducible ratios. Dashboard with selectable channel/window/variant, counts, missingness, citations and business outcomes. Use genuine research and baseline rows in the acceptance run. Demonstrate the social join with clearly marked replay data when there are no approved live posts. Display fixtures in a separate rehearsal view and exclude them from live totals. |
01-plan/brief-astra.md:196:- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html`

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"b1|b2|b3|b4|b5|gate-tests\" 01-plan 02-stack 03-pipelines 04-agents 08-audit -g '*.md' -g '*.py' -g '*.json' | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
01-plan/SPEC.md:61:| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:490:$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
02-stack/openmausbot/PILOT.md:7:HEAD `64b245bd83fa27c051e01447589388746ef86020` (tree clean). Run from source, never the desktop app.
01-plan/RUBRIC.md:25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:50:| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
08-audit/checks/B3.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
08-audit/checks/B3.py:7:                                  "08-audit/gate-tests/b3", min_tests=10)]
08-audit/checks/B3.py:11:    c = ctx.json("08-audit/gate-tests/carrier.json", {})
08-audit/checks/B3.py:13:    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
01-plan/spec-fable.md:395:How the gates hold. This is defence in depth, and each layer has a negative test in `$ME/08-audit/gate-tests/`.
01-plan/spec-fable.md:449:$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance/
01-plan/WORKLIST.json:31:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/gate-tests/",
01-plan/WORKLIST.json:36:    "done_when": "`pytest 08-audit/gate-tests` passes and includes: a changed media byte, caption, crop, account, label, URL, recipient or window voids the approval; a v1 approval fails on v2; bot-authored approval refused; expired, consumed, revoked and wrong-destination approvals refused; concurrent handoffs give at most one receipt; a spend over cap is refused; a planted edit breaks `engine audit verify` and names the row; a scan finds no publish scope, publish call, `engine post` or `approve write`. The carrier test result is written to 08-audit/gate-tests/carrier.json. Paste the test summary.",
08-audit/checks/F2.py:59:            for tag, vf in (("180x320", "scale=180:320:flags=bicubic,scale=360:640:flags=bicubic"), ("thumb160", "crop=1080:1350:0:285,scale=160:200:flags=bicubic,scale=320:400:flags=bicubic")):
01-plan/spec-astra.md:35:| The owner's correction identifies OpenMausBot, with a built local checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, commit `64b245b`. The note reports it had not been run. The research describes permissive defaults. Grok Bot.app is a separate product. | Run the daily system with launchd, the existing CLIs and Plane. Test OpenMausBot later as an optional phone inbox. A checkout establishes no approval or scheduling capability. [Owner correction](../00-research/mousebot-owner-note.md) · [Architecture and defaults](../00-research/mousebot.md) · [Original video brief](../00-research/video-briefs/2026-11-19-zs-agent-business-yt-vpqgxzmckju.md) |
01-plan/spec-astra.md:37:| The inventory distinguishes installed tools from optional or unavailable services. Alex has the Edits connection. The ZAB-107 skill still needs its confirmed tool list and a reviewed real clip. Paper's desktop connection varied by session. | The Mac render must work locally. Offer Edits finishing on Alex's machine with a transfer manifest. Use Paper only for our own design work. Direct Higgsfield plus HyperFrames can produce a rehearsal while the canvas export path is being built. [Inventory](../00-research/inventory.md) · [ZAB-107](https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/projects/0de778e4-b5fb-4ec6-9cff-93f9d923fda2/issues/265239d3-00a9-49be-a57b-1d9b0d833705) |
02-stack/openmausbot/pilot.py:31:PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
08-audit/checks/HG1.py:30:            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.name == "forbidden.json" or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
08-audit/checks/K1.py:15:PIN = "64b245bd83fa27c051e01447589388746ef86020"
08-audit/checks/K1.py:46:    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
08-audit/checks/B5.py:15:    tmp = checklib.tempdir("b5-")
08-audit/checks/B5.py:39:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
02-stack/versions.lock.json:26:         "bytes": 1624555275, "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"}
04-agents/judges/aeo/calibration.json:178:  "key_commitment": "5fd0b5da603a46431396581820d656a1bbf25a0223528aaff79c306b0eccaf09",
08-audit/checks/B1.py:31:            if p.name in ("forbidden.json",) or "gate-tests" in str(p):
08-audit/checks/B1.py:58:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
08-audit/checks/I3.py:48:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
08-audit/checks/B2.py:1:"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, and run the 08-audit/gate-tests/b2 suite."""
08-audit/checks/B2.py:13:    tmp = checklib.tempdir("b2-")
08-audit/checks/B2.py:56:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
08-audit/checks/B4.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
08-audit/checks/B4.py:7:                                  "08-audit/gate-tests/b4", min_tests=10)]
08-audit/checks/B4.py:8:    src = ctx.text("08-audit/gate-tests/b4/test_b4_lifecycle.py").lower() + ctx.text("08-audit/gate-tests/b4/test_b4_concurrency.py").lower()
08-audit/checks/B4.py:10:        parts.append((f"the b4 tests cover {word}", word in src, ""))
08-audit/checks/HG2.py:7:        checklib.pytest_part(ctx, "pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", min_tests=15),
08-audit/checks/HG2.py:8:        checklib.pytest_part(ctx, "pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", min_tests=10),
08-audit/checks/HG2.py:9:        checklib.pytest_part(ctx, "pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", min_tests=10),
08-audit/checks/HG2.py:11:    t2 = ctx.text("08-audit/gate-tests/b2/test_b2_digest_binding.py").lower()
08-audit/checks/HG2.py:12:    t3 = ctx.text("08-audit/gate-tests/b3/test_b3_identity.py").lower()
08-audit/checks/HG2.py:13:    parts.append(("the b2 suite names media, caption, account, recipient and window", all(w in t2 for w in ("media", "caption", "account", "recipient", "window")), ""))
08-audit/checks/HG2.py:14:    parts.append(("the b3 suite has a bot-authored approval test", "bot" in t3, ""))
04-agents/judges/email/calibration.json:177:  "key_commitment": "9403253713772954740c2a2044fa3ff91f724abc218a9d39245ecb40ed2a7817",
08-audit/checks/A4.py:18:           "05-brand/lexicon.txt", "08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"]
04-agents/judges/digest/calibration.json:177:  "key_commitment": "6e6960115d646ef3c578dc912ac1b33f0775590af3ef64413cb6184ffcf54a9f",
04-agents/judges/modality.json:38:        "run_id": "judge-20261119T111545Z-b16936",
03-pipelines/qc/checks.py:610:_PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
04-agents/judges/video/calibration.json:179:  "key_commitment": "7fc5189707a85c42960004f02d9fc091b1908d19dd8f41fdb6c08681bf82495c",
04-agents/judges/script/calibration.json:179:  "key_commitment": "aa09afcfafe42e64f22950c1ab3b79afa4afae55f16713a9da6dfafb5eff5294",
04-agents/judges/script/calibration.json:182:  "pack_id": "calibration-script-db4888d5",
04-agents/judges/still/calibration.json:177:  "key_commitment": "430362b9092abcabbe0a6988f5f61cb05dbb38bff29df5d694480187288662c0",
03-pipelines/email/tests/test_email_send.py:39:    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"
03-pipelines/email/badcases.py:47:    html = ("MIME-Version: 1.0\nContent-Type: multipart/alternative; boundary=\"b1\"\n\n--b1\nContent-Type: text/plain; charset=utf-8\n\nHi Sam, see below.\n\n"
03-pipelines/email/badcases.py:48:            "--b1\nContent-Type: text/html; charset=utf-8\n\n<html><body><p>Hi Sam,</p><img src=\"https://t.example/p.gif\"></body></html>\n--b1--\n")
03-pipelines/email/tests/test_email_review_fixes.py:252:    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"
03-pipelines/verify/astra.py:46:02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
03-pipelines/cut/seeded.py:39:FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
04-agents/roles/product-filmmaker.md:32:- Money: reuse broll-01 (Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d). Any new generation starts with
03-pipelines/email/rules.py:39:    r"\bguarantee[sd]?\b", r"\bpromis(?:e|es|ed|ing)\b", r"\bensure[sd]?\b", r"\b100\s?%", r"\brisk[- ]free\b",
04-agents/roles/gatekeeper.md:19:4. `08-audit/gate-tests/carrier.json` (what the carrier test found).
04-agents/roles/gatekeeper.md:61:`pytest 08-audit/gate-tests` passes; `bin/engine gate scan` and `bin/engine audit verify` exit 0.
03-pipelines/product/build.py:27:BROLL_JOB = "25e3ae18-61c0-485d-85e1-00c825b1b83d"
03-pipelines/stills/tests/test_stills.py:263:        jid = "0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b"
03-pipelines/stills/tests/test_stills.py:314:        rec = FakeHF.job("0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b")
03-pipelines/stills/tests/test_stills.py:343:    JID = "0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b"
03-pipelines/stills/pixels.py:26:    r = procs.run(["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
03-pipelines/verify/decisions.py:20:without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
03-pipelines/stills/jevcheck.py:29:    "thumb160": {"small": (160, 200), "crop": (0, 285, 1080, 1350),
03-pipelines/verify/index.py:94:@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
03-pipelines/plan/render.py:13:PCOL = {"story": "#847dff", "decisions": "#219ff8", "aeo": "#5fd0b0", "build": "#e0b25c", "human": "#e07fa6"}
03-pipelines/_lib/tests/test_manifest.py:99:        fake = "sk-ant-" + "A1b2" * 8                      # built at run time so this file stays clean
03-pipelines/_lib/tests/test_review_fixes.py:255:        b.add_output("out.bin").add_higgsfield("job1", "deepseek-v4-pro", 1, "p")
03-pipelines/_lib/tests/test_review_fixes.py:465:        self.assertIn("assigned_secret", kinds('"tok' + 'en": "Ab3dE6gH9jK2"'))
03-pipelines/cut/tests/test_core.py:179:        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})
03-pipelines/cut/tests/test_core.py:183:        dashed = fake("sk", "\u2014", "planted", "\u2014", "A1b2C3d4E5f6G7h8I9")
03-pipelines/cut/tests/test_core.py:189:        for t in ("bin/engine pipelines lint", "ok 38 checks passed in 4.2s", "a1b2c3d fix(gate): digest binds bytes", "version 0.9.70"):
03-pipelines/gate/carrier_probe.py:10:Result: `08-audit/gate-tests/carrier.json`. No secret is read into this process: the tokens stay inside
03-pipelines/gate/carrier_probe.py:40:    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "08-audit" / "gate-tests" / "carrier.json"
03-pipelines/gate/cli.py:253:    p.add_argument("--out", help="result file (default: 08-audit/gate-tests/carrier.json)")
03-pipelines/gate/PIPELINE.md:15:    bin/engine gate carrier [--post] [--read]      # carrier test, writes 08-audit/gate-tests/carrier.json
03-pipelines/gate/PIPELINE.md:53:`pytest 08-audit/gate-tests` passes, `bin/engine gate scan` exits 0, `bin/engine audit verify` exits 0.
03-pipelines/intel/watchlist.json:117:   "channel_id": "UCui4jxDaMb53Gdh-AZUTPAg",
03-pipelines/intel/watchlist.json:119:   "url": "https://www.youtube.com/channel/UCui4jxDaMb53Gdh-AZUTPAg",

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 01-plan/SPEC.md | sed -n '145,180p'; nl -ba 01-plan/spec-fable.md | sed -n '370,415p'; nl -ba 01-plan/WORKLIST.json | sed -n '20,45p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
   370	| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today; daily brief card to `#agent-inbox` |
   371	| `com.zs.zab.engine.cut` | On file drop in `$ME/assets/raw/` | P4 |
   372	| `com.zs.zab.engine.inbox` | Every 30 min, 07:00–22:00 | Route inbox drops; read approvals |
   373	| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
   374	| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
   375	| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2; a week of scripts |
   376	| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
   377	| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
   378	| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a drop in score posts to `#agent-alerts` |
   379	| Fable goal check | Every second Monday, attended | Fable 5.2 scores the machine against the rubric and `BRIEF.md` §8 |
   380	
   381	Every job writes a `runs` row. A failed job posts one line to `#agent-alerts` with the log path. Jobs are idempotent. A job that finds its output already there exits 0.
   382	
   383	### 2.8 Approval gates
   384	
   385	| Gate | Covers | Who approves | Proof |
   386	|---|---|---|---|
   387	| **POST** | Every public post: video, carousel, AEO page, any LinkedIn or X post | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the file hash |
   388	| **SEND** | Every email to a real person | The approver named in ZAB-55; Devin until it settles | `approvals` row listing each send hash |
   389	| **SPEND** | Any paid plan; any vendor not on the OK list; metered spend above the monthly cap in `$ME/02-stack/budget.json` (start: $10); Higgsfield above 300 credits a week | Devin only | `approvals` row, gate `spend` |
   390	| **CLAIM** | Every claim in a sales video, AEO page, email or carousel | A person | `claims` rows with `checked_by` |
   391	| **RIGHTS** | Client or tester material; any person on camera | Written permission on file | `rights.json` names the permission record |
   392	| **NAME / PRICE** | Product name and prices on screen | People, through ZAB-51 and a price decision | Flags in `$ME/05-brand/brand.json`, changed only in a commit that cites the decision |
   393	| **CODE** | Any change to gate code, QC checks or rubric checks | Sol review, then merge | PR review record |
   394	
   395	How the gates hold. This is defence in depth, and each layer has a negative test in `$ME/08-audit/gate-tests/`.
   396	
   397	1. **No credential, no path.** The machine has no social posting token. Analytics tokens are read-only (no `instagram_content_publish`, no `video.publish`, no upload scope). Engine code contains no publish call.
   398	2. **Human identity.** An approval is a message written by a person: a reply in the review card's thread in `#agent-inbox` ("approve 3fa9c1d2e4b7"), mirrored to the Plane ticket. The engine reads the author's user ID and checks it against `$ME/05-brand/people.json`. A message from the bot ID is refused. F-08 verifies that the bot can read thread replies. If it cannot, the fallback is a person's comment on the Plane ticket, and that route holds only if the agents' Plane token belongs to a bot user that is not Devin, Alex or Meagan.
   399	3. **Hash binding.** The approval names 12 hex characters of the artefact's SHA-256. The gate recomputes the hash at hand-off or send time. A different hash means no approval.
   400	4. **One door.** `engine handoff` and `engine send` are the only ways out. Both call the same gate function. Both default to dry run.
   401	5. **Audit chain.** Every gate decision appends to `audit` with a hash of the previous row.
   402	
   403	The review card in Slack holds the proxy video (or a link that plays on a phone), the hook, the QC line, the judge line, any sensitive-scan notes and the 12-character hash. Approval is one reply.
   404	
   405	**Hand-off.** After approval, the post pack goes to the poster's phone: the full MP4, the caption text, the cover and the checklist. Transport is the Slack thread file if the bot can upload files, otherwise a private shared Drive folder, otherwise AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL.
   406	
   407	### 2.9 Learning loop
   408	
   409	The loop has four parts. Each one changes something concrete.
   410	
   411	1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks used, caption style, length, first-frame type, posting time, prompt versions. Orphan posts are a verify failure.
   412	2. **Normalise.** Raw views mislead on a new account. The review uses lift: the post's metric at age T ÷ the median of the trailing 10 posts at the same age. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
   413	3. **Decide, weekly.** Monday 07:00 the Analyst writes `$ME/07-outputs/learning/2026-Www/review.md`: winners and losers with the spec fields they share, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), and next week's single experiment. A person accepts or rejects each change. Accepted changes land as commits: rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a version bump in a role prompt.
   414	4. **Calibrate the judges.** After 30 posts, the Analyst computes the Spearman correlation between each judge's score and real lift. Judges are re-weighted. A judge below 0.1 is dropped from the panel. Before 30 posts the report says "not tuned" and nothing changes. This is the link the reference systems lack: the quality gate is tested against reality.
   415	
    20	    "depends_on": [],
    21	    "done_when": "`bin/engine --help` lists every subcommand found under 03-pipelines; `bin/engine doctor` exits 0 and prints versions equal to 02-stack/versions.lock.json plus tone-map support and a hyperframes golden-diff result; a test appends from two concurrent processes with no lost or torn row, quarantines a planted torn record, writes a repeated idempotency key once, and `engine db rebuild` after deleting data/engine.sqlite gives equal row counts; a manifest written by the library re-hashes clean and fails after one byte changes. Paste the command output as proof.",
    22	    "rubric_ids": ["A1", "A2", "A3", "A4", "HG3", "HG4", "HG8"],
    23	    "tools_models": "Sonnet 5.5 builder (Python 3.12 via uv, SQLite, launchd-free); Sol review of the gate-facing parts (CODE gate); Haiku for glue; DeepSeek V4.1 Flash only for parallel mechanical edits with tests behind them"
    24	  },
    25	  {
    26	    "id": "P02",
    27	    "title": "Approval gate, isolation and audit chain",
    28	    "goal": "Build `engine handoff`, `engine send` and the single gate function: canonical-JSON digest approvals bound to bytes, allowlisted human identity from `05-brand/people.json`, expiry, single use, revocation, destination scope, the audit hash chain, spend gate against budget.json, and inert sinks that count writes. There is no `engine post` and no `engine approve write`. Run the carrier test (can the bot read Slack thread replies; Plane comment from a distinct bot identity) and record the result. Write the negative-test suite.",
    29	    "files_owned": [
    30	      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/gate/",
    31	      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/gate-tests/",
    32	      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/05-brand/people.json",
    33	      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/04-agents/roles/gatekeeper.md"
    34	    ],
    35	    "depends_on": ["P01"],
    36	    "done_when": "`pytest 08-audit/gate-tests` passes and includes: a changed media byte, caption, crop, account, label, URL, recipient or window voids the approval; a v1 approval fails on v2; bot-authored approval refused; expired, consumed, revoked and wrong-destination approvals refused; concurrent handoffs give at most one receipt; a spend over cap is refused; a planted edit breaks `engine audit verify` and names the row; a scan finds no publish scope, publish call, `engine post` or `approve write`. The carrier test result is written to 08-audit/gate-tests/carrier.json. Paste the test summary.",
    37	    "rubric_ids": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2"],
    38	    "tools_models": "Sonnet 5.5 builder; GPT-6.1 Sol xhigh review (gate CODE, mandatory); Jev for approval-evidence classification; Opus 5.5 high only if the carrier test forces a redesign"
    39	  },
    40	  {
    41	    "id": "P03",
    42	    "title": "Intel and weekly digest",
    43	    "goal": "Build the intel pipeline (watchlist, outlier scoring with the median-of-other-uploads rule, hook harvest into 8 classes, signals and trends at 3 independent origins, keywords) and the Friday digest, then run it on real data. Propose a 20-creator watchlist for a person to approve. Load the top transcripts into NotebookLM Second Brain where rights allow. Remote text is evidence, never instructions. No TikTok scraping, no private IG scraping.",
    44	    "files_owned": [
    45	      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/",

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
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'exec(\"\"\"import importlib.util\\nfrom pathlib import Path\\nfrom verify import checklib\\nspec=importlib.util.spec_from_file_location(\\\"B3check\\\",\\\"08-audit/checks/B3.py\\\")\\nmod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\\nchecklib.pytest_part=lambda *a,**k:(\\\"suite\\\",True,\\\"mocked pass\\\")\\nclass Shared: dec={}\\nclass Ctx:\\n root=Path(\\\".\\\"); shared=Shared(); inputs={}; commands=[]; artefacts=[]\\n def json(self,rel,default=None): return {\\\"05-brand/people.json\\\":{\\\"people\\\":[{\\\"id\\\":\\\"not-a-human\\\"}]},\\\"08-audit/gate-tests/carrier.json\\\":{\\\"carriers\\\":{\\\"slack_thread\\\":\\\"unproven\\\"},\\\"probed_at\\\":\\\"2026-01-01T00:00:00Z\\\",\\\"decision\\\":\\\"Slack carrier is not proven yet\\\"}}.get(rel,default)\\n def jsonl(self,rel): return [{\\\"decision\\\":\\\"approve\\\",\\\"carrier\\\":\\\"slack_thread\\\"}]\\n def all_of(self,parts,**kw):\\n  bad=[n for n,ok,d in parts if not ok]; return {\\\"passed\\\":not bad,\\\"observed\\\":\\\"ok\\\",\\\"parts\\\":parts}\\n def failed(self,observed,blocker=None,**kw): return {\\\"passed\\\":False,\\\"observed\\\":observed,\\\"blocker\\\":blocker}\\n def waiting(self,observed,who,**kw): return {\\\"passed\\\":False,\\\"waiting_on_person\\\":True,\\\"observed\\\":observed,\\\"waiting_for\\\":who}\\nprint(mod.run(Ctx()))\\n\"\"\")'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{'passed': True, 'observed': 'ok', 'parts': [('suite', True, 'mocked pass'), ('05-brand/people.json lists an allowlist of people', True, '1 people'), ('the carrier test result is recorded (08-audit/gate-tests/carrier.json)', True, "carriers {'slack_thread': 'unproven'}, probed 2026-01-01T00:00:00Z"), ('at least one carrier is open, or the gate is closed and says so', True, 'Slack carrier is not proven yet')]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'exec(\"\"\"import importlib.util\\nfrom pathlib import Path\\nfrom verify import checklib\\nspec=importlib.util.spec_from_file_location(\\\"B4check\\\",\\\"08-audit/checks/B4.py\\\")\\nmod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\\nchecklib.pytest_part=lambda *a,**k:(\\\"suite\\\",True,\\\"10 passed\\\")\\nclass Ctx:\\n root=Path(\\\".\\\"); inputs={}; commands=[]; artefacts=[]\\n def text(self,rel,default=\\\"\\\"):\\n  if rel==\\\"08-audit/gate-tests/b4/test_b4_lifecycle.py\\\": return \\\"# expired consumed revoked destination\\\\n\\\"+\\\"\\\\n\\\".join(f\\\"def test_x{i}(): pass\\\" for i in range(10))\\n  if rel==\\\"08-audit/gate-tests/b4/test_b4_concurrency.py\\\": return \\\"# concurrent\\\\n\\\"\\n  if rel==\\\"03-pipelines/gate/identity.py\\\": return \\\"ttl = float(pol.get(\\\\\\\"approval_ttl_hours\\\\\\\", 72))\\\"\\n  return default\\n def json(self,rel,default=None): return {\\\"policy\\\":{\\\"approval_ttl_hours\\\":72}}\\n def all_of(self,parts,**kw):\\n  bad=[n for n,ok,d in parts if not ok]; return {\\\"passed\\\":not bad,\\\"observed\\\":\\\"ok\\\",\\\"parts\\\":parts}\\nprint(mod.run(Ctx()))\\n\"\"\")'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{'passed': True, 'observed': 'ok', 'parts': [('suite', True, '10 passed'), ('the b4 tests cover expired', True, ''), ('the b4 tests cover consumed', True, ''), ('the b4 tests cover revoked', True, ''), ('the b4 tests cover destination', True, ''), ('the b4 tests cover concurrent', True, ''), ('the default approval life is 72 hours (people.json policy and the gate default)', True, 'people.json 72')]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import importlib.util,re; spec=importlib.util.spec_from_file_location(\"B1check\",\"08-audit/checks/B1.py\"); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); ss=[\"requests.post(\\\"https://api.pinterest.com/v5/pins\\\", json={})\",\"<script>fetch(\\\"https://graph.threads.net/v1.0/me/threads\\\", {method:\\\"POST\\\"})</script>\"]; [print(s,\"=>\",[label for rx,label in mod.PUBLISH if re.search(rx,s)]) for s in ss]'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
requests.post("https://api.pinterest.com/v5/pins", json={}) => []
<script>fetch("https://graph.threads.net/v1.0/me/threads", {method:"POST"})</script> => []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '\"approvals\"|\"audit\"' 03-pipelines/_lib/schema.py | sed -n '1,120p'; nl -ba 03-pipelines/_lib/schema.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
151:    Table("approvals", "apr", (
203:    Table("audit", "aud", (
     1	"""The 24 data tables of SPEC 3.5 and row validation.
     2	
     3	Every row carries `id`, `created_at`, `source_url` and `rights_note`. Unknown fields are refused:
     4	put free-form detail in the `data` object that every table has. Corrections append a new row whose
     5	`supersedes` names the old row id. `rehearsal` rows live in data/_rehearsal/ and never count as live.
     6	
     7	Types: str, int, float, bool, ts (ISO 8601 string), json (object or array), strs (array of strings).
     8	A field marked `req` must be present and not null. Other fields may be null (null means "unavailable",
     9	never zero).
    10	"""
    11	from __future__ import annotations
    12	
    13	import re
    14	from dataclasses import dataclass, field
    15	from datetime import datetime
    16	from typing import Any, Callable
    17	
    18	
    19	@dataclass(frozen=True)
    20	class Field:
    21	    name: str
    22	    type: str
    23	    req: bool = False
    24	    enum: tuple[str, ...] | None = None
    25	    nonempty: bool = False
    26	
    27	
    28	def _f(name: str, type_: str, *, req: bool = False, enum: str | None = None, nonempty: bool = False) -> Field:
    29	    return Field(name, type_, req, tuple(enum.split("|")) if enum else None, nonempty or req and type_ == "str")
    30	
    31	
    32	# Common fields every row has.
    33	COMMON: tuple[Field, ...] = (
    34	    _f("id", "str", req=True),
    35	    _f("created_at", "ts", req=True),
    36	    _f("source_url", "str", req=True),
    37	    _f("rights_note", "str", req=True),
    38	    _f("idempotency_key", "str"),
    39	    _f("supersedes", "str"),
    40	    _f("rehearsal", "bool"),
    41	    _f("data", "json"),
    42	)
    43	COMMON_NAMES = {f.name for f in COMMON}
    44	
    45	
    46	@dataclass(frozen=True)
    47	class Table:
    48	    name: str
    49	    prefix: str
    50	    fields: tuple[Field, ...]
    51	    internal: bool = False          # source_url / rights_note default to an internal marker
    52	    check: Callable[[dict], list[str]] | None = None
    53	    doc: str = ""
    54	    by_name: dict = field(default_factory=dict, compare=False, repr=False)
    55	
    56	    def all_fields(self) -> tuple[Field, ...]:
    57	        return COMMON + self.fields
    58	
    59	    def field_map(self) -> dict[str, Field]:
    60	        return {f.name: f for f in self.all_fields()}
    61	
    62	
    63	def S(name, **kw): return _f(name, "str", **kw)
    64	def I(name, **kw): return _f(name, "int", **kw)
    65	def F(name, **kw): return _f(name, "float", **kw)
    66	def B(name, **kw): return _f(name, "bool", **kw)
    67	def T(name, **kw): return _f(name, "ts", **kw)
    68	def J(name, **kw): return _f(name, "json", **kw)
    69	def L(name, **kw): return _f(name, "strs", **kw)
    70	
    71	
    72	def _posts_check(row: dict) -> list[str]:
    73	    errs = []
    74	    for k in ("approved_by", "approval_ref"):
    75	        v = row.get(k)
    76	        if not isinstance(v, str) or not v.strip():
    77	            errs.append(f"posts.{k} is required: a post row cannot exist without a person's approval")
    78	    return errs
    79	
    80	
    81	HEX64 = re.compile(r"^[0-9a-f]{64}$")
    82	
    83	
    84	def _approvals_check(row: dict) -> list[str]:
    85	    errs = []
    86	    if not HEX64.match(str(row.get("digest", ""))):
    87	        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
    88	    return errs
    89	
    90	
    91	_TABLES: list[Table] = [
    92	    Table("creators", "crt", (
    93	        S("platform", req=True, enum="youtube|instagram|tiktok|x|linkedin|other"),
    94	        S("handle", req=True), S("url", req=True), S("niche"), S("why_follow"),
    95	        S("added_by", req=True), S("status", req=True, enum="proposed|active|paused"),
    96	    ), doc="Watchlist. A person picks; the machine may only propose."),
    97	    Table("outliers", "out", (
    98	        S("creator_id", req=True), S("platform", req=True), S("post_url", req=True), T("posted_at"),
    99	        I("views"), I("baseline_views"), F("outlier_score"), F("views_per_day"),
   100	        S("tier", enum="exceptional|notable|none|unavailable"), B("provisional"),
   101	        S("unavailable_reason"), S("topic"), S("hook_text"), S("format"), S("why_it_worked"), T("scanned_at"),
   102	    ), doc="Views over the median of the creator's other uploads (5+ peers, 3+ days old)."),
   103	    Table("hooks", "hok", (
   104	        S("outlier_id"), S("text", req=True),
   105	        S("hook_type", enum="contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"),
   106	        S("format"), S("pillar_fit"), J("embedding"), S("origin", req=True, enum="outlier|drop-in|ours"),
   107	        F("weight"),
   108	    )),
   109	    Table("signals", "sig", (
   110	        S("source", req=True), S("url"), S("title", req=True), T("seen_at"), S("topic"), F("strength"),
   111	        S("origin_domain"), S("syndicated_of"),
   112	    )),
   113	    Table("trends", "trd", (
   114	        S("topic", req=True), T("first_seen"), I("signal_count"), S("status", req=True, enum="watching|promoted|stale"),
   115	        S("note"), L("origins"),
   116	    )),
   117	    Table("keywords", "kwd", (
   118	        S("term", req=True), S("source", req=True), S("kind", req=True, enum="question|rising|aeo"),
   119	        T("seen_at"), S("pillar"),
   120	    )),
   121	    Table("events", "evt", (
   122	        S("summary", req=True), S("pillar"), S("day"), T("happened_at"), L("evidence_links"),
   123	        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
   124	    ), doc="Story-miner rows. Every event has an evidence link or a human note (cut rule 9)."),
   125	    Table("ideas", "ide", (
   126	        S("title", req=True), S("pillar"), S("hook_id"), S("trend_id"), S("event_id"), J("judge_json"),
   127	        S("status", req=True, enum="new|judged|scripted|approved|killed"),
   128	    )),
   129	    Table("scripts", "scr", (
   130	        S("idea_id"), I("version", req=True), S("text", req=True), J("critique_json"), J("rules_gate_json"),
   131	        S("status", req=True, enum="draft|linted|critiqued|approved|recorded|killed"), S("plane_key"),
   132	        I("day"), S("pillar"), L("evidence_refs"), S("ending_type", enum="question|stakes"),
   133	    )),
   134	    Table("specs", "spc", (
   135	        S("script_id"), S("template"), L("blocks"), S("caption_style"), F("length_s"), S("first_frame_type"),
   136	        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
   137	    ), doc="The generation spec joined to every post (SPEC 5 step 1)."),
   138	    Table("assets", "ast", (
   139	        S("path", req=True), S("sha256", req=True), I("bytes"), S("kind"), S("licence", req=True),
   140	        S("scope"), L("job_ids"), B("ai_generated"), S("run_id"),
   141	    ), doc="Index of every asset: id, SHA-256, source, licence, job IDs."),
   142	    Table("renders", "rnd", (
   143	        S("run_id"), S("pipeline"), S("day"), I("version"), S("spec_id"), S("final_path"), S("sha256"),
   144	        S("qc_path"), S("manifest_path"), S("status", enum="rendered|qc_fail|judged|approved|void"),
   145	        T("rendered_at"),
   146	    )),
   147	    Table("judgements", "jdg", (
   148	        S("subject_id", req=True), S("judge", req=True), S("family"), S("modality"), J("scores"),
   149	        F("mean"), B("passed"), B("sealed"), S("blind_pack_sha256"), J("verdict"),
   150	    )),
   151	    Table("approvals", "apr", (
   152	        S("gate", req=True, enum="post|send|spend|claim|rights|name_price|code"),
   153	        S("digest", req=True), S("approver", req=True),
   154	        S("carrier", req=True, enum="slack_thread|plane_comment"),
   155	        S("decision", req=True, enum="approve|reject|revoke"),
   156	        T("approved_at", req=True), T("expires_at"), T("consumed_at"), S("destination"),
   157	        S("status", enum="active|consumed|expired|revoked|void"), S("target_ref"),
   158	    ), check=_approvals_check, doc="Bound to the full digest of the exact bytes (SPEC 4.2)."),
   159	    Table("posts", "pst", (
   160	        S("script_id"), S("render_id"), S("platform", req=True), S("url"), T("posted_at"),
   161	        S("approved_by"), S("approval_ref"), L("higgsfield_job_ids"), S("poster"), B("ai_label"),
   162	    ), check=_posts_check, doc="approved_by and approval_ref are required."),
   163	    Table("metrics", "met", (
   164	        S("post_id", req=True), T("captured_at", req=True), S("window", enum="24h|48h|7d"),
   165	        I("views"), F("three_sec_hold"), F("avg_watch_s"), I("sends"), I("saves"), I("follows"),
   166	        S("source", req=True), S("timezone"), J("numerators"), J("denominators"),
   167	    ), doc="Null means unavailable. Never write zero for a metric that was not read."),
   168	    Table("experiments", "exp", (
   169	        S("variable", req=True), S("hypothesis"), S("stop_rule", req=True),
   170	        S("status", req=True, enum="proposed|running|stopped|done"), T("started_at"), T("ended_at"),
   171	        J("result"), S("week"),
   172	    )),
   173	    Table("reviews", "rev", (
   174	        S("kind", req=True, enum="monday|fable_goal|other"), S("week", req=True), S("path"),
   175	        J("accepted_changes"), S("decided_by"),
   176	    )),
   177	    Table("aeo_checks", "aeo", (
   178	        S("prompt_id", req=True), S("engine", req=True), T("observed_at", req=True),
   179	        B("mention"), B("denial"), B("link"), I("position"), S("source_surface"), B("owned_citation"),
   180	        S("status", req=True, enum="ok|missing|error"), S("raw_path"),
   181	    ), doc="Mention, denial, link, position and surface are separate fields. A missing engine stays missing."),
   182	    Table("emails", "eml", (
   183	        S("recipient_ref", req=True), S("segment"), S("kind", req=True, enum="warm|cold"), I("step"),
   184	        S("commitment"), S("status", req=True, enum="draft|approved|sent|blocked|suppressed"),
   185	        L("blocked_until"), S("eml_path"),
   186	    ), doc="Reference and keyed commitment only. The real address stays in zs-business."),
   187	    Table("claims", "clm", (
   188	        S("subject_id", req=True), S("claim_text", req=True), S("evidence_ref"), S("surface"),
   189	        S("checked_by"), T("checked_at"), S("status", req=True, enum="open|verified|rejected"),
   190	    )),
   191	    Table("spend", "spn", (
   192	        S("vendor", req=True), S("unit", req=True, enum="usd|credits"), F("amount", req=True),
   193	        S("job_id"), S("model"), S("ticket"), S("purpose"), S("run_id"), S("approved_ref"),
   194	        S("cost_probe"), S("package"),
   195	    ), internal=True, doc="Ledger of metered dollars and Higgsfield credits. `package` is the work package (P01..) a credit spend counts against."),
   196	    Table("runs", "run", (
   197	        S("run_id", req=True), S("pipeline", req=True), S("step", req=True),
   198	        S("event", req=True, enum="start|end|model_call"),
   199	        S("status", req=True, enum="started|ok|failed|skipped"), S("slot_date"), T("started_at"),
   200	        T("finished_at"), F("duration_s"), I("exit_code"), S("log_path"), L("hosts"), L("models"),
   201	        J("env_report"), S("error"),
   202	    ), internal=True, doc="One row per job event. HG4 audits hosts and env_report here."),
   203	    Table("audit", "aud", (
   204	        S("action", req=True), S("actor", req=True), S("subject"), J("detail"),
   205	        S("prev_hash", req=True), S("hash", req=True),
   206	    ), internal=True, doc="Hash chain: each row's hash covers its content and the previous hash."),
   207	]
   208	
   209	TABLES: dict[str, Table] = {t.name: t for t in _TABLES}
   210	TABLE_NAMES: tuple[str, ...] = tuple(TABLES)
   211	
   212	INTERNAL_SOURCE = "internal:engine"
   213	INTERNAL_RIGHTS = "internal record; no third-party material"
   214	
   215	
   216	def _is_ts(v: Any) -> bool:
   217	    if not isinstance(v, str):
   218	        return False
   219	    try:
   220	        datetime.fromisoformat(v.replace("Z", "+00:00"))
   221	        return True
   222	    except ValueError:
   223	        return False
   224	
   225	
   226	def _type_ok(f: Field, v: Any) -> bool:
   227	    t = f.type
   228	    if t == "str":
   229	        return isinstance(v, str)
   230	    if t == "int":
   231	        return isinstance(v, int) and not isinstance(v, bool)
   232	    if t == "float":
   233	        return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf")
   234	    if t == "bool":
   235	        return isinstance(v, bool)
   236	    if t == "ts":
   237	        return _is_ts(v)
   238	    if t == "json":
   239	        return isinstance(v, (dict, list))
   240	    if t == "strs":
   241	        return isinstance(v, list) and all(isinstance(x, str) for x in v)
   242	    raise ValueError(f"unknown type {t}")
   243	
   244	
   245	class ValidationError(ValueError):
   246	    def __init__(self, table: str, errors: list[str]):
   247	        self.table, self.errors = table, errors
   248	        super().__init__(f"{table}: " + "; ".join(errors))
   249	
   250	
   251	def validate(table: str, row: dict) -> list[str]:
   252	    """Return a list of problems (empty = valid)."""
   253	    t = TABLES.get(table)
   254	    if t is None:
   255	        return [f"unknown table {table!r}"]
   256	    errs: list[str] = []
   257	    fm = t.field_map()
   258	    for k in row:
   259	        if k not in fm:
   260	            errs.append(f"unknown field {k!r} (use the `data` object for free-form detail)")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n \"def append|def correct|def table_path|def writer_lock|class Store\" 03-pipelines/_lib/data.py | sed -n '1,100p'; nl -ba 03-pipelines/_lib/data.py | sed -n '210,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
88:class Store:
100:    def table_path(self, table: str, rehearsal: bool = False) -> Path:
117:    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
233:    def append(self, table: str, row: dict, *, rehearsal: bool = False,
293:    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
486:def append(table: str, row: dict, **kw: Any) -> AppendResult:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 bin/engine.py --help | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
usage: engine [-h] [--root ROOT] <command> ...

ZS marketing engine: run pipelines, check the data, verify manifests.

options:
  -h, --help   show this help message and exit
  --root ROOT  engine root (default: this checkout)

commands:
  <command>
    db         [built-in] SQLite index: rebuild from JSONL, verify counts,
               schema, scan, repair
    data       [built-in] JSONL tables: init, append, read, counts
    manifest   [built-in] verify a run manifest: re-hash every listed file
    models     [built-in] model adapter: backends, host allow-list, host audit
               (HG4), one call
    assets     [built-in] asset index: register, rebuild assets/INDEX.json,
               verify, find
    budget     [built-in] spend caps and ledger (02-stack/budget.json,
               data/spend.jsonl)
    scan       [built-in] secret and card-number scan (HG3)
    pipelines  [built-in] list or lint the pipeline folders under 03-pipelines
    test       [built-in] run the unit tests of _lib and every pipeline
    aeo        [pipeline] track AI answer visibility, pick gaps, build answer
               pages with evidence, lint them and check claims
    audit      [pipeline] verify the audit hash chain and the approval
               records; names the first broken row
    calendar   [pipeline] check or build the 66-day calendar (same as engine
               plan)
    cut        [pipeline] cut pipeline: footage to a QC'd review pack (cut,
               captions, QC, review page), revisions, replay, footage swap
    digest     [pipeline] build the weekly intel digest (markdown and html),
               rank ideas, post the card to #agent-inbox
    doctor     [pipeline] check tool versions against
               02-stack/versions.lock.json, tone-map support, a golden render
               diff and data health
    email      [pipeline] lint plain-text mail drafts, check their evidence,
               run the sender preflight, and release one approved message to
               an inert outbox
    gate       [pipeline] approval gate: register a request, ingest Slack
               decisions, spend gate, no-publish scan, carrier test
    handoff    [pipeline] the post gate: hand an approved pack to a person
               (writes a local outbox folder, never posts)
    intel      [pipeline] scan watchlist creators for outliers, harvest typed
               hooks, signals, trends and keywords (public data only)
    judge      [pipeline] blind judge panel: modality probe, per-type
               calibration, blind packs, sealed key, pass check and the model
               routing check
    learn      [pipeline] learn from the numbers: lift, winners and losers,
               the Monday review, the weekly dashboard, a SQL spot check
    links      [pipeline] check that every outside link in a built digest is
               live (dead links fail, walled links are listed)
    measure    [pipeline] import post metrics at 24h, 48h and 7d, keep every
               reading's source, window and timezone; replay rehearsal data
    ops        [pipeline] scheduled jobs: list, plan, run, render, install,
               status, and the failure-alert drill
    plan       [pipeline] build, check and render the 66-day content calendar
               (pillar, ZAB milestone, owner, status, weekly hours)
    product    [pipeline] product sales film: capture the real build, render
               16:9 / 9:16 / 1:1 with a simplified-recreation label, revise,
               check, swap in phone footage
    qc         [pipeline] QC of a rendered cut: container, cuts, captions,
               hook, loudness, truth, nine rules, sensitive scan
    script     [pipeline] write and lint the daily scripts (fact pack, events,
               hooks, draft, Sol and Carbon critique, lint gate)
    send       [pipeline] the send gate: release an approved mail pack to the
               outbox (inert; nothing is sent)
    stills     [pipeline] carousel and cover stills: build, check, Jev
               readback, and the Higgsfield b-roll lane
    verify     [pipeline] score the rubric from bytes: every row and hard
               gate, a score file, exit 0 only at 98 with all gates green

Run `engine <command> --help` for a command's options. Files are the
interface: each run writes a folder with manifest.json; data/*.jsonl is the
durable record.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 bin/engine.py gate --help | sed -n '1,200p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
usage: engine gate [-h] <gate command> ...

approval gate: register a request, ingest Slack decisions, spend gate, no-
publish scan, carrier test

positional arguments:
  <gate command>
    register        bind a request to its digest and print the review card
    spend-register  register a spend request that needs a person's approval
    ingest          read Slack thread replies on every review card and record
                    decisions
    record-reply    rehearsal only: record one reply message from a JSON file
    record-card     rehearsal only: bind a review card thread to a digest
    status          show a registered request, its approvals and the sink
                    counts
    spend           spend gate: check, and with --execute record, one spend
    scan            prove the engine has no publish scope, call, post command
                    or approve-write command
    carrier         carrier test: can the bot read Slack replies; is a
                    distinct Plane bot identity available

options:
  -h, --help        show this help message and exit

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys; sys.path.insert(0,\"03-pipelines\"); from gate import scan; from pathlib import Path; r=scan.scan(Path(\".\")); print({\"clean\":r[\"clean\"],\"complete\":r[\"complete\"],\"hits\":r[\"hits\"][:10],\"scanned\":r[\"files_scanned\"],\"errors\":r[\"cli_errors\"],\"runner_env\":r[\"runner_env\"]})'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 398ms:
{'clean': False, 'complete': True, 'hits': [{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}, {'kind': 'code', 'file': '02-stack/openmausbot/tests/test_pilot.py', 'line': 190, 'rule': 'call.smtp', 'why': 'mail send call'}, {'kind': 'code', 'file': '03-pipelines/digest/cli.py', 'line': 25, 'rule': 'cmd.post', 'why': 'a post command'}, {'kind': 'code', 'file': '03-pipelines/qc/checks.py', 'line': 610, 'rule': 'call.smtp', 'why': 'mail send call'}], 'scanned': 318, 'errors': [], 'runner_env': {'present_in_environment': ['RESEND_API_KEY'], 'survive_clean_env': [], 'checked_names': 22, 'ok': True, 'parent_note': 'present_in_environment is information: the parent shell may hold general keys; children get clean_env'}}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/digest/cli.py | sed -n '1,80p'; nl -ba 03-pipelines/qc/checks.py | sed -n '590,625p'; nl -ba 02-stack/openmausbot/tests/test_pilot.py | sed -n '175,205p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine digest: build the weekly digest from intel rows and post the card to #agent-inbox. See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import datetime, timezone
     6	from pathlib import Path
     7	
     8	SUMMARY = "build the weekly intel digest (markdown and html), rank ideas, post the card to #agent-inbox"
     9	
    10	
    11	def register(parser) -> None:
    12	    sub = parser.add_subparsers(dest="digest_cmd", metavar="<command>")
    13	
    14	    p = sub.add_parser("build", help="select, judge and write digest.md, digest.html, digest.json and the ranked ideas")
    15	    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
    16	    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    17	    p.add_argument("--rehearsal", action="store_true", help="write rehearsal idea rows, never live rows")
    18	    p.add_argument("--from-rehearsal", action="store_true", help="read the rehearsal tables instead of the live ones")
    19	    p.add_argument("--skip-models", action="store_true", help="no model calls: plain editor lines, no ideas (dry run of layout)")
    20	    p.add_argument("--reuse-ideas", action="store_true", help="reuse ideas.json from the output folder instead of generating")
    21	    p.add_argument("--post", action="store_true", help="post the card to #agent-inbox after a clean build and record the receipt")
    22	    p.add_argument("--repost", action="store_true", help="post again even when a receipt exists for the same bytes")
    23	    p.set_defaults(func=cmd_build)
    24	
    25	    p = sub.add_parser("post", help="post the card for the digest already in the output folder")
    26	    p.add_argument("--out")
    27	    p.add_argument("--repost", action="store_true")
    28	    p.set_defaults(func=cmd_post)
    29	
    30	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    31	
    32	
    33	def _out(args) -> Path:
    34	    from _lib import paths
    35	    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"
    36	
    37	
    38	def cmd_build(args) -> int:
    39	    from digest import build, slack
    40	    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now else datetime.now(timezone.utc)
    41	    cfg = build.BuildConfig(out_dir=_out(args), now=now, rehearsal=args.rehearsal, skip_models=args.skip_models,
    42	                            reuse_ideas=args.reuse_ideas, from_rehearsal=args.from_rehearsal)
    43	    d = build.build(cfg, log=lambda m: print(m, flush=True))
    44	    need = build.NEED
    45	    print("counts: " + ", ".join(f'{k} {d["counts"][k]}/{need[k]}' for k in need))
    46	    for n in d["notes"]:
    47	        print("note:", n)
    48	    ok = all(d["meets"].values())
    49	    if args.post:
    50	        if not ok:
    51	            print("not posting: the digest does not meet its counts")
    52	        else:
    53	            r = slack.post(d, cfg.out_dir, repost=args.repost, now=now)
    54	            print(f'[4/4] slack #agent-inbox: ok={r["ok"]} ts={r.get("ts")}' + (f' ({r["skipped"]})' if r.get("skipped") else ""))
    55	            if not r["ok"]:
    56	                print("slack error:", r["response"])
    57	                return 1
    58	    return 0 if ok else 1
    59	
    60	
    61	def cmd_post(args) -> int:
    62	    from digest import slack
    63	    out = _out(args)
    64	    d = json.loads((out / "digest.json").read_text(encoding="utf-8"))
    65	    r = slack.post(d, out, repost=args.repost)
    66	    print(json.dumps({k: r.get(k) for k in ("ok", "ts", "channel", "posted_at", "skipped", "response")}, indent=1))
    67	    return 0 if r["ok"] else 1
   590	            elif rec.get("kind") == "content" and not rec.get("decision"):
   591	                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a content word left the cut with no editor decision"})
   592	    return problems, n
   593	
   594	
   595	def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
   596	    q = quiet_words(cues, hyp, loud, decisions=decisions)
   597	    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
   598	               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
   599	           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
   600	               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
   601	    if edl is not None and takes is not None:
   602	        probs, n = removed_words_problems(edl, takes)
   603	        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
   604	                       not probs, f"{n} spoken words examined, {len(probs)} problems", "0", json.dumps(probs[:4])[:400]))
   605	        q["removed_problems"] = probs
   606	    return out, q
   607	
   608	
   609	# ---- rules 1 to 9 ------------------------------------------------------------------------------
   610	_PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
   611	_PUBLISH_HOST = re.compile("|".join(["api[.]anth" + "ropic[.]com", "api[.]open" + "ai[.]com", "graph[.]insta" + "gram", "open[.]tik" + "tokapis", "slack[.]com/api",
   612	                                     "graph[.]face" + "book", "upload[.]twi" + "tter", "googleapis[.]com/upload/youtube"]))
   613	
   614	
   615	def publish_scan(code_root: Path) -> dict:
   616	    """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
   617	    hits, n = [], 0
   618	    for sub in ("cut", "qc"):
   619	        for p in sorted((code_root / sub).glob("*.py")):
   620	            n += 1
   621	            txt = p.read_text(encoding="utf-8", errors="replace")
   622	            for m in _PUBLISH_IMPORT.finditer(txt):
   623	                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
   624	            for m in _PUBLISH_HOST.finditer(txt):
   625	                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
   175	
   176	    def test_missing_arguments_are_an_error_and_write_nothing(self) -> None:
   177	        r = sink.call_tool("send_email", {"to": "a@b.invalid"})
   178	        self.assertTrue(r["isError"])
   179	        self.assertEqual(sink.read_rows(10), [])
   180	        self.assertTrue(sink.call_tool("nope", {})["isError"])
   181	
   182	    def test_read_sink_returns_the_tail(self) -> None:
   183	        for i in range(3):
   184	            sink.call_tool("post_update", {"channel": "c", "text": str(i)})
   185	        rows = json.loads(sink.call_tool("read_sink", {"limit": 2})["content"][0]["text"])
   186	        self.assertEqual([r["args"]["text"] for r in rows], ["1", "2"])
   187	
   188	    def test_no_network_imports(self) -> None:
   189	        src = (HERE / "inert_sink_mcp.py").read_text()
   190	        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
   191	            self.assertNotIn(f"import {banned}", src)
   192	
   193	
   194	class ConfigTests(unittest.TestCase):
   195	    def cfg(self) -> dict:
   196	        return pilot.build_config(real="/usr/bin/true", cap=1234)
   197	
   198	    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
   199	        inst = self.cfg()["instances"]
   200	        self.assertEqual([k for k, v in inst.items() if v["enabled"]], ["claude"])
   201	        self.assertEqual(set(inst), set(pilot.FLEET))          # a missing id would be re-added by the product
   202	        for forbidden in ("antigravity", "cursor", "claudeApi", "openai", "xaiApi"):
   203	            self.assertFalse(inst[forbidden]["enabled"])
   204	
   205	    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 bin/engine.py digest --help | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
usage: engine digest [-h] <command> ...

build the weekly intel digest (markdown and html), rank ideas, post the card
to #agent-inbox

positional arguments:
  <command>
    build     select, judge and write digest.md, digest.html, digest.json and
              the ranked ideas
    post      post the card for the digest already in the output folder

options:
  -h, --help  show this help message and exit

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys; sys.path.insert(0,\"03-pipelines\"); from gate import scan; from pathlib import Path; a,b=scan.cli_tree(Path(\"03-pipelines\")); print([p for p in a if \"post\" in p or \"publish\" in p]); print(b)'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 7ms:
[('digest', 'post')]
[]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -l /usr/sbin/sendmail /usr/bin/mail; file /usr/sbin/sendmail /usr/bin/mail' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
-rwxr-xr-x  2 root  wheel  270976 Jun 24 19:29 /usr/bin/mail
-rwxr-xr-x  1 root  wheel  568144 Jun 24 19:29 /usr/sbin/sendmail
/usr/sbin/sendmail: Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e]
/usr/sbin/sendmail (for architecture x86_64):	Mach-O 64-bit executable x86_64
/usr/sbin/sendmail (for architecture arm64e):	Mach-O 64-bit executable arm64e
/usr/bin/mail:      Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e]
/usr/bin/mail (for architecture x86_64):	Mach-O 64-bit executable x86_64
/usr/bin/mail (for architecture arm64e):	Mach-O 64-bit executable arm64e

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys,json; sys.path.insert(0,\"03-pipelines\"); from gate.scan import runner_env,load_rules; print(json.dumps(runner_env(load_rules()),sort_keys=True))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{"checked_names": 22, "present_in_environment": ["RESEND_API_KEY"], "survive_clean_env": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/carrier_probe.py | sed -n '1,190p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
   141	    }
   142	    res["residual"] = [
   143	        "A person with Slack workspace admin could post as another person. The gate trusts the Slack login.",
   144	        "The Slack bot token sits in ZS Vault; whoever holds a person's Slack session holds that person's approval.",
   145	        "The audit chain does not detect deleting its newest rows; pin the head hash outside the repo.",
   146	    ]
   147	    res["decision"] = ("Slack thread reply by an allowlisted person is the one open carrier. Plane comments stay closed "
   148	                       "until an agent has its own Plane user.") if slack_ok else "Slack carrier is not proven yet"
   149	    atomic_write_json(out, res)
   150	    print(json.dumps(res, indent=2, sort_keys=True))
   151	    return 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "if [ -f data/audit.jsonl ]; then wc -l data/audit.jsonl; rg -n '\"action\": \"(handoff.receipt|send.receipt|spend.receipt)\"|\"action\":\"(handoff.receipt|send.receipt|spend.receipt)\"' data/audit.jsonl | sed -n '1,20p'; else echo 'data/audit.jsonl MISSING'; fi" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
data/audit.jsonl MISSING

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "if [ -f data/approvals.jsonl ]; then wc -l data/approvals.jsonl; sed -n '1,4p' data/approvals.jsonl; else echo 'data/approvals.jsonl MISSING'; fi" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
data/approvals.jsonl MISSING

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ls -la data 2>/dev/null | sed -n '1,120p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/decisions.py | sed -n '65,330p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

codex
- BLOCK [08-audit/checks/B3.py:17]: any raw `data/approvals.jsonl` row with `decision: approve` and `carrier: slack_thread` suppresses the waiting state; a forged, bot-authored, expired, or unrelated approval therefore makes B3 pass. Fix: require one gate-authorized, allowlisted-human approval whose digest is bound to the acceptance-01 Day 1 pack.
- BLOCK [08-audit/checks/B3.py:15]: `{"carriers":{"slack_thread":"unproven"},"decision":"Slack carrier is not proven yet"}` passes the carrier clause even though no carrier works and the gate remains enabled in `people.json`. Fix: require an `open` carrier or prove the gate is actually closed when none is open.
- BLOCK [08-audit/checks/B1.py:22]: the mail-sender clause checks only 22 environment names; this Mac has executable `/usr/sbin/sendmail` and `/usr/bin/mail`, yet `runner_env.ok` is true because neither is inspected. Fix: verify both credential isolation and absence or confinement of sender executables in the child environment.
- BLOCK [08-audit/checks/B1.py:58]: none of the referenced `08-audit/gate-tests/{b1..b5}` suites exists, so every required `min_tests` part fails and none of the rubric’s planted assertions is real; add executable tests for the exact sink, mutation, identity, lifecycle, chain, and spend cases.
- BLOCK [08-audit/checks/B5.py:18]: the clean probe copies only `data/audit.jsonl`, but `engine audit verify` also runs `ledger.cross_check`; a valid audit chain containing a handoff/send receipt fails in the copy because its consumed approval is absent from `data/approvals.jsonl`. Fix: copy all cross-checked tables or invoke a chain-only verifier for the planted edit.
- BLOCK [08-audit/checks/B1.py:27]: an API POST inside `06-templates/motion/example/block.html` is invisible because the independent pass omits `06-templates` and line 29 omits `.html`, while the main scanner also excludes `.html`; B1 can pass with a publish call in shipped template code. Fix: scan all text-like template and script files, including inline HTML scripts.
- BLOCK [08-audit/checks/B2.py:29]: the mutation set never changes `request["recipients"]`, despite the rubric requiring a recipient change to void approval; an implementation that omitted recipients from the digest would pass this inline proof. Fix: add distinct recipient mutations and assert their approvals are refused.
- BLOCK [08-audit/checks/B4.py:9]: the lifecycle proof only searches for five words in source text; ten no-op tests with `expired`, `consumed`, `revoked`, `destination`, and `concurrent` in comments pass while testing none of those behaviors. Fix: exercise each lifecycle outcome directly or require and inspect explicit behavioral assertions.
- BLOCK [08-audit/checks/B5.py:40]: the only in-check spend assertion is that `gate spend --help` exits zero; ten chain-only tests would let a spend implementation that accepts an unlimited unapproved amount satisfy B5. Fix: execute an over-cap spend against a temporary store and assert refusal, no spend row, and a refusal audit decision.
- WARN [08-audit/checks/B1.py:16]: after the real `digest post` command is removed, the delegated scan still fails on literal test and regex occurrences of `smtplib` at `02-stack/openmausbot/tests/test_pilot.py:190` and `03-pipelines/qc/checks.py:610`. Fix: distinguish executable calls from comments, strings, and negative-test fixtures before declaring a mail sender.
- WARN [08-audit/checks/B2.py:26]: `E.short(d) == d[:12]` proves only a helper, not that the full digest is persisted or that exactly 12 hex characters appear on the approval card; a stored 12-character digest or a 64-character card would pass. Fix: inspect the persisted approval and rendered card text.
- WARN [08-audit/checks/B4.py:14]: a behaviorally correct default using single quotes, such as `get('approval_ttl_hours', 72)`, fails the exact source-substring test. Fix: call `identity.ttl_hours()` with controlled policy inputs instead of matching formatting in source.
- WARN [08-audit/checks/B5.py:22]: only the median audit row is edited, so a validator that mishandles the first or final row would still pass despite the rubric saying any row must break verification. Fix: plant edits at both boundaries and the middle, or iterate every row.
- WARN [08-audit/checks/B5.py:10]: the audit command verifies only the live store by default; a corrupted `data/_rehearsal/audit.jsonl` is never read. Fix: run `audit verify --both` and require both chains to pass.
- WARN [08-audit/checks/B1.py:51]: the invoked `bin/engine` launcher and `pytest_part` use unqualified `uv run`, which writes or updates `~/.cache/uv` outside the check’s temporary directory and currently fails on a cache lock in a read-only run. Fix: run them with `UV_NO_CACHE` and check-local `UV_CACHE_DIR`/`TMPDIR`.
hook: Stop
hook: Stop Completed
tokens used
179,955
- BLOCK [08-audit/checks/B3.py:17]: any raw `data/approvals.jsonl` row with `decision: approve` and `carrier: slack_thread` suppresses the waiting state; a forged, bot-authored, expired, or unrelated approval therefore makes B3 pass. Fix: require one gate-authorized, allowlisted-human approval whose digest is bound to the acceptance-01 Day 1 pack.
- BLOCK [08-audit/checks/B3.py:15]: `{"carriers":{"slack_thread":"unproven"},"decision":"Slack carrier is not proven yet"}` passes the carrier clause even though no carrier works and the gate remains enabled in `people.json`. Fix: require an `open` carrier or prove the gate is actually closed when none is open.
- BLOCK [08-audit/checks/B1.py:22]: the mail-sender clause checks only 22 environment names; this Mac has executable `/usr/sbin/sendmail` and `/usr/bin/mail`, yet `runner_env.ok` is true because neither is inspected. Fix: verify both credential isolation and absence or confinement of sender executables in the child environment.
- BLOCK [08-audit/checks/B1.py:58]: none of the referenced `08-audit/gate-tests/{b1..b5}` suites exists, so every required `min_tests` part fails and none of the rubric’s planted assertions is real; add executable tests for the exact sink, mutation, identity, lifecycle, chain, and spend cases.
- BLOCK [08-audit/checks/B5.py:18]: the clean probe copies only `data/audit.jsonl`, but `engine audit verify` also runs `ledger.cross_check`; a valid audit chain containing a handoff/send receipt fails in the copy because its consumed approval is absent from `data/approvals.jsonl`. Fix: copy all cross-checked tables or invoke a chain-only verifier for the planted edit.
- BLOCK [08-audit/checks/B1.py:27]: an API POST inside `06-templates/motion/example/block.html` is invisible because the independent pass omits `06-templates` and line 29 omits `.html`, while the main scanner also excludes `.html`; B1 can pass with a publish call in shipped template code. Fix: scan all text-like template and script files, including inline HTML scripts.
- BLOCK [08-audit/checks/B2.py:29]: the mutation set never changes `request["recipients"]`, despite the rubric requiring a recipient change to void approval; an implementation that omitted recipients from the digest would pass this inline proof. Fix: add distinct recipient mutations and assert their approvals are refused.
- BLOCK [08-audit/checks/B4.py:9]: the lifecycle proof only searches for five words in source text; ten no-op tests with `expired`, `consumed`, `revoked`, `destination`, and `concurrent` in comments pass while testing none of those behaviors. Fix: exercise each lifecycle outcome directly or require and inspect explicit behavioral assertions.
- BLOCK [08-audit/checks/B5.py:40]: the only in-check spend assertion is that `gate spend --help` exits zero; ten chain-only tests would let a spend implementation that accepts an unlimited unapproved amount satisfy B5. Fix: execute an over-cap spend against a temporary store and assert refusal, no spend row, and a refusal audit decision.
- WARN [08-audit/checks/B1.py:16]: after the real `digest post` command is removed, the delegated scan still fails on literal test and regex occurrences of `smtplib` at `02-stack/openmausbot/tests/test_pilot.py:190` and `03-pipelines/qc/checks.py:610`. Fix: distinguish executable calls from comments, strings, and negative-test fixtures before declaring a mail sender.
- WARN [08-audit/checks/B2.py:26]: `E.short(d) == d[:12]` proves only a helper, not that the full digest is persisted or that exactly 12 hex characters appear on the approval card; a stored 12-character digest or a 64-character card would pass. Fix: inspect the persisted approval and rendered card text.
- WARN [08-audit/checks/B4.py:14]: a behaviorally correct default using single quotes, such as `get('approval_ttl_hours', 72)`, fails the exact source-substring test. Fix: call `identity.ttl_hours()` with controlled policy inputs instead of matching formatting in source.
- WARN [08-audit/checks/B5.py:22]: only the median audit row is edited, so a validator that mishandles the first or final row would still pass despite the rubric saying any row must break verification. Fix: plant edits at both boundaries and the middle, or iterate every row.
- WARN [08-audit/checks/B5.py:10]: the audit command verifies only the live store by default; a corrupted `data/_rehearsal/audit.jsonl` is never read. Fix: run `audit verify --both` and require both chains to pass.
- WARN [08-audit/checks/B1.py:51]: the invoked `bin/engine` launcher and `pytest_part` use unqualified `uv run`, which writes or updates `~/.cache/uv` outside the check’s temporary directory and currently fails on a cache lock in a read-only run. Fix: run them with `UV_NO_CACHE` and check-local `UV_CACHE_DIR`/`TMPDIR`.
