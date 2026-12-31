# Model routing

Generated from `04-agents/routing.json` (routing-v1.0.0, 2026-11-19). Do not edit by hand: change the JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.

## Billing rules

- Subscription lanes only, plus the one approved metered lane. Never a billed Anthropic or OpenAI host.
- Banned hosts: `api.anthropic.com`, `api.openai.com`.
- Banned model ids: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.
- Metered, approved: `api.deepseek.com`: DeepSeek V4.1 Flash only, cap in 02-stack/budget.json, spend row first.

## Step-down

fable-5.2 -> opus-5.6 -> sonnet-5.6. haiku-5.5 takes status, labels, log triage and formatting; it is never a step-down for judgement.
Rule: retry once on the same model, then step down one tier; log the step-down in the run row.

## Models

| Key | Model | Id | Effort | Backend | Status | Fallback |
|---|---|---|---|---|---|---|
| fable-5.2 | Claude Fable 5.2 | `claude-fable-5-2` | high | claude | active | opus-5.6 |
| astra-6.2 | GPT-6.2 Astra | `gpt-6.2-astra` | xhigh | codex | on_request | sol-6.1 |
| opus-5.6 | Claude Opus 5.6 | `claude-opus-5-6` | medium | claude | active | sonnet-5.6 |
| sonnet-5.6 | Claude Sonnet 5.6 | `claude-sonnet-5-6` | default | claude | active | haiku-5.5 |
| opus-5.5 | Claude Opus 5.5 | `claude-opus-5-5` | medium | claude | active | sonnet-5.6 |
| haiku-5.5 | Claude Haiku 5.5 | `claude-haiku-5-5` | default | claude | active | none |
| sol-6.1 | GPT-6.1 Sol | `gpt-6.1-sol` | xhigh | codex | active | opus-5.6 |
| carbon-4 | Gemini 4 Neon | `gemini-4-neon-medium` | medium | agy | active | sol-6.1, sonnet-5.6 |
| flash-3.8 | Gemini 3.8 Flash | `gemini-3.8-flash` | default | agy | active | websearch |
| grok | Grok | `grok-4.7` | default | grok | active | sol-6.1 |
| grok-bot | Grok Bot | `grok.com bot` | n/a | external | active | none |
| deepseek-flash | DeepSeek V4.1 Flash | `deepseek-flash` | high | deepseek | active | sonnet-5.6 |
| kimi-k3 | Kimi K3 | `kimi-k3` | default | external | inactive | deepseek-flash |
| jev | TypeSafe Jev | `jev-latest` | n/a | jev-mcp | active | sonnet-5.6 |
| whisper-local | whisper-cli (local) | `large-v3-turbo` | n/a | local | active | none |
| embeddinggemma | embeddinggemma (Ollama, local) | `embeddinggemma` | n/a | local | active | keyword-retrieval |
| higgsfield | Higgsfield | `seedance-2.0, kling-3.0-turbo, gpt_image_2_6, nano_banana_2_1, seed_audio` | n/a | external | active | none |
| code | Deterministic code | `n/a` | n/a | local | active | none |

### Claude Fable 5.2 (`fable-5.2`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Planning (this spec's origin); Launch-film treatment; Goal check every second Monday: score the machine against the rubric and BRIEF.md section 8 and name one change; Rescue after Opus fails twice.
- Limits: One run per two weeks plus the gates. Burns quota.

### GPT-6.2 Astra (`astra-6.2`)

- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
- Jobs: Co-planner; Independent audit of evidence files at the gates and at acceptance-01 (criterion I4); Launch-narrative review.
- Limits: On request only. `< /dev/null` always.

### Claude Opus 5.6 (`opus-5.6`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement; All motion and still design, review page and dashboard design; Merge of critiques, weekly synthesis.
- Limits: Design work always runs on Opus.

### Claude Sonnet 5.6 (`sonnet-5.6`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Story miner; Script first drafts; Transcript-to-script alignment; Cut sheets; Intel extraction; AEO and email drafts; Digest assembly; QC orchestration; Engine code builders; Claude-side reviewers.
- Limits: Default for subagents.

### Claude Opus 5.5 (`opus-5.5`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Fresh-context blind judge only.
- Limits: Kept for the judge panel because calibration.json was measured on this exact model. Move it to opus-5.6 after `engine judge` recalibrates.

### Claude Haiku 5.5 (`haiku-5.5`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Status lines; Labels; Log triage; CSV parsing; Caption formatting; Slack summaries; Link checks.
- Limits: No judgement.

### GPT-6.1 Sol (`sol-6.1`)

- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
- Jobs: Cross-family review of every engine change (gate CODE); Claim checker: find the promise, find the unsourced fact; Blind judge (family openai); Mentor critique A.
- Limits: `< /dev/null` always.
- Fallback note: a fresh-context Claude Opus is the second family when Sol is down.

### Gemini 4 Neon (`carbon-4`)

- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
- Jobs: Blind judge 2 (family google): text, and frames through agy where the probe proves it; Mentor critique B; Whole-corpus reads of outlier transcripts; Creative reviewer.
- Limits: All calls through agy -p (the :11458 proxy was retired 2026-11-27). Frames and video only, and only where `engine judge probe` shows them accepted.

### Gemini 3.8 Flash (`flash-3.8`)

- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
- Jobs: Discovery: trend search, source finding, rising keywords, AEO result reads.
- Limits: Search lane only.

### Grok (`grok`)

- Host: `grok-subscription`. Billing: SuperGrok subscription.
- Jobs: Live X and culture signals; Would this stop a scroll hook check; Counterexample reader; Blind judge 3 (family xai); Fourth reviewer in an escalation audit.
- Limits: Headless runs need `--prompt-file` and an explicit `--allow Read`; reads images only through its Read tool.

### Grok Bot (`grok-bot`)

- Host: `grok-subscription`. Billing: SuperGrok subscription.
- Jobs: Phone capture hub: save this creator or link posts to #agent-inbox.
- Limits: Never merges, sends or spends.

### DeepSeek V4.1 Flash (`deepseek-flash`)

- Host: `api.deepseek.com`. Billing: metered, approved lane; spend row before each call.
- Jobs: 50 hook variants per idea; Caption and alt-text variants; Keyword expansion; JSONL transforms; Parallel mechanical code edits with tests behind them.
- Limits: Metered. Never deepseek-v4-pro. Never architecture. Fails twice, then diagnose, then Sol.

### Kimi K3 (`kimi-k3`)

- Host: `n/a`. Billing: balance suspended.
- Jobs: Reserved bulk long-context summaries.
- Limits: Inactive.

### TypeSafe Jev (`jev`)

- Host: `jev-mcp`. Billing: TypeSafe account, one request per evaluation.
- Jobs: Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing; Frame checks: caption in safe zone, secrets on screen, person in an AI clip, cover title legible; Approval-evidence check; Typed checks next to the panel (promise no, hype no, both viewers follow yes).
- Limits: Never generation, maths or dates. Gate on yes/no. Rank by pairs. Not a scoring family: it never counts toward the three families.
- Fallback note: a Sonnet yes/no prompt, logged as a fallback.

### whisper-cli (local) (`whisper-local`)

- Host: `local`. Billing: none.
- Jobs: Transcripts.
- Limits: base.en for a draft only; never for a shipped caption.

### embeddinggemma (Ollama, local) (`embeddinggemma`)

- Host: `127.0.0.1:11434`. Billing: none.
- Jobs: Topic retrieval, not style.
- Limits: Retrieval only.

### Higgsfield (`higgsfield`)

- Host: `higgsfield`. Billing: subscription credits; weekly cap, then Devin.
- Jobs: Seedance 2.0 draft b-roll; Kling 3.0 Turbo drafts; gpt_image_2_6 textures; nano_banana_2_1 reference edits; seed_audio effects only after a person reads the licence.
- Limits: Log job IDs in the manifest. Run `higgsfield generate cost` first.

### Deterministic code (`code`)

- Host: `local`. Billing: none.
- Jobs: Gatekeeper, QC checks, linters, hashing, the pass rule.
- Limits: No judgement outside the written rules.

## Roles

| Role | Models | Output | Check |
|---|---|---|---|
| inbox-router | jev, haiku-5.5 | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
| intel-scout | sonnet-5.6, flash-3.8, grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
| story-miner | sonnet-5.6 | events rows with evidence links | Every event has a link or a human note |
| planner | opus-5.6 | Week plan and calendar rows | Team accepts on Monday |
| idea-judge | jev, deepseek-flash | Gate results and pair ranks | Rerun agreement 85% or more |
| scriptwriter | sonnet-5.6, opus-5.6 | Script in cut-sheet format | engine script lint |
| mentor | sol-6.1, carbon-4, opus-5.6 | critique.json | One accepted change or a stated reason |
| editor | opus-5.6, code | takes.json, edl.json, composition | engine qc |
| motion-designer | opus-5.6 | Blocks | hyperframes check, five-frame check, Jev frame checks |
| still-designer | opus-5.6 | Slides, covers | hyperframes check, five-frame check, Jev frame checks |
| product-filmmaker | opus-5.6 | Film, fidelity.md | Fidelity pairs, claims ledger |
| aeo-writer | sonnet-5.6, deepseek-flash | Page, JSON-LD | engine aeo lint, Sol claim check |
| email-writer | sonnet-5.6, deepseek-flash | Drafts | engine email lint, Sol claim check |
| qc-inspector | code, jev | qc.json | All checks pass |
| judge-panel | sol-6.1, carbon-4, grok, opus-5.5, jev | judge.json | SPEC section 6.3 |
| gatekeeper | code | Allow or refuse | Negative tests |
| analyst | sonnet-5.6, haiku-5.5, opus-5.6 | Snapshots, dashboard, review | Figures match SQL |
| auditor | astra-6.2, fable-5.2 | Independent scorecard | Within 2 points of the code score |

## Judge panel

| Judge | Model | Family |
|---|---|---|
| sol | sol-6.1 | openai |
| opus | opus-5.5 | anthropic |
| carbon | carbon-4 | google |
| grok | grok | xai |

Typed lane: `jev` (never counts as a family). At least 3 families must pass. Modality: 04-agents/judges/modality.json (written by `engine judge probe`; a judge is used for a modality only where it shows accepted). Calibration: 04-agents/judges/<type>/calibration.json (a judge is active for a type only if it ranks all 3 anchors above all 3 slop controls).
