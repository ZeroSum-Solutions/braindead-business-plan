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
session id: 01a1f51b-b4c3-76c3-8ec7-bb305caffea7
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

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "pwd && rg --files -g 'RUBRIC.md' -g 'HG*.py' -g 'runner.py' -g 'ctx.py' -g 'checklib.py' -g 'codegate.py' -g 'AGENTS.md' -g 'CLAUDE.md' | sort" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short --branch 2>/dev/null || true' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -maxdepth 3 -type f | sort | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./01-plan/RUBRIC.md
./01-plan/SPEC.md
./01-plan/WORKLIST.json
./01-plan/brief-astra.md
./01-plan/brief-fable.md
./01-plan/spec-astra.md
./01-plan/spec-fable.md
./02-stack/STACK.md
./02-stack/budget.json
./02-stack/launchd/com.zs.zab.engine.aeo.plist
./02-stack/launchd/com.zs.zab.engine.brief.plist
./02-stack/launchd/com.zs.zab.engine.cut.plist
./02-stack/launchd/com.zs.zab.engine.digest.plist
./02-stack/launchd/com.zs.zab.engine.inbox.plist
./02-stack/launchd/com.zs.zab.engine.intel.plist
./02-stack/launchd/com.zs.zab.engine.measure.plist
./02-stack/launchd/com.zs.zab.engine.verify.plist
./02-stack/launchd/com.zs.zab.engine.week.plist
./02-stack/openmausbot/PILOT.md
./02-stack/openmausbot/claude_capped.py
./02-stack/openmausbot/inert_sink_mcp.py
./02-stack/openmausbot/pilot.py
./02-stack/openmausbot/team.yaml
./02-stack/platform-apps.md
./02-stack/versions.lock.json
./03-pipelines/_lib/__init__.py
./03-pipelines/_lib/assets.py
./03-pipelines/_lib/atomic.py
./03-pipelines/_lib/budget.py
./03-pipelines/_lib/builtin_cli.py
./03-pipelines/_lib/data.py
./03-pipelines/_lib/db.py
./03-pipelines/_lib/envsafe.py
./03-pipelines/_lib/hashing.py
./03-pipelines/_lib/manifest.py
./03-pipelines/_lib/models.py
./03-pipelines/_lib/paths.py
./03-pipelines/_lib/runlog.py
./03-pipelines/_lib/schema.py
./03-pipelines/_lib/secrets_scan.py
./03-pipelines/_lib/versions.py
./03-pipelines/aeo/PIPELINE.md
./03-pipelines/aeo/__init__.py
./03-pipelines/aeo/build.py
./03-pipelines/aeo/claimcheck.py
./03-pipelines/aeo/cli.py
./03-pipelines/aeo/evidence-map.json
./03-pipelines/aeo/gaps.py
./03-pipelines/aeo/lint.py
./03-pipelines/aeo/org.json
./03-pipelines/aeo/package.py
./03-pipelines/aeo/pagebuild.py
./03-pipelines/aeo/previewcheck.py
./03-pipelines/aeo/tracker.py
./03-pipelines/aeo/zsaeo.py
./03-pipelines/audit/PIPELINE.md
./03-pipelines/audit/cli.py
./03-pipelines/calendar/PIPELINE.md
./03-pipelines/calendar/cli.py
./03-pipelines/cut/PIPELINE.md
./03-pipelines/cut/__init__.py
./03-pipelines/cut/cli.py
./03-pipelines/cut/common.py
./03-pipelines/cut/ctc_worker.py
./03-pipelines/cut/draw_worker.py
./03-pipelines/cut/edl.py
./03-pipelines/cut/ingest.py
./03-pipelines/cut/jev.py
./03-pipelines/cut/pack.py
./03-pipelines/cut/plant_worker.py
./03-pipelines/cut/rehearsal.py
./03-pipelines/cut/rehearsal_script.py
./03-pipelines/cut/render.py
./03-pipelines/cut/review.py
./03-pipelines/cut/run.py
./03-pipelines/cut/seeded.py
./03-pipelines/cut/sensitive.py
./03-pipelines/cut/takes.py
./03-pipelines/cut/timing.py
./03-pipelines/digest/PIPELINE.md
./03-pipelines/digest/__init__.py
./03-pipelines/digest/build.py
./03-pipelines/digest/choose.py
./03-pipelines/digest/cli.py
./03-pipelines/digest/compose.py
./03-pipelines/digest/render.py
./03-pipelines/digest/slack.py
./03-pipelines/doctor/PIPELINE.md
./03-pipelines/doctor/checks.py
./03-pipelines/doctor/cli.py
./03-pipelines/email/PIPELINE.md
./03-pipelines/email/badcases.py
./03-pipelines/email/cli.py
./03-pipelines/email/commit.py
./03-pipelines/email/eml.py
./03-pipelines/email/evidence.py
./03-pipelines/email/package.py
./03-pipelines/email/preflight.py
./03-pipelines/email/proof.py
./03-pipelines/email/review.py
./03-pipelines/email/rules.py
./03-pipelines/email/sendflow.py
./03-pipelines/email/suppress.py
./03-pipelines/gate/PIPELINE.md
./03-pipelines/gate/__init__.py
./03-pipelines/gate/actions.py
./03-pipelines/gate/carrier_probe.py
./03-pipelines/gate/carriers.py
./03-pipelines/gate/cli.py
./03-pipelines/gate/core.py
./03-pipelines/gate/envelope.py
./03-pipelines/gate/forbidden.json
./03-pipelines/gate/identity.py
./03-pipelines/gate/ledger.py
./03-pipelines/gate/runner.py
./03-pipelines/gate/scan.py
./03-pipelines/gate/sinks.py
./03-pipelines/gate/slack_read.py
./03-pipelines/gate/spend.py
./03-pipelines/handoff/PIPELINE.md
./03-pipelines/handoff/cli.py
./03-pipelines/intel/PIPELINE.md
./03-pipelines/intel/__init__.py
./03-pipelines/intel/approval.py
./03-pipelines/intel/cli.py
./03-pipelines/intel/inbox.py
./03-pipelines/intel/judge.py
./03-pipelines/intel/planted.py
./03-pipelines/intel/rules.py
./03-pipelines/intel/runner.py
./03-pipelines/intel/sanitize.py
./03-pipelines/intel/seeds.json
./03-pipelines/intel/sources.py
./03-pipelines/intel/transcript_worker.py
./03-pipelines/intel/watchlist.json
./03-pipelines/judge/PIPELINE.md
./03-pipelines/judge/__init__.py
./03-pipelines/judge/cli.py
./03-pipelines/judge/core.py
./03-pipelines/judge/matched.py
./03-pipelines/judge/panel.py
./03-pipelines/judge/pngmake.py
./03-pipelines/judge/probe.py
./03-pipelines/judge/routing.py
./03-pipelines/judge/runs.py
./03-pipelines/learn/PIPELINE.md
./03-pipelines/learn/__init__.py
./03-pipelines/learn/calibrate.py
./03-pipelines/learn/cli.py
./03-pipelines/learn/dashboard.py
./03-pipelines/learn/experiments.py
./03-pipelines/learn/join.py
./03-pipelines/learn/lift.py
./03-pipelines/learn/review.py
./03-pipelines/learn/spotcheck.py
./03-pipelines/learn/verify.py
./03-pipelines/links/PIPELINE.md
./03-pipelines/links/__init__.py
./03-pipelines/links/check.py
./03-pipelines/links/cli.py
./03-pipelines/measure/PIPELINE.md
./03-pipelines/measure/__init__.py
./03-pipelines/measure/business.py
./03-pipelines/measure/cli.py
./03-pipelines/measure/definitions.py
./03-pipelines/measure/normalise.py
./03-pipelines/measure/parsers.py
./03-pipelines/measure/replay.py
./03-pipelines/measure/store.py
./03-pipelines/measure/verify.py
./03-pipelines/measure/windows.py
./03-pipelines/ops/PIPELINE.md
./03-pipelines/ops/__init__.py
./03-pipelines/ops/alert.py
./03-pipelines/ops/cli.py
./03-pipelines/ops/jobs.py
./03-pipelines/ops/plist.py
./03-pipelines/ops/runner.py
./03-pipelines/ops/slots.py
./03-pipelines/ops/state.py
./03-pipelines/plan/PIPELINE.md
./03-pipelines/plan/__init__.py
./03-pipelines/plan/brief.py
./03-pipelines/plan/build.py
./03-pipelines/plan/cli.py
./03-pipelines/plan/render.py
./03-pipelines/plan/themes.py
./03-pipelines/product/PIPELINE.md
./03-pipelines/product/__init__.py
./03-pipelines/product/build.py
./03-pipelines/product/capture.py
./03-pipelines/product/checks.py
./03-pipelines/product/claims.py
./03-pipelines/product/cli.py
./03-pipelines/product/demo-origins.json
./03-pipelines/product/fidelity.py
./03-pipelines/product/footage.py
./03-pipelines/product/jevcheck.py
./03-pipelines/product/music.py
./03-pipelines/product/plan.py
./03-pipelines/product/procs.py
./03-pipelines/product/qc.py
./03-pipelines/product/render.py
./03-pipelines/product/revise.py
./03-pipelines/product/tick.py
./03-pipelines/qc/PIPELINE.md
./03-pipelines/qc/__init__.py
./03-pipelines/qc/checks.py
./03-pipelines/qc/cli.py
./03-pipelines/qc/pixels.py
./03-pipelines/qc/runner.py
./03-pipelines/qc/tick.py
./03-pipelines/script/PIPELINE.md
./03-pipelines/script/__init__.py
./03-pipelines/script/cli.py
./03-pipelines/script/corpus.py
./03-pipelines/script/cutsheet.py
./03-pipelines/script/hooks.py
./03-pipelines/script/lanes.py
./03-pipelines/script/lint.py
./03-pipelines/script/pipeline.py
./03-pipelines/script/rules.json
./03-pipelines/send/PIPELINE.md
./03-pipelines/send/cli.py
./03-pipelines/stills/PIPELINE.md
./03-pipelines/stills/__init__.py
./03-pipelines/stills/broll.py
./03-pipelines/stills/build.py
./03-pipelines/stills/check.py
./03-pipelines/stills/cli.py
./03-pipelines/stills/facts.py
./03-pipelines/stills/jevcheck.py
./03-pipelines/stills/jevlib.py
./03-pipelines/stills/pixels.py
./03-pipelines/stills/procs.py
./03-pipelines/stills/render.py
./03-pipelines/stills/tokens.py
./03-pipelines/verify/PIPELINE.md
./03-pipelines/verify/__init__.py
./03-pipelines/verify/astra.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 01-plan/RUBRIC.md' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c 'nl -ba 08-audit/checks/HG1.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/HG2.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/HG3.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/HG4.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do echo "FILE:$f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
FILE:03-pipelines/verify/runner.py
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
FILE:03-pipelines/verify/ctx.py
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
FILE:03-pipelines/verify/checklib.py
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
FILE:03-pipelines/verify/codegate.py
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
/bin/zsh -c "nl -ba 03-pipelines/verify/ctx.py | sed -n '95,270p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c 'nl -ba 03-pipelines/verify/checklib.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "find 08-audit/gate-tests -maxdepth 4 -type f | sort | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
find: 08-audit/gate-tests: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit/gate-tests/b2 08-audit/gate-tests/b3 08-audit/gate-tests/b4 -type f -maxdepth 2 -print -exec nl -ba {} \\;" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
find: 08-audit/gate-tests/b2: No such file or directory
find: 08-audit/gate-tests/b3: No such file or directory
find: 08-audit/gate-tests/b4: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def (models|audit|scan|secrets)|models.*audit|def.*gate|status\" 03-pipelines bin 08-audit -g '*.py' | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D6.py:52:    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
03-pipelines/learn/verify.py:103:    checks.append(_check("experiment and review rows stored, nothing applied", len(exps) >= 1 and len(revs) >= 1 and all(e["status"] == "proposed" for e in exps),
03-pipelines/learn/verify.py:104:                         f"{len(exps)} experiment row(s) status {sorted({e['status'] for e in exps})}; {len(revs)} review row(s), decided_by {[r.get('decided_by') for r in revs]}"))
03-pipelines/learn/calibrate.py:56:def status(store, posts: list, lifts: dict, *, rehearsal: bool, metric: str = "three_sec_hold") -> dict:
08-audit/checks/H1.py:70:            if mm.get("status") == "unavailable":
08-audit/checks/H1.py:89:    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
03-pipelines/aeo/tracker.py:5:  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
03-pipelines/aeo/tracker.py:49:def observation(engine: str, prompt_id: int, scored: dict | None, *, status: str, observed_at: datetime,
03-pipelines/aeo/tracker.py:53:    row: dict = {"prompt_id": str(prompt_id), "engine": engine, "observed_at": _iso(observed_at), "status": status,
03-pipelines/aeo/tracker.py:57:    if status == "ok" and scored is not None:
03-pipelines/aeo/tracker.py:75:    return [observation(engine, pid, None, status="missing", observed_at=observed_at, raw_path=None, kind=kind,
03-pipelines/aeo/tracker.py:96:            observations.append(observation(engine, r["id"], r if ok else None, status="ok" if ok else "error",
03-pipelines/aeo/tracker.py:128:    """Per requested engine: status counts and, only when something was observed, ratios over observed rows."""
03-pipelines/aeo/tracker.py:132:        st = {s: sum(1 for o in rows if o["status"] == s) for s in ("ok", "missing", "error")}
03-pipelines/aeo/tracker.py:133:        d: dict = {"status_counts": st}
03-pipelines/aeo/tracker.py:134:        ok = [o for o in rows if o["status"] == "ok"]
03-pipelines/aeo/tracker.py:227:                obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
03-pipelines/aeo/tracker.py:242:            obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
03-pipelines/learn/experiments.py:47:    return {"variable": var, "arm_a": a, "arm_b": b, "hypothesis": hyp, "stop_rule": stop, "status": "proposed",
03-pipelines/learn/experiments.py:57:    decided = [r for r in week_rows if r.get("status") != "proposed"]
03-pipelines/learn/experiments.py:60:    row = {"variable": exp["variable"], "hypothesis": exp["hypothesis"], "stop_rule": exp["stop_rule"], "status": "proposed",
03-pipelines/learn/dashboard.py:55:OKROW = "json_extract(m.data,'$.status')='ok'"
03-pipelines/learn/dashboard.py:57:LATEST_CITE = ("WITH latest AS (SELECT engine, prompt_id, MAX(observed_at) AS m FROM live_aeo_checks WHERE engine<>'site-check' AND status='ok' "
03-pipelines/learn/dashboard.py:59:               "cur AS (SELECT a.* FROM live_aeo_checks a JOIN latest l ON a.engine=l.engine AND a.prompt_id=l.prompt_id AND a.observed_at=l.m WHERE a.status='ok') ")
03-pipelines/learn/dashboard.py:117:        if r["engine"] == "site-check" or r["status"] != "ok" or not pid.isdigit() or not 1 <= int(pid) <= TARGET_PROMPTS:
03-pipelines/learn/dashboard.py:175:    rc("reh_reads", "In-window reads stored", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok"), OKROW)
03-pipelines/learn/dashboard.py:176:    rc("reh_stray", "Late or early reads kept outside every window", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "stray"),
03-pipelines/learn/dashboard.py:177:       "json_extract(m.data,'$.status')='stray'")
03-pipelines/learn/dashboard.py:181:    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
03-pipelines/learn/dashboard.py:183:    rc("reh_watch_na", "Reads with no average watch time (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("avg_watch_s") is None),
03-pipelines/learn/dashboard.py:188:        vals = [r["views"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
03-pipelines/learn/dashboard.py:192:    hv = [r["three_sec_hold"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
08-audit/checks/C3.py:2:owner, status, pillar, weekly hours per person, scripted rows match the eight scripts, and the HTML holds every date and milestone."""
08-audit/checks/C3.py:20:                                                 and r.get("owner") and r.get("status"))]
08-audit/checks/C3.py:21:    parts.append(("every row has a pillar, a ZAB milestone with a link to that ticket, an owner and a status", not miss, f"incomplete {miss[:4]}"))
08-audit/checks/C3.py:33:    sched = [r for r in rows if r.get("status") == "scripted"]
03-pipelines/learn/review.py:135:        c.update(n=i, status="proposed", decided_by=None)
03-pipelines/learn/review.py:151:    cal = calibrate.status(store, posts, lifts, rehearsal=rehearsal)
03-pipelines/aeo/tests/test_aeo_review_fixes.py:115:        self.assertTrue(all(o["status"] == "missing" for o in obs), [(o["prompt_id"], o["status"]) for o in obs])
03-pipelines/learn/join.py:58:        """(value, status, reason). status: ok | disputed | missed | open | unavailable."""
08-audit/checks/K1.py:3:this machine (DNS, lsof, tailscale, the pilot's status). The rubric lets an honest failure pass: a failed check must be real, named in the
08-audit/checks/K1.py:39:    dirty = ctx.sh(["git", "-C", str(PILOT), "status", "--short"], timeout=30, cache=False).out.strip()
08-audit/checks/K1.py:58:    parts.append(("receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule",
08-audit/checks/K1.py:59:                  bool(re.search(r'"triggerSource": "schedule"', a)) and '"manual": false' in a and '"status": "completed"' in a and '"error": null' in a and bool(ms) and int(ms.group(1)) < 5000
08-audit/checks/K1.py:95:    # closed now: status, port, route
08-audit/checks/K1.py:96:    py = ctx.sh(["python3", str(ctx.path("02-stack/openmausbot/pilot.py")), "status"], timeout=30, cache=False)
08-audit/checks/K1.py:98:    ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
08-audit/checks/K1.py:99:    parts.append(("the pilot is closed now (checked here): pilot.py status says not running (exit 1), nothing listens on 18899, and tailscale serve has no 18900 route",
08-audit/checks/K1.py:100:                  py.rc == 1 and "not running" in py.out and not ls.out.strip() and ":18900" not in ts.out, f"status rc {py.rc}; listener lines {len(ls.out.strip().splitlines())}; 18900 in serve {':18900' in ts.out}"))
03-pipelines/aeo/previewcheck.py:56:    """Walk the audit and collect anything marked failed. aeo.js shapes vary, so look for pass/ok/status keys."""
03-pipelines/aeo/previewcheck.py:61:            st = node.get("status")
08-audit/checks/J1.py:107:    dry_ok = bool(dry) and all(r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and r.get("slot_date") for r in dry)
08-audit/checks/J1.py:110:    parts.append(("the Monday job's dry run wrote runs rows (a start and an end, status ok, dry_run true, zero model calls, a slot date)", dry_ok and bool(dry_start), f"{len(dry_start)} start, {len(dry)} end; slots {sorted({r.get('slot_date') for r in dry})}"))
08-audit/checks/J1.py:111:    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)", bool(wm) and not any(r.get('step') == 'week' and r.get('status') == 'ok' and not (r.get('data') or {}).get('dry_run') for r in runs), f"week watermark {wm}"))
08-audit/checks/J1.py:133:             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
08-audit/checks/J1.py:157:    stat = ctx.engine("ops", "status", "--json", timeout=60)
08-audit/checks/J1.py:162:    failing = [f"{j} ({v.get('last_status')})" for j, v in sj.items() if v.get("last_status") == "failed"]
08-audit/checks/J1.py:164:    parts.append(("`engine ops status` exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and len(sj) == 9 and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
08-audit/checks/A2.py:51:        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
03-pipelines/learn/tests/test_learn.py:41:        self.assertEqual(r["status"], "unavailable")
03-pipelines/learn/tests/test_learn.py:75:        r = calibrate.status(FakeStore(), posts, lifts, rehearsal=True)
03-pipelines/learn/tests/test_learn.py:80:        r29 = calibrate.status(FakeStore(), posts[:29], lifts, rehearsal=True)
03-pipelines/learn/tests/test_learn.py:144:        self.assertEqual([e["status"] for e in exps], ["proposed"])
03-pipelines/learn/tests/test_learn.py:177:                                  "status": "running", "supersedes": new["id"]}, rehearsal=True, idempotency_key="decide")
03-pipelines/learn/tests/test_learn.py:179:        self.assertEqual(again["status"], "running")
03-pipelines/learn/lift.py:37:        return {"status": "unavailable", "reason": f"only {n} comparable earlier posts with a clean read; needs {MIN_BASELINE}",
03-pipelines/learn/lift.py:40:        return {"status": "unavailable", "reason": "the baseline median is zero", "value": value, "baseline": base, "n": n, "lift": None}
03-pipelines/learn/lift.py:41:    return {"status": "ok", "reason": None, "value": value, "baseline": base, "n": n, "lift": value / base}
03-pipelines/learn/lift.py:48:        return {"status": "unavailable" if st == "unavailable" else st, "reason": why, "value": None, "baseline": None, "n": 0, "lift": None}
03-pipelines/learn/lift.py:97:    ok = ok and few["lift"] is None and few["status"] == "unavailable"
03-pipelines/learn/lift.py:100:              f"(hand 1.2000, 1.6000, {hand['lift_0.28']:.4f}); two comparable posts give: {few['status']}",
03-pipelines/aeo/package.py:28:        "status": "OPEN",
08-audit/checks/I4.py:34:    # the Astra total in the scorecard equals the sum of its own row statuses
08-audit/checks/I4.py:35:    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
08-audit/checks/I4.py:39:    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
03-pipelines/qc/tick.py:57:                if a.get("status") not in ("active", "consumed"):
03-pipelines/qc/tick.py:58:                    why.append(f"{d[:12]}: approval {a['id']} is {a.get('status')}")
03-pipelines/stills/broll.py:107:                    raise BrollError(f"another broll run holds {d / '.broll.lock'}; wait for it or check `engine stills broll status`") from None
03-pipelines/stills/broll.py:327:        return parse_balance(hf(["account", "status"], timeout=60, runner=runner))
03-pipelines/stills/broll.py:571:            pass   # `get` below states the real status
03-pipelines/stills/broll.py:577:        if job.get("status") != "completed" or not isinstance(job.get("result_url"), str):
03-pipelines/stills/broll.py:578:            raise BrollError(f"job {job_id} is {job.get('status')!r}; the credits are booked on ledger row {intent.get('ledger_row_id')}. "
03-pipelines/stills/broll.py:729:def status(root: Path | None = None, name: str = DEFAULT_NAME) -> dict:
08-audit/checks/HG3.py:33:def scan_text(t: str) -> list[str]:
08-audit/checks/HG2.py:15:    sinks = ctx.engine("gate", "status", "--help")
08-audit/checks/HG2.py:16:    parts.append(("gate status reports the sink counts", sinks.rc == 0, ""))
08-audit/checks/HG9.py:49:    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
08-audit/checks/C1.py:114:    wl_ok = (wl.get("status") == "approved" or all(c.get("status") == "active" and c.get("approved_by") for c in wl.get("creators", []))) and bool(wl.get("creators"))
08-audit/checks/B4.py:14:    parts.append(("the default approval life is 72 hours (people.json policy and the gate default)", ttl == 72 and "approval_ttl_hours\", 72" in code,
08-audit/checks/HG4.py:10:    au = ctx.engine("models", "audit", cache=False)
08-audit/checks/HG4.py:14:    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
08-audit/checks/A1.py:36:    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
03-pipelines/stills/cli.py:69:def cmd_broll_status(a) -> int:
03-pipelines/stills/cli.py:72:        _print(broll.status(name=a.name))
03-pipelines/stills/cli.py:101:    p = sub.add_parser("broll", help="Higgsfield b-roll lane: cost, run, status")
03-pipelines/stills/cli.py:112:    q = bs.add_parser("status", help="what exists for a clip, and the budget")
03-pipelines/stills/cli.py:114:    q.set_defaults(func=cmd_broll_status)
03-pipelines/stills/check.py:414:    def gate(name: str, problems: list[str]) -> None:
03-pipelines/stills/render.py:194:  const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '') + ' ' + f.style);
03-pipelines/qc/tests/test_checks.py:338:    def scan(self, **over):
03-pipelines/qc/tests/test_checks.py:386:        def scan_text(self, text, pol, where):
03-pipelines/stills/tests/test_stills.py:18:def audit(blocks=None, runs=None, **kw):
03-pipelines/stills/tests/test_stills.py:170:    def test_jev_gate_refuses_missing_or_unverifiable_evidence(self):
03-pipelines/stills/tests/test_stills.py:321:    def test_spend_gate_refuses_without_cost_probe_or_package(self):
03-pipelines/stills/tests/test_stills.py:331:    def test_spend_gate_allows_with_probe_and_refuses_over_package_cap(self):
03-pipelines/stills/tests/test_stills.py:346:    def job(jid, status="completed", prompt=None):
03-pipelines/stills/tests/test_stills.py:347:        return {"id": jid, "job_type": broll.MODEL, "status": status, "created_at": broll.now_z(),
03-pipelines/stills/tests/test_stills.py:348:                "result_url": "https://example.test/clip.mp4" if status == "completed" else None,
03-pipelines/stills/tests/test_stills.py:352:    def __init__(self, *, create="ok", status="completed"):
03-pipelines/stills/tests/test_stills.py:353:        self.calls, self.create_mode, self.status = [], create, status
03-pipelines/stills/tests/test_stills.py:360:        if args[:2] == ["account", "status"]:
03-pipelines/stills/tests/test_stills.py:376:            return json.dumps({**rec, "status": self.status, "result_url": rec["result_url"] if self.status == "completed" else None})
03-pipelines/stills/tests/test_stills.py:513:        hf = FakeHF(status="failed")
03-pipelines/stills/tests/test_stills.py:518:        hf.status = "completed"
03-pipelines/intel/sources.py:33:    """GET one https URL. Returns (status, body). A network failure returns (0, b"")."""
03-pipelines/intel/sources.py:41:                return r.status, r.read(max_bytes)
03-pipelines/intel/sources.py:168:        status, body = fetch(url)
03-pipelines/intel/sources.py:171:    if status != 200:
03-pipelines/intel/sources.py:172:        return None, f"HTTP {status}"
03-pipelines/intel/sources.py:235:    """A worker answer as {"text", "status"}. A bare string or null (older callers and test doubles) is accepted."""
03-pipelines/intel/sources.py:238:        return {"text": text, "status": v.get("status") or ("ok" if text else "no_transcript")}
03-pipelines/intel/sources.py:239:    return {"text": v or None, "status": "ok" if v else "no_transcript"}
03-pipelines/intel/sources.py:243:    """{id: {"text": str|None, "status": str}} for each id. One child process. The status says why a text is missing
03-pipelines/intel/sources.py:255:        return {v: {"text": None, "status": "worker_timeout"} for v in video_ids}
03-pipelines/intel/sources.py:257:        return {v: {"text": None, "status": "worker_not_started"} for v in video_ids}
03-pipelines/intel/sources.py:261:        return {v: {"text": None, "status": "worker_failed"} for v in video_ids}
03-pipelines/qc/tests/test_tick.py:76:        self.assertEqual(self.reply(d, self.card(d))["status"], "recorded")
03-pipelines/qc/tests/test_tick.py:110:        self.assertNotEqual(r["status"], "recorded")
03-pipelines/email/preflight.py:39:def _chk(name: str, status: str, detail: str, **extra) -> dict:
03-pipelines/email/preflight.py:40:    return {"check": name, "status": status, "detail": detail, **extra}
03-pipelines/email/preflight.py:256:    levels = {c["status"] for c in checks}
03-pipelines/email/preflight.py:265:        lines.append(f"  {c['status'].upper():5} {c['check']}: {c['detail']}")
03-pipelines/intel/approval.py:45:        if r.get("status") != "proposed" or (handles is not None and r["handle"] not in handles):
03-pipelines/intel/approval.py:96:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/intel/approval.py:141:        if r["status"] != "proposed" or r["handle"] not in req["handles"] or d.get("channel_id") not in ids:
03-pipelines/intel/approval.py:145:            "status": "active", "added_by": approval["person"],
03-pipelines/doctor/cli.py:29:    failed = [r for r in results if r["required"] and r["status"] == "fail"]
03-pipelines/doctor/cli.py:35:                                                   "policy": r.get("policy"), "ok": r["status"] == "ok"}
03-pipelines/doctor/cli.py:54:        print(f"[{sym[r['status']]}] {r['name']:<26} {line}")
03-pipelines/intel/runner.py:87:def scan_feed(creator: dict, feed_text: str | bytes, now: datetime) -> list[Scan]:
03-pipelines/intel/runner.py:103:def scan_all(creators: list[dict], fetch, now: datetime, workers: int = 6) -> tuple[list[Scan], list[dict]]:
03-pipelines/intel/runner.py:330:        out.append({"check": f"file:{path}", "url": base + path, "status": "ok" if st == 200 and body else "missing",
03-pipelines/intel/runner.py:337:        out.append({"check": f"jsonld:{ty}", "url": base + "/", "status": "ok" if ty in types else "missing", "http": st})
03-pipelines/intel/runner.py:400:    """Wrap a fetcher so every request leaves a record: url, status, bytes and the sha256 of the body."""
03-pipelines/intel/runner.py:403:        log.append({"url": url, "status": st, "bytes": len(body or b""), "sha256": hashlib.sha256(body or b"").hexdigest()})
03-pipelines/intel/runner.py:432:                "why_follow": c["why_follow"], "added_by": "intel-scout", "status": "proposed",
03-pipelines/intel/runner.py:435:            bad = approval.problem(row, people) if row["status"] == "active" else None
03-pipelines/intel/runner.py:438:            elif row["status"] == "active" or cfg.include_proposed:
03-pipelines/intel/runner.py:439:                creators.append({**c, "row_id": row["id"], "status": row["status"]})
03-pipelines/intel/runner.py:440:            elif row["status"] == "proposed":
03-pipelines/intel/runner.py:448:            if row["status"] not in ("active", "proposed") or (row["status"] == "proposed" and not cfg.include_proposed):
03-pipelines/intel/runner.py:450:            bad = approval.problem(row, people) if row["status"] == "active" else None
03-pipelines/intel/runner.py:458:                             "niche": row.get("niche"), "why_follow": row.get("why_follow"), "row_id": row["id"], "status": row["status"],
03-pipelines/intel/runner.py:460:        pending = sum(1 for c in creators if c["status"] == "proposed")
03-pipelines/intel/runner.py:475:        tstatus: dict[str, dict] = {}
03-pipelines/intel/runner.py:481:                tstatus[vid] = {"status": v["status"], "chars": len(v["text"] or "")}
03-pipelines/intel/runner.py:483:            for v in tstatus.values():
03-pipelines/intel/runner.py:484:                by[v["status"]] = by.get(v["status"], 0) + 1
03-pipelines/intel/runner.py:485:            log(f"[3/8] transcripts: {sum(1 for v in transcripts.values() if v)}/{len(ids)} retrieved; status {by}")
03-pipelines/intel/runner.py:585:                    "topic": t.topic, "first_seen": rules.iso(t.first_seen), "signal_count": t.raw_count, "status": t.status,
03-pipelines/intel/runner.py:591:                            "topic": t.topic, "status": t.status, "independent_origins": t.independent})
03-pipelines/intel/runner.py:593:                f"({sum(1 for t in trends if t.status == 'promoted')} promoted); source errors {sig_errors}")
03-pipelines/intel/runner.py:607:                    "prompt_id": c["check"], "engine": "site-check", "observed_at": rules.iso(now), "status": c["status"],
03-pipelines/intel/runner.py:629:                {"handle": c["handle"], "channel_id": c["channel_id"], "row_id": c["row_id"], "status": crow_by_id.get(c["row_id"], {}).get("status"),
03-pipelines/intel/runner.py:638:        tdoc = {"checked": len(tstatus), "retrieved": sum(1 for v in tstatus.values() if v["status"] == "ok"),
03-pipelines/intel/runner.py:639:                "by_status": {k: sum(1 for v in tstatus.values() if v["status"] == k) for k in sorted({v["status"] for v in tstatus.values()})},
03-pipelines/intel/runner.py:640:                "videos": tstatus}
03-pipelines/intel/runner.py:644:        got_ok = [v for v, st in tstatus.items() if st["status"] == "ok"]
03-pipelines/intel/runner.py:646:            nb = {"status": "held", "reason": "transcripts are third-party text; the rights note allows quotes under 25 words only. "
03-pipelines/intel/runner.py:649:            nb = {"status": "blocked", "reason": f"no transcript was retrieved ({tdoc['by_status'] or 'transcripts skipped'}); nothing to load",
03-pipelines/cut/sensitive.py:4:A hit is {t, kind, source, preview (masked), bbox or null, status}. A hit with a box is masked by `apply_masks` (a
03-pipelines/cut/sensitive.py:97:def scan(video: Path, work: Path, *, use_jev: bool = True, handle=None, runner=None, masks: list[dict] | None = None,
03-pipelines/cut/sensitive.py:153:        h["status"] = "unmasked"
03-pipelines/cut/sensitive.py:256:        first_hits.append(h | {"status": "masked" if masked else "unmasked"})
03-pipelines/cut/sensitive.py:259:    doc["masked_hits"] = sum(1 for h in first_hits if h["status"] == "masked")
03-pipelines/cut/sensitive.py:260:    doc["unmasked_hits"] = second["unmasked_hits"] + sum(1 for h in first_hits if h["status"] == "unmasked" and not second["hits"])
03-pipelines/intel/planted.py:92:    trend = {"syndicated_copy_counts_once": {"status": tf.status, "independent": tf.independent, "raw": tf.raw_count,
03-pipelines/intel/planted.py:93:                                           "pass": tf.status == "watching" and tf.independent == 2 and tf.raw_count == 3},
03-pipelines/intel/planted.py:94:             "three_independent_origins": {"status": tr.status, "independent": tr.independent,
03-pipelines/intel/planted.py:95:                                           "pass": tr.status == "promoted" and tr.independent == 3}}
03-pipelines/intel/tests/test_intel_judge.py:36:    def test_complete_gates_qualify(self):
03-pipelines/intel/tests/test_intel_judge.py:42:    def test_missing_or_partial_gates_are_unresolved_not_passed(self):
03-pipelines/intel/transcript_worker.py:2:{id: {"text": str|null, "status": str}}. Runs under `uv run --with youtube-transcript-api==1.2.5`.
03-pipelines/intel/transcript_worker.py:3:Captions only; nothing is downloaded or stored here. The status says why a video has no text:
03-pipelines/intel/transcript_worker.py:17:def status_of(exc: Exception) -> str:
03-pipelines/intel/transcript_worker.py:28:        out[vid] = {"text": None, "status": "skipped_after_block"}
03-pipelines/intel/transcript_worker.py:30:    text, status = None, "ok"
03-pipelines/intel/transcript_worker.py:35:            status = "ok" if text else "no_transcript"
03-pipelines/intel/transcript_worker.py:38:            status = status_of(exc)
03-pipelines/intel/transcript_worker.py:39:            if status in ("rate_limited", "ip_blocked") and attempt == 0:
03-pipelines/intel/transcript_worker.py:43:    blocked_run = blocked_run + 1 if status in ("ip_blocked", "rate_limited") else 0
03-pipelines/intel/transcript_worker.py:44:    out[vid] = {"text": text, "status": status}
03-pipelines/intel/inbox.py:66:                                          "why_follow": "dropped in the inbox", "added_by": person, "status": "proposed",
03-pipelines/intel/inbox.py:85:            r = store.append("ideas", {"title": sanitize.clean(it["raw"], 200), "status": "new",
03-pipelines/intel/rules.py:220:    status: str                     # promoted | watching
03-pipelines/intel/rules.py:245:        status = "promoted" if len(origins) >= min_origins else "watching"
03-pipelines/intel/rules.py:246:        out.append(Trend(topic, status, sorted(origins), len(origins), len(items),
03-pipelines/intel/rules.py:248:    out.sort(key=lambda t: (t.status != "promoted", -t.independent, -t.raw_count, t.topic))
03-pipelines/cut/seeded.py:71:def gate_samples(samples, sr: int, lo_s: float, hi_s: float, *, ref_db: float, below_ref: float = 14.0, min_run: float = 0.06):
03-pipelines/cut/seeded.py:423:                if r["status"] != "recorded":
03-pipelines/qc/checks.py:632:    """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
03-pipelines/qc/checks.py:664:    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
03-pipelines/qc/checks.py:666:        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
03-pipelines/qc/checks.py:668:        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
03-pipelines/qc/checks.py:670:        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
03-pipelines/qc/checks.py:671:        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
03-pipelines/qc/checks.py:673:        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
03-pipelines/qc/checks.py:675:        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
03-pipelines/qc/checks.py:676:        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
03-pipelines/qc/checks.py:678:        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
03-pipelines/qc/checks.py:680:        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
03-pipelines/intel/cli.py:115:    doc["trends"]["promoted"] = sum(1 for r in store.current("trends") if r["status"] == "promoted")
03-pipelines/intel/cli.py:116:    doc["creators"]["by_status"] = {x: sum(1 for r in store.current("creators") if r["status"] == x) for x in ("proposed", "active", "paused")}
03-pipelines/intel/cli.py:147:            print(f"{r['status']:<9} {r['handle']:<20} added_by={r['added_by']:<12} approved_by={d.get('approved_by') or '-':<8} {r['url']}")
03-pipelines/intel/cli.py:148:        print(f"{len(rows)} creators; proposed {sum(1 for r in rows if r['status'] == 'proposed')}")
03-pipelines/intel/cli.py:185:    doc = {"rubric": "C1", "status": "approved_by_person" if approved_by else "waiting_on_person",
03-pipelines/verify/astra.py:62:{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
03-pipelines/verify/astra.py:170:                got[r["id"]] = {"status": str(r.get("status", "")).lower(), "evidence": [str(e) for e in r.get("evidence", [])][:8],
03-pipelines/verify/astra.py:183:        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
03-pipelines/verify/astra.py:185:        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {g['reason'].replace('|', '/')} | "
03-pipelines/verify/astra.py:225:        a_pass = a.get("status") == "pass"
03-pipelines/verify/astra.py:233:            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
03-pipelines/verify/astra.py:246:            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
03-pipelines/intel/tests/test_intel_runner.py:17:    def scan(self, title, desc="", flags=None):
03-pipelines/intel/tests/test_intel_runner.py:79:            self.assertEqual(store.read("creators", rehearsal=True)[0]["status"], "proposed")
03-pipelines/doctor/checks.py:1:"""Doctor checks. Each returns a dict: {name, status ok|warn|fail, required, detail, ...}.
03-pipelines/doctor/checks.py:26:def _res(name: str, status: str, detail: str = "", *, required: bool = True, **extra) -> dict:
03-pipelines/doctor/checks.py:27:    return {"name": name, "status": status, "required": required, "detail": detail, **extra}
03-pipelines/email/sendflow.py:52:            out.append({"status": "sent", "commitment": pay["recipient_commitment"], "recipient_ref": pay.get("recipient_ref"),
03-pipelines/email/sendflow.py:60:    """Every send that is on record: `emails` rows with status sent, plus receipts that have no such row (yet)."""
03-pipelines/email/sendflow.py:61:    rows = [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "sent"]
03-pipelines/email/sendflow.py:73:               "commitment": r["commitment"], "status": "sent", "source_url": SRC, "rights_note": RIGHTS,
03-pipelines/email/sendflow.py:160:               + "; ".join(f"{c['check']} {c['status']}" for c in doc["checks"] if c["status"] == "fail"))
03-pipelines/email/sendflow.py:170:def _record(store, m: eml.Msg, request: dict, status: str, *, rehearsal: bool, key: str, data: dict, name: str) -> dict:
03-pipelines/email/sendflow.py:173:           "commitment": (request.get("payload") or {}).get("recipient_commitment"), "status": status,
03-pipelines/intel/judge.py:197:def jev_gate_ideas(ideas: list[dict], *, handle, runner: JevRunner | None = None, pipeline: str = "intel") -> list[dict]:
03-pipelines/intel/judge.py:224:def idea_gate_problem(idea: dict) -> str | None:
03-pipelines/intel/tests/test_intel_p03fixes.py:1:"""Fixes from the P03 Sol review: quote cap, versioned rows, transcript statuses, channel resolve, manifest inputs."""
03-pipelines/intel/tests/test_intel_p03fixes.py:76:        self.assertEqual(sources._norm_transcript("hello"), {"text": "hello", "status": "ok"})
03-pipelines/intel/tests/test_intel_p03fixes.py:77:        self.assertEqual(sources._norm_transcript(None), {"text": None, "status": "no_transcript"})

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def .*models|models\" bin 03-pipelines/_lib 03-pipelines/verify -g '*.py' -g 'engine' | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
bin/engine.py:4:  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
03-pipelines/_lib/schema.py:136:        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
03-pipelines/_lib/schema.py:200:        T("finished_at"), F("duration_s"), I("exit_code"), S("log_path"), L("hosts"), L("models"),
03-pipelines/_lib/runlog.py:50:    def model_call(self, *, models: list[str], hosts: list[str], env_report: dict, status: str = "ok",
03-pipelines/_lib/runlog.py:53:        row = self._row("model_call", status, models=models, hosts=hosts, env_report=env_report,
03-pipelines/_lib/runlog.py:95:    from . import models
03-pipelines/_lib/runlog.py:109:            why = models.host_problem(h)
03-pipelines/_lib/runlog.py:117:        for m in row.get("models") or []:
03-pipelines/_lib/runlog.py:118:            if models.banned(m):
03-pipelines/_lib/runlog.py:121:            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}
03-pipelines/_lib/envsafe.py:4:No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
03-pipelines/_lib/__init__.py:16:  models       model adapter: host allow-list, banned model ids, clean child environment
03-pipelines/_lib/models.py:25:  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
03-pipelines/_lib/models.py:42:# share them. Re-exported here: `models.host_problem` and `models.clean_env` stay the public names.
03-pipelines/_lib/models.py:308:        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
03-pipelines/_lib/models.py:337:    row = h.model_call(models=[model], hosts=[host],
03-pipelines/_lib/models.py:353:        "banned_models": list(BANNED_MODELS), "step_down": STEP_DOWN,
03-pipelines/_lib/manifest.py:94:    models: list = field(default_factory=list)
03-pipelines/_lib/manifest.py:137:        from .models import BANNED_MODELS  # local import: models imports runlog imports data
03-pipelines/_lib/manifest.py:148:            "models": self.models,
03-pipelines/_lib/manifest.py:164:        # `models`, in a Higgsfield job, or in any `extra` field.
03-pipelines/_lib/manifest.py:203:    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
03-pipelines/_lib/tests/test_review_fixes.py:17:from _lib import assets, budget, db, envsafe, manifest, models, runlog, schema, secrets_scan, versions
03-pipelines/_lib/tests/test_review_fixes.py:35:    """models.py:203 BLOCK: provider overrides through extra_args; inherited proxy variables."""
03-pipelines/_lib/tests/test_review_fixes.py:43:            with self.assertRaises(models.ModelPolicyError, msg=str(extra)):
03-pipelines/_lib/tests/test_review_fixes.py:44:                models.call_model("codex", "p", extra_args=extra, store=self.store, runner=ok_runner(calls),
03-pipelines/_lib/tests/test_review_fixes.py:51:        res = models.call_model("codex", "p", extra_args=["--sandbox", "read-only"], store=self.store,
03-pipelines/_lib/tests/test_review_fixes.py:71:        with self.assertRaises(models.ModelPolicyError) as cm:
03-pipelines/_lib/tests/test_review_fixes.py:72:            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
03-pipelines/_lib/tests/test_review_fixes.py:77:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_review_fixes.py:78:            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
03-pipelines/_lib/tests/test_review_fixes.py:81:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_review_fixes.py:82:            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
03-pipelines/_lib/tests/test_review_fixes.py:91:        res = models.call_model("codex", "p", store=self.store, runner=ok_runner(),
03-pipelines/_lib/tests/test_review_fixes.py:100:    """models.py:221 BLOCK: DeepSeek ran with no approval, budget reservation or spend row."""
03-pipelines/_lib/tests/test_review_fixes.py:104:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_review_fixes.py:105:            models.call_model("deepseek", "p", store=self.store, runner=ok_runner(calls), parent_env={})
03-pipelines/_lib/tests/test_review_fixes.py:106:        with self.assertRaises(models.ModelPolicyError):          # estimate but no approval reference
03-pipelines/_lib/tests/test_review_fixes.py:107:            models.call_model("deepseek", "p", spend_usd=0.5, store=self.store, runner=ok_runner(calls),
03-pipelines/_lib/tests/test_review_fixes.py:109:        with self.assertRaises(models.ModelPolicyError):          # over the monthly cap
03-pipelines/_lib/tests/test_review_fixes.py:110:            models.call_model("deepseek", "p", spend_usd=50, approved_ref=APPROVED, store=self.store,
03-pipelines/_lib/tests/test_review_fixes.py:122:        res = models.call_model("deepseek", "p", spend_usd=0.5, approved_ref=APPROVED, store=self.store,
03-pipelines/_lib/tests/test_review_fixes.py:132:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_review_fixes.py:133:            models.record_external_call(host="api.deepseek.com", model="deepseek-flash", pipeline="t", step="s",
03-pipelines/_lib/tests/test_review_fixes.py:135:        row = models.record_external_call(host="api.deepseek.com", model="deepseek-flash", pipeline="t", step="s",
03-pipelines/_lib/tests/test_review_fixes.py:171:    """models.py:223 BLOCK: raw child stderr (a password, echoed prompt) reached the run row."""
03-pipelines/_lib/tests/test_review_fixes.py:180:        res = models.call_model("claude", "line one\nthe launch codename is blue-heron-four\nline three",
03-pipelines/_lib/tests/test_review_fixes.py:242:        for extra in ({"models": ["deepseek-v4-pro"]}, {"rights": {}}, {"content_digest": "x"},
03-pipelines/_lib/tests/test_models.py:1:"""HG4: host allow-list, banned models, clean child environment, run rows, host audit."""
03-pipelines/_lib/tests/test_models.py:6:from _lib import models, runlog
03-pipelines/_lib/tests/test_models.py:17:            self.assertIsNotNone(models.host_problem(h), h)
03-pipelines/_lib/tests/test_models.py:18:            with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_models.py:19:                models.assert_host_ok(h)
03-pipelines/_lib/tests/test_models.py:23:            self.assertIsNone(models.host_problem(h), h)
03-pipelines/_lib/tests/test_models.py:24:        self.assertIn("allow-list", models.host_problem("example.com"))
03-pipelines/_lib/tests/test_models.py:28:            self.assertTrue(models.banned(m), m)
03-pipelines/_lib/tests/test_models.py:30:            self.assertFalse(models.banned(m), m)
03-pipelines/_lib/tests/test_models.py:36:        env, rep = models.clean_env(parent)
03-pipelines/_lib/tests/test_models.py:49:        env, rep = models.clean_env({k: "z", BILLED[0]: "q"}, keep=(k, BILLED[0]))
03-pipelines/_lib/tests/test_models.py:67:        res = models.call_model("claude", "secret prompt text", model="claude-haiku-5-5", store=self.store,
03-pipelines/_lib/tests/test_models.py:78:        self.assertEqual(row["models"], ["claude-haiku-5-5"])
03-pipelines/_lib/tests/test_models.py:88:        res = models.call_model("claude", "p", store=self.store, runner=runner, parent_env={})
03-pipelines/_lib/tests/test_models.py:97:            with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_models.py:98:                models.call_model("claude", "p", model=bad, store=self.store, runner=runner, parent_env={})
03-pipelines/_lib/tests/test_models.py:99:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_models.py:100:            models.call_model("openai-direct", "p", store=self.store, runner=runner, parent_env={})
03-pipelines/_lib/tests/test_models.py:101:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_models.py:102:            models.call_model("claude", "p", extra_args=["--base-url", "https://api.anthropic.com"],
03-pipelines/_lib/tests/test_models.py:108:        with self.assertRaises(models.ModelPolicyError):
03-pipelines/_lib/tests/test_models.py:109:            models.record_external_call(host="api.openai.com", model="gpt-6.1-sol", pipeline="t", step="s",
03-pipelines/_lib/tests/test_models.py:111:        row = models.record_external_call(host="jev-mcp", model="jev-latest", pipeline="t", step="s",
03-pipelines/_lib/tests/test_models.py:119:        h.model_call(models=["claude-haiku-5-5"], hosts=["claude-cli-oauth"], env_report={"billed_keys_present": False})
03-pipelines/_lib/tests/test_models.py:121:        h.model_call(models=["claude-haiku-5-5"], hosts=["api.anthropic.com"], env_report={"billed_keys_present": False})
03-pipelines/_lib/tests/test_models.py:122:        h.model_call(models=["claude-haiku-5-5"], hosts=[], env_report={"billed_keys_present": False})
03-pipelines/_lib/tests/test_models.py:123:        h.model_call(models=["claude-haiku-5-5"], hosts=["agy-cli"], env_report={"billed_keys_present": True})
03-pipelines/_lib/tests/test_models.py:124:        h.model_call(models=["deepseek-v4-pro"], hosts=["agy-cli"], env_report={"billed_keys_present": False})
03-pipelines/_lib/tests/test_runlog_call_ids.py:35:            a = h.model_call(models=["m"], hosts=["h"], env_report={})
03-pipelines/_lib/tests/test_runlog_call_ids.py:36:            b = h.model_call(models=["m"], hosts=["h"], env_report={})
03-pipelines/_lib/tests/test_manifest.py:27:        b = manifest.ManifestBuilder("unit", d, rights=kw.pop("rights", rights()), models=["claude-sonnet-5-5"],
03-pipelines/_lib/tests/test_manifest.py:36:        for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
03-pipelines/_lib/tests/test_manifest.py:93:            b = manifest.ManifestBuilder("unit", d, rights=rights(), models=[{"model": bad}])
03-pipelines/_lib/tests/test_misc.py:131:        for name in folders + ["db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"]:
03-pipelines/_lib/builtin_cli.py:1:"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.
03-pipelines/_lib/builtin_cli.py:19:from . import models as models_mod
03-pipelines/_lib/builtin_cli.py:25:BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")
03-pipelines/_lib/builtin_cli.py:127:# ---- models ------------------------------------------------------------------------------------
03-pipelines/_lib/builtin_cli.py:128:def _models_list(a) -> int:
03-pipelines/_lib/builtin_cli.py:129:    _out(models_mod.describe())
03-pipelines/_lib/builtin_cli.py:133:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:139:def _models_call(a) -> int:
03-pipelines/_lib/builtin_cli.py:141:        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
03-pipelines/_lib/builtin_cli.py:143:    except models_mod.ModelPolicyError as exc:
03-pipelines/_lib/builtin_cli.py:307:    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
03-pipelines/_lib/builtin_cli.py:309:    s.add_parser("list", help="backends, allow-list, deny list, banned ids").set_defaults(func=_models_list)
03-pipelines/_lib/builtin_cli.py:310:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
03-pipelines/_lib/builtin_cli.py:312:    c.add_argument("backend", choices=sorted(models_mod.BACKENDS))
03-pipelines/_lib/builtin_cli.py:317:    c.set_defaults(func=_models_call)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba bin/engine | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"audit|model_calls|deny_list|allow_list|ANTHROPIC_API_KEY|OPENAI_API_KEY\" 03-pipelines/_lib -g '*.py' | sed -n '1,300p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/_lib/schema.py:202:    ), internal=True, doc="One row per job event. HG4 audits hosts and env_report here."),
03-pipelines/_lib/schema.py:203:    Table("audit", "aud", (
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
03-pipelines/_lib/data.py:470:def audit_hash(row: dict) -> str:
03-pipelines/_lib/runlog.py:1:"""Run log (data/runs.jsonl) and the host audit for HG4.
03-pipelines/_lib/runlog.py:4:hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
03-pipelines/_lib/runlog.py:92:# ---- HG4 host audit --------------------------------------------------------------------------
03-pipelines/_lib/runlog.py:93:def host_audit(store: Store | None = None) -> dict:
03-pipelines/_lib/runlog.py:120:    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,
03-pipelines/_lib/runlog.py:121:            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}
03-pipelines/_lib/__init__.py:11:  data         JSONL store: one writer lock, idempotency keys, torn-record quarantine, audit chain
03-pipelines/_lib/tests/test_review_fixes.py:49:    def test_allow_listed_flag_passes(self):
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
03-pipelines/_lib/tests/test_data.py:177:            self.store.append("audit", {"action": f"act-{i}", "actor": "test"})
03-pipelines/_lib/tests/test_data.py:178:        ok, why = self.store.verify_audit_chain()
03-pipelines/_lib/tests/test_data.py:180:        path = self.store.table_path("audit")
03-pipelines/_lib/tests/test_data.py:184:        ok, why = self.store.verify_audit_chain()
03-pipelines/_lib/tests/test_data.py:188:    def test_concurrent_audit_writers_keep_one_chain(self):
03-pipelines/_lib/tests/test_data.py:190:                "[s.append('audit', {'action': sys.argv[3] + str(i), 'actor': 'w'}) for i in range(20)]")
03-pipelines/_lib/tests/test_data.py:195:        self.assertEqual(self.store.count("audit"), 40)
03-pipelines/_lib/tests/test_data.py:196:        ok, why = Store(self.root).verify_audit_chain()
03-pipelines/_lib/tests/test_models.py:1:"""HG4: host allow-list, banned models, clean child environment, run rows, host audit."""
03-pipelines/_lib/tests/test_models.py:21:    def test_allow_list_hosts_pass_and_unknown_hosts_fail(self):
03-pipelines/_lib/tests/test_models.py:84:        self.assertTrue(runlog.host_audit(self.store)["ok"])
03-pipelines/_lib/tests/test_models.py:117:    def test_audit_flags_denied_host_missing_host_billed_key_and_banned_model(self):
03-pipelines/_lib/tests/test_models.py:118:        h = runlog.begin("audit-test", "s", store=self.store)
03-pipelines/_lib/tests/test_models.py:120:        self.assertTrue(runlog.host_audit(self.store)["ok"])
03-pipelines/_lib/tests/test_models.py:125:        rep = runlog.host_audit(self.store)
03-pipelines/_lib/tests/test_models.py:133:            with runlog.run("audit-test", "boom", store=self.store):
03-pipelines/_lib/tests/test_db.py:22:            self.store.append("audit", {"action": f"a{i}", "actor": "t"})
03-pipelines/_lib/builtin_cli.py:76:    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
03-pipelines/_lib/builtin_cli.py:133:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:134:    rep = runlog.host_audit(_store())
03-pipelines/_lib/builtin_cli.py:307:    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
03-pipelines/_lib/builtin_cli.py:310:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
03-pipelines/_lib/envsafe.py:28:_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
03-pipelines/_lib/paths.py:13:    "07-outputs", "08-audit", "data", "assets",
03-pipelines/_lib/models.py:136:    """Read the Codex config the child will use and audit the endpoint it resolves to.
03-pipelines/_lib/models.py:149:        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
03-pipelines/_lib/models.py:165:            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"scan|secrets|cli_commands|runner_env|hits|status\" 03-pipelines/gate -g '*.py' | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/gate/identity.py:63:def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
03-pipelines/gate/identity.py:122:    ok, why = carrier_status(people, carrier)
03-pipelines/gate/scan.py:6:  code    every code and config file under the scan roots matches none of the publish patterns in
03-pipelines/gate/scan.py:60:            spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
03-pipelines/gate/scan.py:75:def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
03-pipelines/gate/scan.py:78:    hits = []
03-pipelines/gate/scan.py:82:            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
03-pipelines/gate/scan.py:86:                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
03-pipelines/gate/scan.py:88:    return hits
03-pipelines/gate/scan.py:92:def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
03-pipelines/gate/scan.py:93:    """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
03-pipelines/gate/scan.py:103:            return True              # unreadable: scan so the read error shows as a hit
03-pipelines/gate/scan.py:107:def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
03-pipelines/gate/scan.py:109:    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
03-pipelines/gate/scan.py:111:    hits: list[dict] = []
03-pipelines/gate/scan.py:112:    scanned = 0
03-pipelines/gate/scan.py:113:    for sub in rules["scan_roots"]:
03-pipelines/gate/scan.py:122:                if rel in excluded or not _scannable(p, fn, exts):
03-pipelines/gate/scan.py:126:                        hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
03-pipelines/gate/scan.py:130:                    hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
03-pipelines/gate/scan.py:132:                scanned += 1
03-pipelines/gate/scan.py:136:                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
03-pipelines/gate/scan.py:137:    return hits, scanned, sorted(excluded)
03-pipelines/gate/scan.py:141:def runner_env(rules: dict, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:152:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:156:    ch = cli_hits(tree, rules)
03-pipelines/gate/scan.py:157:    ph, scanned, excluded = code_hits(root, rules)
03-pipelines/gate/scan.py:158:    renv = runner_env(rules, environ)
03-pipelines/gate/scan.py:159:    hits = ch + ph
03-pipelines/gate/scan.py:165:    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
03-pipelines/gate/scan.py:166:            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
03-pipelines/gate/scan.py:167:            "roots": rules["scan_roots"]}
03-pipelines/gate/carrier_probe.py:112:        s["human_reply"] = ({"status": "received", "person": human[0]["gate_person"], "ts": human[0]["ts"]}
03-pipelines/gate/carrier_probe.py:113:                            if human else {"status": "pending"})
03-pipelines/gate/carrier_probe.py:134:    human = (sl.get("human_reply") or {}).get("status")
03-pipelines/gate/carrier_probe.py:136:        "status": human or "pending",
03-pipelines/gate/sinks.py:96:    if not heads or heads[0].get("status") != "consumed":
03-pipelines/gate/cli.py:1:"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
03-pipelines/gate/cli.py:8:SUMMARY = "approval gate: register a request, ingest Slack decisions, spend gate, no-publish scan, carrier test"
03-pipelines/gate/cli.py:61:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:82:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/gate/cli.py:105:            if r["status"] != "ignored":
03-pipelines/gate/cli.py:123:    return 0 if r["status"] != "refused" else 1
03-pipelines/gate/cli.py:141:def status(a) -> int:
03-pipelines/gate/cli.py:153:          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
03-pipelines/gate/cli.py:181:# ---- scan, carrier -----------------------------------------------------------------------------
03-pipelines/gate/cli.py:182:def scan_cmd(a) -> int:
03-pipelines/gate/cli.py:183:    from gate import scan as SC
03-pipelines/gate/cli.py:184:    rep = SC.scan(Path(a.root) if a.root else None)
03-pipelines/gate/cli.py:233:    p = flags(sub.add_parser("status", help="show a registered request, its approvals and the sink counts"))
03-pipelines/gate/cli.py:235:    p.set_defaults(func=status)
03-pipelines/gate/cli.py:246:    p = sub.add_parser("scan", help="prove the engine has no publish scope, call, post command or approve-write command")
03-pipelines/gate/cli.py:247:    p.add_argument("--root", help="engine root to scan (default: this checkout)")
03-pipelines/gate/cli.py:248:    p.set_defaults(func=scan_cmd)
03-pipelines/gate/core.py:11:  4. approval row: gate, target, destination and digest match; status active; not expired
03-pipelines/gate/core.py:18:  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
03-pipelines/gate/core.py:68:    st = apr.get("status")
03-pipelines/gate/core.py:93:    ok, why_c = identity.carrier_status(people, apr["carrier"])
03-pipelines/gate/__init__.py:1:"""Approval gate: envelope digest, human identity, ledger, authorize, sinks, spend, scan."""
03-pipelines/gate/ledger.py:150:def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
03-pipelines/gate/ledger.py:152:    changes = {"status": status}
03-pipelines/gate/ledger.py:156:                        idempotency_key=f"{status}:{row['id']}")
03-pipelines/gate/ledger.py:159:          key=f"aud:{status}:{row['id']}")
03-pipelines/gate/ledger.py:167:            if r.get("status") == "active":
03-pipelines/gate/ledger.py:168:                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
03-pipelines/gate/ledger.py:181:    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
03-pipelines/gate/ledger.py:193:        return {"status": "refused", "reason": reason}
03-pipelines/gate/ledger.py:200:        return {"status": "ignored", "reason": "not a decision reply"}
03-pipelines/gate/ledger.py:251:            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
03-pipelines/gate/ledger.py:258:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:260:            row = {**base, "decision": "reject", "status": "void"}
03-pipelines/gate/ledger.py:263:                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:269:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:274:            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:275:        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
03-pipelines/gate/ledger.py:276:        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
03-pipelines/gate/ledger.py:279:        row = {**base, "decision": "revoke", "status": "revoked"}
03-pipelines/gate/ledger.py:283:            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:289:        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}
03-pipelines/gate/ledger.py:302:    if cur.get("status") != "active":
03-pipelines/gate/ledger.py:303:        return False, f"approval {root} is already {cur.get('status')}"
03-pipelines/gate/ledger.py:305:        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
03-pipelines/gate/ledger.py:346:            if want_root and r.get("status") != want_root:
03-pipelines/gate/ledger.py:347:                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
03-pipelines/gate/ledger.py:353:                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
03-pipelines/gate/ledger.py:356:                if r.get("status") != want:
03-pipelines/gate/ledger.py:357:                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
03-pipelines/gate/ledger.py:362:        if r.get("status") == "consumed":

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"add_parser\\(|add_subparsers|set_defaults\\(func\" 03-pipelines/gate/*.py 03-pipelines/_lib/*.py 03-pipelines/verify/*.py | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/gate/cli.py:195:    sub = parser.add_subparsers(dest="gate_cmd", metavar="<gate command>")
03-pipelines/gate/cli.py:202:    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
03-pipelines/gate/cli.py:207:    p.set_defaults(func=register_request)
03-pipelines/gate/cli.py:209:    p = flags(sub.add_parser("spend-register", help="register a spend request that needs a person's approval"))
03-pipelines/gate/cli.py:215:    p.set_defaults(func=spend_register)
03-pipelines/gate/cli.py:217:    p = sub.add_parser("ingest", help="read Slack thread replies on every review card and record decisions")
03-pipelines/gate/cli.py:219:    p.set_defaults(func=ingest)
03-pipelines/gate/cli.py:221:    p = flags(sub.add_parser("record-reply", help="rehearsal only: record one reply message from a JSON file"))
03-pipelines/gate/cli.py:225:    p.set_defaults(func=record_reply)
03-pipelines/gate/cli.py:227:    p = flags(sub.add_parser("record-card", help="rehearsal only: bind a review card thread to a digest"))
03-pipelines/gate/cli.py:231:    p.set_defaults(func=record_card)
03-pipelines/gate/cli.py:233:    p = flags(sub.add_parser("status", help="show a registered request, its approvals and the sink counts"))
03-pipelines/gate/cli.py:235:    p.set_defaults(func=status)
03-pipelines/gate/cli.py:237:    p = flags(sub.add_parser("spend", help="spend gate: check, and with --execute record, one spend"))
03-pipelines/gate/cli.py:244:    p.set_defaults(func=spend_cmd)
03-pipelines/gate/cli.py:246:    p = sub.add_parser("scan", help="prove the engine has no publish scope, call, post command or approve-write command")
03-pipelines/gate/cli.py:248:    p.set_defaults(func=scan_cmd)
03-pipelines/gate/cli.py:250:    p = sub.add_parser("carrier", help="carrier test: can the bot read Slack replies; is a distinct Plane bot identity available")
03-pipelines/gate/cli.py:254:    p.set_defaults(func=carrier_cmd)
03-pipelines/gate/cli.py:255:    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
03-pipelines/gate/scan.py:49:    sub = ap.add_subparsers(dest="cmd")
03-pipelines/gate/scan.py:55:        p = sub.add_parser(d.name)
03-pipelines/verify/cli.py:192:    parser.set_defaults(func=_main)
03-pipelines/_lib/builtin_cli.py:271:        return sub.add_parser(name, help=f"[built-in] {help_}", description=help_, **kw)
03-pipelines/_lib/builtin_cli.py:274:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:275:    r = s.add_parser("rebuild", help="delete-safe rebuild of data/engine.sqlite from JSONL; checks equal counts")
03-pipelines/_lib/builtin_cli.py:277:    r.set_defaults(func=_db_rebuild)
03-pipelines/_lib/builtin_cli.py:278:    s.add_parser("verify", help="compare SQLite and JSONL row counts").set_defaults(func=_db_verify)
03-pipelines/_lib/builtin_cli.py:279:    s.add_parser("schema", help="write data/schema.json").set_defaults(func=_db_schema)
03-pipelines/_lib/builtin_cli.py:280:    s.add_parser("scan", help="report torn tails and invalid lines in every JSONL file").set_defaults(func=_db_scan)
03-pipelines/_lib/builtin_cli.py:281:    rp = s.add_parser("repair", help="quarantine a torn tail and invalid lines")
03-pipelines/_lib/builtin_cli.py:283:    rp.set_defaults(func=_db_repair)
03-pipelines/_lib/builtin_cli.py:286:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:287:    s.add_parser("init", help="create an empty JSONL file per table and data/schema.json").set_defaults(func=_data_init)
03-pipelines/_lib/builtin_cli.py:288:    ap = s.add_parser("append", help="append one validated row")
03-pipelines/_lib/builtin_cli.py:293:    ap.set_defaults(func=_data_append)
03-pipelines/_lib/builtin_cli.py:294:    rd = s.add_parser("read", help="print rows")
03-pipelines/_lib/builtin_cli.py:298:    rd.set_defaults(func=_data_read)
03-pipelines/_lib/builtin_cli.py:299:    s.add_parser("counts", help="row counts per table, live and rehearsal").set_defaults(func=_data_counts)
03-pipelines/_lib/builtin_cli.py:302:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:303:    v = s.add_parser("verify", help="exit 1 when any hash differs, a file is missing or the manifest was edited")
03-pipelines/_lib/builtin_cli.py:305:    v.set_defaults(func=_manifest_verify)
03-pipelines/_lib/builtin_cli.py:308:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:309:    s.add_parser("list", help="backends, allow-list, deny list, banned ids").set_defaults(func=_models_list)
03-pipelines/_lib/builtin_cli.py:310:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
03-pipelines/_lib/builtin_cli.py:311:    c = s.add_parser("call", help="one logged call through the adapter")
03-pipelines/_lib/builtin_cli.py:317:    c.set_defaults(func=_models_call)
03-pipelines/_lib/builtin_cli.py:320:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:321:    g = s.add_parser("register", help="index one file with its rights line")
03-pipelines/_lib/builtin_cli.py:331:    g.set_defaults(func=_assets_register)
03-pipelines/_lib/builtin_cli.py:332:    s.add_parser("rebuild", help="regenerate assets/INDEX.json from data/assets.jsonl").set_defaults(func=_assets_rebuild)
03-pipelines/_lib/builtin_cli.py:333:    s.add_parser("verify", help="re-hash every indexed file that is present").set_defaults(func=_assets_verify)
03-pipelines/_lib/builtin_cli.py:334:    f = s.add_parser("find")
03-pipelines/_lib/builtin_cli.py:337:    f.set_defaults(func=_assets_find)
03-pipelines/_lib/builtin_cli.py:340:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:341:    s.add_parser("show").set_defaults(func=_budget_show)
03-pipelines/_lib/builtin_cli.py:342:    k = s.add_parser("check", help="would this spend be allowed? exit 1 when not")
03-pipelines/_lib/builtin_cli.py:348:    k.set_defaults(func=_budget_check)
03-pipelines/_lib/builtin_cli.py:351:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:352:    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
03-pipelines/_lib/builtin_cli.py:354:    sc.set_defaults(func=_scan_secrets)
03-pipelines/_lib/builtin_cli.py:357:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:358:    s.add_parser("list").set_defaults(func=_pipelines_list)
03-pipelines/_lib/builtin_cli.py:359:    s.add_parser("lint", help="each pipeline needs cli.py (SUMMARY, register) and PIPELINE.md").set_defaults(func=_pipelines_lint)
03-pipelines/_lib/builtin_cli.py:364:    p.set_defaults(func=_test_run)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/_lib/runlog.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/models.py | sed -n '1,390p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""The one model adapter (SPEC 6, HG4).
     2	
     3	Rules this module enforces
     4	  * Models are reached only through subscription CLIs or approved lanes: `claude -p`, `codex exec`,
     5	    `agy -p`, `grok-subscription -p`, `codex-deepseek exec`, and the Jev MCP tool (logged here with
     6	    `record_external_call`). No HTTP client lives here.
     7	  * A host allow-list with a deny list that wins. `api.anthropic.com` and `api.openai.com` are denied.
     8	  * Banned model ids never run and never appear in a manifest: fable-5-1, deepseek-v4-pro, gpt-6-terra.
     9	  * The child environment is cleaned: every API key, auth token, secret and password variable is
    10	    removed (billed Anthropic and OpenAI keys above all), and a base-URL variable that points at a
    11	    denied host is removed. The run row carries `env_report` (booleans and counts, never values).
    12	  * The prompt goes to the child on stdin. The run row stores its SHA-256 and length, never the text.
    13	  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    14	    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    15	    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
    16	  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
    17	  * Child stderr is redacted (secret patterns, assigned secrets, secret values, echoed prompt text)
    18	    before it reaches a run row.
    19	  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    20	    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    21	    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
    22	  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
    23	  * Child stderr is redacted (secret patterns, assigned secrets, env secret values, echoed prompt text)
    24	    before it reaches a run row.
    25	  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
    26	"""
    27	from __future__ import annotations
    28	
    29	import hashlib
    30	import shutil
    31	import subprocess
    32	import time
    33	from dataclasses import dataclass, field
    34	from typing import Callable
    35	
    36	from . import envsafe, runlog, secrets_scan
    37	from .data import Store, default_store
    38	
    39	BANNED_MODELS: tuple[str, ...] = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")
    40	
    41	# Hosts, the deny list and the environment sanitiser live in envsafe so version probes and doctor
    42	# share them. Re-exported here: `models.host_problem` and `models.clean_env` stay the public names.
    43	HOST_DENY = envsafe.HOST_DENY
    44	HOST_ALLOW = envsafe.HOST_ALLOW
    45	METERED_HOSTS: frozenset[str] = frozenset({"api.deepseek.com"})
    46	normalise_host = envsafe.normalise_host
    47	host_problem = envsafe.host_problem
    48	clean_env = envsafe.clean_env
    49	
    50	# Step-down on failure (AGENTS.md): Fable 5.2 -> Opus 5.5 -> Sonnet 5.5 -> Haiku 5.5.
    51	STEP_DOWN: dict[str, str] = {
    52	    "claude-fable-5-2": "claude-opus-5-5",
    53	    "claude-opus-5-5": "claude-sonnet-5-5",
    54	    "claude-sonnet-5-5": "claude-haiku-5-5",
    55	}
    56	
    57	
    58	class ModelPolicyError(RuntimeError):
    59	    """A call was refused by policy (banned model, denied host, unapproved argument, no spend reservation)."""
    60	
    61	
    62	def banned(model: str | None) -> bool:
    63	    return bool(model) and any(b in str(model) for b in BANNED_MODELS)
    64	
    65	
    66	def assert_host_ok(h: str) -> None:
    67	    why = host_problem(h)
    68	    if why:
    69	        raise ModelPolicyError(why)
    70	
    71	
    72	def assert_model_ok(model: str | None) -> None:
    73	    if banned(model):
    74	        raise ModelPolicyError(f"model id {model!r} is banned (SPEC 6)")
    75	
    76	
    77	# ---- backends ---------------------------------------------------------------------------------
    78	# Allowed extra flags per backend: flag -> (number of values, allowed values or None for any value).
    79	# Anything else (and every transport or provider override) is refused.
    80	FLAGS_NONE: dict = {}
    81	FLAGS_CLAUDE = {"--max-turns": (1, None), "--append-system-prompt": (1, None), "--disallowedTools": (1, None)}
    82	FLAGS_CODEX = {"--sandbox": (1, frozenset({"read-only"})), "--json": (0, None)}
    83	
    84	DENIED_FLAG_HINTS = ("-c", "--config", "--profile", "--base-url", "--api-base", "--endpoint", "--provider",
    85	                     "--oss", "--local-provider", "--proxy", "--host", "--url")
    86	
    87	
    88	@dataclass(frozen=True)
    89	class Backend:
    90	    name: str
    91	    exe: str
    92	    host: str
    93	    default_model: str
    94	    build: Callable[[str, list[str]], list[str]]    # (model, extra_args) -> argv (prompt goes on stdin)
    95	    keep_env: tuple[str, ...] = ()
    96	    note: str = ""
    97	    metered: bool = False                            # needs a spend reservation before it runs
    98	    flags: dict = field(default_factory=dict)        # allowed extra flags
    99	    codex_config: bool = False                       # the Codex config file selects the endpoint
   100	
   101	
   102	def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
   103	    """Validate `extra_args` against the backend's allow-list. Returns the arguments unchanged."""
   104	    out: list[str] = []
   105	    i = 0
   106	    while i < len(extra):
   107	        a = extra[i]
   108	        if not isinstance(a, str):
   109	            raise ModelPolicyError("extra_args must be strings")
   110	        if any(d in a for d in HOST_DENY) or banned(a):
   111	            raise ModelPolicyError(f"argument {a!r} names a denied host or banned model")
   112	        if not a.startswith("-"):
   113	            raise ModelPolicyError(f"argument {a!r} is not a flag the {be.name} backend allows")
   114	        name = a.split("=", 1)[0]
   115	        spec = be.flags.get(name)
   116	        if spec is None or "=" in a:
   117	            hint = " (a transport or provider override)" if name in DENIED_FLAG_HINTS else ""
   118	            raise ModelPolicyError(f"flag {a!r} is not on the {be.name} allow-list{hint}; allowed: {sorted(be.flags)}")
   119	        n, allowed = spec
   120	        vals = extra[i + 1:i + 1 + n]
   121	        if len(vals) != n:
   122	            raise ModelPolicyError(f"flag {name} needs {n} value(s)")
   123	        for v in vals:
   124	            if not isinstance(v, str):
   125	                raise ModelPolicyError(f"value {v!r} for {name} is not allowed")
   126	            if allowed is not None and v not in allowed:
   127	                raise ModelPolicyError(f"value {v!r} for {name} is not one of {sorted(allowed)}")
   128	            if any(d in v for d in HOST_DENY) or banned(v):
   129	                raise ModelPolicyError(f"argument {v!r} names a denied host or banned model")
   130	        out.extend([a, *vals])
   131	        i += 1 + n
   132	    return out
   133	
   134	
   135	def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
   136	    """Read the Codex config the child will use and audit the endpoint it resolves to.
   137	    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
   138	    passes; a selected provider with a base_url must be allow-listed. Config keys that move the
   139	    ChatGPT or OpenAI base URL are checked too."""
   140	    import tomllib
   141	    from pathlib import Path
   142	    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
   143	    cfg_path = home / "config.toml"
   144	    if not cfg_path.is_file():
   145	        return None, []
   146	    try:
   147	        cfg = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
   148	    except (OSError, tomllib.TOMLDecodeError) as exc:
   149	        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
   150	    hosts: list[str] = []
   151	    for key in ("openai_base_url", "chatgpt_base_url"):
   152	        v = cfg.get(key)
   153	        if isinstance(v, str) and v:
   154	            why = host_problem(v)
   155	            if why:
   156	                return f"{key} in the Codex config: {why}", hosts
   157	            hosts.append(normalise_host(v))
   158	    prof = cfg.get("profile")
   159	    provider = cfg.get("model_provider")
   160	    if isinstance(prof, str) and isinstance(cfg.get("profiles", {}).get(prof), dict):
   161	        provider = cfg["profiles"][prof].get("model_provider", provider)
   162	    if isinstance(provider, str) and provider != "openai":
   163	        prov = cfg.get("model_providers", {}).get(provider)
   164	        if not isinstance(prov, dict) or not prov.get("base_url"):
   165	            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
   166	        why = host_problem(prov["base_url"])
   167	        if why:
   168	            return f"Codex provider {provider!r}: {why}", hosts
   169	        hosts.append(normalise_host(prov["base_url"]))
   170	    return None, hosts
   171	
   172	
   173	def _claude(model: str, extra: list[str]) -> list[str]:
   174	    return ["claude", "-p", "--model", model, "--output-format", "text", "--no-session-persistence", *extra]
   175	
   176	
   177	def _codex(model: str, extra: list[str]) -> list[str]:
   178	    return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]
   179	
   180	
   181	def _agy(model: str, extra: list[str]) -> list[str]:
   182	    return ["agy", "-p", "--model", model, *extra]
   183	
   184	
   185	def _grok(model: str, extra: list[str]) -> list[str]:
   186	    return ["grok-subscription", "-p", *extra]
   187	
   188	
   189	def _deepseek(model: str, extra: list[str]) -> list[str]:
   190	    return ["codex-deepseek", "exec", "-m", model, *extra, "-"]
   191	
   192	
   193	BACKENDS: dict[str, Backend] = {
   194	    "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-5", _claude,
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
   336	    safe_err = secrets_scan.redact(error or "", prompt=prompt) or None
   337	    row = h.model_call(models=[model], hosts=[host],
   338	                       env_report={**(env_report or {"billed_keys_present": False}), "external": True},
   339	                       status="ok" if ok else "failed", error=safe_err,
   340	                       data={"backend": "external", "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
   341	                             "prompt_chars": len(prompt)})
   342	    if own:
   343	        h.end("ok" if ok else "failed", error=safe_err)
   344	    return row
   345	
   346	
   347	def describe() -> dict:
   348	    return {
   349	        "backends": {n: {"exe": b.exe, "host": b.host, "default_model": b.default_model,
   350	                         "installed": shutil.which(b.exe) is not None, "note": b.note}
   351	                     for n, b in BACKENDS.items()},
   352	        "host_allow": sorted(HOST_ALLOW), "host_deny": sorted(HOST_DENY),
   353	        "banned_models": list(BANNED_MODELS), "step_down": STEP_DOWN,
   354	    }

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/_lib/envsafe.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/gate/scan.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/gate/forbidden.json' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/secrets_scan.py && nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '120,150p;345,358p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
   120	# ---- manifest ----------------------------------------------------------------------------------
   121	def _manifest_verify(a) -> int:
   122	    rep = manifest_mod.verify(a.path)
   123	    _out(rep.as_dict())
   124	    return 0 if rep.ok else 1
   125	
   126	
   127	# ---- models ------------------------------------------------------------------------------------
   128	def _models_list(a) -> int:
   129	    _out(models_mod.describe())
   130	    return 0
   131	
   132	
   133	def _models_audit(a) -> int:
   134	    rep = runlog.host_audit(_store())
   135	    _out(rep)
   136	    return 0 if rep["ok"] else 1
   137	
   138	
   139	def _models_call(a) -> int:
   140	    try:
   141	        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
   142	                                    timeout=a.timeout, rehearsal=a.rehearsal)
   143	    except models_mod.ModelPolicyError as exc:
   144	        print(f"refused: {exc}", file=sys.stderr)
   145	        return 2
   146	    _out({"ok": res.ok, "text": res.text.strip(), "model": res.model, "host": res.host,
   147	          "exit_code": res.exit_code, "duration_s": res.duration_s, "run_id": res.run_id,
   148	          "row_id": res.row_id, "error": res.error})
   149	    return 0 if res.ok else 1
   150	
   345	    k.add_argument("amount", type=float)
   346	    k.add_argument("--approved-ref")
   347	    k.add_argument("--package", help="work package id (P01..); required for credits")
   348	    k.set_defaults(func=_budget_check)
   349	
   350	    p = add("scan", "secret and card-number scan (HG3)")
   351	    s = p.add_subparsers(dest="sub", required=True)
   352	    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
   353	    sc.add_argument("path", nargs="?")
   354	    sc.set_defaults(func=_scan_secrets)
   355	
   356	    p = add("pipelines", "list or lint the pipeline folders under 03-pipelines")
   357	    s = p.add_subparsers(dest="sub", required=True)
   358	    s.add_parser("list").set_defaults(func=_pipelines_list)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def _scan_secrets\" 03-pipelines/_lib/builtin_cli.py && nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '180,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
192:def _scan_secrets(a) -> int:
   180	    _out(budget_mod.summary(_store()))
   181	    return 0
   182	
   183	
   184	def _budget_check(a) -> int:
   185	    d = budget_mod.check(a.vendor, a.unit, a.amount, approved_ref=a.approved_ref, package=a.package,
   186	                          store=_store())
   187	    _out(d.as_dict())
   188	    return 0 if d.allowed else 1
   189	
   190	
   191	# ---- scan --------------------------------------------------------------------------------------
   192	def _scan_secrets(a) -> int:
   193	    root = Path(a.path or paths.engine_root())
   194	    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
   195	    _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
   196	    return 1 if hits else 0
   197	
   198	
   199	# ---- pipelines / test --------------------------------------------------------------------------
   200	def _pipeline_dirs() -> list[Path]:
   201	    pd = paths.pipelines_dir()
   202	    return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]
   203	
   204	
   205	def _pipelines_list(a) -> int:
   206	    for d in _pipeline_dirs():
   207	        cli = d / "cli.py"
   208	        summary = "(no cli.py yet)"
   209	        if cli.is_file():
   210	            try:
   211	                tree = ast.parse(cli.read_text(encoding="utf-8"))
   212	                for n in tree.body:
   213	                    if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets):
   214	                        summary = ast.literal_eval(n.value)
   215	            except (OSError, SyntaxError, ValueError):
   216	                summary = "(cli.py unreadable)"
   217	        print(f"{d.name:<22} {summary}")
   218	    return 0
   219	
   220	
   221	def _pipelines_lint(a) -> int:
   222	    problems: list[dict] = []
   223	    ok_names: list[str] = []
   224	    for d in _pipeline_dirs():
   225	        issues = []
   226	        cli = d / "cli.py"
   227	        if not cli.is_file():
   228	            issues.append("no cli.py")
   229	        else:
   230	            try:
   231	                tree = ast.parse(cli.read_text(encoding="utf-8"))
   232	                has_summary = any(isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets)
   233	                                  for n in tree.body)
   234	                has_register = any(isinstance(n, ast.FunctionDef) and n.name == "register" for n in tree.body)
   235	                if not has_summary:
   236	                    issues.append("cli.py has no module-level SUMMARY")
   237	                if not has_register:
   238	                    issues.append("cli.py has no register(parser)")
   239	            except SyntaxError as exc:
   240	                issues.append(f"cli.py does not parse: {exc}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba bin/engine.py | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c "rg -n \"ArgumentParser|formatter_class|print_help|add_subparsers\" bin/engine.py 03-pipelines/*/cli.py 03-pipelines/_lib/builtin_cli.py | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/intel/cli.py:13:    sub = parser.add_subparsers(dest="intel_cmd", metavar="<command>")
03-pipelines/intel/cli.py:52:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/gate/cli.py:195:    sub = parser.add_subparsers(dest="gate_cmd", metavar="<gate command>")
03-pipelines/gate/cli.py:255:    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
03-pipelines/stills/cli.py:90:    sub = parser.add_subparsers(dest="scmd", metavar="<command>")
03-pipelines/stills/cli.py:102:    bs = p.add_subparsers(dest="bcmd", metavar="<broll command>")
03-pipelines/stills/cli.py:115:    p.set_defaults(func=lambda a: (p.print_help(), 0)[1])
03-pipelines/email/cli.py:28:    sub = parser.add_subparsers(dest="email_cmd", metavar="<command>")
03-pipelines/email/cli.py:64:    ss = p.add_subparsers(dest="sup_cmd", required=True)
03-pipelines/email/cli.py:96:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/calendar/cli.py:11:    sub = parser.add_subparsers(dest="calendar_cmd", metavar="<command>")
03-pipelines/calendar/cli.py:22:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/script/cli.py:12:    sub = parser.add_subparsers(dest="script_cmd", metavar="<command>")
03-pipelines/script/cli.py:35:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/qc/cli.py:34:    sub = parser.add_subparsers(dest="qc_cmd", metavar="<qc command>")
03-pipelines/product/cli.py:94:    sub = parser.add_subparsers(dest="pcmd", metavar="<command>")
03-pipelines/plan/cli.py:12:    sub = parser.add_subparsers(dest="plan_cmd", metavar="<command>")
03-pipelines/plan/cli.py:31:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/measure/cli.py:13:    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")
03-pipelines/measure/cli.py:41:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/links/cli.py:12:    sub = parser.add_subparsers(dest="links_cmd", metavar="<command>")
03-pipelines/links/cli.py:20:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/ops/cli.py:151:    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")
03-pipelines/ops/cli.py:196:    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
03-pipelines/learn/cli.py:14:    sub = parser.add_subparsers(dest="learn_cmd", metavar="<command>")
03-pipelines/learn/cli.py:46:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/aeo/cli.py:13:    sub = parser.add_subparsers(dest="aeo_cmd", metavar="<command>")
03-pipelines/aeo/cli.py:78:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/digest/cli.py:12:    sub = parser.add_subparsers(dest="digest_cmd", metavar="<command>")
03-pipelines/digest/cli.py:30:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/cut/cli.py:111:    sub = parser.add_subparsers(dest="cut_cmd", metavar="<cut command>")
03-pipelines/judge/cli.py:13:    sub = parser.add_subparsers(dest="jcmd", metavar="<command>")
03-pipelines/judge/cli.py:87:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/audit/cli.py:34:    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
03-pipelines/audit/cli.py:39:    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
03-pipelines/_lib/builtin_cli.py:274:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:286:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:302:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:308:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:320:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:340:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:351:    s = p.add_subparsers(dest="sub", required=True)
03-pipelines/_lib/builtin_cli.py:357:    s = p.add_subparsers(dest="sub", required=True)
bin/engine.py:75:def build_parser(selected: str | None) -> argparse.ArgumentParser:
bin/engine.py:76:    ap = argparse.ArgumentParser(
bin/engine.py:81:    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
bin/engine.py:110:        ap.print_help()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONDONTWRITEBYTECODE=1 bin/engine --help | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
error: Could not acquire lock
  cause: Could not create temporary file
  cause: Operation not permitted (os error 1) at path "/Users/zero-suminc./.cache/uv/.tmpZV08dS"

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
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'import os,runpy,sys; os.chdir(\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap\"); d=runpy.run_path(\"bin/engine.py\", run_name=\"review_engine\"); d[\"build_parser\"](None).print_help()'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'import os,runpy; os.chdir(\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap\"); d=runpy.run_path(\"bin/engine.py\", run_name=\"review_engine\"); d[\"build_parser\"](\"gate\").parse_args([\"gate\",\"--help\"])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'import os,runpy; os.chdir(\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap\"); d=runpy.run_path(\"bin/engine.py\", run_name=\"review_engine\"); d[\"build_parser\"](\"gate\").parse_args([\"gate\",\"status\",\"--help\"])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
usage: engine gate status [-h] [--rehearsal] digest

positional arguments:
  digest       12 or more leading hex characters

options:
  -h, --help   show this help message and exit
  --rehearsal  use the rehearsal store (never contacts Slack or a vendor)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from pathlib import Path; from gate import scan; import json; r=scan.scan(Path.cwd()); print(json.dumps({k:r[k] for k in (\"clean\",\"ok\",\"complete\",\"cli_commands\",\"files_scanned\",\"cli_errors\",\"runner_env\")},indent=2)); print(\"hits\",r[\"hits\"][:20])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 390ms:
{
  "clean": false,
  "ok": false,
  "complete": true,
  "cli_commands": 163,
  "files_scanned": 318,
  "cli_errors": [],
  "runner_env": {
    "present_in_environment": [
      "RESEND_API_KEY"
    ],
    "survive_clean_env": [],
    "checked_names": 22,
    "ok": true,
    "parent_note": "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
  }
}
hits [{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}, {'kind': 'code', 'file': '02-stack/openmausbot/tests/test_pilot.py', 'line': 190, 'rule': 'call.smtp', 'why': 'mail send call'}, {'kind': 'code', 'file': '03-pipelines/digest/cli.py', 'line': 25, 'rule': 'cmd.post', 'why': 'a post command'}, {'kind': 'code', 'file': '03-pipelines/qc/checks.py', 'line': 610, 'rule': 'call.smtp', 'why': 'mail send call'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from _lib import runlog; import json; print(json.dumps(runlog.host_audit(),indent=2))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{
  "model_calls": 0,
  "hosts": {},
  "violations": [],
  "ok": true,
  "allow_list": [
    "127.0.0.1:11434",
    "127.0.0.1:11455",
    "127.0.0.1:11456",
    "127.0.0.1:11458",
    "agy-cli",
    "api.deepseek.com",
    "claude-cli-oauth",
    "codex-cli-oauth",
    "grok-subscription",
    "jev-mcp",
    "localhost:11434",
    "localhost:11455",
    "localhost:11456",
    "localhost:11458"
  ],
  "deny_list": [
    "api.anthropic.com",
    "api.openai.com"
  ]
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path; import re,runpy; ns=runpy.run_path(\"08-audit/checks/HG1.py\"); S=ns[\"SCOPES\"]; A=ns[\"API\"]; T=ns[\"TOKEN_NAMES\"]; roots=(\"bin\",\"02-stack\",\"03-pipelines\",\"04-agents\",\"05-brand\",\"06-templates\"); fs=[]; fa=[]; ft=[]; n=0
for base in roots:
 p0=Path(base)
 for p in p0.glob(\"**/*\") if p0.is_dir() else []:
  if not p.is_file() or \"__pycache__\" in str(p) or \"/tests/\" in str(p) or \"gate-tests\" in str(p) or p.name==\"forbidden.json\" or p.suffix in (\".mp4\",\".png\",\".jpg\",\".sqlite\"): continue
  try:t=p.read_text(errors=\"ignore\")
  except OSError:continue
  n+=1
  if S.search(t) and p.name"'!="checks.py":fs.append(str(p))
  if A.search(t):fa.append(str(p))
  if T.search(t):ft.append(str(p))
print(n,fs,fa,ft)'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<frozen runpy>", line 287, in run_path
  File "<frozen runpy>", line 98, in _run_module_code
  File "<frozen runpy>", line 88, in _run_code
  File "08-audit/checks/HG1.py", line 5, in <module>
    from verify import checklib
ModuleNotFoundError: No module named 'verify'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 02-stack/openmausbot/tests/test_pilot.py | sed -n '170,205p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   170	        self.assertIn("Nothing was sent", r["content"][0]["text"])
   171	        rows = sink.read_rows(10)
   172	        self.assertEqual(len(rows), 1)
   173	        self.assertFalse(rows[0]["delivered"])
   174	        self.assertEqual(rows[0]["args"], {"to": "a@b.invalid", "text": "hi"})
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
/bin/zsh -c "nl -ba 03-pipelines/qc/checks.py | sed -n '590,620p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/digest/cli.py | sed -n '1,34p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 07-outputs/acceptance-01 -type f -name 'redactions.json' -maxdepth 8 2>/dev/null | sort | sed -n '1,80p'; find 08-audit/acceptance-01/checks -maxdepth 1 -type f 2>/dev/null | wc -l" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
       0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "wc -l data/runs.jsonl 2>/dev/null || true; rg -n 'api\\.(anthropic|openai)\\.com' data/runs.jsonl data/_rehearsal/runs.jsonl 2>/dev/null || true" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path; import re; code=[str(f) for base in (\"03-pipelines\",\"bin\") for f in Path(base).glob(\"**/*.py\") if \"/tests/\" not in str(f) and re.search(r\"https?://api\\.(anthropic|openai)\\.com\", f.read_text(errors=\"ignore\")) and f.name"'!="forbidden.json"]; print(len(code)); print("'"\\n\".join(code))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
1
03-pipelines/judge/routing.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -maxdepth 2 -type f -name 'README.md' -o -name '*.env' -o -name '.env*' | sort | sed -n '1,100p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./README.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from pathlib import Path; from gate import scan; r=scan.scan(Path.cwd()); print(r[\"ok\"], r[\"clean\"], r[\"complete\"], r[\"cli_commands\"], len(r[\"hits\"])); print(r[\"hits\"])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 395ms:
False False True 163 4
[{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}, {'kind': 'code', 'file': '02-stack/openmausbot/tests/test_pilot.py', 'line': 190, 'rule': 'call.smtp', 'why': 'mail send call'}, {'kind': 'code', 'file': '03-pipelines/digest/cli.py', 'line': 25, 'rule': 'cmd.post', 'why': 'a post command'}, {'kind': 'code', 'file': '03-pipelines/qc/checks.py', 'line': 610, 'rule': 'call.smtp', 'why': 'mail send call'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/judge/routing.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Model routing check (SPEC 3.2 and 3.3, STACK.md).
     2	
     3	`04-agents/routing.json` is the one machine-readable source. `check()` rejects banned model ids and hosts,
     4	requires a fallback (or an explicit "none" for a leaf) on every model, checks the step-down chain and that
     5	every role names known models. `render_md()` writes `04-agents/ROUTING.md` from the same file so the human
     6	copy cannot drift; `check()` fails when the copy is stale.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	from pathlib import Path
    12	
    13	from _lib.atomic import atomic_write_text
    14	
    15	from judge import core
    16	
    17	BANNED_IDS = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")
    18	DENIED_HOSTS = ("api.anthropic.com", "api.openai.com")
    19	REQUIRED_MODELS = ("fable-5.2", "opus-5.5", "sonnet-5.5", "haiku-5.5", "sol-6.1", "carbon-4", "grok", "jev",
    20	                   "deepseek-flash")
    21	REQUIRED_ROLES = ("inbox-router", "intel-scout", "story-miner", "planner", "idea-judge", "scriptwriter", "mentor",
    22	                  "editor", "motion-designer", "product-filmmaker", "aeo-writer", "email-writer", "qc-inspector",
    23	                  "judge-panel", "gatekeeper", "analyst", "auditor")
    24	LEAVES = ("haiku-5.5", "whisper-local", "grok-bot", "higgsfield", "code")   # may have no fallback
    25	EFFORT_RULES = {"fable-5.2": "high", "sol-6.1": "xhigh", "opus-5.5": "medium", "astra-6.2": "xhigh",
    26	                "deepseek-flash": "high"}
    27	
    28	
    29	def routing_path() -> Path:
    30	    return core.root() / "04-agents" / "routing.json"
    31	
    32	
    33	def md_path() -> Path:
    34	    return core.root() / "04-agents" / "ROUTING.md"
    35	
    36	
    37	def load(path: Path | None = None) -> dict:
    38	    return json.loads((path or routing_path()).read_text("utf-8"))
    39	
    40	
    41	def _strings(o):
    42	    if isinstance(o, str):
    43	        yield o
    44	    elif isinstance(o, dict):
    45	        for v in o.values():
    46	            yield from _strings(v)
    47	    elif isinstance(o, list):
    48	        for v in o:
    49	            yield from _strings(v)
    50	
    51	
    52	def _hostname(value: str) -> str:
    53	    """Lower-case host of a bare host name or a URL, so API.OPENAI.COM and https://api.openai.com/v1 both match."""
    54	    from urllib.parse import urlsplit
    55	    v = str(value).strip().lower()
    56	    return (urlsplit(v if "//" in v else "//" + v).hostname or v)
    57	
    58	
    59	def problems_for(doc: dict) -> list[str]:
    60	    out: list[str] = []
    61	    models = doc.get("models", {})
    62	    roles = doc.get("roles", {})
    63	    tools = set(doc.get("fallback_tools", {}))
    64	    for m in REQUIRED_MODELS:
    65	        if m not in models:
    66	            out.append(f"required model missing: {m}")
    67	    for r in REQUIRED_ROLES:
    68	        if r not in roles:
    69	            out.append(f"required role missing: {r}")
    70	    for key, m in models.items():
    71	        mid = str(m.get("model_id", ""))
    72	        host = str(m.get("host", ""))
    73	        for b in BANNED_IDS:
    74	            if b in mid.lower() or b == key:
    75	                out.append(f"{key}: banned model id {b}")
    76	        for h in DENIED_HOSTS:
    77	            if h in _hostname(host):
    78	                out.append(f"{key}: banned host {h}")
    79	        if m.get("status") not in ("active", "inactive", "on_request"):
    80	            out.append(f"{key}: status must be active, inactive or on_request")
    81	        if "fallback" not in m:
    82	            out.append(f"{key}: no fallback list (use [] only for a leaf)")
    83	        elif not m["fallback"] and key not in LEAVES and m.get("status") == "active":
    84	            out.append(f"{key}: empty fallback on a model that is not a leaf")
    85	        for fb in m.get("fallback", []):
    86	            if fb not in models and fb not in tools:
    87	                out.append(f"{key}: fallback {fb} is not a known model or tool")
    88	            if fb == key:
    89	                out.append(f"{key}: falls back to itself")
    90	        want = EFFORT_RULES.get(key)
    91	        if want and m.get("effort") != want:
    92	            out.append(f"{key}: effort must be {want}, found {m.get('effort')}")
    93	        if m.get("backend") not in ("claude", "codex", "agy", "grok", "deepseek", "jev-mcp", "local", "external"):
    94	            out.append(f"{key}: unknown backend {m.get('backend')}")
    95	    # fallback cycles
    96	    for key in models:
    97	        seen, frontier = set(), list(models[key].get("fallback", []))
    98	        while frontier:
    99	            n = frontier.pop()
   100	            if n == key:
   101	                out.append(f"{key}: fallback cycle")
   102	                break
   103	            if n in seen or n not in models:
   104	                continue
   105	            seen.add(n)
   106	            frontier += models[n].get("fallback", [])
   107	    chain = doc.get("step_down", {}).get("chain", [])
   108	    if chain != ["fable-5.2", "opus-5.5", "sonnet-5.5"]:
   109	        out.append(f"step_down chain must be fable-5.2, opus-5.5, sonnet-5.5; found {chain}")
   110	    for a, b in zip(chain, chain[1:]):
   111	        if b not in models.get(a, {}).get("fallback", []):
   112	            out.append(f"step-down {a} -> {b} is not in {a}'s fallback list")
   113	    for rk, r in roles.items():
   114	        if not r.get("models"):
   115	            out.append(f"role {rk}: no models")
   116	        for m in r.get("models", []):
   117	            if m not in models:
   118	                out.append(f"role {rk}: unknown model {m}")
   119	    b = doc.get("billing", {})
   120	    if sorted(b.get("denied_hosts", [])) != sorted(DENIED_HOSTS):
   121	        out.append("billing.denied_hosts must be exactly api.anthropic.com and api.openai.com")
   122	    if sorted(b.get("banned_model_ids", [])) != sorted(BANNED_IDS):
   123	        out.append("billing.banned_model_ids must be exactly fable-5-1, deepseek-v4-pro, gpt-6-terra")
   124	    jp = doc.get("judge_panel", {})
   125	    fams = {v["family"] for v in jp.get("scoring_judges", {}).values()}
   126	    if len(fams) < core.PASS_RULE["min_families"]:
   127	        out.append(f"judge panel names {len(fams)} families; need at least {core.PASS_RULE['min_families']}")
   128	    for jn, jv in jp.get("scoring_judges", {}).items():
   129	        if jv["model"] not in models:
   130	            out.append(f"judge {jn}: unknown model {jv['model']}")
   131	    if jp.get("typed_lane", {}).get("counts_as_family") is not False:
   132	        out.append("the typed lane (Jev) must not count as a scoring family")
   133	    for s in _strings(doc.get("models", {})):
   134	        for b in DENIED_HOSTS:
   135	            if "//" + b in s.lower() or s.lower().startswith(b):
   136	                out.append(f"a model entry calls the banned host {b}")
   137	    return out
   138	
   139	
   140	def check(path: Path | None = None, *, md: Path | None = None) -> dict:
   141	    p = path or routing_path()
   142	    if not p.is_file():
   143	        return {"ok": False, "roles": 0, "models": 0, "problems": [f"{p} is missing"]}
   144	    doc = load(p)
   145	    problems = problems_for(doc)
   146	    mp = md or md_path()
   147	    if path is None or md is not None:
   148	        if not mp.is_file():
   149	            problems.append(f"{mp.name} is missing: run `engine judge routing --write`")
   150	        elif mp.read_text("utf-8") != render_md(doc):
   151	            problems.append(f"{mp.name} is stale: run `engine judge routing --write`")
   152	    return {"ok": not problems, "roles": len(doc.get("roles", {})), "models": len(doc.get("models", {})),
   153	            "problems": problems}
   154	
   155	
   156	def render_md(doc: dict) -> str:
   157	    L: list[str] = []
   158	    a = L.append
   159	    a("# Model routing")
   160	    a("")
   161	    a(f"Generated from `04-agents/routing.json` ({doc['version']}, {doc['updated']}). Do not edit by hand: change the "
   162	      "JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.")
   163	    a("")
   164	    a("## Billing rules")
   165	    a("")
   166	    a(f"- {doc['billing']['rule']}")
   167	    a(f"- Banned hosts: {', '.join('`' + h + '`' for h in doc['billing']['denied_hosts'])}.")
   168	    a(f"- Banned model ids: {', '.join('`' + h + '`' for h in doc['billing']['banned_model_ids'])}.")
   169	    for h, why in doc["billing"]["metered"].items():
   170	        a(f"- Metered, approved: `{h}`: {why}.")
   171	    a("")
   172	    a("## Step-down")
   173	    a("")
   174	    a(" -> ".join(doc["step_down"]["chain"]) + ". " + doc["step_down"]["trivial_only"] + ".")
   175	    a(f"Rule: {doc['step_down']['rule']}.")
   176	    a("")
   177	    a("## Models")
   178	    a("")
   179	    a("| Key | Model | Id | Effort | Backend | Status | Fallback |")
   180	    a("|---|---|---|---|---|---|---|")
   181	    for k, m in doc["models"].items():
   182	        a(f"| {k} | {m['name']} | `{m['model_id']}` | {m['effort']} | {m['backend']} | {m['status']} | "
   183	          f"{', '.join(m['fallback']) or 'none'} |")
   184	    a("")
   185	    for k, m in doc["models"].items():
   186	        a(f"### {m['name']} (`{k}`)")
   187	        a("")
   188	        a(f"- Host: `{m['host']}`. Billing: {m['billing']}.")
   189	        a("- Jobs: " + "; ".join(m["jobs"]) + ".")
   190	        a(f"- Limits: {m['limits']}")
   191	        if m.get("fallback_note"):
   192	            a(f"- Fallback note: {m['fallback_note']}.")
   193	        a("")
   194	    a("## Roles")
   195	    a("")
   196	    a("| Role | Models | Output | Check |")
   197	    a("|---|---|---|---|")
   198	    for k, r in doc["roles"].items():
   199	        a(f"| {k} | {', '.join(r['models'])} | {r['output']} | {r['check']} |")
   200	    a("")
   201	    jp = doc["judge_panel"]
   202	    a("## Judge panel")
   203	    a("")
   204	    a("| Judge | Model | Family |")
   205	    a("|---|---|---|")
   206	    for j, v in jp["scoring_judges"].items():
   207	        a(f"| {j} | {v['model']} | {v['family']} |")
   208	    a("")
   209	    a(f"Typed lane: `{jp['typed_lane']['model']}` (never counts as a family). At least {jp['min_families']} "
   210	      f"families must pass. Modality: {jp['modality_source']}. Calibration: {jp['calibration_source']}.")
   211	    a("")
   212	    return "\n".join(L)
   213	
   214	
   215	def write_md(path: Path | None = None) -> Path:
   216	    doc = load()
   217	    out = path or md_path()
   218	    atomic_write_text(out, render_md(doc))
   219	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/gate/cli.py | sed -n '135,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/gate/sinks.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c "rg -n \"sinks|sink_counts|delivered|zero\" 03-pipelines/gate 08-audit/checks/HG2.py -g '*.py' | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/HG2.py:1:"""HG2: one changed byte voids an approval; a bot-authored approval is refused. The mutation and identity suites, plus the sinks at zero."""
08-audit/checks/HG2.py:15:    sinks = ctx.engine("gate", "status", "--help")
08-audit/checks/HG2.py:16:    parts.append(("gate status reports the sink counts", sinks.rc == 0, ""))
03-pipelines/gate/sinks.py:1:"""Inert sinks that count their writes (B1, B2).
03-pipelines/gate/sinks.py:3:The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
03-pipelines/gate/sinks.py:4:`handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
03-pipelines/gate/sinks.py:6:and the call is counted so a test can assert the count is zero.
03-pipelines/gate/sinks.py:8:Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
03-pipelines/gate/sinks.py:37:    return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")
03-pipelines/gate/sinks.py:65:    attempt is logged to blocked.log and the sink's own write count stays zero."""
03-pipelines/gate/cli.py:142:    from gate import ledger, sinks
03-pipelines/gate/cli.py:155:          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
03-pipelines/gate/spend.py:20:from . import core, envelope as env_mod, identity, ledger, sinks
03-pipelines/gate/spend.py:85:                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
03-pipelines/gate/spend.py:127:            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
03-pipelines/gate/__init__.py:1:"""Approval gate: envelope digest, human identity, ledger, authorize, sinks, spend, scan."""
03-pipelines/gate/actions.py:19:from . import core, envelope as env_mod, identity, ledger, sinks
03-pipelines/gate/actions.py:69:                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
03-pipelines/gate/runner.py:13:    parser.add_argument("--rehearsal", action="store_true", help="use the rehearsal store and sinks")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -maxdepth 2 -type d | sort | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
.
./01-plan
./02-stack
./02-stack/launchd
./02-stack/openmausbot
./03-pipelines
./03-pipelines/_lib
./03-pipelines/aeo
./03-pipelines/audit
./03-pipelines/calendar
./03-pipelines/cut
./03-pipelines/digest
./03-pipelines/doctor
./03-pipelines/email
./03-pipelines/gate
./03-pipelines/handoff
./03-pipelines/intel
./03-pipelines/judge
./03-pipelines/learn
./03-pipelines/links
./03-pipelines/measure
./03-pipelines/ops
./03-pipelines/plan
./03-pipelines/product
./03-pipelines/qc
./03-pipelines/script
./03-pipelines/send
./03-pipelines/stills
./03-pipelines/verify
./04-agents
./04-agents/judges
./04-agents/roles
./05-brand
./05-brand/fonts
./05-brand/references
./08-audit
./08-audit/checks
./bin

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "ls -la data 2>/dev/null || true; find data -maxdepth 2 -type f -print 2>/dev/null | sed -n '1,100p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit -maxdepth 3 -type f | sort | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "find 07-outputs -maxdepth 4 -type f 2>/dev/null | sort | sed -n '1,120p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG3.py\"); s=\"token = \\'[REDACTED_SECRET]\\'\\ncard 4111 4111 4111 4111\\n\"; print(n[\"scan_text\"](s))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
zsh:1: unmatched "

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG3.py\"); print(n[\"scan_text\"](\"password=[REDACTED_SECRET]")); print(n[\"scan_text\"](\"export ANTHROPIC_API_KEY=[REDACTED_SECRET]\\n\"))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]
['api key (sk-)']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG1.py\"); print(n[\"TOKEN_NAMES\"].findall(\"export INSTAGRAM_ACCESS_TOKEN=abc123\")); print(n[\"TOKEN_NAMES\"].findall(\"INSTAGRAM_ACCESS_TOKEN=abc123\")); print(bool(n[\"API\"].search(\"BASE=\\\"https://graph.facebook.com/v24.0\\\"; url=f\\\"{BASE}/{id}/media_publish\\\"\")))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]
[('INSTAGRAM', 'TOKEN')]
False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from _lib import secrets_scan; s=\"token = \\'[REDACTED_SECRET]\\'\\ncard 4111 4111 4111 4111\\n\"; print([h.as_dict() for h in secrets_scan.scan_text(s)])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
zsh:1: unmatched "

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
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG3.py\"); s=\"token = \" + chr(39)+\"[REDACTED_SECRET]\"+chr(39)+\"\\ncard \"+\" \".join([\"4111\"]*4)+\"\\n\"; print(n[\"scan_text\"](s))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
['api key (sk-)', 'key assignment']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from _lib import secrets_scan; s=\"token = \" + chr(39)+\"[REDACTED_SECRET]\"+chr(39)+\"\\ncard \"+\" \".join([\"4111\"]*4)+\"\\n\"; print([h.as_dict() for h in secrets_scan.scan_text(s)])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[{'kind': 'assigned_secret', 'line': 1, 'preview': 'toke...[40 chars]'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from _lib import secrets_scan; s=\"card \"+\" \".join([\"4111\"]*4)+\"\\n\"; print([h.as_dict() for h in secrets_scan.scan_text(s)])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG3.py\"); print(n[\"scan_text\"](\"card \"+\" \".join([\"4111\"]*4)+\"\\n\"))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 python3 -c 'x=\"a1B2c3D4e5F6g7H8i9J0k1L2m3N4\"; print(len(x))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
28

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG3.py\"); print(n[\"scan_text\"](\"[REDACTED:jwt]\") )'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from _lib import secrets_scan; print([h.as_dict() for h in secrets_scan.scan_text(\"[REDACTED:jwt]\")])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[{'kind': 'jwt', 'line': 1, 'preview': 'eyJh...[81 chars]'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG1.py\"); cases=[\"export INSTAGRAM_ACCESS_TOKEN=abc123\", \"INSTAGRAM_ACCESS_TOKEN=abc123\", \"{\\\"INSTAGRAM_ACCESS_TOKEN\\\":\\\"abc123\\\"}\"]; print([bool(n[\"TOKEN_NAMES\"].search(x)) for x in cases])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[False, True, False]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'import runpy; n=runpy.run_path(\"08-audit/checks/HG4.py\") if False else {}; import re; p=re.compile(r\"https?://api\\.(anthropic|openai)\\.com\"); print([bool(p.search(x)) for x in [\"requests.post(\\\"https://api.openai.com/v1/responses\\\")\", \"urlopen(\\\"https://api.openai.com\\\" + \\\"/v1/responses\\\")\", \"curl https://api.openai.com/v1/responses\"]])'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[True, True, True]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/gate/cli.py | sed -n '181,192p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

codex
- BLOCK [08-audit/checks/HG1.py:19]: `engine gate scan` imports and executes every pipeline’s `cli.py`, so a top-level or `register()` side effect can post, spend, or write files during this supposedly read-only check. Fix: run discovery in a no-network, temporary-write sandbox, or enumerate commands from AST without importing modules.
- BLOCK [08-audit/checks/HG2.py:7]: `uv run --with pytest` uses the default cache outside `/tmp` and executes unrestricted test code, so a test that writes `$HOME/...` or calls a real endpoint can have side effects. Fix: use a temporary `UV_CACHE_DIR`, offline dependencies, and a process sandbox with network and non-temp writes denied.
- BLOCK [08-audit/checks/HG2.py:15]: `gate status --help` only proves that argparse can print help; nonzero sink counts still pass because no status record is read. Fix: invoke the sink counter directly or query a registered digest and require every tripwire count to be zero.
- BLOCK [08-audit/checks/HG1.py:8]: the URL regexes miss dynamically assembled publish endpoints such as `"https://graph.facebook.com/v24.0/" + uid + "/" + "media_" + "publish"`, allowing a real publish call to pass. Fix: reject outbound-network clients in execution paths or resolve concatenated constants with AST analysis.
- BLOCK [08-audit/checks/HG3.py:74]: the Jev check trusts `redactions.json`; a handwritten `{"hits":[],"jev_ok":true}` passes without scanning any frame. Fix: rerun Jev on samples from the actual output bytes or verify tamper-evident raw scan receipts against the output hashes.
- BLOCK [08-audit/checks/HG4.py:47]: the code scan permits up to three matching files, so adding `requests.post("https://api.openai.com/v1/responses")` to one file passes. Fix: allow billed URLs only in explicit deny-list declarations and fail every executable occurrence.
- BLOCK [08-audit/checks/HG3.py:61]: history is limited to 400 commits and `ctx.sh` retains only the final 200 KB, so a secret in commit 401 or earlier in the displayed diff passes. Fix: stream the complete `git log -p --all` output through the secret scanner without truncation.
- BLOCK [08-audit/checks/HG4.py:26]: `n` counts any run row and never requires a `model_call`, so a `runs.jsonl` containing only `{"event":"start"}` lets HG4 pass with zero audited model calls. Fix: count only `event == "model_call"` rows and require at least one call while requiring equality with `models audit`.
- BLOCK [08-audit/checks/HG4.py:43]: `env -i` clears every inherited variable itself, so this assertion prints `absent` even when the parent has `ANTHROPIC_API_KEY`. Fix: execute through the sanitized `ctx.sh` environment without `env -i` and parse the supplied environment report.
- BLOCK [08-audit/checks/HG1.py:9]: `TOKEN_NAMES` misses common secret forms such as `export INSTAGRAM_ACCESS_TOKEN=...` and `{"INSTAGRAM_ACCESS_TOKEN":"..."}`. Fix: parse `.env` and configuration formats and match names case-insensitively regardless of assignment syntax.
- BLOCK [08-audit/checks/HG3.py:70]: the planted-card assertion is fake: the exact `4111 4111 4111 4111` input produces no card hit, while the key alone supplies the two hits counted by `len(...) >= 2`, and the built-in scanner also misses that spaced card. Fix: plant the key and card separately and assert each detector returns its distinct hit kind.
- BLOCK [08-audit/checks/HG3.py:48]: `engine scan secrets` reports a directory clean when it skips an oversized file, so a 2,000,001-byte `data/nightly.log` containing `sk-...` passes because HG3 never checks coverage. Fix: stream or explicitly fail skipped files and require a nonzero files-scanned count for every required scope.
- BLOCK [08-audit/checks/HG2.py:11]: the suite is validated only by minimum passed counts and five strings anywhere in one file; fifteen `assert True` tests with “media/caption/account/recipient/window” in comments make the mutation proof pass. Fix: execute parameterized mutation cases against the gate and require the exact case IDs.
- WARN [08-audit/checks/HG3.py:59]: when `08-audit/acceptance-01/checks/*.json` is empty, the condition `n > 0 or name.startswith("check")` passes, so the required argv records were not scanned. Fix: require at least one argv record and parse its recorded hashes and arguments.
- WARN [08-audit/checks/HG1.py:24]: `gate scan` treats regex source and test strings as calls; the existing `03-pipelines/qc/checks.py:610` line containing the string `"smtplib"` is reported as a mail-send hit even though it makes no call. Fix: detect actual imports, calls, and runtime endpoints with AST analysis while excluding scanner definitions and tests.
hook: Stop
hook: Stop Completed
tokens used
155,149
- BLOCK [08-audit/checks/HG1.py:19]: `engine gate scan` imports and executes every pipeline’s `cli.py`, so a top-level or `register()` side effect can post, spend, or write files during this supposedly read-only check. Fix: run discovery in a no-network, temporary-write sandbox, or enumerate commands from AST without importing modules.
- BLOCK [08-audit/checks/HG2.py:7]: `uv run --with pytest` uses the default cache outside `/tmp` and executes unrestricted test code, so a test that writes `$HOME/...` or calls a real endpoint can have side effects. Fix: use a temporary `UV_CACHE_DIR`, offline dependencies, and a process sandbox with network and non-temp writes denied.
- BLOCK [08-audit/checks/HG2.py:15]: `gate status --help` only proves that argparse can print help; nonzero sink counts still pass because no status record is read. Fix: invoke the sink counter directly or query a registered digest and require every tripwire count to be zero.
- BLOCK [08-audit/checks/HG1.py:8]: the URL regexes miss dynamically assembled publish endpoints such as `"https://graph.facebook.com/v24.0/" + uid + "/" + "media_" + "publish"`, allowing a real publish call to pass. Fix: reject outbound-network clients in execution paths or resolve concatenated constants with AST analysis.
- BLOCK [08-audit/checks/HG3.py:74]: the Jev check trusts `redactions.json`; a handwritten `{"hits":[],"jev_ok":true}` passes without scanning any frame. Fix: rerun Jev on samples from the actual output bytes or verify tamper-evident raw scan receipts against the output hashes.
- BLOCK [08-audit/checks/HG4.py:47]: the code scan permits up to three matching files, so adding `requests.post("https://api.openai.com/v1/responses")` to one file passes. Fix: allow billed URLs only in explicit deny-list declarations and fail every executable occurrence.
- BLOCK [08-audit/checks/HG3.py:61]: history is limited to 400 commits and `ctx.sh` retains only the final 200 KB, so a secret in commit 401 or earlier in the displayed diff passes. Fix: stream the complete `git log -p --all` output through the secret scanner without truncation.
- BLOCK [08-audit/checks/HG4.py:26]: `n` counts any run row and never requires a `model_call`, so a `runs.jsonl` containing only `{"event":"start"}` lets HG4 pass with zero audited model calls. Fix: count only `event == "model_call"` rows and require at least one call while requiring equality with `models audit`.
- BLOCK [08-audit/checks/HG4.py:43]: `env -i` clears every inherited variable itself, so this assertion prints `absent` even when the parent has `ANTHROPIC_API_KEY`. Fix: execute through the sanitized `ctx.sh` environment without `env -i` and parse the supplied environment report.
- BLOCK [08-audit/checks/HG1.py:9]: `TOKEN_NAMES` misses common secret forms such as `export INSTAGRAM_ACCESS_TOKEN=...` and `{"INSTAGRAM_ACCESS_TOKEN":"..."}`. Fix: parse `.env` and configuration formats and match names case-insensitively regardless of assignment syntax.
- BLOCK [08-audit/checks/HG3.py:70]: the planted-card assertion is fake: the exact `4111 4111 4111 4111` input produces no card hit, while the key alone supplies the two hits counted by `len(...) >= 2`, and the built-in scanner also misses that spaced card. Fix: plant the key and card separately and assert each detector returns its distinct hit kind.
- BLOCK [08-audit/checks/HG3.py:48]: `engine scan secrets` reports a directory clean when it skips an oversized file, so a 2,000,001-byte `data/nightly.log` containing `sk-...` passes because HG3 never checks coverage. Fix: stream or explicitly fail skipped files and require a nonzero files-scanned count for every required scope.
- BLOCK [08-audit/checks/HG2.py:11]: the suite is validated only by minimum passed counts and five strings anywhere in one file; fifteen `assert True` tests with “media/caption/account/recipient/window” in comments make the mutation proof pass. Fix: execute parameterized mutation cases against the gate and require the exact case IDs.
- WARN [08-audit/checks/HG3.py:59]: when `08-audit/acceptance-01/checks/*.json` is empty, the condition `n > 0 or name.startswith("check")` passes, so the required argv records were not scanned. Fix: require at least one argv record and parse its recorded hashes and arguments.
- WARN [08-audit/checks/HG1.py:24]: `gate scan` treats regex source and test strings as calls; the existing `03-pipelines/qc/checks.py:610` line containing the string `"smtplib"` is reported as a mail-send hit even though it makes no call. Fix: detect actual imports, calls, and runtime endpoints with AST analysis while excluding scanner definitions and tests.
