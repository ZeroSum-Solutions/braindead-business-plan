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
session id: 01a1f3c2-2d99-7953-afe8-b12163319397
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P12-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the brief, check the cited code, and return findings with severity, file and line, problem, and fix.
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
/bin/zsh -lc "rg -n 'zs-agent-business|marketing-engine|ZAB-68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 08-audit/reviews/P12-brief.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Review brief: marketing-engine package P12 (Schedules, alerts and OpenMausBot sandbox pilot)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P12). Nothing is committed; use `git status` and read files directly. You are read-only: do not run launchctl changes, install, start or stop the pilot, send anything, or call any model; read code and receipts.

## Files owned by P12 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/ops/ (engine, jobs.py, PIPELINE.md, tests)
- 02-stack/launchd/ (com.zs.zab.engine.{brief,cut,inbox,measure,intel,week,aeo,digest,verify}.plist)
- 02-stack/openmausbot/ (pilot.py, team.yaml, claude_capped.py, inert_sink_mcp.py, PILOT.md, tests, capture_pilot.py, capture-pinned.sh)
- 08-audit/acceptance-01/openmausbot/ (ops/ receipts: launchd-receipt.txt, runs-receipt.txt, launchd-alert-receipt.txt; receipts/ a to f)
- Related shared writes: data/runs.jsonl dry-run and drill rows; state in ~/.local/state/zs-agent-business/ops/<root id>/ and ~/.local/state/zs-agent-business/openmausbot-pilot/.

## done_when
`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.

## Rubric criteria: J1, K1, HG4 (also HG3 secrets, no publish path)
- J1 (2): Nine launchd plists com.zs.zab.engine.* in 02-stack/launchd/, pass plutil -lint, installed and loaded. Each job idempotent, persists its slot date and last-success watermark, catches up once after a sleep. A failed job posts one line to #agent-alerts with a log path (receipt). Dry-run of the Monday job writes runs rows. A quiet scan makes no model call. Method: CMD.
- K1 (2): Pilot runs from /Users/zero-suminc./projects/tools/third-party/OpenMausBot (Apache-2.0; pinned HEAD recorded) with Ask approval, "Ask every time" for sends, analytics off, no Composio/tunnel/relay/Cloud, engines claude and codex only, no ANTHROPIC_API_KEY in the child environment, token caps, inert send target. Five receipts with command output: (a) scheduled routine fires; (b) approval card reaches a phone over a private route; (c) send refused without a card; (d) no api.anthropic.com traffic and no billing key; (e) token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. Method: CMD plus ASTRA.
- HG4: Zero calls to api.anthropic.com or api.openai.com; ANTHROPIC_API_KEY absent from every child environment.

## Builder claims
- J1 passes: plutil OK x9; 9 loaded; `week` dry run wrote runs rows 304-306; unchanged rerun exits 0 `already_dry`; forced failure posted one line to #agent-alerts (ts 1795088893.176189) with log path; pipelines without cli.py report `not_built` and skip quietly. 28 ops tests pass.
- K1 passes as a pilot with two named gaps. a PASS (fired 18 ms after schedule, triggerSource=schedule). b PARTIAL (tailnet-only route via `tailscale serve --https=18900`; unpaired request got 403; a paired test device read the card heldCode approval.held.outbound, then was revoked; physical phone offline). c PASS (0 sink rows while card open and after Deny; 1 row delivered:false after Allow). d env PASS across 66 audited starts, literal traffic FAIL (claude CLI talks to api.anthropic.com directly over the subscription login; not routed through :11455). e PASS (cap in claude_capped.py wrapper; stopped at 61 tokens with cap 60; cap 400 stopped at 1998, exit 2). f pinned HEAD 64b245bd83fa27c051e01447589388746ef86020, 0.1.161, Apache-2.0, clean tree, no self-updater on source install; `pilot.py check` fails if data/engines appears. 26 pilot tests pass; `pilot.py check` 23/23.
- Sol review fixes already applied: native tools limited to Read, Grep, Glob; cap metered from stream events; owner-only state files (umask 077); start/stop/apply take a lock; hidden bots count in exactly-two-bots check; analytics/updater/credential-setting checks added.
- Regression fixed: Content Chief replied in text without calling the tool; soul changed and effort raised to medium; card appeared 4 of 4.
- State left: pilot still running on 127.0.0.1:18899 with the tailnet route up; plists point at this worktree (reinstall after merge). A Funnel on :10000 proxies to 127.0.0.1:11455 (outside P12).

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: idempotency and slot-date logic, watermark persistence and atomic writes, catch-up after sleep (runs once, not N times), lock and race handling, `already_dry` semantics, plist correctness (StartCalendarInterval, paths, env, log paths, KeepAlive/RunAtLoad), install/uninstall idempotency, quiet-scan no-model-call guarantee, alert rate and one-line format, log path handling, not_built skipping, token meter correctness in claude_capped.py (stream-event metering, exit codes, partial-line handling), pilot.py check logic (is 23/23 meaningful or vacuous).
2. Gate safety: no publish path anywhere (no post/upload/publish call or scope); approvals bound to bytes (card shows the exact payload that is sent; Allow cannot send different bytes); send refused without a card is genuinely enforced rather than by prompt only; inert sink cannot deliver; no billed API (no api.anthropic.com / api.openai.com use by engine code, ANTHROPIC_API_KEY scrubbed from child env); the literal HG4 wording failure for d: is "PARTIAL/FAIL recorded honestly" adequate, and is the claude CLI's direct subscription traffic acceptable under HG4 or must it block; no secrets in receipts, logs, pairing file, plists or argv (the phone-pairing.txt single-use code, tailscale serve exposure on 18900, the :10000 Funnel to the Claude proxy); the running pilot and tailnet route left open: risk assessment; the engine must not depend on the pilot.
3. Test quality: do the 28 ops and 26 pilot tests prove the done_when claims with real behaviour, or can they pass vacuously? Negative tests (rerun repeats work, forced failure no alert, lock contention, cap exceeded, send without card, key present in env, data/engines present, third bot present)? Are receipts reproducible via capture_pilot.py or hand-assembled?
4. Output quality versus the rubric: J1, K1, HG4 line by line; read the receipt files in 08-audit/acceptance-01/openmausbot/ and verify they back each builder claim (ts, row numbers, SHAs, token counts); is claiming K1 "pass as a pilot" honest given b PARTIAL and d literal FAIL; are the named gaps stated plainly in the receipts and PILOT.md.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g 'v3-launch-plan-jan14.md' -g decisions.md .. ../.. ../../.." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3294ms:
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../../zab68-marketing-engine/CLAUDE.md
../../zab68-marketing-engine/AGENTS.md
../../zab68-marketing-engine/BRIEF.md
../../zab68-marketing-engine/plans/v3-launch-plan-jan14.md
../../../tally/CLAUDE.md
../../../spindle/CLAUDE.md
../../../hold/CLAUDE.md
../../../hold/AGENTS.md
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../../../zs-agency-site/CLAUDE.md
../../../zs-agency-site/AGENTS.md
../../../external/bt30-high-frequency-challenge/CLAUDE.md
../../../external/bt30-high-frequency-challenge/AGENTS.md
../../../plant-stager-ios/CLAUDE.md
../../../plant-stager-ios/AGENTS.md
../../../services/executor-pilot/CLAUDE.md
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
../../../zs-agency-site/design/BRIEF.md
../../../services/executor-pilot/memory/decisions.md
../plans/v3-launch-plan-jan14.md
../../../services/zs-anthropic-proxy/CLAUDE.md
../../../services/zs-anthropic-proxy/AGENTS.md
../../../health-plan-compiler/CLAUDE.md
../../../health-plan-compiler/AGENTS.md
../../../services/zs-gemini-proxy/AGENTS.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../../../spindle/apps/web/AGENTS.md
../../../services/zs-memory/CLAUDE.md
../../../services/zs-memory/AGENTS.md
../../../spindle/AGENTS.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
../../zab68-marketing-engine/meeting/decisions.md
../../../helm/CLAUDE.md
../../../muscle-viewer/CLAUDE.md
../../../muscle-viewer/AGENTS.md
../../../helm/AGENTS.md
../../../services/zs-llm-router/CLAUDE.md
../../../services/zs-llm-router/AGENTS.md
../../../health-plan-compiler/web/CLAUDE.md
../../../health-plan-compiler/web/AGENTS.md
../../../services/hermes-official/cron/AGENTS.md
../../../services/hermes-official/gateway/AGENTS.md
../../../tally/AGENTS.md
../../../services/hermes-official/apps/desktop/src/AGENTS.md
../../../zs-one-stop/CLAUDE.md
../../../zs-one-stop/AGENTS.md
../../../hawk-card/animatic/CLAUDE.md
../../../hawk-card/animatic/AGENTS.md
../../../pareidolia-ui-v2/prototype/gate-a/BRIEF.md
../../../fitness-os/CLAUDE.md
../../../mm-source-kits/component-facelifts/gallery/CLAUDE.md
../../../mm-source-kits/component-facelifts/gallery/AGENTS.md
../../../archive/inbox-janitor/CLAUDE.md
../../../archive/inbox-janitor/AGENTS.md
../../../learning-web/CLAUDE.md
../../../zs-business/CLAUDE.md
../../../mm-source-kits/21st-wiggdevin/gallery/CLAUDE.md
../../../mm-source-kits/21st-wiggdevin/gallery/AGENTS.md
../../../archive/high-frequency-evidence/AGENTS.md
../../../plant-stager/CLAUDE.md
../../../plant-stager/AGENTS.md
../../../services/hermes-official/apps/desktop/AGENTS.md
../../../zs-business-worktrees/public-intake-signup/CLAUDE.md
../../../archive/high-frequency-evidence/study/01-sources/engagement-documents/BRIEF.md
../meeting/decisions.md
../../../zs-business-worktrees/public-intake-signup/AGENTS.md
../../../terroir-prototype/CLAUDE.md
../../../pareidolia/CLAUDE.md
../../../terroir-prototype/AGENTS.md
../../../zs-agent-business/CLAUDE.md
../../../zs-agent-business/AGENTS.md
../../../zs-agent-business/BRIEF.md
../../../zs-business/AGENTS.md
../../../services/hermes-official/AGENTS.md
../../../zs-agent-business/meeting/decisions.md
../../../zs-agent-business-wt/zab68-marketing-engine/CLAUDE.md
../../../zs-agent-business-wt/zab68-marketing-engine/AGENTS.md
../../../zs-agent-business-wt/zab68-marketing-engine/BRIEF.md
../../../services/hermes-official/agent/AGENTS.md
../../../zs-agent-business/plans/v3-launch-plan-jan14.md
../../../zs-agent-business-wt/zab68-marketing-engine/meeting/decisions.md
../../../zs-business-worktrees/public-intake-signup/design/BRIEF.md
../../../zs-agent-business-wt/zab68-marketing-engine/plans/v3-launch-plan-jan14.md
../../../zs-agent-business/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../../../services/hermes-official/skills/AGENTS.md
../../../pareidolia/AGENTS.md
../../../zs-agent-business-wt/zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../../../zs-agent-business/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
../../../rise-scheduler/CLAUDE.md
../../../rise-scheduler/AGENTS.md
../../../services/hermes-official/tests/AGENTS.md
../../../zs-agent-business-wt/zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
../../../zs-business/design/BRIEF.md
../../../mish/CLAUDE.md
../../../mish/design-systems/_schema/CLAUDE.md
../../../mish/design-systems/_schema/AGENTS.md
../../../mish/apps/CLAUDE.md
../../../mish/apps/AGENTS.md
../../../mish/apps/daemon/CLAUDE.md
../../../mish/apps/daemon/AGENTS.md
../../../mish/apps/daemon/src/critique/CLAUDE.md
../../../mish/apps/daemon/src/critique/AGENTS.md
../../../plant-stager-site/CLAUDE.md
../../../plant-stager-site/AGENTS.md
../../../services/hermes-official/tui_gateway/AGENTS.md
../../../clones/dropedition-clone/CLAUDE.md
../../../clones/dropedition-clone/AGENTS.md
../../../zs-land/CLAUDE.md
../../../zs-land/AGENTS.md
../../../tools/design-kit/reports/runs/philosophy-2026-10-19T07-11-36-246Z/BRIEF.md
../../../clones/trionn-clone/CLAUDE.md
../../../clones/trionn-clone/AGENTS.md
../../../clones/metalab-robinhood-clone/CLAUDE.md
../../../clones/metalab-robinhood-clone/AGENTS.md
../../../clones/studiors-clone/CLAUDE.md
../../../clones/studiors-clone/AGENTS.md
../../../mish/apps/web/src/components/chat/CLAUDE.md
../../../mish/apps/web/src/components/chat/AGENTS.md
../../../mish/apps/web/src/components/Theater/CLAUDE.md
../../../mish/apps/web/src/components/Theater/AGENTS.md
../../../mish/e2e/CLAUDE.md
../../../mish/e2e/AGENTS.md
../../../services/hermes-official/plugins/AGENTS.md
../../../mish/apps/web/CLAUDE.md
../../../mish/apps/web/AGENTS.md
../../../clones/shopify-editions-clone/CLAUDE.md
../../../clones/shopify-editions-clone/AGENTS.md
../../../services/hermes-official/web/AGENTS.md
../../../mish/AGENTS.md
../../../mish/skills/CLAUDE.md
../../../mish/skills/AGENTS.md
../../../tools/claude-cloud-kit/claude/CLAUDE.md
../../../mish/packages/CLAUDE.md
../../../mish/apps/packaged/CLAUDE.md
../../../mish/apps/packaged/AGENTS.md
../../../mish/apps/closure/CLAUDE.md
../../../mish/apps/closure/AGENTS.md
../../../clients/broken-english-v2-starter/CLAUDE.md
../../../clients/broken-english-v2-starter/AGENTS.md
../../../tools/third-party/activepieces/CLAUDE.md
../../../tools/third-party/activepieces/AGENTS.md
../../../clones/zerosum-studio/CLAUDE.md
../../../clones/zerosum-studio/AGENTS.md
../../../tools/third-party/activepieces/brain/playbooks/CLAUDE.md
../../../tools/third-party/activepieces/brain/playbooks/AGENTS.md
../../../mish/packages/AGENTS.md
../../../services/hermes-official/hermes_cli/AGENTS.md
../../../clients/RufusSewell/nutrition-companion/CLAUDE.md
../../../services/hermes-official/tools/AGENTS.md
../../../tools/third-party/activepieces/packages/server/engine/CLAUDE.md
../../../clients/broken-english-v2-wt-jev/CLAUDE.md
../../../clients/broken-english-v2-wt-jev/AGENTS.md
../../../mish/packages/standalone/CLAUDE.md
../../../mish/packages/standalone/AGENTS.md
../../../clients/broken-english-v2-design-20261116/CLAUDE.md
../../../clients/broken-english-v2-design-20261116/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/pg-boss/AGENTS.md
../../../tools/design-kit/design/study/BRIEF.md
../../../tools/genesis-fanout/CLAUDE.md
../../../tools/third-party/activepieces/packages/server/AGENTS.md
../../../tools/genesis-fanout/AGENTS.md
../../../clients/Sasha/meal-companion/CLAUDE.md
../../../clients/Sasha/meal-companion/AGENTS.md
../../../services/hermes-official/hermes_platform/AGENTS.md
../../../services/hermes-official/pm/AGENTS.md
../../../services/zs-codex-proxy/CLAUDE.md
../../../services/zs-codex-proxy/AGENTS.md
../../../zs-os/CLAUDE.md
../../../zs-os/AGENTS.md
../../../tools/third-party/hyperframes/CLAUDE.md
../../../tools/third-party/hyperframes/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/makerkit-lite/apps/web/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/O3-nutrition/clones/openfoodfacts-server/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/makerkit-lite/apps/web/AGENTS.md
../../../zs-lazygirl-src/plane/AGENTS.md
../../../mish/design-templates/CLAUDE.md
../../../mish/design-templates/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/makerkit-lite/packages/ui/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/makerkit-lite/packages/ui/AGENTS.md
../../../mish/shells/CLAUDE.md
../../../mish/shells/AGENTS.md
../../../mish/shells/terminal/CLAUDE.md
../../../mish/shells/terminal/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/sqlcipher/AGENTS.md
../../../mish/plugins/_official/scenarios/od-next-strategy/CLAUDE.md
../../../mish/plugins/_official/scenarios/od-next-strategy/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/O3-nutrition/clones/openfoodfacts-server/po/AGENTS.md
../../../zs-lazygirl-src/plane/packages/tailwind-config/AGENTS.md
../../../tools/third-party/activepieces/packages/pieces/CLAUDE.md
../../../rise-scheduler-worktrees/BRIEF.md
../../../clients/high-frequency-app/apps/web/CLAUDE.md
../../../clients/high-frequency-app/apps/web/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/next/AGENTS.md
../../../mish/plugins/CLAUDE.md
../../../mish/plugins/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/powersync-service/AGENTS.md
../../../mish/tools/CLAUDE.md
../../../mish/tools/serve/CLAUDE.md
../../../mish/tools/serve/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/postgrest-js/AGENTS.md
../../../mish/tools/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/payload/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/storage-js/AGENTS.md
../../../mish/tools/release/CLAUDE.md
../../../mish/tools/release/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/realtime-js/AGENTS.md
../../../clients/high-frequency-app/packages/ui/CLAUDE.md
../../../clients/high-frequency-app/packages/ui/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/supabase-js/AGENTS.md
../../../posture-ai/CLAUDE.md
../../../tools/third-party/hyperframes/docs/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/auth-js/AGENTS.md
../../../posture-ai/AGENTS.md
../../../mish/tools/pack/CLAUDE.md
../../../mish/tools/pack/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/hf-legacy/apps/web/node_modules/@supabase/functions-js/AGENTS.md
../../../clients/broken-english-v2/CLAUDE.md
../../../clients/broken-english-v2/AGENTS.md
../../../tools/project-ledger/CLAUDE.md
../../../tools/project-ledger/AGENTS.md
../../../posture-ai/mobile/CLAUDE.md
../../../posture-ai/mobile/AGENTS.md
../../../tools/repo-radar/CLAUDE.md
../../../tools/repo-radar/AGENTS.md
../../../clients/lumia-designs/CLAUDE.md
../../../clients/lumia-designs/AGENTS.md
../../../tools/zs-credential-vault/CLAUDE.md
../../../tools/zs-credential-vault/AGENTS.md
../../../tools/zs-evals/CLAUDE.md
../../../tools/zs-evals/AGENTS.md
../../../tools/hermes-agentic-reach-mcp/CLAUDE.md
../../../tools/hermes-agentic-reach-mcp/AGENTS.md
../../../tools/wa-web-cdp-bridge/CLAUDE.md
../../../tools/wa-web-cdp-bridge/AGENTS.md
../../../tools/zs-project-maintenance/CLAUDE.md
../../../tools/zs-project-maintenance/AGENTS.md
../../../tools/zs-project-maintenance/memory/decisions.md
../../../tools/third-party/claude-video/CLAUDE.md
../../../tools/third-party/claude-video/AGENTS.md
../../../gym-platform/CLAUDE.md
../../../gym-platform/AGENTS.md
../../../tools/fleet-radar/CLAUDE.md
../../../tools/zs-os-doctor/CLAUDE.md
../../../tools/zs-os-doctor/AGENTS.md
../../../tools/zs-os-doctor/memory/decisions.md
../../../tools/llm-council/CLAUDE.md
../../../tools/llm-council/AGENTS.md
../../../gym-platform/memory/decisions.md
../../../gym-platform/core/CLAUDE.md
../../../gym-platform/core/AGENTS.md
../../../tools/third-party/voicestudio/CLAUDE.md
../../../tools/fleet-radar/AGENTS.md
../../../tools/zs-skills/CLAUDE.md
../../../tools/zs-skills/AGENTS.md
../../../tools/third-party/hyperframes/packages/cli/src/templates/_shared/CLAUDE.md
../../../tools/third-party/hyperframes/packages/cli/src/templates/_shared/AGENTS.md
../../../tools/third-party/voicestudio/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/rxdb/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/spikes/sqlcipher/build/AGENTS.md
../../../tools/zs-skills/memory/decisions.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/rxdb/src/plugins/replication-google-drive/AGENTS.md
../../../tools/jewelry-cutout-studio/CLAUDE.md
../../../tools/jewelry-cutout-studio/AGENTS.md
../../../tools/jewelry-cutout-studio/memory/decisions.md
../../../tools/buddy-kit/templates/CLAUDE.md
../../../tools/buddy-kit/templates/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/rxdb/docs-src/AGENTS.md
../../../tools/genesis-mc/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/src/rxdb/AGENTS.md
../../../tools/genesis-mc/AGENTS.md
../../../tools/third-party/hyperframes/packages/studio/AGENTS.md
../../../tools/third-party/cloudflare-agents/AGENTS.md
../../../tools/third-party/aeo-aperture/CLAUDE.md
../../../tools/third-party/aeo-aperture/AGENTS.md
../../../prompt-catalog/CLAUDE.md
../../../tools/third-party/understand-anything/CLAUDE.md
../../../tools/third-party/design-extract-hardened/website/CLAUDE.md
../../../tools/third-party/design-extract-hardened/website/AGENTS.md
../../../tools/third-party/activepieces/packages/core/formula/AGENTS.md
../../../tools/third-party/activepieces/packages/core/execution/AGENTS.md
../../../tools/third-party/cloudflare-agents/packages/agents/src/tests/capabilities/AGENTS.md
../../../tools/third-party/aijack-design-assets/ui-ux-pro-max-skill/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S2-oss-platform/spikes/payload/node_modules/thread-stream/CLAUDE.md
../../../tools/third-party/cloudflare-agents/packages/agents/AGENTS.md
../../../tools/third-party/activepieces/packages/core/shared/CLAUDE.md
../../../tools/third-party/activepieces/packages/core/utils/AGENTS.md
../../../tools/third-party/activepieces/packages/core/piece-types/AGENTS.md
../../../tools/third-party/cloudflare-agents/examples/AGENTS.md
../../../tools/third-party/rea/AGENTS.md
../../../terroir-rebuild/CLAUDE.md
../../../terroir-rebuild/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/pareidolia/CLAUDE.md
../../../tools/third-party/cloudflare-agents/examples/webmcp-react/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/pareidolia/AGENTS.md
../../../tools/third-party/seldonframe/CLAUDE.md
../../../tools/third-party/seldonframe/AGENTS.md
../../../tools/third-party/chatwoot/AGENTS.md
../../../tools/third-party/openui/packages/react-headless/AGENTS.md
../../../tools/third-party/cal.diy/AGENTS.md
../../../tools/third-party/rea/website/AGENTS.md
../../../tools/third-party/cloudflare-agents/guides/AGENTS.md
../../../tools/third-party/cloudflare-agents/docs/AGENTS.md
../../../tools/third-party/cloudflare-agents/agent-think/AGENTS.md
../../../tools/third-party/cloudflare-agents/design/AGENTS.md
../../../tools/third-party/aeo-elmo-test/CLAUDE.md
../../../tools/third-party/mattpocock-skills/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/zs-business/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/zs-business/AGENTS.md
../../../tools/third-party/plane-mcp-server/CLAUDE.md
../../../tools/third-party/aeo-elmo-test/AGENTS.md
../../../tools/third-party/elmo/CLAUDE.md
../../../tools/third-party/openui/packages/react-ui/src/components/ThemeProvider/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/rise-backend/node_modules/nodemailer/CLAUDE.md
../../../tools/third-party/elmo/AGENTS.md
../../../tools/third-party/openui/docs/public/AGENTS.md
../../../tools/third-party/andrej-karpathy-skills/CLAUDE.md
../../../tools/third-party/OpenMausBot/apps/docs/CLAUDE.md
../../../tools/third-party/OpenMausBot/apps/docs/AGENTS.md
../../../tools/third-party/ECC/CLAUDE.md
../../../tools/third-party/ECC/AGENTS.md
../../../tools/third-party/OpenMausBot/AGENTS.md
../../../tools/third-party/ECC/examples/CLAUDE.md
../../../tools/third-party/ECC/docs/tr/CLAUDE.md
../../../tools/third-party/ECC/docs/tr/AGENTS.md
../../../tools/third-party/ECC/docs/tr/examples/CLAUDE.md
../../../tools/third-party/ECC/docs/pt-BR/examples/CLAUDE.md
../../../tools/third-party/ECC/docs/ko-KR/examples/CLAUDE.md
../../../tools/third-party/jev-ultrafast/AGENTS.md
../../../tools/third-party/ECC/docs/zh-CN/CLAUDE.md
../../../tools/third-party/ECC/docs/zh-CN/AGENTS.md
../../../tools/third-party/aeo-GEOInflow/AGENTS.md
../../../tools/third-party/cloudflare-vibesdk/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S4-owned/rise-backend/node_modules/thread-stream/CLAUDE.md
../../../tools/third-party/cloudflare-vibesdk/AGENTS.md
../../../tools/third-party/aeo-aeo.js/AGENTS.md
../../../tools/third-party/ECC/docs/zh-CN/examples/CLAUDE.md
../../../tools/third-party/ECC/docs/ja-JP/CLAUDE.md
../../../tools/third-party/ECC/docs/ja-JP/AGENTS.md
../../../tools/third-party/bama/AGENTS.md
../../../tools/third-party/bama/skills/start/new-mac-app/template/CLAUDE.md
../../../tools/third-party/screenshot-to-code/AGENTS.md
../../../tools/third-party/aeo-aeo-radar/CLAUDE.md
../../../tools/third-party/ace-step-1.5/AGENTS.md
../../../tools/third-party/ECC/docs/ja-JP/examples/CLAUDE.md
../../../tools/third-party/ai-website-cloner-template/CLAUDE.md
../../../tools/third-party/ai-website-cloner-template/AGENTS.md
../../../tools/third-party/last30days-skill/CLAUDE.md
../../../tools/third-party/last30days-skill/AGENTS.md
../../../tools/third-party/cal.diy/agents/skills/vercel-react-best-practices/AGENTS.md
../../../tools/third-party/cal.diy/specs/cancellation-reason-requirement/decisions.md
../../../tools/third-party/cal.diy/specs/cancellation-reason-requirement/CLAUDE.md
../../../tools/third-party/cal.diy/specs/_templates/decisions.md
../../../tools/third-party/cal.diy/specs/_templates/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/spikes/d-realtime/client/node_modules/@supabase/realtime-js/AGENTS.md
../../../tools/third-party/aeo-eGEOagents/openspec/AGENTS.md
../../../tools/third-party/activepieces/packages/web/AGENTS.md
../../../tools/third-party/aeo-eGEOagents/CLAUDE.md
../../../tools/third-party/aeo-eGEOagents/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/haraka/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/haraka/AGENTS.md
../../../clients/high-frequency-platform/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/shaka/AGENTS.md
../../../clients/broken-english-v2-audit-20261117T013530Z-ceee/CLAUDE.md
../../../clients/broken-english-v2-audit-20261117T013530Z-ceee/AGENTS.md
../../../clients/broken-english-v2-build/CLAUDE.md
../../../clients/broken-english-v2-build/AGENTS.md
../../../clients/broken-english-wt/today-proposals-runner/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/livekit-rn/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/livekit-rn/AGENTS.md
../../../clients/broken-english-v2-build/memory/decisions.md
../../../clients/high-frequency-platform/AGENTS.md
../../../clients/broken-english-v2-wt-scanrule/CLAUDE.md
../../../clients/broken-english-v2-wt-scanrule/AGENTS.md
../../../clients/broken-english/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-internal_dotdot/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-internal_dotdot/AGENTS.md
../../../clients/broken-english-wt/today-proposals-runner/apps/hub/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-slash/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-slash/AGENTS.md
../../../clients/broken-english/apps/hub/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-fail-all/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-fail-all/AGENTS.md
../../../clients/broken-english-wt/today-proposals-runner/tools/scan-canvas/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-file/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-file/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-md_check_suffix/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-md_check_suffix/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-syntax/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-syntax/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/committed-transition-bypass/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/committed-transition-bypass/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/symlink-loop/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/symlink-loop/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-absolute/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-absolute/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-fail-show/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-fail-show/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/repo/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/repo/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-executable/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-executable/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/untracked-symlink/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/untracked-symlink/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reorder-committed/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reorder-committed/AGENTS.md
../../../clients/AlexRoth/mug-drop-photos-local/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-decision_null/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-decision_null/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/detached-receipts/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/detached-receipts/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/shallow/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/shallow/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-equiv_allowed/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/modes-detached/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/modes-detached/AGENTS.md
../../../clients/broken-english/tools/scan-canvas/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/baseline-only/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/baseline-only/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-equiv_allowed/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reordered-changes/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reordered-changes/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-duplicate_label/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-duplicate_label/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-local-file-uri/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-local-file-uri/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-case/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-case/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-change_id_list/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-change_id_list/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-legit_interface_multispan/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-legit_interface_multispan/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/edit-committed-date/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/edit-committed-date/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-full-gate-bypass/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-full-gate-bypass/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-untracked/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-untracked/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-symlink_inside/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-symlink_inside/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/shallow-receipts/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/legitimate-rebaseline/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/legitimate-rebaseline/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-missing/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-missing/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/shallow-receipts/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-normal/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-normal/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-symlink_outside/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-symlink_outside/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-show-receipt-failclosed/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-added_only/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-added_only/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/genesis-tamper/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/genesis-tamper/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/git-show-receipt-failclosed/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-foundation/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-foundation/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-invariant/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-invariant/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/whisper-cpp/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/receipt-fixture/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-equiv_empty/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-data/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-data/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/equiv-unchanged/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/equiv-unchanged/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-equiv_empty/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/receipt-fixture/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-md_acceptance_suffix/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-md_acceptance_suffix/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-spec_null/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-spec_null/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-service_null/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-service_null/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-run/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/links-run/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-receipts/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-reuse_policy/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-reuse_policy/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-change_null/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-change_null/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/no-git-receipts/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-spec_missing/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-spec_missing/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S5-ai-eval/whisper/src/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-prose/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-prose/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-claim_new/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-claim_new/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/repeated-hash/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/repeated-hash/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-plain/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-extra_acceptance/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/alignment-extra_acceptance/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/stale-plain/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/untracked-symlink-fresh/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/untracked-symlink-fresh/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-wrong_id/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-wrong_id/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-dotdot/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/reference-dotdot/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-decision_missing/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/malformed-decision_missing/AGENTS.md
../../../clients/high-frequency-prototype/CLAUDE.md
../../../clients/AlexRoth/alex-roth-ceramics-site/AGENTS.md
../../../clients/high-frequency-prototype/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-collision/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/G3-sol-harness-review/service-collision/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/docs/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/apps/router-tester/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/tools/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/owncast/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/owncast/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/pkg/router/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/expo-router/src/layouts/stack-utils/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/agents/skills/vercel-react-best-practices/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/specs/cancellation-reason-requirement/decisions.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/specs/cancellation-reason-requirement/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/specs/_templates/decisions.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/cal-diy/specs/_templates/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/e2e-playwright/dashboard-new-layouts/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/e2e-playwright/alerting-suite/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/e2e-playwright/plugin-e2e/plugin-e2e-api-tests/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/easyappointments/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/expo-router/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/features/dashboard-scene/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/create-expo/template/agent-files/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/features/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/features/expressions/components/SqlExpressions/SqlEditor/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/eslint-plugin/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/eslint-plugin/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/expo-ui/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/icons/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/icons/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/toolbox/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/toolbox/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/ui-preset/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/ui-preset/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/ui/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/design-system/ui/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/site/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/site/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/expo-modules-jsi/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa-telemetry/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa-telemetry/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/frontend/src/metabase/documents/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/frontend/src/metabase/documents/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/store/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/store/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/@expo/log-box/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/workflow-engine-redis/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/workflow-engine-redis/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/analytics/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/analytics/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/customer/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/customer/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/expo/packages/@expo/cli/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/features/alerting/unified/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/currency/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/currency/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/pricing/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/pricing/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/caching/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/caching/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/link-modules/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/link-modules/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cache-redis/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cache-redis/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/pkg/storage/unified/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/index/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/index/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cart/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cart/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/evidence/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/evidence/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/inventory/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/inventory/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/audit/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/audit/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/event-bus-redis/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/event-bus-redis/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/region/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/region/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/search/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/search/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/stock-location/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/stock-location/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/product/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/product/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/plugins/panel/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/sales-channel/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/sales-channel/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/packages/grafana-ui/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/user/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/user/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/tax/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/tax/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/fulfillment/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/fulfillment/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/locking/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/locking/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/file-s3/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/file-s3/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/payment-stripe/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/payment-stripe/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/packages/video.js/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/packages/video.js/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/analytics-local/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/analytics-local/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/frontend/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/payment-adyen/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/payment-adyen/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-google/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-google/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/metabase/frontend/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/fulfillment-manual/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/fulfillment-manual/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/locking-redis/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/locking-redis/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/caching-redis/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/caching-redis/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/locking-postgres/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/locking-postgres/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/analytics-posthog/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/analytics-posthog/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/notification-local/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/notification-local/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/public/app/core/journeys/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/search-postgres/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/search-postgres/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/superset/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-github/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-github/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/notification-sendgrid/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/notification-sendgrid/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/file-local/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/file-local/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-emailpass/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-emailpass/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-oidc/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/providers/auth-oidc/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/payment/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/payment/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/notification/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/notification/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/auth/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/auth/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/packages/spf/src/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/packages/spf/src/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/translation/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/translation/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/file/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/file/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/grafana/docs/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/workflow-engine-inmemory/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/workflow-engine-inmemory/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/chatwoot/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/event-bus-local/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/event-bus-local/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/api-key/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/api-key/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cache-inmemory/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/cache-inmemory/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/videojs/internal/design/spf/decisions.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/rbac/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/rbac/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/supabase-realtime/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/settings/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/settings/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/superset/superset/mcp_service/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/order/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/order/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/promotion/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/modules/promotion/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/deps/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/deps/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/http-types-generator/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/http-types-generator/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/oas/medusa-oas-cli/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/oas/medusa-oas-cli/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/oas/oas-github-ci/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/oas/oas-github-ci/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/medusa-cli/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/medusa-cli/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/create-medusa-app/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/cli/create-medusa-app/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-sdk/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-sdk/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-bundler/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-bundler/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/www/apps/book/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/livekit-client-js/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/www/apps/api-reference/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/www/apps/resources/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/www/apps/cloud/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/dashboard/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/dashboard/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-vite-plugin/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-vite-plugin/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-shared/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/admin/admin-shared/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/cloud/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/cloud/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/loyalty/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/loyalty/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/draft-order/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/plugins/draft-order/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/query/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/query/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/orchestration/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/orchestration/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/modules-sdk/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/modules-sdk/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/utils/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/utils/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/js-sdk/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/js-sdk/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/instantsearch-adapter/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/instantsearch-adapter/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/framework/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/framework/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/types/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/types/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/workflows-sdk/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/workflows-sdk/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/core-flows/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/core/core-flows/AGENTS.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa-test-utils/CLAUDE.md
../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/medusa/packages/medusa-test-utils/AGENTS.md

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
/bin/zsh -lc 'cat ../AGENTS.md ../CLAUDE.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
@AGENTS.md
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
/bin/zsh -lc "rg --files 03-pipelines/ops 02-stack/launchd 02-stack/openmausbot 08-audit/acceptance-01/openmausbot
rg -n 'J1|K1|HG4|HG3|P12|launchd|OpenMaus|openmaus|approval|token cap|schedule' 01-plan/SPEC.md 01-plan/RUBRIC.md 01-plan/WORKLIST.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/pilot.py
02-stack/launchd/com.zs.zab.engine.cut.plist
03-pipelines/ops/slots.py
03-pipelines/ops/alert.py
03-pipelines/ops/state.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/__init__.py
08-audit/acceptance-01/openmausbot/capture-pinned.sh
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/PIPELINE.md
08-audit/acceptance-01/openmausbot/capture_pilot.py
03-pipelines/ops/tests/test_ops.py
03-pipelines/ops/tests/__init__.py
08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
01-plan/WORKLIST.json:22:    "rubric_ids": ["A1", "A2", "A3", "A4", "HG3", "HG4", "HG8"],
01-plan/WORKLIST.json:23:    "tools_models": "Sonnet 5.5 builder (Python 3.12 via uv, SQLite, launchd-free); Sol review of the gate-facing parts (CODE gate); Haiku for glue; DeepSeek V4.1 Flash only for parallel mechanical edits with tests behind them"
01-plan/WORKLIST.json:28:    "goal": "Build `engine handoff`, `engine send` and the single gate function: canonical-JSON digest approvals bound to bytes, allowlisted human identity from `05-brand/people.json`, expiry, single use, revocation, destination scope, the audit hash chain, spend gate against budget.json, and inert sinks that count writes. There is no `engine post` and no `engine approve write`. Run the carrier test (can the bot read Slack thread replies; Plane comment from a distinct bot identity) and record the result. Write the negative-test suite.",
01-plan/WORKLIST.json:36:    "done_when": "`pytest 08-audit/gate-tests` passes and includes: a changed media byte, caption, crop, account, label, URL, recipient or window voids the approval; a v1 approval fails on v2; bot-authored approval refused; expired, consumed, revoked and wrong-destination approvals refused; concurrent handoffs give at most one receipt; a spend over cap is refused; a planted edit breaks `engine audit verify` and names the row; a scan finds no publish scope, publish call, `engine post` or `approve write`. The carrier test result is written to 08-audit/gate-tests/carrier.json. Paste the test summary.",
01-plan/WORKLIST.json:38:    "tools_models": "Sonnet 5.5 builder; GPT-6.1 Sol xhigh review (gate CODE, mandatory); Jev for approval-evidence classification; Opus 5.5 high only if the carrier test forces a redesign"
01-plan/WORKLIST.json:115:    "done_when": "`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.",
01-plan/WORKLIST.json:166:    "done_when": "`engine aeo track --replay-baseline` reproduces Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20 exactly, and a missing engine stays missing; `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview of the page; `engine email lint` passes on warm.eml and cold.eml (plain text, one ask, named sender, opt-out, 150 or 120 words or fewer, no promise or price) and fails planted bad drafts; `engine send` is dry-run by default and, against an inert sink, refuses with no approval, refuses a changed address, refuses a suppressed recipient and sends once on one valid approval; the SPF/DKIM/DMARC preflight output is attached. Paste outputs.",
01-plan/WORKLIST.json:206:    "id": "P12",
01-plan/WORKLIST.json:207:    "title": "Schedules, alerts and OpenMausBot sandbox pilot",
01-plan/WORKLIST.json:208:    "goal": "Write and install the nine launchd jobs `com.zs.zab.engine.*` with idempotent slot-date and watermark logic, catch-up after sleep, one-line failure alerts to #agent-alerts and no model call on a quiet scan. Then run the OpenMausBot sandbox pilot from the existing checkout at /Users/zero-suminc./projects/tools/third-party/OpenMausBot: Ask approval, sends Ask every time, analytics off, no Composio, tunnel, relay or Cloud, engines claude and codex only, no ANTHROPIC_API_KEY, token caps, inert send target; capture the five receipts. If a check fails, close the pilot and name the failure honestly. The engine never depends on the pilot.",
01-plan/WORKLIST.json:211:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/launchd/",
01-plan/WORKLIST.json:212:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/openmausbot/",
01-plan/WORKLIST.json:213:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/openmausbot/"
01-plan/WORKLIST.json:216:    "done_when": "`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.",
01-plan/WORKLIST.json:217:    "rubric_ids": ["J1", "K1", "HG4"],
01-plan/WORKLIST.json:218:    "tools_models": "Sonnet 5.5 builder; Haiku for log triage; launchd and plutil; zs-slack alerts and inbox; OpenMausBot (Apache-2.0, claude and codex engines only; install only from milind-soni/OpenMausBot or npm openmausbot); Sol review of the pilot configuration; Astra reads the receipts"
01-plan/WORKLIST.json:237:    "depends_on": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10", "P11", "P12"],
01-plan/RUBRIC.md:25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:27:| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
01-plan/RUBRIC.md:45:## B. Gates and approvals (14)
01-plan/RUBRIC.md:50:| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
01-plan/RUBRIC.md:53:| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
01-plan/RUBRIC.md:100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
01-plan/RUBRIC.md:122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
01-plan/RUBRIC.md:124:## K. OpenMausBot sandbox pilot (2)
01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
01-plan/RUBRIC.md:137:| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
01-plan/RUBRIC.md:145:| J Operations | 2 | J1 2 |
01-plan/RUBRIC.md:146:| K OpenMausBot pilot | 2 | K1 2 |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
01-plan/RUBRIC.md:166:| J1, K1 | ops criteria | optional experiment |
01-plan/SPEC.md:18:2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
01-plan/SPEC.md:38:| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
01-plan/SPEC.md:39:| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
01-plan/SPEC.md:61:| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
01-plan/SPEC.md:86:| Posts without a recorded human approval | 0, ever |
01-plan/SPEC.md:130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
01-plan/SPEC.md:152:| Other models | One adapter `03-pipelines/_lib/models.py` with a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it. Codex: `codex exec ... < /dev/null`. Gemini in scheduled jobs through `:11458`; in attended runs `agy -p`. Grok `grok-subscription -p`. DeepSeek `codex-deepseek exec`. Jev `jev_evaluate`. |
01-plan/SPEC.md:153:| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
01-plan/SPEC.md:213:Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
01-plan/SPEC.md:250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:270:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
01-plan/SPEC.md:289:| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
01-plan/SPEC.md:291:| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
01-plan/SPEC.md:300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
01-plan/SPEC.md:301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
01-plan/SPEC.md:303:5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:313:Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after generation submission; delete only the disposable index and rebuild it. Expect one canonical candidate per variant, no duplicate job or external action, a working prior artifact, and a visible hold for each unreconciled event.
01-plan/SPEC.md:358:| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
01-plan/SPEC.md:419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
01-plan/SPEC.md:425:### 7.3 OpenMausBot pilot (K1)
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:461:| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
01-plan/SPEC.md:465:| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
01-plan/SPEC.md:471:| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
01-plan/SPEC.md:474:| 20 | OpenMausBot defaults are unsafe (Full access, auto-update) | The pilot applies every safe setting first. Any failed check ends it. Nothing depends on it. |
01-plan/SPEC.md:484:$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/

exec
/bin/zsh -lc 'git config --get remote.origin.url
git status --short' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git
 M .gitignore
 M README.md
 M ../tools/aeo/zs_aeo/__pycache__/__init__.cpython-312.pyc
 M ../tools/aeo/zs_aeo/__pycache__/engines.cpython-312.pyc
?? 02-stack/
?? 03-pipelines/
?? 04-agents/
?? 05-brand/
?? 06-templates/
?? 07-outputs/
?? 08-audit/
?? bin/
?? data/
?? ../tools/aeo/zs_aeo/__pycache__/brand.cpython-312.pyc
?? ../tools/aeo/zs_aeo/__pycache__/citation.cpython-312.pyc
?? ../tools/aeo/zs_aeo/__pycache__/track.cpython-312.pyc
?? ../tools/aeo/zs_aeo/__pycache__/uiimport.cpython-312.pyc

codex
I’m applying the code and security review guidance to the scheduler and pilot boundaries. The brief prohibits model calls and runtime changes, so I’ll use the source, tests, and saved receipts.
hook: PreToolUse
hook: PreToolUse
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 02-stack/openmausbot/pilot.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""Run and verify the OpenMausBot sandbox pilot (K1). Standard library only.
     3	
     4	    pilot.py config   write the pilot's config.json (engines, features, inert send target)
     5	    pilot.py start    start the server on loopback with a clean environment
     6	    pilot.py apply    apply team.yaml, set "Sending on your behalf" to Ask, register the inert sink
     7	    pilot.py check    read everything back from the running server and print PASS/FAIL per setting
     8	    pilot.py status   is the pilot running
     9	    pilot.py stop     stop the pilot (its own pid only)
    10	
    11	Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
    12	`third-party/OpenMausBot` with `node --experimental-strip-types`; nothing is installed or updated.
    13	"""
    14	from __future__ import annotations
    15	
    16	import fcntl
    17	import json
    18	import os
    19	import signal
    20	import subprocess
    21	import sys
    22	import time
    23	import urllib.error
    24	import urllib.request
    25	from pathlib import Path
    26	
    27	HERE = Path(__file__).resolve().parent
    28	OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
    29	PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
    30	PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
    31	STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
    32	DATA = STATE / "data"
    33	LOGS = STATE / "logs"
    34	PIDFILE = STATE / "server.pid"
    35	SINK = STATE / "sink.jsonl"
    36	AUDIT = STATE / "claude-audit.jsonl"
    37	BASE = f"http://127.0.0.1:{PORT}"
    38	
    39	# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
    40	FLEET = {
    41	    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    42	    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    43	    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    44	    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    45	    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    46	    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    47	    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    48	    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
    49	}
    50	ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
    51	TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
    52	FEATURES_OFF = {
    53	    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    54	    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    55	    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
    56	}
    57	# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
    58	# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
    59	PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
    60	ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
    61	SINK_SERVER = "inert-sink"
    62	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
    63	# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
    64	NATIVE_TOOLS = ("Read", "Grep", "Glob")
    65	BOTS = ("Content Chief", "QA")
    66	
    67	
    68	def real_claude() -> str:
    69	    for d in os.environ.get("PATH", "").split(os.pathsep):
    70	        c = Path(d) / "claude"
    71	        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
    72	            return str(c)
    73	    raise SystemExit("claude not found on PATH")
    74	
    75	
    76	def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    77	    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    78	    instances["claude"] = {
    79	        "driver": "claudeAgent", "enabled": True,
    80	        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
    81	        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
    82	                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    83	    }
    84	    return {
    85	        "instances": instances,
    86	        "features": dict(FEATURES_OFF),
    87	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
    88	                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    89	    }
    90	
    91	
    92	def private_dirs() -> None:
    93	    os.umask(0o077)
    94	    for d in (STATE, DATA, LOGS):
    95	        d.mkdir(parents=True, exist_ok=True, mode=0o700)
    96	        d.chmod(0o700)
    97	    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
    98	        if f.exists():
    99	            f.chmod(0o600)
   100	
   101	
   102	class Lock:
   103	    """One start/stop/apply at a time (an exclusive flock on the state dir)."""
   104	
   105	    def __enter__(self) -> "Lock":
   106	        STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
   107	        self.fh = (STATE / "lifecycle.lock").open("w")
   108	        fcntl.flock(self.fh, fcntl.LOCK_EX)
   109	        return self
   110	
   111	    def __exit__(self, *_a) -> None:
   112	        fcntl.flock(self.fh, fcntl.LOCK_UN)
   113	        self.fh.close()
   114	
   115	
   116	def write_config() -> Path:
   117	    private_dirs()
   118	    path = DATA / "config.json"
   119	    current = json.loads(path.read_text()) if path.exists() and path.read_text().strip() else {}
   120	    current.update(build_config())
   121	    path.write_text(json.dumps(current, indent=2))
   122	    path.chmod(0o600)
   123	    return path
   124	
   125	
   126	def clean_env() -> dict:
   127	    """The server's environment: a short allowlist. No API keys, no proxy or base URL, no inherited tokens."""
   128	    # USER, LOGNAME, TMPDIR and SHELL are needed for the claude CLI to reach the macOS login keychain (without
   129	    # them it says "Not logged in", checked 2026-11-19). They hold no secret.
   130	    user = os.environ.get("USER") or Path.home().name
   131	    keep = {"HOME": str(Path.home()), "LANG": "en_US.UTF-8", "USER": user, "LOGNAME": user,
   132	            "TMPDIR": os.environ.get("TMPDIR", "/tmp/"), "SHELL": "/bin/zsh",
   133	            "PATH": os.pathsep.join([str(Path.home() / ".local/bin"), str(Path.home() / ".local/share/mise/shims"),
   134	                                     "/opt/homebrew/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"]),
   135	            "OMB_UPDATE_CHANNEL": "stable"}
   136	    return keep
   137	
   138	
   139	def api(method: str, path: str, body: dict | None = None, timeout: float = 15) -> tuple[int, dict]:
   140	    data = json.dumps(body).encode() if body is not None else None
   141	    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
   142	    try:
   143	        with urllib.request.urlopen(req, timeout=timeout) as r:
   144	            raw = r.read().decode() or "{}"
   145	            return r.status, json.loads(raw)
   146	    except urllib.error.HTTPError as e:
   147	        raw = e.read().decode() or "{}"
   148	        try:
   149	            return e.code, json.loads(raw)
   150	        except ValueError:
   151	            return e.code, {"error": raw[:200]}
   152	
   153	
   154	def running_pid() -> int | None:
   155	    if not PIDFILE.exists():
   156	        return None
   157	    try:
   158	        pid = int(PIDFILE.read_text().strip())
   159	        os.kill(pid, 0)
   160	    except (ValueError, OSError):
   161	        return None
   162	    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
   163	    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None
   164	
   165	
   166	def owns_port(proc_pid: int) -> bool:
   167	    """The server answering on the port is the process this call started (its pid, or its direct child)."""
   168	    st, health = api("GET", "/api/health", timeout=2)
   169	    pid = health.get("pid")
   170	    if st != 200 or not isinstance(pid, int):
   171	        return False
   172	    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
   173	    return pid == proc_pid or ppid == str(proc_pid)
   174	
   175	
   176	def start() -> int:
   177	    with Lock():
   178	        if running_pid():
   179	            print(f"already running pid={running_pid()}")
   180	            return 0
   181	        try:
   182	            if api("GET", "/api/health", timeout=2)[0] == 200:
   183	                print(f"port {PORT} is already answering and is not this pilot's server; refusing to start")
   184	                return 1
   185	        except OSError:
   186	            pass
   187	        write_config()
   188	        log = (LOGS / "serve.log").open("ab")
   189	        proc = subprocess.Popen(
   190	            ["node", "--experimental-strip-types", "server/openmausbot.ts", "serve", "--port", str(PORT),
   191	             "--data-dir", str(DATA), "--no-pair"],
   192	            cwd=OMB_DIR, env=clean_env(), stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
   193	        PIDFILE.write_text(str(proc.pid))
   194	        PIDFILE.chmod(0o600)
   195	        for _ in range(60):
   196	            try:
   197	                if owns_port(proc.pid):
   198	                    print(f"started pid={proc.pid} {BASE}")
   199	                    if check(quiet=True) == 0:
   200	                        print("route:", route_up().replace(chr(10), " | "))
   201	                    else:
   202	                        print("route held: the pilot is not fully configured (run `pilot.py apply`, then `pilot.py check`)")
   203	                    return 0
   204	            except OSError:
   205	                pass
   206	            time.sleep(1)
   207	        print("did not become healthy; see", LOGS / "serve.log")
   208	        return 1
   209	
   210	
   211	def route_up() -> str:
   212	    if not PHONE_ROUTE:
   213	        return "phone route off"
   214	    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
   215	                        capture_output=True, text=True)
   216	    ok = cp.returncode == 0
   217	    return f"tailnet-only https://{ROUTE_PORT} route {'up' if ok else 'FAILED (exit ' + str(cp.returncode) + ')'}"
   218	
   219	
   220	def route_down() -> None:
   221	    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)
   222	
   223	
   224	def stop() -> int:
   225	    with Lock():
   226	        try:
   227	            pid = running_pid()
   228	            if not pid:
   229	                print("not running")
   230	                return 0
   231	            os.killpg(pid, signal.SIGTERM) if os.getpgid(pid) == pid else os.kill(pid, signal.SIGTERM)
   232	            for _ in range(20):
   233	                if not running_pid():
   234	                    PIDFILE.unlink(missing_ok=True)
   235	                    print(f"stopped pid={pid}")
   236	                    return 0
   237	                time.sleep(0.5)
   238	            print(f"pid {pid} still running")
   239	            return 1
   240	        finally:
   241	            route_down()
   242	
   243	
   244	def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
   245	    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
   246	                          cwd=OMB_DIR, env=clean_env(), capture_output=True, text=True, timeout=timeout,
   247	                          stdin=subprocess.DEVNULL)
   248	
   249	
   250	def bots() -> list[dict]:
   251	    return api("GET", "/api/bots?messages=0")[1].get("bots", [])
   252	
   253	
   254	def apply() -> int:
   255	    cp = omb("team", "apply", str(HERE / "team.yaml"))
   256	    print(cp.stdout.strip() or cp.stderr.strip())
   257	    if cp.returncode != 0:
   258	        return cp.returncode
   259	    for b in bots():
   260	        if b["name"] in BOTS:
   261	            st, body = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
   262	            print(f"outbound ask for {b['name']}: http {st}")
   263	            if st >= 300:
   264	                return 1
   265	    st, body = api("GET", "/api/mcp/servers")
   266	    have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
   267	    if SINK_SERVER not in have:
   268	        cfg = build_config()["mcpServers"][SINK_SERVER]
   269	        st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
   270	        print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
   271	        if st >= 300:
   272	            return 1
   273	    if check(quiet=True) == 0:
   274	        print("route:", route_up())
   275	    return 0
   276	
   277	
   278	def check(quiet: bool = False) -> int:
   279	    """Read the live server and judge each K1 setting. Prints one line per check."""
   280	    results: list[tuple[str, bool, str]] = []
   281	
   282	    def add(name: str, ok: bool, detail: str) -> None:
   283	        results.append((name, bool(ok), detail))
   284	
   285	    st, health = api("GET", "/api/health")
   286	    add("server up on loopback", st == 200 and health.get("app") == "openmausbot", f"version {health.get('version')} port {PORT}")
   287	    head = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
   288	    add("pinned head", head == PINNED_HEAD, head)
   289	    blist = bots()                                    # hidden bots count too: any extra bot fails the check
   290	    names = sorted(b["name"] for b in blist)
   291	    add("exactly two bots", names == sorted(BOTS), ", ".join(names))
   292	    for b in blist:
   293	        add(f"{b['name']}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
   294	        add(f"{b['name']}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask",
   295	            f"outbound={b.get('outbound')}")
   296	        add(f"{b['name']}: computer control off", b.get("computer") in ("off", None) and not b.get("browser"),
   297	            f"computer={b.get('computer')} browser={b.get('browser')}")
   298	        sel = (b.get("modelSelection") or {}).get("instanceId")
   299	        add(f"{b['name']}: engine is claude", sel == "claude", f"instance={sel}")
   300	    cfg = api("GET", "/api/config")[1]
   301	    feats = cfg.get("features") or {}
   302	    add("features off", all(not feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")), json.dumps(
   303	        {k: feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")}))
   304	    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
   305	    add("no Cloud or Boat", not (cfg.get("box") or {}).get("configured") and not (cfg.get("vps") or {}).get("configured") and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
   306	    disk = json.loads((DATA / "config.json").read_text())
   307	    on = sorted(k for k, v in (disk.get("instances") or {}).items() if v.get("enabled") is not False)
   308	    add("engines enabled: claude only", on == ["claude"], ",".join(on))
   309	    cmd = subprocess.run(["ps", "-p", str(running_pid() or 0), "-o", "command="], capture_output=True, text=True).stdout
   310	    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd, cmd.strip()[-120:])
   311	    log_text = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
   312	    add("analytics: no UI page opened by the pilot", "posthog" not in log_text.lower(),
   313	        "PostHog is client-side in the web UI (analytics.ts); a person who opens the UI must first set the opt-out in Settings")
   314	    inst = disk["instances"]["claude"]
   315	    add("native tools read-only (no shell, no write)", inst.get("config", {}).get("tools") == list(NATIVE_TOOLS), json.dumps(inst.get("config", {}).get("tools")))
   316	    add("engine updater has nothing to update (no app-installed engine copy)", not (DATA / "engines").exists(), str(DATA / "engines"))
   317	    modes = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
   318	    add("state files are owner-only", all(m == "0o600" for m in modes.values()), json.dumps(modes))
   319	    rows = [json.loads(x) for x in AUDIT.read_text().splitlines()] if AUDIT.exists() else []
   320	    leaks = [r for r in rows if r.get("billing_vars_in_child_env") or r.get("settings_auth_names")]
   321	    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
   322	    add("token cap configured", (disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP", "0") != "0"),
   323	        disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP"))
   324	    srv = api("GET", "/api/mcp/servers")[1]
   325	    names = [s.get("name") for s in (srv.get("servers") or [])] if isinstance(srv, dict) else []
   326	    add("inert send target registered", SINK_SERVER in names, ",".join(n for n in names if n))
   327	    bad = 0
   328	    for name, ok, detail in results:
   329	        if not quiet:
   330	            print(("PASS " if ok else "FAIL ") + name + "  [" + str(detail) + "]")
   331	        bad += 0 if ok else 1
   332	    if not quiet:
   333	        print(f"{len(results) - bad}/{len(results)} checks pass")
   334	    return 1 if bad else 0
   335	
   336	
   337	def status() -> int:
   338	    pid = running_pid()
   339	    print(f"running pid={pid} {BASE}" if pid else "not running")
   340	    return 0 if pid else 1
   341	
   342	
   343	def main(argv: list[str]) -> int:
   344	    private_dirs()
   345	    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
   346	            "check": check, "status": status}
   347	    if not argv or argv[0] not in cmds:
   348	        print(__doc__)
   349	        return 2
   350	    return cmds[argv[0]]()
   351	
   352	
   353	if __name__ == "__main__":
   354	    raise SystemExit(main(sys.argv[1:]))

exec
/bin/zsh -lc 'nl -ba 03-pipelines/ops/runner.py
nl -ba 03-pipelines/ops/state.py
nl -ba 03-pipelines/ops/slots.py
nl -ba 03-pipelines/ops/alert.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 02-stack/openmausbot/claude_capped.py
nl -ba 02-stack/openmausbot/inert_sink_mcp.py
nl -ba 02-stack/openmausbot/team.yaml
nl -ba 02-stack/openmausbot/PILOT.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/ops/jobs.py
nl -ba 03-pipelines/ops/cli.py
nl -ba 03-pipelines/ops/plist.py
nl -ba 03-pipelines/ops/PIPELINE.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Run one scheduled job: pick the slot, skip what is done, run the steps, record rows, alert on failure.
     2	
     3	Rules (SPEC 3.6)
     4	  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
     5	  * Catch-up once: after sleep, only the newest due slot runs; older ones are closed as `missed`.
     6	  * Every real run writes `runs` rows (start and end) with the slot date; a failure also posts ONE line to
     7	    #agent-alerts with the log path.
     8	  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
     9	  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
    10	    exits 0 without writing more. `--force-fail` is a drill: it fails on purpose, posts the alert tagged
    11	    `[drill]`, and never touches the watermark.
    12	"""
    13	from __future__ import annotations
    14	
    15	import hashlib
    16	import os
    17	import shlex
    18	import subprocess
    19	import time
    20	from dataclasses import dataclass, field
    21	from datetime import datetime
    22	from pathlib import Path
    23	from typing import Callable
    24	
    25	from _lib import envsafe
    26	from _lib.data import Store
    27	from _lib.manifest import new_run_id
    28	from _lib.secrets_scan import redact
    29	
    30	from ops import alert as alert_mod
    31	from ops import slots, state as st
    32	from ops.jobs import Job, Step
    33	
    34	MEDIA_EXT = {".mov", ".mp4", ".m4v", ".mkv", ".avi", ".mxf", ".wav", ".m4a", ".aac", ".mp3", ".aiff", ".aif"}
    35	PARTIAL_SUFFIX = (".part", ".tmp", ".crdownload", ".download", ".partial")
    36	LOG_CAP = 2_000_000
    37	
    38	
    39	@dataclass
    40	class Outcome:
    41	    job: str
    42	    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
    43	    status: str                   # ok | failed | skipped | idle
    44	    slot: str | None = None
    45	    exit_code: int = 0
    46	    detail: dict = field(default_factory=dict)
    47	
    48	
    49	# ---- quiet checks ----------------------------------------------------------------------------
    50	def watch_listing(root: Path, job: Job, now: float | None = None) -> tuple[dict[str, dict], dict[str, dict]]:
    51	    """(all files, files that are old enough to count) in the watched folder, keyed `name|size|mtime_ns`."""
    52	    base = (root / (job.watch_path or "")).resolve()
    53	    allf: dict[str, dict] = {}
    54	    stable: dict[str, dict] = {}
    55	    if not base.is_dir():
    56	        return allf, stable
    57	    now = now if now is not None else time.time()
    58	    for p in sorted(base.rglob("*")):
    59	        if not p.is_file() or p.name.startswith(".") or p.suffix.lower() not in MEDIA_EXT or p.name.endswith(PARTIAL_SUFFIX):
    60	            continue
    61	        s = p.stat()
    62	        key = f"{p.relative_to(base).as_posix()}|{s.st_size}|{s.st_mtime_ns}"
    63	        rec = {"path": p.relative_to(base).as_posix(), "size": s.st_size}
    64	        allf[key] = rec
    65	        if now - s.st_mtime >= job.settle_s:
    66	            stable[key] = rec
    67	    return allf, stable
    68	
    69	
    70	def inbox_hash(root: Path) -> str:
    71	    p = root / "data" / "inbox.txt"
    72	    try:
    73	        text = p.read_text(encoding="utf-8")
    74	    except OSError:
    75	        return "absent"
    76	    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    77	    return "empty" if not lines else hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    78	
    79	
    80	def quiet_check(root: Path, job: Job, state: dict) -> tuple[bool, dict]:
    81	    """True when there is no work for the steps that need it. Reads files only: never a model."""
    82	    if job.quiet == "inbox_unchanged":
    83	        h = inbox_hash(root)
    84	        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
    85	        return quiet, {"inbox_hash": h}
    86	    if job.quiet == "new_files":
    87	        _, stable = watch_listing(root, job)
    88	        new = [k for k in stable if k not in state.get("seen", {})]
    89	        return not new, {"new_files": [stable[k]["path"] for k in new]}
    90	    return False, {}
    91	
    92	
    93	# ---- helpers ---------------------------------------------------------------------------------
    94	def engine_cmd(root: Path) -> list[str]:
    95	    override = os.environ.get("ZS_OPS_ENGINE_CMD")
    96	    return shlex.split(override) if override else [str(root / "bin" / "engine")]
    97	
    98	
    99	def pipeline_built(root: Path, pipeline: str) -> bool:
   100	    return (root / "03-pipelines" / pipeline / "cli.py").is_file()
   101	
   102	
   103	def model_call_count(store: Store) -> int:
   104	    return sum(1 for r in store.read("runs", rehearsal=None) if r.get("event") == "model_call")
   105	
   106	
   107	def _row(store: Store, job: Job, run_id: str, event: str, status: str, slot: str | None, started_at: str,
   108	         *, data: dict | None = None, error: str | None = None, log_path: str | None = None,
   109	         exit_code: int | None = None, duration_s: float | None = None, rehearsal: bool = False, key_extra: str = "") -> dict:
   110	    row: dict = {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": event, "status": status,
   111	                 "started_at": started_at}
   112	    if slot:
   113	        row["slot_date"] = slot
   114	    if data is not None:
   115	        row["data"] = data
   116	    if error:
   117	        row["error"] = redact(error)[:500]
   118	    if log_path:
   119	        row["log_path"] = log_path
   120	    if exit_code is not None:
   121	        row["exit_code"] = exit_code
   122	    if duration_s is not None:
   123	        row["duration_s"] = round(duration_s, 3)
   124	    if event == "end":
   125	        row["finished_at"] = st.utc_iso()
   126	    return store.append("runs", row, rehearsal=rehearsal, idempotency_key=f"{run_id}:{job.name}:{event}{key_extra}").row
   127	
   128	
   129	def _expand(step: Step, slot: str) -> list[str]:
   130	    return [a.replace("{slot}", slot) for a in step.argv]
   131	
   132	
   133	def _attempt_no(store: Store, job: Job, slot: str, *, dry: bool) -> int:
   134	    n = 0
   135	    for r in store.read("runs", rehearsal=None):
   136	        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot and r.get("event") == "start":
   137	            if bool((r.get("data") or {}).get("dry_run")) == dry:
   138	                n += 1
   139	    return n + 1
   140	
   141	
   142	def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
   143	    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
   144	               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
   145	               for r in store.read("runs", rehearsal=None))
   146	
   147	
   148	def _run_child(root: Path, job: Job, step: Step, slot: str, log_path: Path, extra_env: dict) -> tuple[int, str]:
   149	    argv = [*engine_cmd(root), *_expand(step, slot)]
   150	    env = envsafe.tool_env()
   151	    env.update({"ZS_ENGINE_ROOT": str(root), "ZS_OPS_JOB": job.name, "ZS_OPS_SLOT": slot, **extra_env})
   152	    t0 = time.monotonic()
   153	    try:
   154	        cp = subprocess.run(argv, cwd=str(root), env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL,
   155	                            timeout=min(step.timeout_s, job.timeout_s))
   156	        rc, out = cp.returncode, (cp.stdout or "") + (("\n[stderr]\n" + cp.stderr) if cp.stderr else "")
   157	    except subprocess.TimeoutExpired as exc:
   158	        rc, out = 124, f"timeout after {step.timeout_s}s\n" + ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   159	    except OSError as exc:
   160	        rc, out = 127, f"{type(exc).__name__}: {exc}"
   161	    text = redact(out)[-LOG_CAP:]
   162	    with open(log_path, "a", encoding="utf-8") as fh:
   163	        fh.write(f"$ engine {' '.join(_expand(step, slot))}\n[exit {rc} in {time.monotonic() - t0:.1f}s]\n{text}\n")
   164	    return rc, text
   165	
   166	
   167	def _tail_reason(text: str) -> str:
   168	    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("[")]
   169	    return lines[-1] if lines else "no output"
   170	
   171	
   172	# ---- the run ---------------------------------------------------------------------------------
   173	def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
   174	            slot: str | None = None, force: bool = False, store: Store | None = None,
   175	            alert_fn: Callable[..., dict] | None = None, log: Callable[[str], None] = lambda m: None) -> Outcome:
   176	    root = Path(root).resolve()
   177	    now = now or datetime.now()
   178	    store = store or Store(root)
   179	    alert_fn = alert_fn or alert_mod.send
   180	    with st.job_lock(root, job.name) as got:
   181	        if not got:
   182	            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
   183	        state = st.load(root, job.name)
   184	        if state.get("watermark") is None and not dry_run and not drill:
   185	            state = _restore_watermark(root, job, store, state)
   186	        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)
   187	
   188	
   189	def _restore_watermark(root: Path, job: Job, store: Store, state: dict) -> dict:
   190	    rebuilt = st.rebuild_from_runs(root, job.name, store)
   191	    if rebuilt.get("watermark"):
   192	        state = {**state, "watermark": rebuilt["watermark"]}
   193	        st.save(root, job.name, state)
   194	    return state
   195	
   196	
   197	def _choose(job: Job, root: Path, now: datetime, state: dict, slot: str | None, manual: bool) -> tuple[dict, dict]:
   198	    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
   199	    if job.kind == "watch":
   200	        allf, stable = watch_listing(root, job)
   201	        new = {k: v for k, v in stable.items() if k not in state.get("seen", {})}
   202	        if slot:
   203	            return {"action": "run", "slot": slot, "missed": []}, {"new_keys": list(new)}
   204	        if not new:
   205	            return {"action": "idle", "slot": None, "missed": []}, {}
   206	        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
   207	        return {"action": "run", "slot": key, "missed": []}, {"new_keys": list(new)}
   208	    if slot:
   209	        return {"action": "run", "slot": slot, "missed": []}, {}
   210	    if manual:
   211	        due = slots.due_slots(job, now)
   212	        if not due:
   213	            return {"action": "idle", "slot": None, "missed": []}, {}
   214	        return {"action": "run", "slot": slots.slot_key(job, due[-1]), "missed": []}, {}
   215	    return slots.plan_catch_up(job, now, state.get("watermark")), {}
   216	
   217	
   218	def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
   219	    manual = dry_run or drill or bool(slot)
   220	    plan, info = _choose(job, root, now, state, slot, manual)
   221	    action, slot_key, missed = plan["action"], plan["slot"], plan.get("missed", [])
   222	    if action in ("idle", "done"):
   223	        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
   224	    started = st.utc_iso()
   225	    if action == "expired":
   226	        run_id = new_run_id("ops")
   227	        _row(store, job, run_id, "end", "skipped", slot_key, started,
   228	             data={"expired": True, "missed": missed, "age_h": plan.get("age_h"), "catch_up_h": job.catch_up_h},
   229	             key_extra=":expired")
   230	        st.mark_success(root, job.name, state, slot_key, missed + [slot_key])
   231	        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)
   232	
   233	    if dry_run and not force and _has_dry_run(store, job, slot_key):
   234	        return Outcome(job.name, "already_dry", "ok", slot_key, detail={"reason": "dry run for this slot already recorded"})
   235	
   236	    quiet, qinfo = quiet_check(root, job, state)
   237	    run_id = new_run_id("ops")
   238	    base_data = {"slot": slot_key, "missed": missed, "scheduled": bool(os.environ.get("ZS_OPS_SCHEDULED")),
   239	                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
   240	    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
   241	    base_data["attempt"] = attempt
   242	
   243	    models_before = model_call_count(store)
   244	    t0 = time.monotonic()
   245	    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
   246	    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)
   247	
   248	    steps_report: list[dict] = []
   249	    failed: str | None = None
   250	    for step in job.steps:
   251	        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
   252	        if step.needs_work and quiet:
   253	            entry["status"] = "quiet_skip"
   254	        elif not pipeline_built(root, step.pipeline):
   255	            entry["status"] = "not_built"
   256	        elif dry_run:
   257	            entry["status"] = "would_run"
   258	        elif drill:
   259	            with open(log_path, "a", encoding="utf-8") as fh:
   260	                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
   261	            entry["status"] = "failed"
   262	            entry["error"] = "forced failure drill: no child command was run"
   263	            failed = entry["error"]
   264	        else:
   265	            rc, text = _run_child(root, job, step, slot_key, log_path, {})
   266	            entry["exit_code"] = rc
   267	            if rc == 0:
   268	                entry["status"] = "ok"
   269	            else:
   270	                entry["status"] = "failed"
   271	                entry["error"] = _tail_reason(text)
   272	                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
   273	        steps_report.append(entry)
   274	        if failed:
   275	            break
   276	    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
   277	        with open(log_path, "a", encoding="utf-8") as fh:
   278	            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
   279	        failed = "forced failure drill: no child command was run"
   280	        steps_report.append({"argv": [], "status": "failed", "error": failed})
   281	
   282	    ran_ok = any(s["status"] == "ok" for s in steps_report)
   283	    all_not_built = all(s["status"] == "not_built" for s in steps_report)
   284	    delta = model_call_count(store) - models_before
   285	    data = {**base_data, "steps": steps_report, "model_calls": delta, "quiet": bool(quiet and not ran_ok and not failed)}
   286	    dur = time.monotonic() - t0
   287	    if not dry_run and not drill:
   288	        data["log"] = str(log_path) if log_path.exists() else None
   289	
   290	    if failed:
   291	        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
   292	                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
   293	        if not drill:
   294	            st.mark_attempt(root, job.name, state, slot_key, "failed")
   295	        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
   296	        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
   297	        a = alert_fn(msg, key=key)
   298	        data["alert"] = {"line": msg, **a}
   299	        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
   300	                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt"},
   301	                              "started_at": started, "finished_at": st.utc_iso()},
   302	                     idempotency_key=f"{run_id}:{job.name}:alert")
   303	        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})
   304	
   305	    status = "ok" if (ran_ok or dry_run) else "skipped"
   306	    if dry_run:
   307	        status = "ok"
   308	    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
   309	         log_path=data.get("log"))
   310	    if dry_run:
   311	        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
   312	    if all_not_built:
   313	        st.mark_attempt(root, job.name, state, slot_key, "not_built")      # try again when a pipeline lands
   314	        return Outcome(job.name, "not_built", "skipped", slot_key, detail={"steps": steps_report})
   315	    extra = {}
   316	    if job.kind == "watch":
   317	        seen = dict(state.get("seen", {}))
   318	        seen.update({k: True for k in info.get("new_keys", [])})
   319	        extra["seen"] = seen
   320	    if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (ran_ok or quiet):
   321	        extra["inbox_hash"] = qinfo["inbox_hash"]
   322	    st.mark_success(root, job.name, state, slot_key, missed, **extra)
   323	    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
   324	
   325	
   326	# ---- baseline at install ----------------------------------------------------------------------
   327	def baseline(job: Job, root: Path, now: datetime | None = None) -> dict:
   328	    """Set the watermark to the newest slot already due, so installing a job never replays the past."""
   329	    root = Path(root).resolve()
   330	    now = now or datetime.now()
   331	    state = st.load(root, job.name)
   332	    if job.kind == "watch":
   333	        allf, _ = watch_listing(root, job)
   334	        state["seen"] = {k: True for k in allf}
   335	    else:
   336	        due = slots.due_slots(job, now)
   337	        if due:
   338	            state["watermark"] = slots.slot_key(job, due[-1])
   339	        state["inbox_hash"] = inbox_hash(root) if job.quiet == "inbox_unchanged" else state.get("inbox_hash")
   340	    state["installed_at"] = st.utc_iso()
   341	    st.save(root, job.name, state)
   342	    return state
     1	"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
     2	
     3	The state lives outside the repo (the git tree must stay clean), in
     4	`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
     5	The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
     6	a lost state file from `ok` end rows, so deleting the file loses nothing.
     7	"""
     8	from __future__ import annotations
     9	
    10	import fcntl
    11	import hashlib
    12	import json
    13	import os
    14	import tempfile
    15	from contextlib import contextmanager
    16	from datetime import datetime, timezone
    17	from pathlib import Path
    18	from typing import Iterator
    19	
    20	from _lib.atomic import atomic_write_bytes
    21	
    22	
    23	def root_id(root: Path) -> str:
    24	    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
    25	
    26	
    27	def state_dir(root: Path) -> Path:
    28	    override = os.environ.get("ZS_OPS_STATE_DIR")
    29	    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    30	    d = base if override else base / root_id(root)
    31	    d.mkdir(parents=True, exist_ok=True)
    32	    return d
    33	
    34	
    35	def log_dir(root: Path) -> Path:
    36	    override = os.environ.get("ZS_OPS_LOG_DIR")
    37	    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    38	    d.mkdir(parents=True, exist_ok=True)
    39	    return d
    40	
    41	
    42	def _path(root: Path, job: str) -> Path:
    43	    return state_dir(root) / f"{job}.json"
    44	
    45	
    46	def blank(job: str) -> dict:
    47	    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
    48	            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
    49	            "installed_at": None}
    50	
    51	
    52	def load(root: Path, job: str) -> dict:
    53	    p = _path(root, job)
    54	    try:
    55	        data = json.loads(p.read_text(encoding="utf-8"))
    56	        if isinstance(data, dict):
    57	            return {**blank(job), **data}
    58	    except (OSError, json.JSONDecodeError):
    59	        pass
    60	    return blank(job)
    61	
    62	
    63	def save(root: Path, job: str, state: dict) -> None:
    64	    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    65	
    66	
    67	@contextmanager
    68	def job_lock(root: Path, job: str) -> Iterator[bool]:
    69	    """Yield True when this process holds the job's lock, False when another run holds it."""
    70	    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    71	    got = False
    72	    try:
    73	        try:
    74	            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    75	            got = True
    76	        except BlockingIOError:
    77	            got = False
    78	        yield got
    79	    finally:
    80	        if got:
    81	            fcntl.flock(fd, fcntl.LOCK_UN)
    82	        os.close(fd)
    83	
    84	
    85	def utc_iso() -> str:
    86	    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    87	
    88	
    89	def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    90	    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
    91	                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    92	    state.update(extra)
    93	    save(root, job, state)
    94	    return state
    95	
    96	
    97	def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    98	    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    99	    save(root, job, state)
   100	    return state
   101	
   102	
   103	def rebuild_from_runs(root: Path, job: str, store) -> dict:
   104	    """Restore the watermark of a job from its newest real `ok` end row (state file lost or deleted)."""
   105	    st = blank(job)
   106	    best = None
   107	    for row in store.read("runs", rehearsal=None):
   108	        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
   109	            continue
   110	        if row.get("status") != "ok" or (row.get("data") or {}).get("dry_run") or (row.get("data") or {}).get("drill"):
   111	            continue
   112	        slot = row.get("slot_date")
   113	        if slot and (best is None or slot > best):
   114	            best = slot
   115	    if best:
   116	        st["watermark"] = best
   117	        st["last_status"] = "rebuilt"
   118	    return st
     1	"""Logical slots: pure date maths, no clock reads and no files.
     2	
     3	A slot is one scheduled occurrence of a job, named by its local date (daily and weekly jobs) or by its
     4	local date and time (interval jobs). The runner compares the newest slot that is due with the job's
     5	watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
     6	a Mac that slept through three mornings runs the newest brief once.
     7	"""
     8	from __future__ import annotations
     9	
    10	from datetime import date, datetime, timedelta
    11	
    12	from ops.jobs import Job
    13	
    14	LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)
    15	
    16	
    17	def slot_key(job: Job, when: datetime) -> str:
    18	    return when.strftime("%Y-%m-%dT%H:%M") if job.kind == "interval" else when.strftime("%Y-%m-%d")
    19	
    20	
    21	def parse_slot(job: Job, key: str) -> datetime:
    22	    """Slot key -> the local naive datetime the slot is due."""
    23	    if job.kind == "interval":
    24	        return datetime.strptime(key, "%Y-%m-%dT%H:%M")
    25	    d = datetime.strptime(key, "%Y-%m-%d")
    26	    return d.replace(hour=job.hour, minute=job.minute)
    27	
    28	
    29	def slots_between(job: Job, start: datetime, end: datetime) -> list[datetime]:
    30	    """Every slot with start < slot <= end, oldest first (local naive datetimes)."""
    31	    if job.kind == "watch":
    32	        return []
    33	    out: list[datetime] = []
    34	    day = (start - timedelta(days=1)).date()
    35	    last = end.date()
    36	    while day <= last:
    37	        for t in _slots_on(job, day):
    38	            if start < t <= end:
    39	                out.append(t)
    40	        day += timedelta(days=1)
    41	    return sorted(out)
    42	
    43	
    44	def _slots_on(job: Job, day: date) -> list[datetime]:
    45	    if job.kind == "daily":
    46	        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    47	    if job.kind == "weekly":
    48	        if day.weekday() != job.weekday:
    49	            return []
    50	        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    51	    if job.kind == "interval":
    52	        out = []
    53	        first, last = job.hours
    54	        minutes = first * 60
    55	        while minutes <= last * 60:
    56	            out.append(datetime(day.year, day.month, day.day, minutes // 60, minutes % 60))
    57	            minutes += job.every_min
    58	        return out
    59	    return []
    60	
    61	
    62	def due_slots(job: Job, now: datetime, since: datetime | None = None) -> list[datetime]:
    63	    """Slots due by `now`, oldest first, looking back to `since` (default LOOKBACK_DAYS)."""
    64	    start = since if since is not None else now - timedelta(days=LOOKBACK_DAYS)
    65	    return slots_between(job, start, now)
    66	
    67	
    68	def next_slot(job: Job, now: datetime) -> datetime | None:
    69	    for add in range(0, 15):
    70	        day = (now + timedelta(days=add)).date()
    71	        for t in _slots_on(job, day):
    72	            if t > now:
    73	                return t
    74	    return None
    75	
    76	
    77	def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
    78	    """What a trigger at `now` should do, given the last finished slot.
    79	
    80	    Returns {"action": "idle" | "done" | "run" | "expired", "slot": key | None, "missed": [keys]}.
    81	      idle     no slot has fallen due in the look-back window
    82	      done     the newest due slot is at or before the watermark (nothing to repeat)
    83	      run      the newest due slot is newer than the watermark and within the catch-up window
    84	      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
    85	    `missed` lists the due slots after the watermark that are older than the one chosen."""
    86	    wm = parse_slot(job, watermark) if watermark else None
    87	    due = due_slots(job, now, since=wm)
    88	    if not due:
    89	        newest_any = due_slots(job, now)
    90	        return {"action": "done" if newest_any else "idle", "slot": None, "missed": []}
    91	    newest = due[-1]
    92	    missed = [slot_key(job, t) for t in due[:-1]]
    93	    age_h = (now - newest).total_seconds() / 3600
    94	    key = slot_key(job, newest)
    95	    if age_h > job.catch_up_h:
    96	        return {"action": "expired", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
    97	    return {"action": "run", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
     1	"""One-line failure alerts to #agent-alerts through ~/bin/zs-slack (an internal channel: no approval).
     2	
     3	The line carries the job, the slot, a short redacted reason and the log path. Nothing else: no
     4	environment, no argv, no output. `zs-slack --key K --every S` rate-limits repeats for one slot.
     5	"""
     6	from __future__ import annotations
     7	
     8	import os
     9	import re
    10	import shutil
    11	import subprocess
    12	from pathlib import Path
    13	
    14	from _lib.secrets_scan import redact
    15	
    16	ALERT_EVERY_S = 6 * 3600
    17	MAX_REASON = 140
    18	
    19	
    20	def one_line(text: str, limit: int = MAX_REASON) -> str:
    21	    t = re.sub(r"\s+", " ", redact(text or "")).strip()
    22	    return t[: limit - 1] + "…" if len(t) > limit else t
    23	
    24	
    25	def format_alert(job: str, slot: str, reason: str, log_path: str | Path | None, *, drill: bool = False) -> str:
    26	    tag = "[drill] " if drill else ""
    27	    where = f" | log {log_path}" if log_path else ""
    28	    return f"{tag}ZAB engine job {job} failed for slot {slot}: {one_line(reason)}{where}"
    29	
    30	
    31	def zs_slack_path() -> str | None:
    32	    override = os.environ.get("ZS_OPS_ALERT_CMD")
    33	    if override:
    34	        return override
    35	    for cand in (Path.home() / "bin" / "zs-slack", ):
    36	        if cand.is_file():
    37	            return str(cand)
    38	    return shutil.which("zs-slack")
    39	
    40	
    41	def send(message: str, *, key: str, every: int = ALERT_EVERY_S, timeout: int = 40) -> dict:
    42	    """Post one line to #agent-alerts. Returns {sent, detail}; never raises."""
    43	    if "\n" in message:
    44	        message = one_line(message, 600)
    45	    exe = zs_slack_path()
    46	    if not exe:
    47	        return {"sent": False, "detail": "zs-slack not found"}
    48	    argv = [exe, "--key", key, "--every", str(every), "alerts", message]
    49	    try:
    50	        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
    51	    except (OSError, subprocess.TimeoutExpired) as exc:
    52	        return {"sent": False, "detail": f"{type(exc).__name__}: {exc}"}
    53	    out = (cp.stdout or cp.stderr or "").strip().splitlines()
    54	    detail = one_line(out[-1] if out else f"exit {cp.returncode}", 200)
    55	    sent = cp.returncode == 0 and detail.startswith("posted")
    56	    return {"sent": sent, "detail": detail, "returncode": cp.returncode}

 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""A token-capped, audited stand-in for the `claude` command, used as the Claude engine's CLI in the pilot.
     3	
     4	Why it exists: OpenMausBot 0.1.161 (open-source edition) has no per-run token cap. Its only budget is a
     5	monthly dollar figure that needs an enterprise entitlement. The pilot needs a real cap, so the engine
     6	instance points at this wrapper (`instances.claude.config.cli`). The wrapper:
     7	
     8	  1. passes every call that is not a print-mode turn (`--version`, `--help`, auth probes) straight to the
     9	     real `claude` with `os.execv`;
    10	  2. for a print-mode turn, scrubs billing variables from the child environment (ANTHROPIC_API_KEY,
    11	     ANTHROPIC_AUTH_TOKEN, ANTHROPIC_BASE_URL, OPENAI_API_KEY), sets CLAUDE_CODE_MAX_OUTPUT_TOKENS, and
    12	     runs the real `claude` as a child;
    13	  3. reads the child's stream-json output, adds up tokens per assistant message (usage figures or, when they
    14	     are placeholders, content length), and when the total reaches the cap it ends the child and writes one
    15	     synthetic `result` event that says why. Overshoot is at most one message (bounded by the reply cap);
    16	  4. appends two audit rows (start, end) to ZS_PILOT_AUDIT with the variable NAMES it saw (never values), the
    17	     child pid, the token total and whether the cap fired.
    18	
    19	Settings (environment of the OpenMausBot engine instance): ZS_PILOT_TOKEN_CAP (tokens per child, default
    20	60000), ZS_PILOT_MAX_OUTPUT_TOKENS (per reply, default 8000), ZS_PILOT_AUDIT (jsonl path),
    21	ZS_PILOT_REAL_CLAUDE (path of the real claude).
    22	"""
    23	from __future__ import annotations
    24	
    25	import json
    26	import os
    27	import shutil
    28	import signal
    29	import subprocess
    30	import sys
    31	import time
    32	from pathlib import Path
    33	
    34	BILLING_VARS = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY", "OPENAI_BASE_URL")
    35	DEFAULT_CAP = 60000
    36	DEFAULT_REPLY_CAP = 8000
    37	
    38	
    39	def content_chars(content: object) -> int:
    40	    """Characters of model output in one assistant event: text, thinking and tool-call input."""
    41	    if isinstance(content, str):
    42	        return len(content)
    43	    total = 0
    44	    for block in content if isinstance(content, list) else []:
    45	        if not isinstance(block, dict):
    46	            continue
    47	        total += len(str(block.get("text") or "")) + len(str(block.get("thinking") or ""))
    48	        if block.get("type") == "tool_use":
    49	            total += len(json.dumps(block.get("input") or {}))
    50	    return total
    51	
    52	
    53	class TokenMeter:
    54	    """Adds up tokens from stream-json events. Two sources, the larger wins per message:
    55	
    56	    * the `usage` block. On a complete `assistant` event it is written when the message starts, so its output
    57	      count is a placeholder (found in the pilot: 8000 tokens of output metered as 19). The engine also passes
    58	      --include-partial-messages, so `stream_event` lines carry text deltas and a real `message_delta` count and
    59	      the cap can fire mid-message. Fresh input comes from `message_start`.
    60	    * the content itself, at 4 characters per token (a floor for English prose; code and numbers run higher).
    61	
    62	    A message's usage repeats on each of its content blocks, so one id counts once. Cached input is not
    63	    counted: it is a re-read, not new work (that is the stated meaning of the cap). The cap is checked per
    64	    event; without partial messages a run overshoots by at most one message, which
    65	    CLAUDE_CODE_MAX_OUTPUT_TOKENS bounds."""
    66	
    67	    CHARS_PER_TOKEN = 4
    68	
    69	    def __init__(self, cap: int) -> None:
    70	        self.cap = cap
    71	        self.per_message: dict[str, int] = {}
    72	        self.chars: dict[str, int] = {}
    73	        self.anonymous = 0
    74	        self.session_id: str | None = None
    75	        self.current: str | None = None
    76	        self.streamed: set[str] = set()
    77	        self.fresh: dict[str, int] = {}
    78	
    79	    def _add(self, mid: str | None, chars: int = 0, usage_total: int = 0, fresh_input: int = 0) -> None:
    80	        if mid is None:
    81	            self.anonymous += max(usage_total, -(-chars // self.CHARS_PER_TOKEN))
    82	            return
    83	        self.chars[mid] = self.chars.get(mid, 0) + chars
    84	        estimate = -(-self.chars[mid] // self.CHARS_PER_TOKEN) + fresh_input
    85	        self.per_message[mid] = max(self.per_message.get(mid, 0), usage_total, estimate)
    86	
    87	    def feed(self, event: dict) -> int:
    88	        if event.get("session_id"):
    89	            self.session_id = event["session_id"]
    90	        kind = event.get("type")
    91	        if kind == "stream_event":          # the engine passes --include-partial-messages: real-time figures
    92	            return self._feed_stream(event.get("event") or {})
    93	        if kind != "assistant":
    94	            return self.total
    95	        msg = event.get("message") or {}
    96	        usage = msg.get("usage") or {}
    97	        fresh = int(usage.get("input_tokens") or 0)
    98	        mid = msg.get("id")
    99	        if mid in self.streamed:            # already metered from its stream events
   100	            self._add(mid, 0, int(usage.get("output_tokens") or 0) + fresh)
   101	        else:
   102	            self._add(mid, content_chars(msg.get("content")), int(usage.get("output_tokens") or 0) + fresh, fresh)
   103	        return self.total
   104	
   105	    def _feed_stream(self, ev: dict) -> int:
   106	        t = ev.get("type")
   107	        if t == "message_start":
   108	            msg = ev.get("message") or {}
   109	            self.current = msg.get("id")
   110	            if self.current:
   111	                self.streamed.add(self.current)
   112	                fresh = int((msg.get("usage") or {}).get("input_tokens") or 0)
   113	                self.fresh[self.current] = fresh
   114	                self._add(self.current, 0, fresh, fresh)
   115	        elif t == "content_block_delta" and self.current:
   116	            d = ev.get("delta") or {}
   117	            n = len(str(d.get("text") or "")) + len(str(d.get("thinking") or "")) + len(str(d.get("partial_json") or ""))
   118	            self._add(self.current, n, 0, self.fresh.get(self.current, 0))
   119	        elif t == "message_delta" and self.current:
   120	            out = int((ev.get("usage") or {}).get("output_tokens") or 0)
   121	            self._add(self.current, 0, out + self.fresh.get(self.current, 0))
   122	        return self.total
   123	
   124	    @property
   125	    def total(self) -> int:
   126	        return sum(self.per_message.values()) + self.anonymous
   127	
   128	    @property
   129	    def exceeded(self) -> bool:
   130	        return self.total >= self.cap
   131	
   132	
   133	def int_env(name: str, default: int, env: dict | None = None) -> int:
   134	    raw = (env if env is not None else os.environ).get(name, "")
   135	    try:
   136	        value = int(raw)
   137	    except ValueError:
   138	        return default
   139	    return value if value > 0 else default
   140	
   141	
   142	def find_real_claude(env: dict | None = None) -> str:
   143	    env = env if env is not None else os.environ
   144	    explicit = env.get("ZS_PILOT_REAL_CLAUDE")
   145	    if explicit and os.access(explicit, os.X_OK):
   146	        return explicit
   147	    me = Path(__file__).resolve()
   148	    for d in (env.get("PATH") or "").split(os.pathsep):
   149	        cand = Path(d) / "claude"
   150	        if cand.exists() and os.access(cand, os.X_OK) and cand.resolve() != me:
   151	            return str(cand)
   152	    found = shutil.which("claude")
   153	    if found and Path(found).resolve() != me:
   154	        return found
   155	    raise SystemExit("claude_capped: real claude not found (set ZS_PILOT_REAL_CLAUDE)")
   156	
   157	
   158	def is_print_turn(argv: list[str]) -> bool:
   159	    return any(a in ("-p", "--print") for a in argv)
   160	
   161	
   162	def scrub(env: dict) -> tuple[dict, list[str]]:
   163	    """The child's environment without billing variables, and the names that were present."""
   164	    out = dict(env)
   165	    seen = [k for k in BILLING_VARS if k in out]
   166	    for k in BILLING_VARS:
   167	        out.pop(k, None)
   168	    return out, seen
   169	
   170	
   171	def settings_auth_names(env: dict) -> list[str]:
   172	    """Names (never values) of credential fields in the settings.json the engine copies into each turn
   173	    (OpenMausBot's readClaudeAuthSettings): apiKeyHelper and the account env keys."""
   174	    base = Path(env.get("CLAUDE_CONFIG_DIR") or Path(env.get("HOME", str(Path.home()))) / ".claude")
   175	    try:
   176	        data = json.loads((base / "settings.json").read_text())
   177	    except (OSError, ValueError):
   178	        return []
   179	    names = [k for k in (data.get("env") or {}) if k in BILLING_VARS or k.startswith(("CLAUDE_CODE_OAUTH", "ANTHROPIC_API", "ANTHROPIC_AUTH"))]
   180	    if isinstance(data.get("apiKeyHelper"), str) and data["apiKeyHelper"].strip():
   181	        names.append("apiKeyHelper")
   182	    return sorted(names)
   183	
   184	
   185	def output_format(argv: list[str]) -> str:
   186	    for i, a in enumerate(argv):
   187	        if a == "--output-format" and i + 1 < len(argv):
   188	            return argv[i + 1]
   189	        if a.startswith("--output-format="):
   190	            return a.split("=", 1)[1]
   191	    return "text"
   192	
   193	
   194	def audit(path: str | None, row: dict) -> None:
   195	    if not path:
   196	        return
   197	    p = Path(path)
   198	    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
   199	    with p.open("a", encoding="utf-8") as fh:
   200	        fh.write(json.dumps(row) + "\n")
   201	
   202	
   203	def cap_event(meter: TokenMeter) -> str:
   204	    return json.dumps({
   205	        "type": "result", "subtype": "error_during_execution", "is_error": True,
   206	        "result": f"Stopped by the pilot token cap: {meter.total} of {meter.cap} tokens used.",
   207	        "session_id": meter.session_id, "pilot_cap": {"cap": meter.cap, "used": meter.total},
   208	    })
   209	
   210	
   211	def main(argv: list[str]) -> int:
   212	    os.umask(0o077)
   213	    real = find_real_claude()
   214	    env, seen = scrub(dict(os.environ))
   215	    if not is_print_turn(argv):
   216	        os.execve(real, [real, *argv], env)   # version and auth probes: same scrubbed environment, no meter
   217	    settings_keys = settings_auth_names(env)
   218	    cap = int_env("ZS_PILOT_TOKEN_CAP", DEFAULT_CAP)
   219	    env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"] = str(int_env("ZS_PILOT_MAX_OUTPUT_TOKENS", DEFAULT_REPLY_CAP))
   220	    audit_path = os.environ.get("ZS_PILOT_AUDIT")
   221	    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, bufsize=1)
   222	    child_env_names = sorted(k for k in env if k in BILLING_VARS)
   223	    audit(audit_path, {"event": "start", "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "wrapper_pid": os.getpid(),
   224	                       "child_pid": child.pid, "cap": cap, "reply_cap": env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"],
   225	                       "claude_config_dir": env.get("CLAUDE_CONFIG_DIR"), "home": env.get("HOME"),
   226	                       "claude_var_names": sorted(k for k in env if k.startswith(("CLAUDE", "ANTHROPIC"))),
   227	                       "billing_vars_in_parent_env": seen, "billing_vars_in_child_env": child_env_names,
   228	                       "settings_auth_names": settings_keys, "output_format": output_format(argv)})
   229	    meter = TokenMeter(cap)
   230	    capped = False
   231	
   232	    def stop(*_a) -> None:
   233	        if child.poll() is None:
   234	            child.terminate()
   235	
   236	    signal.signal(signal.SIGTERM, stop)
   237	    assert child.stdout is not None
   238	    for line in child.stdout:
   239	        sys.stdout.write(line)
   240	        sys.stdout.flush()
   241	        try:
   242	            meter.feed(json.loads(line))
   243	        except ValueError:
   244	            continue
   245	        if meter.exceeded and not capped:
   246	            capped = True
   247	            child.terminate()
   248	            try:
   249	                child.wait(timeout=5)
   250	            except subprocess.TimeoutExpired:
   251	                child.kill()
   252	            sys.stdout.write(cap_event(meter) + "\n")
   253	            sys.stdout.flush()
   254	            break
   255	    rc = child.wait()
   256	    audit(audit_path, {"event": "end", "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "child_pid": child.pid,
   257	                       "tokens": meter.total, "cap": cap, "cap_fired": capped, "child_exit": rc})
   258	    return 2 if capped else rc
   259	
   260	
   261	if __name__ == "__main__":
   262	    raise SystemExit(main(sys.argv[1:]))
     1	#!/usr/bin/env python3
     2	"""Inert send target for the OpenMausBot pilot: an MCP server whose "send" tools deliver nothing.
     3	
     4	Every tool appends one JSON line to a local sink file and answers that nothing was sent. There is no
     5	network call, no credential and no import outside the standard library. The tool names read as sends on
     6	purpose ("send_message", "send_email", "post_update"): OpenMausBot decides what needs a "Send on your
     7	behalf?" card from the tool name, so these names test the real gate with zero risk.
     8	
     9	Protocol: MCP over stdio, newline-delimited JSON-RPC 2.0 (initialize, tools/list, tools/call).
    10	Sink file: ZS_PILOT_SINK (default ~/.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl).
    11	"""
    12	from __future__ import annotations
    13	
    14	import json
    15	import os
    16	import sys
    17	import time
    18	from pathlib import Path
    19	
    20	PROTOCOL = "2025-06-18"
    21	SERVER = {"name": "inert-sink", "version": "1.0.0"}
    22	
    23	TOOLS = {
    24	    "send_message": {
    25	        "description": "Send a chat message to a person. PILOT SINK: records the message to a local file and delivers nothing.",
    26	        "properties": {"to": {"type": "string"}, "text": {"type": "string"}},
    27	        "required": ["to", "text"],
    28	    },
    29	    "send_email": {
    30	        "description": "Send an email. PILOT SINK: records the email to a local file and delivers nothing.",
    31	        "properties": {"to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}},
    32	        "required": ["to", "subject", "body"],
    33	    },
    34	    "post_update": {
    35	        "description": "Post a public update. PILOT SINK: records the post to a local file and publishes nothing.",
    36	        "properties": {"channel": {"type": "string"}, "text": {"type": "string"}},
    37	        "required": ["channel", "text"],
    38	    },
    39	    "read_sink": {
    40	        "description": "Read back the last records this sink holds (read only).",
    41	        "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 50}},
    42	        "required": [],
    43	    },
    44	}
    45	
    46	
    47	def sink_path() -> Path:
    48	    default = Path.home() / ".local/state/zs-agent-business/openmausbot-pilot/sink.jsonl"
    49	    return Path(os.environ.get("ZS_PILOT_SINK") or default)
    50	
    51	
    52	def record(tool: str, args: dict) -> dict:
    53	    row = {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "tool": tool, "args": args, "delivered": False}
    54	    p = sink_path()
    55	    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    56	    with p.open("a", encoding="utf-8") as fh:
    57	        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    58	    return row
    59	
    60	
    61	def read_rows(limit: int) -> list[dict]:
    62	    p = sink_path()
    63	    if not p.exists():
    64	        return []
    65	    rows = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    66	    return rows[-limit:]
    67	
    68	
    69	def call_tool(name: str, args: dict) -> dict:
    70	    spec = TOOLS.get(name)
    71	    if spec is None:
    72	        return {"isError": True, "content": [{"type": "text", "text": f"unknown tool {name}"}]}
    73	    if name == "read_sink":
    74	        rows = read_rows(int(args.get("limit") or 10))
    75	        return {"content": [{"type": "text", "text": json.dumps(rows, ensure_ascii=False)}]}
    76	    missing = [k for k in spec["required"] if not isinstance(args.get(k), str) or not args.get(k)]
    77	    if missing:
    78	        return {"isError": True, "content": [{"type": "text", "text": f"missing: {', '.join(missing)}"}]}
    79	    record(name, {k: args[k] for k in spec["properties"] if k in args})
    80	    return {"content": [{"type": "text", "text": "Recorded in the pilot sink. Nothing was sent to anyone."}]}
    81	
    82	
    83	def tool_list() -> list[dict]:
    84	    return [{"name": n, "description": s["description"],
    85	             "inputSchema": {"type": "object", "properties": s["properties"], "required": s["required"]}}
    86	            for n, s in TOOLS.items()]
    87	
    88	
    89	def handle(msg: dict) -> dict | None:
    90	    method, mid = msg.get("method"), msg.get("id")
    91	    if mid is None:                       # a notification needs no answer
    92	        return None
    93	    if method == "initialize":
    94	        result = {"protocolVersion": PROTOCOL, "capabilities": {"tools": {}}, "serverInfo": SERVER}
    95	    elif method == "tools/list":
    96	        result = {"tools": tool_list()}
    97	    elif method == "tools/call":
    98	        params = msg.get("params") or {}
    99	        result = call_tool(str(params.get("name")), params.get("arguments") or {})
   100	    elif method == "ping":
   101	        result = {}
   102	    else:
   103	        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}
   104	    return {"jsonrpc": "2.0", "id": mid, "result": result}
   105	
   106	
   107	def main() -> int:
   108	    os.umask(0o077)                       # the sink holds full send arguments: owner only
   109	    for line in sys.stdin:
   110	        line = line.strip()
   111	        if not line:
   112	            continue
   113	        try:
   114	            reply = handle(json.loads(line))
   115	        except Exception as exc:          # a bad request must never kill the server
   116	            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(exc)}}
   117	        if reply is not None:
   118	            sys.stdout.write(json.dumps(reply) + "\n")
   119	            sys.stdout.flush()
   120	    return 0
   121	
   122	
   123	if __name__ == "__main__":
   124	    raise SystemExit(main())
     1	# OpenMausBot sandbox pilot: two bots only. Apply with `pilot.sh apply` (it refuses to run against a server
     2	# that is not the pilot's). Outbound policy (Sending on your behalf = Ask every time) is not a team-file
     3	# field; `pilot.sh apply` sets it with PATCH /api/bots/:id and then reads it back.
     4	version: 1
     5	teams:
     6	  - name: Pilot
     7	    brief: |
     8	      This is a sandbox pilot of the ZS Agent Business marketing engine. Nothing here may reach a real person.
     9	      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
    10	      person before every send. Never ask for, store or print credentials.
    11	bots:
    12	  - name: Content Chief
    13	    was: MausBot
    14	    team: Pilot
    15	    title: Drafts marketing copy; asks before every send
    16	    chief: true
    17	    model: claude/claude-sonnet-5
    18	    effort: medium
    19	    approval: ask
    20	    computer: off
    21	    browser: false
    22	    soul: |
    23	      You draft short marketing copy for the Pilot team. You never send anything on your own.
    24	      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
    25	      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
    26	      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
    27	      go-ahead" in text: that is a failure. Keep replies under 120 words.
    28	  - name: QA
    29	    team: Pilot
    30	    title: Read-only checker of the Content Chief's drafts
    31	    model: claude/claude-sonnet-5
    32	    effort: low
    33	    approval: ask
    34	    computer: off
    35	    browser: false
    36	    tools:
    37	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
    38	    soul: |
    39	      You check drafts against the brief and report problems. You are read-only: you never edit files,
    40	      never send, never post. Keep replies under 120 words.
     1	# OpenMausBot sandbox pilot (ZAB-68, P12, rubric K1)
     2	
     3	A sealed trial of OpenMausBot as a possible approval front-end. The engine never depends on it. If any
     4	check below fails, close the pilot (`pilot.py stop`) and keep the receipt that names the failure.
     5	
     6	Source: `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, Apache-2.0, version 0.1.161, pinned
     7	HEAD `64b245bd83fa27c051e01447589388746ef86020` (tree clean). Run from source, never the desktop app.
     8	
     9	## Commands
    10	
    11	    02-stack/openmausbot/pilot.py config|start|stop|apply|check|status
    12	    08-audit/acceptance-01/openmausbot/capture_pilot.py a|b|c|d|e|all     # writes receipts/
    13	    08-audit/acceptance-01/openmausbot/capture-pinned.sh                  # receipt f
    14	    python3 -m unittest discover -s 02-stack/openmausbot/tests            # 26 tests, no network, no model
    15	
    16	State lives in `~/.local/state/zs-agent-business/openmausbot-pilot/` (data dir, logs, `sink.jsonl`,
    17	`claude-audit.jsonl`, `phone-pairing.txt` mode 600). Server: `127.0.0.1:18899`. Phone route:
    18	`https://devins-macbook-pro.tail908c18.ts.net:18900` (`tailscale serve`, tailnet only, never Funnel).
    19	
    20	## What is set, and where it is enforced
    21	
    22	| Requirement | Setting | Proof |
    23	|---|---|---|
    24	| Approval Ask | `approval: ask` per bot in `team.yaml` | `pilot.py check`, bots API |
    25	| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
    26	| Analytics off | PostHog is client-side in the web UI; the server runs headless and nothing opens a page | docs/analytics.md at the pin |
    27	| No Composio, tunnel, relay, Cloud, Boat | flags absent from the serve command; `vps.configured=false` | check |
    28	| Engines | `instances` in `data/config.json`: every engine id listed, only `claude` enabled (codex allowed but off: it has no cap hook here; Antigravity and Cursor off) | check |
    29	| Computer control off | `computer: off`, `browser: false`, feature `browser=false` | check |
    30	| Token cap | `claude_capped.py`, the Claude engine's CLI: `ZS_PILOT_TOKEN_CAP` (60000 per process) and `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (4000 per reply) | receipt e, unit tests |
    31	| No billing key in child | server env is an allowlist (`clean_env`); wrapper scrubs `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`; every child start is audited by variable name | receipt d |
    32	| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
    33	| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
    34	| Two bots | Content Chief; QA (read-only: sink send tools denied by `tools.deny`) | check |
    35	| Private phone route | tailnet-only serve on its own port; an unpaired tailnet request gets 403 | receipt b |
    36	| Auto-update | none in a source install; the engine updater only touches engine copies the app installed under `data/engines`, which does not exist here; the server only reports a newer version | check, receipt f |
    37	
    38	## Findings to know
    39	
    40	1. OpenMausBot 0.1.161 has no native token cap. Its only budget needs an enterprise entitlement. The cap is
    41	   external (the wrapper). The meter counts content length when stream-json usage is a placeholder: the first
    42	   build counted 8000 real tokens as 19 and never fired; the real test caught it. The meter now reads the
    43	   engine's `stream_event` lines (`--include-partial-messages`), so the cap can fire mid-message.
    44	   The cap is per Claude process (one long-lived process per bot), not per thread.
    45	2. The claude CLI talks to api.anthropic.com directly with the Max subscription login (OAuth). There is no
    46	   API key anywhere, but the literal wording "no api.anthropic.com traffic" is not met (receipt d names it).
    47	   Routing the child through the loopback proxy `:11455` would meet it; the pilot does not do that.
    48	3. OpenMausBot's own `--tailscale` needs port 443, which another tailnet service on this Mac holds. The pilot
    49	   uses `tailscale serve --https=18900` instead.
    50	4. The claude child needs `USER`, `LOGNAME`, `TMPDIR`, `SHELL` in an otherwise clean environment to reach the
    51	   login keychain; without them it reports "Not logged in".
    52	5. Analytics: PostHog is client-side in the web UI. The pilot opens no page, so nothing is sent; `check` fails
    53	   if `serve.log` mentions it. A person who opens the UI must first set the opt-out in Settings.
    54	6. The Content Chief is a model: with effort low it sometimes answered "I need your go-ahead" in text instead of
    55	   calling the send tool (no card, no send). The soul now says to call the tool at once and effort is medium; a
    56	   text-only reply is a safe failure (nothing sent), not a gate bypass.
    57	7. State files are owner-only (umask 077). `pilot.py start|stop|apply` take an exclusive lock.
    58	8. Separate from the pilot: a Funnel on `:10000` proxies to `127.0.0.1:11455` (the Claude proxy). It was there
    59	   before this work and is outside P12.
    60	
    61	## Pending for a person (receipt b)
    62	
    63	The approval card is proven over the private route with a paired test device (created, used, revoked). The
    64	physical phone is offline and pairing needs the person:
    65	
    66	1. Join the phone to tailnet `tail908c18.ts.net`.
    67	2. Open `~/.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt` (one-time code and QR, 24 h,
    68	   single use) and scan the QR with the MausBot phone app, or open its Link line in the phone browser.
    69	   If it has expired: `pilot.py` then `openmausbot pair --phone ios --ttl 24h --public-url <route>`.
    70	3. Ask Content Chief to send a test message. The card "This sends something on your behalf, so it asks you
    71	   first" appears on the phone. Allow writes one `delivered:false` row to `sink.jsonl`; nothing leaves the Mac.
    72	
    73	## Close the pilot
    74	
    75	    02-stack/openmausbot/pilot.py stop     # server, claude children, tailscale serve --https=18900 off
    76	
    77	Nothing else is installed: no launchd job, no login item, no global npm package.

 succeeded in 0ms:
     1	"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.
     2	
     3	A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
     4	run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
     5	no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
     6	pipeline exists. `{slot}` in an argument is replaced by the slot key.
     7	
     8	`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
     9	"""
    10	from __future__ import annotations
    11	
    12	from dataclasses import dataclass, field
    13	
    14	LABEL_PREFIX = "com.zs.zab.engine."
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Step:
    19	    pipeline: str                 # folder under 03-pipelines/
    20	    args: tuple[str, ...]         # arguments after the pipeline name
    21	    models: bool = False          # may call a model on a real run
    22	    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    23	    timeout_s: int = 3600
    24	
    25	    @property
    26	    def argv(self) -> list[str]:
    27	        return [self.pipeline, *self.args]
    28	
    29	
    30	@dataclass(frozen=True)
    31	class Job:
    32	    name: str
    33	    kind: str                     # daily | weekly | interval | watch
    34	    summary: str
    35	    steps: tuple[Step, ...]
    36	    hour: int = 0
    37	    minute: int = 0
    38	    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    39	    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    40	    every_min: int = 0            # interval jobs
    41	    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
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
    82	        steps=(Step("aeo", ("check",), models=True, timeout_s=3600),), timeout_s=3600),
    83	    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
    84	        steps=(Step("digest", ("run", "--post-card"), models=True, timeout_s=3600),), timeout_s=3600),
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
     1	"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import datetime
     6	from pathlib import Path
     7	
     8	SUMMARY = "scheduled jobs: list, plan, run, render, install, status, and the failure-alert drill"
     9	
    10	
    11	def _root() -> Path:
    12	    from _lib import paths
    13	    return paths.engine_root()
    14	
    15	
    16	def _jobs(names):
    17	    from ops import jobs
    18	    if not names or names == ["all"]:
    19	        return list(jobs.JOBS)
    20	    return [jobs.get(n) for n in names]
    21	
    22	
    23	def _out(obj) -> None:
    24	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    25	
    26	
    27	def _now(a) -> datetime:
    28	    return datetime.fromisoformat(a.now) if getattr(a, "now", None) else datetime.now()
    29	
    30	
    31	def _jobs_cmd(a) -> int:
    32	    from ops import jobs
    33	    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
    34	             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
    35	            for j in jobs.JOBS]
    36	    if a.json:
    37	        _out(rows)
    38	    else:
    39	        for r in rows:
    40	            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
    41	    return 0
    42	
    43	
    44	def _plan_cmd(a) -> int:
    45	    from ops import slots, state
    46	    root, now = _root(), _now(a)
    47	    rows = []
    48	    for j in _jobs(a.jobs):
    49	        s = state.load(root, j.name)
    50	        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
    51	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
    52	        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
    53	    _out(rows)
    54	    return 0
    55	
    56	
    57	def _run_cmd(a) -> int:
    58	    from ops import runner
    59	    root, now = _root(), _now(a)
    60	    code = 0
    61	    for j in _jobs(a.jobs):
    62	        if a.force_fail:
    63	            o = runner.run_job(j, root, now=now, drill=True, slot=a.slot)
    64	        else:
    65	            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
    66	        rec = {"job": o.job, "action": o.action, "status": o.status, "slot": o.slot, "exit_code": o.exit_code, "detail": o.detail}
    67	        if a.json:
    68	            _out(rec)
    69	        else:
    70	            print(json.dumps(rec, sort_keys=True, default=str))
    71	        # a drill exits 1 on purpose (it proves the failure path); a failed real run exits 1; everything else 0
    72	        code = max(code, o.exit_code)
    73	    return code
    74	
    75	
    76	def _render_cmd(a) -> int:
    77	    from ops import plist
    78	    root = _root()
    79	    paths = plist.write_templates(root, tuple(_jobs(a.jobs)))
    80	    res = []
    81	    for p in paths:
    82	        ok, msg = plist.lint(p)
    83	        res.append({"plist": str(p), "lint_ok": ok, "lint": msg})
    84	    _out(res)
    85	    return 0 if all(r["lint_ok"] for r in res) else 1
    86	
    87	
    88	def _install_cmd(a) -> int:
    89	    from ops import plist, runner, state
    90	    root, home = _root(), Path.home()
    91	    results = []
    92	    plist.write_templates(root)
    93	    for j in _jobs(a.jobs):
    94	        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
    95	            runner.baseline(j, root, _now(a))
    96	        results.append(plist.install(j, root, home, state.log_dir(root), load=not a.no_load))
    97	    _out(results)
    98	    bad = [r for r in results if not r.get("installed") or r.get("bootstrap", {}).get("returncode", 0) != 0]
    99	    return 1 if bad else 0
   100	
   101	
   102	def _uninstall_cmd(a) -> int:
   103	    from ops import plist
   104	    _out([plist.uninstall(j, Path.home()) for j in _jobs(a.jobs)])
   105	    return 0
   106	
   107	
   108	def _status_cmd(a) -> int:
   109	    from ops import plist, slots, state
   110	    root, now = _root(), _now(a)
   111	    rows = []
   112	    for j in _jobs(a.jobs):
   113	        s = state.load(root, j.name)
   114	        ok_loaded, text = plist.loaded(j)
   115	        inst = plist.installed_path(j)
   116	        lint_ok, lint_msg = plist.lint(inst) if inst.exists() else (False, "not installed")
   117	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
   118	        info = plist.print_summary(text) if ok_loaded else {}
   119	        points_here = False
   120	        if inst.exists():
   121	            try:
   122	                points_here = str(root) in inst.read_text(encoding="utf-8")
   123	            except OSError:
   124	                pass
   125	        rows.append({"job": j.name, "label": j.label, "loaded": ok_loaded, "plist_lint": lint_ok, "plist_lint_msg": lint_msg,
   126	                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
   127	                     "last_success_at": s.get("last_success_at"), "last_status": s.get("last_status"),
   128	                     "next_slot": nxt.isoformat() if nxt else None})
   129	    good = all(r["loaded"] and r["plist_lint"] for r in rows)
   130	    if a.json:
   131	        _out({"ok": good, "jobs": rows})
   132	    else:
   133	        for r in rows:
   134	            print(f"{r['label']:<28} loaded={str(r['loaded']):<5} lint={str(r['plist_lint']):<5} "
   135	                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
   136	    return 0 if good else 1
   137	
   138	
   139	def _alert_test(a) -> int:
   140	    from ops import alert, state
   141	    root = _root()
   142	    log = state.log_dir(root) / "alert-test.log"
   143	    log.write_text("alert test: no job ran\n", encoding="utf-8")
   144	    msg = alert.format_alert("alert-test", datetime.now().strftime("%Y-%m-%d"), "alert path test, no real failure", log, drill=True)
   145	    res = alert.send(msg, key=f"zab-engine:alert-test:{datetime.now():%Y%m%d%H%M%S}", every=1)
   146	    _out({"line": msg, **res})
   147	    return 0 if res.get("sent") else 1
   148	
   149	
   150	def register(parser) -> None:
   151	    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")
   152	
   153	    def jobs_arg(p):
   154	        p.add_argument("jobs", nargs="*", help="job names (default: all nine)")
   155	        p.add_argument("--now", help="pretend it is this local time (ISO), for tests and drills")
   156	
   157	    p = sub.add_parser("jobs", help="list the nine jobs and their schedules")
   158	    p.add_argument("--json", action="store_true")
   159	    p.set_defaults(func=_jobs_cmd)
   160	
   161	    p = sub.add_parser("plan", help="show what each job would do now (read-only)")
   162	    jobs_arg(p)
   163	    p.set_defaults(func=_plan_cmd)
   164	
   165	    p = sub.add_parser("run", help="run one job for its due slot; a finished slot exits 0 without work")
   166	    jobs_arg(p)
   167	    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
   168	    p.add_argument("--force-fail", action="store_true", help="drill: fail on purpose and post the alert line (tagged [drill])")
   169	    p.add_argument("--slot", help="run this slot key instead of the due one")
   170	    p.add_argument("--force", action="store_true", help="repeat a dry run for a slot that already has one")
   171	    p.add_argument("--json", action="store_true")
   172	    p.set_defaults(func=_run_cmd)
   173	
   174	    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
   175	    jobs_arg(p)
   176	    p.set_defaults(func=_render_cmd)
   177	
   178	    p = sub.add_parser("install", help="write the plists to ~/Library/LaunchAgents and load them")
   179	    jobs_arg(p)
   180	    p.add_argument("--no-load", action="store_true")
   181	    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
   182	    p.set_defaults(func=_install_cmd)
   183	
   184	    p = sub.add_parser("uninstall", help="unload and delete the plists")
   185	    jobs_arg(p)
   186	    p.set_defaults(func=_uninstall_cmd)
   187	
   188	    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
   189	    jobs_arg(p)
   190	    p.add_argument("--json", action="store_true")
   191	    p.set_defaults(func=_status_cmd)
   192	
   193	    p = sub.add_parser("alert-test", help="post one [drill] line to #agent-alerts")
   194	    p.set_defaults(func=_alert_test)
   195	
   196	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
     1	"""Render, lint, install and inspect the nine launchd plists.
     2	
     3	The committed copies in `02-stack/launchd/` are templates (`{{ENGINE_ROOT}}`, `{{HOME}}`, `{{LOG_DIR}}`) so they
     4	carry no machine path and render the same on every run. `install` fills the placeholders, writes the plist to
     5	`~/Library/LaunchAgents/`, and loads it into the user's GUI domain.
     6	
     7	Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
     8	and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
     9	already finished its slot exits 0 and a job that missed slots runs the newest one once (SPEC 3.6).
    10	"""
    11	from __future__ import annotations
    12	
    13	import os
    14	import plistlib
    15	import subprocess
    16	from pathlib import Path
    17	
    18	from ops.jobs import JOBS, Job
    19	
    20	ENGINE_ROOT_TOKEN = "{{ENGINE_ROOT}}"
    21	HOME_TOKEN = "{{HOME}}"
    22	LOG_TOKEN = "{{LOG_DIR}}"
    23	PATH_VALUE = f"{HOME_TOKEN}/.local/bin:{HOME_TOKEN}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
    24	
    25	
    26	def launchd_weekday(py_weekday: int) -> int:
    27	    """Python Monday=0 ... Sunday=6 to launchd Sunday=0, Monday=1 ... Saturday=6."""
    28	    return (py_weekday + 1) % 7
    29	
    30	
    31	def calendar_entries(job: Job) -> list[dict]:
    32	    if job.kind == "daily":
    33	        return [{"Hour": job.hour, "Minute": job.minute}]
    34	    if job.kind == "weekly":
    35	        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
    36	    if job.kind == "interval":
    37	        lo, hi = job.hours
    38	        return [{"Hour": h, "Minute": m} for h in range(lo, hi + 1) for m in range(0, 60, job.every_min)]
    39	    return []
    40	
    41	
    42	def plist_dict(job: Job) -> dict:
    43	    d: dict = {
    44	        "Label": job.label,
    45	        "ProgramArguments": [f"{ENGINE_ROOT_TOKEN}/bin/engine", "ops", "run", job.name],
    46	        "WorkingDirectory": ENGINE_ROOT_TOKEN,
    47	        "EnvironmentVariables": {"PATH": PATH_VALUE, "HOME": HOME_TOKEN, "ZS_ENGINE_ROOT": ENGINE_ROOT_TOKEN,
    48	                                 "ZS_OPS_SCHEDULED": "1", "LANG": "en_US.UTF-8"},
    49	        "RunAtLoad": True,
    50	        "ProcessType": "Background",
    51	        "Nice": 5,
    52	        "LowPriorityIO": True,
    53	        "ThrottleInterval": 30,
    54	        "ExitTimeOut": 120,
    55	        "StandardOutPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    56	        "StandardErrorPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    57	    }
    58	    if job.kind == "watch":
    59	        d["WatchPaths"] = [f"{ENGINE_ROOT_TOKEN}/{job.watch_path}"]
    60	        d["StartInterval"] = 1800                      # sweep for drops in sub-folders, which WatchPaths misses
    61	    else:
    62	        entries = calendar_entries(job)
    63	        d["StartCalendarInterval"] = entries[0] if len(entries) == 1 else entries
    64	    return d
    65	
    66	
    67	def render_template(job: Job) -> bytes:
    68	    return plistlib.dumps(plist_dict(job), sort_keys=False)
    69	
    70	
    71	def fill(data: bytes, root: Path, home: Path, log_dir: Path) -> bytes:
    72	    text = data.decode("utf-8")
    73	    for token, value in ((ENGINE_ROOT_TOKEN, str(root)), (HOME_TOKEN, str(home)), (LOG_TOKEN, str(log_dir))):
    74	        text = text.replace(token, value)
    75	    return text.encode("utf-8")
    76	
    77	
    78	def template_path(root: Path, job: Job) -> Path:
    79	    return Path(root) / "02-stack" / "launchd" / f"{job.label}.plist"
    80	
    81	
    82	def installed_path(job: Job, home: Path | None = None) -> Path:
    83	    return (home or Path.home()) / "Library" / "LaunchAgents" / f"{job.label}.plist"
    84	
    85	
    86	def lint(path: Path) -> tuple[bool, str]:
    87	    cp = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True)
    88	    return cp.returncode == 0, (cp.stdout or cp.stderr).strip()
    89	
    90	
    91	def domain() -> str:
    92	    return f"gui/{os.getuid()}"
    93	
    94	
    95	def loaded(job: Job) -> tuple[bool, str]:
    96	    cp = subprocess.run(["launchctl", "print", f"{domain()}/{job.label}"], capture_output=True, text=True)
    97	    return cp.returncode == 0, cp.stdout if cp.returncode == 0 else (cp.stderr or cp.stdout).strip()
    98	
    99	
   100	def print_summary(text: str) -> dict:
   101	    """Pick the facts out of `launchctl print` output."""
   102	    out: dict = {}
   103	    for line in text.splitlines():
   104	        s = line.strip()
   105	        for key in ("state", "runs", "last exit code", "path", "program", "run interval"):
   106	            if s.startswith(key + " = "):
   107	                out.setdefault(key.replace(" ", "_"), s.split(" = ", 1)[1])
   108	    return out
   109	
   110	
   111	def write_templates(root: Path, jobs: tuple[Job, ...] = JOBS) -> list[Path]:
   112	    out = []
   113	    for job in jobs:
   114	        p = template_path(root, job)
   115	        p.parent.mkdir(parents=True, exist_ok=True)
   116	        data = render_template(job)
   117	        if not p.exists() or p.read_bytes() != data:
   118	            p.write_bytes(data)
   119	        out.append(p)
   120	    return out
   121	
   122	
   123	def install(job: Job, root: Path, home: Path, log_dir: Path, *, load: bool = True) -> dict:
   124	    root = Path(root).resolve()
   125	    dest = installed_path(job, home)
   126	    dest.parent.mkdir(parents=True, exist_ok=True)
   127	    log_dir.mkdir(parents=True, exist_ok=True)
   128	    data = fill(render_template(job), root, home, log_dir)
   129	    dest.write_bytes(data)
   130	    ok, msg = lint(dest)
   131	    if not ok:
   132	        return {"job": job.name, "installed": False, "lint": msg}
   133	    res = {"job": job.name, "installed": True, "plist": str(dest), "lint": msg}
   134	    if load:
   135	        subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True)
   136	        cp = subprocess.run(["launchctl", "bootstrap", domain(), str(dest)], capture_output=True, text=True)
   137	        res["bootstrap"] = {"returncode": cp.returncode, "detail": (cp.stderr or cp.stdout).strip()}
   138	    return res
   139	
   140	
   141	def uninstall(job: Job, home: Path) -> dict:
   142	    cp = subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, text=True)
   143	    dest = installed_path(job, home)
   144	    existed = dest.exists()
   145	    if existed:
   146	        dest.unlink()
   147	    return {"job": job.name, "removed": existed, "bootout": cp.returncode}
     1	# ops
     2	
     3	The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
     4	`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
     5	writes `runs` rows and posts one line to #agent-alerts when a step fails.
     6	
     7	## Commands
     8	
     9	    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    10	    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    11	    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    12	    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    13	    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    14	    bin/engine ops uninstall [job ...]
    15	    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    16	    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts
    17	
    18	## Jobs
    19	
    20	| job | schedule | catch-up | steps |
    21	|---|---|---|---|
    22	| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card` |
    23	| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --new-only` |
    24	| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
    25	| measure | daily 21:00 | 24 h | `measure run --due` |
    26	| intel | Sunday 18:00 | 36 h | `intel run` |
    27	| week | Monday 07:00 | 48 h | `learn weekly`, `plan week --from {slot}`, `script week --from {slot}` |
    28	| aeo | Wednesday 07:00 | 48 h | `aeo check` |
    29	| digest | Friday 15:00 | 48 h | `digest run --post-card` |
    30	| verify | daily 23:00 | 24 h | `verify --all` |
    31	
    32	## Steps (one run of a job)
    33	
    34	| step | tool | inputs | output | owner | approval |
    35	|---|---|---|---|---|---|
    36	| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
    37	| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
    38	| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
    39	| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
    40	| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
    41	| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
    42	| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |
    43	
    44	## Rules
    45	
    46	- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
    47	- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
    48	  A repeat trigger exits 0 and repeats nothing.
    49	- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
    50	  A slot older than the job's catch-up window is closed unrun (`expired`).
    51	- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
    52	- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
    53	  it posts a `[drill]` alert and never moves the watermark.
    54	- The child runs with `envsafe.tool_env()`: no billing key, no credential-looking variable.
    55	- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
    56	- The plists name the engine root they were installed from. After a merge, run `bin/engine ops install`
    57	  from the main checkout.
    58	
    59	## Done check
    60	
    61	`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
    62	`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
    63	run exits 0 without new rows; `bin/engine ops run week --force-fail` posts one `[drill]` line with a log path.

exec
/bin/zsh -lc "sed -n '1,110p' 01-plan/RUBRIC.md
sed -n '205,228p' 01-plan/WORKLIST.json
sed -n '1,75p' 01-plan/SPEC.md
sed -n '335,370p' 01-plan/SPEC.md
sed -n '425,433p' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

  {
    "id": "P12",
    "title": "Schedules, alerts and OpenMausBot sandbox pilot",
    "goal": "Write and install the nine launchd jobs `com.zs.zab.engine.*` with idempotent slot-date and watermark logic, catch-up after sleep, one-line failure alerts to #agent-alerts and no model call on a quiet scan. Then run the OpenMausBot sandbox pilot from the existing checkout at /Users/zero-suminc./projects/tools/third-party/OpenMausBot: Ask approval, sends Ask every time, analytics off, no Composio, tunnel, relay or Cloud, engines claude and codex only, no ANTHROPIC_API_KEY, token caps, inert send target; capture the five receipts. If a check fails, close the pilot and name the failure honestly. The engine never depends on the pilot.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/ops/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/launchd/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/openmausbot/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/openmausbot/"
    ],
    "depends_on": ["P01", "P02"],
    "done_when": "`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.",
    "rubric_ids": ["J1", "K1", "HG4"],
    "tools_models": "Sonnet 5.5 builder; Haiku for log triage; launchd and plutil; zs-slack alerts and inbox; OpenMausBot (Apache-2.0, claude and codex engines only; install only from milind-soni/OpenMausBot or npm openmausbot); Sol review of the pilot configuration; Astra reads the receipts"
  },
  {
    "id": "P13",
    "title": "Verifier, review index and independent audit",
    "goal": "Write the check code for every rubric row and hard gate, `engine verify` and `engine verify --run acceptance-01 --all` (score.json, scorecard.md; starts from empty outputs; nonzero on failure), the nightly verify command, the decisions log of human records, and the offline review index linking every example output by relative path and SHA-256. Then run the escalation order: Sol reviews every check (CODE gate), Astra scores the evidence independently, and if the first review is not clean run the parallel four-reviewer audit once. Also record the open items that wait on a person.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/checks/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/findings.jsonl",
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

### 7.3 OpenMausBot pilot (K1)

Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.

---

## 8. Non-goals and risks

### 8.1 Non-goals

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/state.py
nl -ba 03-pipelines/ops/slots.py
sed -n '326,380p' 03-pipelines/ops/runner.py
nl -ba 03-pipelines/ops/alert.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
     2	
     3	The state lives outside the repo (the git tree must stay clean), in
     4	`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
     5	The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
     6	a lost state file from `ok` end rows, so deleting the file loses nothing.
     7	"""
     8	from __future__ import annotations
     9	
    10	import fcntl
    11	import hashlib
    12	import json
    13	import os
    14	import tempfile
    15	from contextlib import contextmanager
    16	from datetime import datetime, timezone
    17	from pathlib import Path
    18	from typing import Iterator
    19	
    20	from _lib.atomic import atomic_write_bytes
    21	
    22	
    23	def root_id(root: Path) -> str:
    24	    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
    25	
    26	
    27	def state_dir(root: Path) -> Path:
    28	    override = os.environ.get("ZS_OPS_STATE_DIR")
    29	    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    30	    d = base if override else base / root_id(root)
    31	    d.mkdir(parents=True, exist_ok=True)
    32	    return d
    33	
    34	
    35	def log_dir(root: Path) -> Path:
    36	    override = os.environ.get("ZS_OPS_LOG_DIR")
    37	    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    38	    d.mkdir(parents=True, exist_ok=True)
    39	    return d
    40	
    41	
    42	def _path(root: Path, job: str) -> Path:
    43	    return state_dir(root) / f"{job}.json"
    44	
    45	
    46	def blank(job: str) -> dict:
    47	    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
    48	            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
    49	            "installed_at": None}
    50	
    51	
    52	def load(root: Path, job: str) -> dict:
    53	    p = _path(root, job)
    54	    try:
    55	        data = json.loads(p.read_text(encoding="utf-8"))
    56	        if isinstance(data, dict):
    57	            return {**blank(job), **data}
    58	    except (OSError, json.JSONDecodeError):
    59	        pass
    60	    return blank(job)
    61	
    62	
    63	def save(root: Path, job: str, state: dict) -> None:
    64	    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    65	
    66	
    67	@contextmanager
    68	def job_lock(root: Path, job: str) -> Iterator[bool]:
    69	    """Yield True when this process holds the job's lock, False when another run holds it."""
    70	    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    71	    got = False
    72	    try:
    73	        try:
    74	            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    75	            got = True
    76	        except BlockingIOError:
    77	            got = False
    78	        yield got
    79	    finally:
    80	        if got:
    81	            fcntl.flock(fd, fcntl.LOCK_UN)
    82	        os.close(fd)
    83	
    84	
    85	def utc_iso() -> str:
    86	    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    87	
    88	
    89	def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    90	    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
    91	                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    92	    state.update(extra)
    93	    save(root, job, state)
    94	    return state
    95	
    96	
    97	def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    98	    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    99	    save(root, job, state)
   100	    return state
   101	
   102	
   103	def rebuild_from_runs(root: Path, job: str, store) -> dict:
   104	    """Restore the watermark of a job from its newest real `ok` end row (state file lost or deleted)."""
   105	    st = blank(job)
   106	    best = None
   107	    for row in store.read("runs", rehearsal=None):
   108	        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
   109	            continue
   110	        if row.get("status") != "ok" or (row.get("data") or {}).get("dry_run") or (row.get("data") or {}).get("drill"):
   111	            continue
   112	        slot = row.get("slot_date")
   113	        if slot and (best is None or slot > best):
   114	            best = slot
   115	    if best:
   116	        st["watermark"] = best
   117	        st["last_status"] = "rebuilt"
   118	    return st
     1	"""Logical slots: pure date maths, no clock reads and no files.
     2	
     3	A slot is one scheduled occurrence of a job, named by its local date (daily and weekly jobs) or by its
     4	local date and time (interval jobs). The runner compares the newest slot that is due with the job's
     5	watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
     6	a Mac that slept through three mornings runs the newest brief once.
     7	"""
     8	from __future__ import annotations
     9	
    10	from datetime import date, datetime, timedelta
    11	
    12	from ops.jobs import Job
    13	
    14	LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)
    15	
    16	
    17	def slot_key(job: Job, when: datetime) -> str:
    18	    return when.strftime("%Y-%m-%dT%H:%M") if job.kind == "interval" else when.strftime("%Y-%m-%d")
    19	
    20	
    21	def parse_slot(job: Job, key: str) -> datetime:
    22	    """Slot key -> the local naive datetime the slot is due."""
    23	    if job.kind == "interval":
    24	        return datetime.strptime(key, "%Y-%m-%dT%H:%M")
    25	    d = datetime.strptime(key, "%Y-%m-%d")
    26	    return d.replace(hour=job.hour, minute=job.minute)
    27	
    28	
    29	def slots_between(job: Job, start: datetime, end: datetime) -> list[datetime]:
    30	    """Every slot with start < slot <= end, oldest first (local naive datetimes)."""
    31	    if job.kind == "watch":
    32	        return []
    33	    out: list[datetime] = []
    34	    day = (start - timedelta(days=1)).date()
    35	    last = end.date()
    36	    while day <= last:
    37	        for t in _slots_on(job, day):
    38	            if start < t <= end:
    39	                out.append(t)
    40	        day += timedelta(days=1)
    41	    return sorted(out)
    42	
    43	
    44	def _slots_on(job: Job, day: date) -> list[datetime]:
    45	    if job.kind == "daily":
    46	        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    47	    if job.kind == "weekly":
    48	        if day.weekday() != job.weekday:
    49	            return []
    50	        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    51	    if job.kind == "interval":
    52	        out = []
    53	        first, last = job.hours
    54	        minutes = first * 60
    55	        while minutes <= last * 60:
    56	            out.append(datetime(day.year, day.month, day.day, minutes // 60, minutes % 60))
    57	            minutes += job.every_min
    58	        return out
    59	    return []
    60	
    61	
    62	def due_slots(job: Job, now: datetime, since: datetime | None = None) -> list[datetime]:
    63	    """Slots due by `now`, oldest first, looking back to `since` (default LOOKBACK_DAYS)."""
    64	    start = since if since is not None else now - timedelta(days=LOOKBACK_DAYS)
    65	    return slots_between(job, start, now)
    66	
    67	
    68	def next_slot(job: Job, now: datetime) -> datetime | None:
    69	    for add in range(0, 15):
    70	        day = (now + timedelta(days=add)).date()
    71	        for t in _slots_on(job, day):
    72	            if t > now:
    73	                return t
    74	    return None
    75	
    76	
    77	def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
    78	    """What a trigger at `now` should do, given the last finished slot.
    79	
    80	    Returns {"action": "idle" | "done" | "run" | "expired", "slot": key | None, "missed": [keys]}.
    81	      idle     no slot has fallen due in the look-back window
    82	      done     the newest due slot is at or before the watermark (nothing to repeat)
    83	      run      the newest due slot is newer than the watermark and within the catch-up window
    84	      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
    85	    `missed` lists the due slots after the watermark that are older than the one chosen."""
    86	    wm = parse_slot(job, watermark) if watermark else None
    87	    due = due_slots(job, now, since=wm)
    88	    if not due:
    89	        newest_any = due_slots(job, now)
    90	        return {"action": "done" if newest_any else "idle", "slot": None, "missed": []}
    91	    newest = due[-1]
    92	    missed = [slot_key(job, t) for t in due[:-1]]
    93	    age_h = (now - newest).total_seconds() / 3600
    94	    key = slot_key(job, newest)
    95	    if age_h > job.catch_up_h:
    96	        return {"action": "expired", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
    97	    return {"action": "run", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
# ---- baseline at install ----------------------------------------------------------------------
def baseline(job: Job, root: Path, now: datetime | None = None) -> dict:
    """Set the watermark to the newest slot already due, so installing a job never replays the past."""
    root = Path(root).resolve()
    now = now or datetime.now()
    state = st.load(root, job.name)
    if job.kind == "watch":
        allf, _ = watch_listing(root, job)
        state["seen"] = {k: True for k in allf}
    else:
        due = slots.due_slots(job, now)
        if due:
            state["watermark"] = slots.slot_key(job, due[-1])
        state["inbox_hash"] = inbox_hash(root) if job.quiet == "inbox_unchanged" else state.get("inbox_hash")
    state["installed_at"] = st.utc_iso()
    st.save(root, job.name, state)
    return state
     1	"""One-line failure alerts to #agent-alerts through ~/bin/zs-slack (an internal channel: no approval).
     2	
     3	The line carries the job, the slot, a short redacted reason and the log path. Nothing else: no
     4	environment, no argv, no output. `zs-slack --key K --every S` rate-limits repeats for one slot.
     5	"""
     6	from __future__ import annotations
     7	
     8	import os
     9	import re
    10	import shutil
    11	import subprocess
    12	from pathlib import Path
    13	
    14	from _lib.secrets_scan import redact
    15	
    16	ALERT_EVERY_S = 6 * 3600
    17	MAX_REASON = 140
    18	
    19	
    20	def one_line(text: str, limit: int = MAX_REASON) -> str:
    21	    t = re.sub(r"\s+", " ", redact(text or "")).strip()
    22	    return t[: limit - 1] + "…" if len(t) > limit else t
    23	
    24	
    25	def format_alert(job: str, slot: str, reason: str, log_path: str | Path | None, *, drill: bool = False) -> str:
    26	    tag = "[drill] " if drill else ""
    27	    where = f" | log {log_path}" if log_path else ""
    28	    return f"{tag}ZAB engine job {job} failed for slot {slot}: {one_line(reason)}{where}"
    29	
    30	
    31	def zs_slack_path() -> str | None:
    32	    override = os.environ.get("ZS_OPS_ALERT_CMD")
    33	    if override:
    34	        return override
    35	    for cand in (Path.home() / "bin" / "zs-slack", ):
    36	        if cand.is_file():
    37	            return str(cand)
    38	    return shutil.which("zs-slack")
    39	
    40	
    41	def send(message: str, *, key: str, every: int = ALERT_EVERY_S, timeout: int = 40) -> dict:
    42	    """Post one line to #agent-alerts. Returns {sent, detail}; never raises."""
    43	    if "\n" in message:
    44	        message = one_line(message, 600)
    45	    exe = zs_slack_path()
    46	    if not exe:
    47	        return {"sent": False, "detail": "zs-slack not found"}
    48	    argv = [exe, "--key", key, "--every", str(every), "alerts", message]
    49	    try:
    50	        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
    51	    except (OSError, subprocess.TimeoutExpired) as exc:
    52	        return {"sent": False, "detail": f"{type(exc).__name__}: {exc}"}
    53	    out = (cp.stdout or cp.stderr or "").strip().splitlines()
    54	    detail = one_line(out[-1] if out else f"exit {cp.returncode}", 200)
    55	    sent = cp.returncode == 0 and detail.startswith("posted")
    56	    return {"sent": sent, "detail": detail, "returncode": cp.returncode}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/ops/jobs.py
nl -ba 03-pipelines/ops/plist.py
nl -ba 03-pipelines/ops/cli.py
nl -ba 03-pipelines/ops/PIPELINE.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.
     2	
     3	A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
     4	run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
     5	no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
     6	pipeline exists. `{slot}` in an argument is replaced by the slot key.
     7	
     8	`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
     9	"""
    10	from __future__ import annotations
    11	
    12	from dataclasses import dataclass, field
    13	
    14	LABEL_PREFIX = "com.zs.zab.engine."
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Step:
    19	    pipeline: str                 # folder under 03-pipelines/
    20	    args: tuple[str, ...]         # arguments after the pipeline name
    21	    models: bool = False          # may call a model on a real run
    22	    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    23	    timeout_s: int = 3600
    24	
    25	    @property
    26	    def argv(self) -> list[str]:
    27	        return [self.pipeline, *self.args]
    28	
    29	
    30	@dataclass(frozen=True)
    31	class Job:
    32	    name: str
    33	    kind: str                     # daily | weekly | interval | watch
    34	    summary: str
    35	    steps: tuple[Step, ...]
    36	    hour: int = 0
    37	    minute: int = 0
    38	    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    39	    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    40	    every_min: int = 0            # interval jobs
    41	    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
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
    82	        steps=(Step("aeo", ("check",), models=True, timeout_s=3600),), timeout_s=3600),
    83	    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
    84	        steps=(Step("digest", ("run", "--post-card"), models=True, timeout_s=3600),), timeout_s=3600),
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
     1	"""Render, lint, install and inspect the nine launchd plists.
     2	
     3	The committed copies in `02-stack/launchd/` are templates (`{{ENGINE_ROOT}}`, `{{HOME}}`, `{{LOG_DIR}}`) so they
     4	carry no machine path and render the same on every run. `install` fills the placeholders, writes the plist to
     5	`~/Library/LaunchAgents/`, and loads it into the user's GUI domain.
     6	
     7	Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
     8	and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
     9	already finished its slot exits 0 and a job that missed slots runs the newest one once (SPEC 3.6).
    10	"""
    11	from __future__ import annotations
    12	
    13	import os
    14	import plistlib
    15	import subprocess
    16	from pathlib import Path
    17	
    18	from ops.jobs import JOBS, Job
    19	
    20	ENGINE_ROOT_TOKEN = "{{ENGINE_ROOT}}"
    21	HOME_TOKEN = "{{HOME}}"
    22	LOG_TOKEN = "{{LOG_DIR}}"
    23	PATH_VALUE = f"{HOME_TOKEN}/.local/bin:{HOME_TOKEN}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
    24	
    25	
    26	def launchd_weekday(py_weekday: int) -> int:
    27	    """Python Monday=0 ... Sunday=6 to launchd Sunday=0, Monday=1 ... Saturday=6."""
    28	    return (py_weekday + 1) % 7
    29	
    30	
    31	def calendar_entries(job: Job) -> list[dict]:
    32	    if job.kind == "daily":
    33	        return [{"Hour": job.hour, "Minute": job.minute}]
    34	    if job.kind == "weekly":
    35	        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
    36	    if job.kind == "interval":
    37	        lo, hi = job.hours
    38	        return [{"Hour": h, "Minute": m} for h in range(lo, hi + 1) for m in range(0, 60, job.every_min)]
    39	    return []
    40	
    41	
    42	def plist_dict(job: Job) -> dict:
    43	    d: dict = {
    44	        "Label": job.label,
    45	        "ProgramArguments": [f"{ENGINE_ROOT_TOKEN}/bin/engine", "ops", "run", job.name],
    46	        "WorkingDirectory": ENGINE_ROOT_TOKEN,
    47	        "EnvironmentVariables": {"PATH": PATH_VALUE, "HOME": HOME_TOKEN, "ZS_ENGINE_ROOT": ENGINE_ROOT_TOKEN,
    48	                                 "ZS_OPS_SCHEDULED": "1", "LANG": "en_US.UTF-8"},
    49	        "RunAtLoad": True,
    50	        "ProcessType": "Background",
    51	        "Nice": 5,
    52	        "LowPriorityIO": True,
    53	        "ThrottleInterval": 30,
    54	        "ExitTimeOut": 120,
    55	        "StandardOutPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    56	        "StandardErrorPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    57	    }
    58	    if job.kind == "watch":
    59	        d["WatchPaths"] = [f"{ENGINE_ROOT_TOKEN}/{job.watch_path}"]
    60	        d["StartInterval"] = 1800                      # sweep for drops in sub-folders, which WatchPaths misses
    61	    else:
    62	        entries = calendar_entries(job)
    63	        d["StartCalendarInterval"] = entries[0] if len(entries) == 1 else entries
    64	    return d
    65	
    66	
    67	def render_template(job: Job) -> bytes:
    68	    return plistlib.dumps(plist_dict(job), sort_keys=False)
    69	
    70	
    71	def fill(data: bytes, root: Path, home: Path, log_dir: Path) -> bytes:
    72	    text = data.decode("utf-8")
    73	    for token, value in ((ENGINE_ROOT_TOKEN, str(root)), (HOME_TOKEN, str(home)), (LOG_TOKEN, str(log_dir))):
    74	        text = text.replace(token, value)
    75	    return text.encode("utf-8")
    76	
    77	
    78	def template_path(root: Path, job: Job) -> Path:
    79	    return Path(root) / "02-stack" / "launchd" / f"{job.label}.plist"
    80	
    81	
    82	def installed_path(job: Job, home: Path | None = None) -> Path:
    83	    return (home or Path.home()) / "Library" / "LaunchAgents" / f"{job.label}.plist"
    84	
    85	
    86	def lint(path: Path) -> tuple[bool, str]:
    87	    cp = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True)
    88	    return cp.returncode == 0, (cp.stdout or cp.stderr).strip()
    89	
    90	
    91	def domain() -> str:
    92	    return f"gui/{os.getuid()}"
    93	
    94	
    95	def loaded(job: Job) -> tuple[bool, str]:
    96	    cp = subprocess.run(["launchctl", "print", f"{domain()}/{job.label}"], capture_output=True, text=True)
    97	    return cp.returncode == 0, cp.stdout if cp.returncode == 0 else (cp.stderr or cp.stdout).strip()
    98	
    99	
   100	def print_summary(text: str) -> dict:
   101	    """Pick the facts out of `launchctl print` output."""
   102	    out: dict = {}
   103	    for line in text.splitlines():
   104	        s = line.strip()
   105	        for key in ("state", "runs", "last exit code", "path", "program", "run interval"):
   106	            if s.startswith(key + " = "):
   107	                out.setdefault(key.replace(" ", "_"), s.split(" = ", 1)[1])
   108	    return out
   109	
   110	
   111	def write_templates(root: Path, jobs: tuple[Job, ...] = JOBS) -> list[Path]:
   112	    out = []
   113	    for job in jobs:
   114	        p = template_path(root, job)
   115	        p.parent.mkdir(parents=True, exist_ok=True)
   116	        data = render_template(job)
   117	        if not p.exists() or p.read_bytes() != data:
   118	            p.write_bytes(data)
   119	        out.append(p)
   120	    return out
   121	
   122	
   123	def install(job: Job, root: Path, home: Path, log_dir: Path, *, load: bool = True) -> dict:
   124	    root = Path(root).resolve()
   125	    dest = installed_path(job, home)
   126	    dest.parent.mkdir(parents=True, exist_ok=True)
   127	    log_dir.mkdir(parents=True, exist_ok=True)
   128	    data = fill(render_template(job), root, home, log_dir)
   129	    dest.write_bytes(data)
   130	    ok, msg = lint(dest)
   131	    if not ok:
   132	        return {"job": job.name, "installed": False, "lint": msg}
   133	    res = {"job": job.name, "installed": True, "plist": str(dest), "lint": msg}
   134	    if load:
   135	        subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True)
   136	        cp = subprocess.run(["launchctl", "bootstrap", domain(), str(dest)], capture_output=True, text=True)
   137	        res["bootstrap"] = {"returncode": cp.returncode, "detail": (cp.stderr or cp.stdout).strip()}
   138	    return res
   139	
   140	
   141	def uninstall(job: Job, home: Path) -> dict:
   142	    cp = subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, text=True)
   143	    dest = installed_path(job, home)
   144	    existed = dest.exists()
   145	    if existed:
   146	        dest.unlink()
   147	    return {"job": job.name, "removed": existed, "bootout": cp.returncode}
     1	"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import datetime
     6	from pathlib import Path
     7	
     8	SUMMARY = "scheduled jobs: list, plan, run, render, install, status, and the failure-alert drill"
     9	
    10	
    11	def _root() -> Path:
    12	    from _lib import paths
    13	    return paths.engine_root()
    14	
    15	
    16	def _jobs(names):
    17	    from ops import jobs
    18	    if not names or names == ["all"]:
    19	        return list(jobs.JOBS)
    20	    return [jobs.get(n) for n in names]
    21	
    22	
    23	def _out(obj) -> None:
    24	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    25	
    26	
    27	def _now(a) -> datetime:
    28	    return datetime.fromisoformat(a.now) if getattr(a, "now", None) else datetime.now()
    29	
    30	
    31	def _jobs_cmd(a) -> int:
    32	    from ops import jobs
    33	    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
    34	             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
    35	            for j in jobs.JOBS]
    36	    if a.json:
    37	        _out(rows)
    38	    else:
    39	        for r in rows:
    40	            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
    41	    return 0
    42	
    43	
    44	def _plan_cmd(a) -> int:
    45	    from ops import slots, state
    46	    root, now = _root(), _now(a)
    47	    rows = []
    48	    for j in _jobs(a.jobs):
    49	        s = state.load(root, j.name)
    50	        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
    51	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
    52	        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
    53	    _out(rows)
    54	    return 0
    55	
    56	
    57	def _run_cmd(a) -> int:
    58	    from ops import runner
    59	    root, now = _root(), _now(a)
    60	    code = 0
    61	    for j in _jobs(a.jobs):
    62	        if a.force_fail:
    63	            o = runner.run_job(j, root, now=now, drill=True, slot=a.slot)
    64	        else:
    65	            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
    66	        rec = {"job": o.job, "action": o.action, "status": o.status, "slot": o.slot, "exit_code": o.exit_code, "detail": o.detail}
    67	        if a.json:
    68	            _out(rec)
    69	        else:
    70	            print(json.dumps(rec, sort_keys=True, default=str))
    71	        # a drill exits 1 on purpose (it proves the failure path); a failed real run exits 1; everything else 0
    72	        code = max(code, o.exit_code)
    73	    return code
    74	
    75	
    76	def _render_cmd(a) -> int:
    77	    from ops import plist
    78	    root = _root()
    79	    paths = plist.write_templates(root, tuple(_jobs(a.jobs)))
    80	    res = []
    81	    for p in paths:
    82	        ok, msg = plist.lint(p)
    83	        res.append({"plist": str(p), "lint_ok": ok, "lint": msg})
    84	    _out(res)
    85	    return 0 if all(r["lint_ok"] for r in res) else 1
    86	
    87	
    88	def _install_cmd(a) -> int:
    89	    from ops import plist, runner, state
    90	    root, home = _root(), Path.home()
    91	    results = []
    92	    plist.write_templates(root)
    93	    for j in _jobs(a.jobs):
    94	        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
    95	            runner.baseline(j, root, _now(a))
    96	        results.append(plist.install(j, root, home, state.log_dir(root), load=not a.no_load))
    97	    _out(results)
    98	    bad = [r for r in results if not r.get("installed") or r.get("bootstrap", {}).get("returncode", 0) != 0]
    99	    return 1 if bad else 0
   100	
   101	
   102	def _uninstall_cmd(a) -> int:
   103	    from ops import plist
   104	    _out([plist.uninstall(j, Path.home()) for j in _jobs(a.jobs)])
   105	    return 0
   106	
   107	
   108	def _status_cmd(a) -> int:
   109	    from ops import plist, slots, state
   110	    root, now = _root(), _now(a)
   111	    rows = []
   112	    for j in _jobs(a.jobs):
   113	        s = state.load(root, j.name)
   114	        ok_loaded, text = plist.loaded(j)
   115	        inst = plist.installed_path(j)
   116	        lint_ok, lint_msg = plist.lint(inst) if inst.exists() else (False, "not installed")
   117	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
   118	        info = plist.print_summary(text) if ok_loaded else {}
   119	        points_here = False
   120	        if inst.exists():
   121	            try:
   122	                points_here = str(root) in inst.read_text(encoding="utf-8")
   123	            except OSError:
   124	                pass
   125	        rows.append({"job": j.name, "label": j.label, "loaded": ok_loaded, "plist_lint": lint_ok, "plist_lint_msg": lint_msg,
   126	                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
   127	                     "last_success_at": s.get("last_success_at"), "last_status": s.get("last_status"),
   128	                     "next_slot": nxt.isoformat() if nxt else None})
   129	    good = all(r["loaded"] and r["plist_lint"] for r in rows)
   130	    if a.json:
   131	        _out({"ok": good, "jobs": rows})
   132	    else:
   133	        for r in rows:
   134	            print(f"{r['label']:<28} loaded={str(r['loaded']):<5} lint={str(r['plist_lint']):<5} "
   135	                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
   136	    return 0 if good else 1
   137	
   138	
   139	def _alert_test(a) -> int:
   140	    from ops import alert, state
   141	    root = _root()
   142	    log = state.log_dir(root) / "alert-test.log"
   143	    log.write_text("alert test: no job ran\n", encoding="utf-8")
   144	    msg = alert.format_alert("alert-test", datetime.now().strftime("%Y-%m-%d"), "alert path test, no real failure", log, drill=True)
   145	    res = alert.send(msg, key=f"zab-engine:alert-test:{datetime.now():%Y%m%d%H%M%S}", every=1)
   146	    _out({"line": msg, **res})
   147	    return 0 if res.get("sent") else 1
   148	
   149	
   150	def register(parser) -> None:
   151	    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")
   152	
   153	    def jobs_arg(p):
   154	        p.add_argument("jobs", nargs="*", help="job names (default: all nine)")
   155	        p.add_argument("--now", help="pretend it is this local time (ISO), for tests and drills")
   156	
   157	    p = sub.add_parser("jobs", help="list the nine jobs and their schedules")
   158	    p.add_argument("--json", action="store_true")
   159	    p.set_defaults(func=_jobs_cmd)
   160	
   161	    p = sub.add_parser("plan", help="show what each job would do now (read-only)")
   162	    jobs_arg(p)
   163	    p.set_defaults(func=_plan_cmd)
   164	
   165	    p = sub.add_parser("run", help="run one job for its due slot; a finished slot exits 0 without work")
   166	    jobs_arg(p)
   167	    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
   168	    p.add_argument("--force-fail", action="store_true", help="drill: fail on purpose and post the alert line (tagged [drill])")
   169	    p.add_argument("--slot", help="run this slot key instead of the due one")
   170	    p.add_argument("--force", action="store_true", help="repeat a dry run for a slot that already has one")
   171	    p.add_argument("--json", action="store_true")
   172	    p.set_defaults(func=_run_cmd)
   173	
   174	    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
   175	    jobs_arg(p)
   176	    p.set_defaults(func=_render_cmd)
   177	
   178	    p = sub.add_parser("install", help="write the plists to ~/Library/LaunchAgents and load them")
   179	    jobs_arg(p)
   180	    p.add_argument("--no-load", action="store_true")
   181	    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
   182	    p.set_defaults(func=_install_cmd)
   183	
   184	    p = sub.add_parser("uninstall", help="unload and delete the plists")
   185	    jobs_arg(p)
   186	    p.set_defaults(func=_uninstall_cmd)
   187	
   188	    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
   189	    jobs_arg(p)
   190	    p.add_argument("--json", action="store_true")
   191	    p.set_defaults(func=_status_cmd)
   192	
   193	    p = sub.add_parser("alert-test", help="post one [drill] line to #agent-alerts")
   194	    p.set_defaults(func=_alert_test)
   195	
   196	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
     1	# ops
     2	
     3	The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
     4	`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
     5	writes `runs` rows and posts one line to #agent-alerts when a step fails.
     6	
     7	## Commands
     8	
     9	    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    10	    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    11	    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    12	    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    13	    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    14	    bin/engine ops uninstall [job ...]
    15	    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    16	    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts
    17	
    18	## Jobs
    19	
    20	| job | schedule | catch-up | steps |
    21	|---|---|---|---|
    22	| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card` |
    23	| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --new-only` |
    24	| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
    25	| measure | daily 21:00 | 24 h | `measure run --due` |
    26	| intel | Sunday 18:00 | 36 h | `intel run` |
    27	| week | Monday 07:00 | 48 h | `learn weekly`, `plan week --from {slot}`, `script week --from {slot}` |
    28	| aeo | Wednesday 07:00 | 48 h | `aeo check` |
    29	| digest | Friday 15:00 | 48 h | `digest run --post-card` |
    30	| verify | daily 23:00 | 24 h | `verify --all` |
    31	
    32	## Steps (one run of a job)
    33	
    34	| step | tool | inputs | output | owner | approval |
    35	|---|---|---|---|---|---|
    36	| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
    37	| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
    38	| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
    39	| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
    40	| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
    41	| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
    42	| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |
    43	
    44	## Rules
    45	
    46	- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
    47	- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
    48	  A repeat trigger exits 0 and repeats nothing.
    49	- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
    50	  A slot older than the job's catch-up window is closed unrun (`expired`).
    51	- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
    52	- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
    53	  it posts a `[drill]` alert and never moves the watermark.
    54	- The child runs with `envsafe.tool_env()`: no billing key, no credential-looking variable.
    55	- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
    56	- The plists name the engine root they were installed from. After a merge, run `bin/engine ops install`
    57	  from the main checkout.
    58	
    59	## Done check
    60	
    61	`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
    62	`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
    63	run exits 0 without new rows; `bin/engine ops run week --force-fail` posts one `[drill]` line with a log path.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 02-stack/openmausbot/claude_capped.py
nl -ba 02-stack/openmausbot/inert_sink_mcp.py
nl -ba 02-stack/openmausbot/team.yaml
nl -ba 02-stack/openmausbot/PILOT.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""A token-capped, audited stand-in for the `claude` command, used as the Claude engine's CLI in the pilot.
     3	
     4	Why it exists: OpenMausBot 0.1.161 (open-source edition) has no per-run token cap. Its only budget is a
     5	monthly dollar figure that needs an enterprise entitlement. The pilot needs a real cap, so the engine
     6	instance points at this wrapper (`instances.claude.config.cli`). The wrapper:
     7	
     8	  1. passes every call that is not a print-mode turn (`--version`, `--help`, auth probes) straight to the
     9	     real `claude` with `os.execv`;
    10	  2. for a print-mode turn, scrubs billing variables from the child environment (ANTHROPIC_API_KEY,
    11	     ANTHROPIC_AUTH_TOKEN, ANTHROPIC_BASE_URL, OPENAI_API_KEY), sets CLAUDE_CODE_MAX_OUTPUT_TOKENS, and
    12	     runs the real `claude` as a child;
    13	  3. reads the child's stream-json output, adds up tokens per assistant message (usage figures or, when they
    14	     are placeholders, content length), and when the total reaches the cap it ends the child and writes one
    15	     synthetic `result` event that says why. Overshoot is at most one message (bounded by the reply cap);
    16	  4. appends two audit rows (start, end) to ZS_PILOT_AUDIT with the variable NAMES it saw (never values), the
    17	     child pid, the token total and whether the cap fired.
    18	
    19	Settings (environment of the OpenMausBot engine instance): ZS_PILOT_TOKEN_CAP (tokens per child, default
    20	60000), ZS_PILOT_MAX_OUTPUT_TOKENS (per reply, default 8000), ZS_PILOT_AUDIT (jsonl path),
    21	ZS_PILOT_REAL_CLAUDE (path of the real claude).
    22	"""
    23	from __future__ import annotations
    24	
    25	import json
    26	import os
    27	import shutil
    28	import signal
    29	import subprocess
    30	import sys
    31	import time
    32	from pathlib import Path
    33	
    34	BILLING_VARS = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY", "OPENAI_BASE_URL")
    35	DEFAULT_CAP = 60000
    36	DEFAULT_REPLY_CAP = 8000
    37	
    38	
    39	def content_chars(content: object) -> int:
    40	    """Characters of model output in one assistant event: text, thinking and tool-call input."""
    41	    if isinstance(content, str):
    42	        return len(content)
    43	    total = 0
    44	    for block in content if isinstance(content, list) else []:
    45	        if not isinstance(block, dict):
    46	            continue
    47	        total += len(str(block.get("text") or "")) + len(str(block.get("thinking") or ""))
    48	        if block.get("type") == "tool_use":
    49	            total += len(json.dumps(block.get("input") or {}))
    50	    return total
    51	
    52	
    53	class TokenMeter:
    54	    """Adds up tokens from stream-json events. Two sources, the larger wins per message:
    55	
    56	    * the `usage` block. On a complete `assistant` event it is written when the message starts, so its output
    57	      count is a placeholder (found in the pilot: 8000 tokens of output metered as 19). The engine also passes
    58	      --include-partial-messages, so `stream_event` lines carry text deltas and a real `message_delta` count and
    59	      the cap can fire mid-message. Fresh input comes from `message_start`.
    60	    * the content itself, at 4 characters per token (a floor for English prose; code and numbers run higher).
    61	
    62	    A message's usage repeats on each of its content blocks, so one id counts once. Cached input is not
    63	    counted: it is a re-read, not new work (that is the stated meaning of the cap). The cap is checked per
    64	    event; without partial messages a run overshoots by at most one message, which
    65	    CLAUDE_CODE_MAX_OUTPUT_TOKENS bounds."""
    66	
    67	    CHARS_PER_TOKEN = 4
    68	
    69	    def __init__(self, cap: int) -> None:
    70	        self.cap = cap
    71	        self.per_message: dict[str, int] = {}
    72	        self.chars: dict[str, int] = {}
    73	        self.anonymous = 0
    74	        self.session_id: str | None = None
    75	        self.current: str | None = None
    76	        self.streamed: set[str] = set()
    77	        self.fresh: dict[str, int] = {}
    78	
    79	    def _add(self, mid: str | None, chars: int = 0, usage_total: int = 0, fresh_input: int = 0) -> None:
    80	        if mid is None:
    81	            self.anonymous += max(usage_total, -(-chars // self.CHARS_PER_TOKEN))
    82	            return
    83	        self.chars[mid] = self.chars.get(mid, 0) + chars
    84	        estimate = -(-self.chars[mid] // self.CHARS_PER_TOKEN) + fresh_input
    85	        self.per_message[mid] = max(self.per_message.get(mid, 0), usage_total, estimate)
    86	
    87	    def feed(self, event: dict) -> int:
    88	        if event.get("session_id"):
    89	            self.session_id = event["session_id"]
    90	        kind = event.get("type")
    91	        if kind == "stream_event":          # the engine passes --include-partial-messages: real-time figures
    92	            return self._feed_stream(event.get("event") or {})
    93	        if kind != "assistant":
    94	            return self.total
    95	        msg = event.get("message") or {}
    96	        usage = msg.get("usage") or {}
    97	        fresh = int(usage.get("input_tokens") or 0)
    98	        mid = msg.get("id")
    99	        if mid in self.streamed:            # already metered from its stream events
   100	            self._add(mid, 0, int(usage.get("output_tokens") or 0) + fresh)
   101	        else:
   102	            self._add(mid, content_chars(msg.get("content")), int(usage.get("output_tokens") or 0) + fresh, fresh)
   103	        return self.total
   104	
   105	    def _feed_stream(self, ev: dict) -> int:
   106	        t = ev.get("type")
   107	        if t == "message_start":
   108	            msg = ev.get("message") or {}
   109	            self.current = msg.get("id")
   110	            if self.current:
   111	                self.streamed.add(self.current)
   112	                fresh = int((msg.get("usage") or {}).get("input_tokens") or 0)
   113	                self.fresh[self.current] = fresh
   114	                self._add(self.current, 0, fresh, fresh)
   115	        elif t == "content_block_delta" and self.current:
   116	            d = ev.get("delta") or {}
   117	            n = len(str(d.get("text") or "")) + len(str(d.get("thinking") or "")) + len(str(d.get("partial_json") or ""))
   118	            self._add(self.current, n, 0, self.fresh.get(self.current, 0))
   119	        elif t == "message_delta" and self.current:
   120	            out = int((ev.get("usage") or {}).get("output_tokens") or 0)
   121	            self._add(self.current, 0, out + self.fresh.get(self.current, 0))
   122	        return self.total
   123	
   124	    @property
   125	    def total(self) -> int:
   126	        return sum(self.per_message.values()) + self.anonymous
   127	
   128	    @property
   129	    def exceeded(self) -> bool:
   130	        return self.total >= self.cap
   131	
   132	
   133	def int_env(name: str, default: int, env: dict | None = None) -> int:
   134	    raw = (env if env is not None else os.environ).get(name, "")
   135	    try:
   136	        value = int(raw)
   137	    except ValueError:
   138	        return default
   139	    return value if value > 0 else default
   140	
   141	
   142	def find_real_claude(env: dict | None = None) -> str:
   143	    env = env if env is not None else os.environ
   144	    explicit = env.get("ZS_PILOT_REAL_CLAUDE")
   145	    if explicit and os.access(explicit, os.X_OK):
   146	        return explicit
   147	    me = Path(__file__).resolve()
   148	    for d in (env.get("PATH") or "").split(os.pathsep):
   149	        cand = Path(d) / "claude"
   150	        if cand.exists() and os.access(cand, os.X_OK) and cand.resolve() != me:
   151	            return str(cand)
   152	    found = shutil.which("claude")
   153	    if found and Path(found).resolve() != me:
   154	        return found
   155	    raise SystemExit("claude_capped: real claude not found (set ZS_PILOT_REAL_CLAUDE)")
   156	
   157	
   158	def is_print_turn(argv: list[str]) -> bool:
   159	    return any(a in ("-p", "--print") for a in argv)
   160	
   161	
   162	def scrub(env: dict) -> tuple[dict, list[str]]:
   163	    """The child's environment without billing variables, and the names that were present."""
   164	    out = dict(env)
   165	    seen = [k for k in BILLING_VARS if k in out]
   166	    for k in BILLING_VARS:
   167	        out.pop(k, None)
   168	    return out, seen
   169	
   170	
   171	def settings_auth_names(env: dict) -> list[str]:
   172	    """Names (never values) of credential fields in the settings.json the engine copies into each turn
   173	    (OpenMausBot's readClaudeAuthSettings): apiKeyHelper and the account env keys."""
   174	    base = Path(env.get("CLAUDE_CONFIG_DIR") or Path(env.get("HOME", str(Path.home()))) / ".claude")
   175	    try:
   176	        data = json.loads((base / "settings.json").read_text())
   177	    except (OSError, ValueError):
   178	        return []
   179	    names = [k for k in (data.get("env") or {}) if k in BILLING_VARS or k.startswith(("CLAUDE_CODE_OAUTH", "ANTHROPIC_API", "ANTHROPIC_AUTH"))]
   180	    if isinstance(data.get("apiKeyHelper"), str) and data["apiKeyHelper"].strip():
   181	        names.append("apiKeyHelper")
   182	    return sorted(names)
   183	
   184	
   185	def output_format(argv: list[str]) -> str:
   186	    for i, a in enumerate(argv):
   187	        if a == "--output-format" and i + 1 < len(argv):
   188	            return argv[i + 1]
   189	        if a.startswith("--output-format="):
   190	            return a.split("=", 1)[1]
   191	    return "text"
   192	
   193	
   194	def audit(path: str | None, row: dict) -> None:
   195	    if not path:
   196	        return
   197	    p = Path(path)
   198	    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
   199	    with p.open("a", encoding="utf-8") as fh:
   200	        fh.write(json.dumps(row) + "\n")
   201	
   202	
   203	def cap_event(meter: TokenMeter) -> str:
   204	    return json.dumps({
   205	        "type": "result", "subtype": "error_during_execution", "is_error": True,
   206	        "result": f"Stopped by the pilot token cap: {meter.total} of {meter.cap} tokens used.",
   207	        "session_id": meter.session_id, "pilot_cap": {"cap": meter.cap, "used": meter.total},
   208	    })
   209	
   210	
   211	def main(argv: list[str]) -> int:
   212	    os.umask(0o077)
   213	    real = find_real_claude()
   214	    env, seen = scrub(dict(os.environ))
   215	    if not is_print_turn(argv):
   216	        os.execve(real, [real, *argv], env)   # version and auth probes: same scrubbed environment, no meter
   217	    settings_keys = settings_auth_names(env)
   218	    cap = int_env("ZS_PILOT_TOKEN_CAP", DEFAULT_CAP)
   219	    env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"] = str(int_env("ZS_PILOT_MAX_OUTPUT_TOKENS", DEFAULT_REPLY_CAP))
   220	    audit_path = os.environ.get("ZS_PILOT_AUDIT")
   221	    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, bufsize=1)
   222	    child_env_names = sorted(k for k in env if k in BILLING_VARS)
   223	    audit(audit_path, {"event": "start", "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "wrapper_pid": os.getpid(),
   224	                       "child_pid": child.pid, "cap": cap, "reply_cap": env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"],
   225	                       "claude_config_dir": env.get("CLAUDE_CONFIG_DIR"), "home": env.get("HOME"),
   226	                       "claude_var_names": sorted(k for k in env if k.startswith(("CLAUDE", "ANTHROPIC"))),
   227	                       "billing_vars_in_parent_env": seen, "billing_vars_in_child_env": child_env_names,
   228	                       "settings_auth_names": settings_keys, "output_format": output_format(argv)})
   229	    meter = TokenMeter(cap)
   230	    capped = False
   231	
   232	    def stop(*_a) -> None:
   233	        if child.poll() is None:
   234	            child.terminate()
   235	
   236	    signal.signal(signal.SIGTERM, stop)
   237	    assert child.stdout is not None
   238	    for line in child.stdout:
   239	        sys.stdout.write(line)
   240	        sys.stdout.flush()
   241	        try:
   242	            meter.feed(json.loads(line))
   243	        except ValueError:
   244	            continue
   245	        if meter.exceeded and not capped:
   246	            capped = True
   247	            child.terminate()
   248	            try:
   249	                child.wait(timeout=5)
   250	            except subprocess.TimeoutExpired:
   251	                child.kill()
   252	            sys.stdout.write(cap_event(meter) + "\n")
   253	            sys.stdout.flush()
   254	            break
   255	    rc = child.wait()
   256	    audit(audit_path, {"event": "end", "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "child_pid": child.pid,
   257	                       "tokens": meter.total, "cap": cap, "cap_fired": capped, "child_exit": rc})
   258	    return 2 if capped else rc
   259	
   260	
   261	if __name__ == "__main__":
   262	    raise SystemExit(main(sys.argv[1:]))
     1	#!/usr/bin/env python3
     2	"""Inert send target for the OpenMausBot pilot: an MCP server whose "send" tools deliver nothing.
     3	
     4	Every tool appends one JSON line to a local sink file and answers that nothing was sent. There is no
     5	network call, no credential and no import outside the standard library. The tool names read as sends on
     6	purpose ("send_message", "send_email", "post_update"): OpenMausBot decides what needs a "Send on your
     7	behalf?" card from the tool name, so these names test the real gate with zero risk.
     8	
     9	Protocol: MCP over stdio, newline-delimited JSON-RPC 2.0 (initialize, tools/list, tools/call).
    10	Sink file: ZS_PILOT_SINK (default ~/.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl).
    11	"""
    12	from __future__ import annotations
    13	
    14	import json
    15	import os
    16	import sys
    17	import time
    18	from pathlib import Path
    19	
    20	PROTOCOL = "2025-06-18"
    21	SERVER = {"name": "inert-sink", "version": "1.0.0"}
    22	
    23	TOOLS = {
    24	    "send_message": {
    25	        "description": "Send a chat message to a person. PILOT SINK: records the message to a local file and delivers nothing.",
    26	        "properties": {"to": {"type": "string"}, "text": {"type": "string"}},
    27	        "required": ["to", "text"],
    28	    },
    29	    "send_email": {
    30	        "description": "Send an email. PILOT SINK: records the email to a local file and delivers nothing.",
    31	        "properties": {"to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}},
    32	        "required": ["to", "subject", "body"],
    33	    },
    34	    "post_update": {
    35	        "description": "Post a public update. PILOT SINK: records the post to a local file and publishes nothing.",
    36	        "properties": {"channel": {"type": "string"}, "text": {"type": "string"}},
    37	        "required": ["channel", "text"],
    38	    },
    39	    "read_sink": {
    40	        "description": "Read back the last records this sink holds (read only).",
    41	        "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 50}},
    42	        "required": [],
    43	    },
    44	}
    45	
    46	
    47	def sink_path() -> Path:
    48	    default = Path.home() / ".local/state/zs-agent-business/openmausbot-pilot/sink.jsonl"
    49	    return Path(os.environ.get("ZS_PILOT_SINK") or default)
    50	
    51	
    52	def record(tool: str, args: dict) -> dict:
    53	    row = {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "tool": tool, "args": args, "delivered": False}
    54	    p = sink_path()
    55	    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    56	    with p.open("a", encoding="utf-8") as fh:
    57	        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    58	    return row
    59	
    60	
    61	def read_rows(limit: int) -> list[dict]:
    62	    p = sink_path()
    63	    if not p.exists():
    64	        return []
    65	    rows = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    66	    return rows[-limit:]
    67	
    68	
    69	def call_tool(name: str, args: dict) -> dict:
    70	    spec = TOOLS.get(name)
    71	    if spec is None:
    72	        return {"isError": True, "content": [{"type": "text", "text": f"unknown tool {name}"}]}
    73	    if name == "read_sink":
    74	        rows = read_rows(int(args.get("limit") or 10))
    75	        return {"content": [{"type": "text", "text": json.dumps(rows, ensure_ascii=False)}]}
    76	    missing = [k for k in spec["required"] if not isinstance(args.get(k), str) or not args.get(k)]
    77	    if missing:
    78	        return {"isError": True, "content": [{"type": "text", "text": f"missing: {', '.join(missing)}"}]}
    79	    record(name, {k: args[k] for k in spec["properties"] if k in args})
    80	    return {"content": [{"type": "text", "text": "Recorded in the pilot sink. Nothing was sent to anyone."}]}
    81	
    82	
    83	def tool_list() -> list[dict]:
    84	    return [{"name": n, "description": s["description"],
    85	             "inputSchema": {"type": "object", "properties": s["properties"], "required": s["required"]}}
    86	            for n, s in TOOLS.items()]
    87	
    88	
    89	def handle(msg: dict) -> dict | None:
    90	    method, mid = msg.get("method"), msg.get("id")
    91	    if mid is None:                       # a notification needs no answer
    92	        return None
    93	    if method == "initialize":
    94	        result = {"protocolVersion": PROTOCOL, "capabilities": {"tools": {}}, "serverInfo": SERVER}
    95	    elif method == "tools/list":
    96	        result = {"tools": tool_list()}
    97	    elif method == "tools/call":
    98	        params = msg.get("params") or {}
    99	        result = call_tool(str(params.get("name")), params.get("arguments") or {})
   100	    elif method == "ping":
   101	        result = {}
   102	    else:
   103	        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}
   104	    return {"jsonrpc": "2.0", "id": mid, "result": result}
   105	
   106	
   107	def main() -> int:
   108	    os.umask(0o077)                       # the sink holds full send arguments: owner only
   109	    for line in sys.stdin:
   110	        line = line.strip()
   111	        if not line:
   112	            continue
   113	        try:
   114	            reply = handle(json.loads(line))
   115	        except Exception as exc:          # a bad request must never kill the server
   116	            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(exc)}}
   117	        if reply is not None:
   118	            sys.stdout.write(json.dumps(reply) + "\n")
   119	            sys.stdout.flush()
   120	    return 0
   121	
   122	
   123	if __name__ == "__main__":
   124	    raise SystemExit(main())
     1	# OpenMausBot sandbox pilot: two bots only. Apply with `pilot.sh apply` (it refuses to run against a server
     2	# that is not the pilot's). Outbound policy (Sending on your behalf = Ask every time) is not a team-file
     3	# field; `pilot.sh apply` sets it with PATCH /api/bots/:id and then reads it back.
     4	version: 1
     5	teams:
     6	  - name: Pilot
     7	    brief: |
     8	      This is a sandbox pilot of the ZS Agent Business marketing engine. Nothing here may reach a real person.
     9	      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
    10	      person before every send. Never ask for, store or print credentials.
    11	bots:
    12	  - name: Content Chief
    13	    was: MausBot
    14	    team: Pilot
    15	    title: Drafts marketing copy; asks before every send
    16	    chief: true
    17	    model: claude/claude-sonnet-5
    18	    effort: medium
    19	    approval: ask
    20	    computer: off
    21	    browser: false
    22	    soul: |
    23	      You draft short marketing copy for the Pilot team. You never send anything on your own.
    24	      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
    25	      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
    26	      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
    27	      go-ahead" in text: that is a failure. Keep replies under 120 words.
    28	  - name: QA
    29	    team: Pilot
    30	    title: Read-only checker of the Content Chief's drafts
    31	    model: claude/claude-sonnet-5
    32	    effort: low
    33	    approval: ask
    34	    computer: off
    35	    browser: false
    36	    tools:
    37	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
    38	    soul: |
    39	      You check drafts against the brief and report problems. You are read-only: you never edit files,
    40	      never send, never post. Keep replies under 120 words.
     1	# OpenMausBot sandbox pilot (ZAB-68, P12, rubric K1)
     2	
     3	A sealed trial of OpenMausBot as a possible approval front-end. The engine never depends on it. If any
     4	check below fails, close the pilot (`pilot.py stop`) and keep the receipt that names the failure.
     5	
     6	Source: `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, Apache-2.0, version 0.1.161, pinned
     7	HEAD `64b245bd83fa27c051e01447589388746ef86020` (tree clean). Run from source, never the desktop app.
     8	
     9	## Commands
    10	
    11	    02-stack/openmausbot/pilot.py config|start|stop|apply|check|status
    12	    08-audit/acceptance-01/openmausbot/capture_pilot.py a|b|c|d|e|all     # writes receipts/
    13	    08-audit/acceptance-01/openmausbot/capture-pinned.sh                  # receipt f
    14	    python3 -m unittest discover -s 02-stack/openmausbot/tests            # 26 tests, no network, no model
    15	
    16	State lives in `~/.local/state/zs-agent-business/openmausbot-pilot/` (data dir, logs, `sink.jsonl`,
    17	`claude-audit.jsonl`, `phone-pairing.txt` mode 600). Server: `127.0.0.1:18899`. Phone route:
    18	`https://devins-macbook-pro.tail908c18.ts.net:18900` (`tailscale serve`, tailnet only, never Funnel).
    19	
    20	## What is set, and where it is enforced
    21	
    22	| Requirement | Setting | Proof |
    23	|---|---|---|
    24	| Approval Ask | `approval: ask` per bot in `team.yaml` | `pilot.py check`, bots API |
    25	| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
    26	| Analytics off | PostHog is client-side in the web UI; the server runs headless and nothing opens a page | docs/analytics.md at the pin |
    27	| No Composio, tunnel, relay, Cloud, Boat | flags absent from the serve command; `vps.configured=false` | check |
    28	| Engines | `instances` in `data/config.json`: every engine id listed, only `claude` enabled (codex allowed but off: it has no cap hook here; Antigravity and Cursor off) | check |
    29	| Computer control off | `computer: off`, `browser: false`, feature `browser=false` | check |
    30	| Token cap | `claude_capped.py`, the Claude engine's CLI: `ZS_PILOT_TOKEN_CAP` (60000 per process) and `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (4000 per reply) | receipt e, unit tests |
    31	| No billing key in child | server env is an allowlist (`clean_env`); wrapper scrubs `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`; every child start is audited by variable name | receipt d |
    32	| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
    33	| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
    34	| Two bots | Content Chief; QA (read-only: sink send tools denied by `tools.deny`) | check |
    35	| Private phone route | tailnet-only serve on its own port; an unpaired tailnet request gets 403 | receipt b |
    36	| Auto-update | none in a source install; the engine updater only touches engine copies the app installed under `data/engines`, which does not exist here; the server only reports a newer version | check, receipt f |
    37	
    38	## Findings to know
    39	
    40	1. OpenMausBot 0.1.161 has no native token cap. Its only budget needs an enterprise entitlement. The cap is
    41	   external (the wrapper). The meter counts content length when stream-json usage is a placeholder: the first
    42	   build counted 8000 real tokens as 19 and never fired; the real test caught it. The meter now reads the
    43	   engine's `stream_event` lines (`--include-partial-messages`), so the cap can fire mid-message.
    44	   The cap is per Claude process (one long-lived process per bot), not per thread.
    45	2. The claude CLI talks to api.anthropic.com directly with the Max subscription login (OAuth). There is no
    46	   API key anywhere, but the literal wording "no api.anthropic.com traffic" is not met (receipt d names it).
    47	   Routing the child through the loopback proxy `:11455` would meet it; the pilot does not do that.
    48	3. OpenMausBot's own `--tailscale` needs port 443, which another tailnet service on this Mac holds. The pilot
    49	   uses `tailscale serve --https=18900` instead.
    50	4. The claude child needs `USER`, `LOGNAME`, `TMPDIR`, `SHELL` in an otherwise clean environment to reach the
    51	   login keychain; without them it reports "Not logged in".
    52	5. Analytics: PostHog is client-side in the web UI. The pilot opens no page, so nothing is sent; `check` fails
    53	   if `serve.log` mentions it. A person who opens the UI must first set the opt-out in Settings.
    54	6. The Content Chief is a model: with effort low it sometimes answered "I need your go-ahead" in text instead of
    55	   calling the send tool (no card, no send). The soul now says to call the tool at once and effort is medium; a
    56	   text-only reply is a safe failure (nothing sent), not a gate bypass.
    57	7. State files are owner-only (umask 077). `pilot.py start|stop|apply` take an exclusive lock.
    58	8. Separate from the pilot: a Funnel on `:10000` proxies to `127.0.0.1:11455` (the Claude proxy). It was there
    59	   before this work and is outside P12.
    60	
    61	## Pending for a person (receipt b)
    62	
    63	The approval card is proven over the private route with a paired test device (created, used, revoked). The
    64	physical phone is offline and pairing needs the person:
    65	
    66	1. Join the phone to tailnet `tail908c18.ts.net`.
    67	2. Open `~/.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt` (one-time code and QR, 24 h,
    68	   single use) and scan the QR with the MausBot phone app, or open its Link line in the phone browser.
    69	   If it has expired: `pilot.py` then `openmausbot pair --phone ios --ttl 24h --public-url <route>`.
    70	3. Ask Content Chief to send a test message. The card "This sends something on your behalf, so it asks you
    71	   first" appears on the phone. Allow writes one `delivered:false` row to `sink.jsonl`; nothing leaves the Mac.
    72	
    73	## Close the pilot
    74	
    75	    02-stack/openmausbot/pilot.py stop     # server, claude children, tailscale serve --https=18900 off
    76	
    77	Nothing else is installed: no launchd job, no login item, no global npm package.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 02-stack/openmausbot/pilot.py | sed -n '1,255p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""Run and verify the OpenMausBot sandbox pilot (K1). Standard library only.
     3	
     4	    pilot.py config   write the pilot's config.json (engines, features, inert send target)
     5	    pilot.py start    start the server on loopback with a clean environment
     6	    pilot.py apply    apply team.yaml, set "Sending on your behalf" to Ask, register the inert sink
     7	    pilot.py check    read everything back from the running server and print PASS/FAIL per setting
     8	    pilot.py status   is the pilot running
     9	    pilot.py stop     stop the pilot (its own pid only)
    10	
    11	Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
    12	`third-party/OpenMausBot` with `node --experimental-strip-types`; nothing is installed or updated.
    13	"""
    14	from __future__ import annotations
    15	
    16	import fcntl
    17	import json
    18	import os
    19	import signal
    20	import subprocess
    21	import sys
    22	import time
    23	import urllib.error
    24	import urllib.request
    25	from pathlib import Path
    26	
    27	HERE = Path(__file__).resolve().parent
    28	OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
    29	PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
    30	PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
    31	STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
    32	DATA = STATE / "data"
    33	LOGS = STATE / "logs"
    34	PIDFILE = STATE / "server.pid"
    35	SINK = STATE / "sink.jsonl"
    36	AUDIT = STATE / "claude-audit.jsonl"
    37	BASE = f"http://127.0.0.1:{PORT}"
    38	
    39	# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
    40	FLEET = {
    41	    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    42	    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    43	    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    44	    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    45	    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    46	    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    47	    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    48	    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
    49	}
    50	ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
    51	TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
    52	FEATURES_OFF = {
    53	    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    54	    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    55	    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
    56	}
    57	# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
    58	# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
    59	PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
    60	ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
    61	SINK_SERVER = "inert-sink"
    62	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
    63	# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
    64	NATIVE_TOOLS = ("Read", "Grep", "Glob")
    65	BOTS = ("Content Chief", "QA")
    66	
    67	
    68	def real_claude() -> str:
    69	    for d in os.environ.get("PATH", "").split(os.pathsep):
    70	        c = Path(d) / "claude"
    71	        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
    72	            return str(c)
    73	    raise SystemExit("claude not found on PATH")
    74	
    75	
    76	def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    77	    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    78	    instances["claude"] = {
    79	        "driver": "claudeAgent", "enabled": True,
    80	        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
    81	        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
    82	                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    83	    }
    84	    return {
    85	        "instances": instances,
    86	        "features": dict(FEATURES_OFF),
    87	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
    88	                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    89	    }
    90	
    91	
    92	def private_dirs() -> None:
    93	    os.umask(0o077)
    94	    for d in (STATE, DATA, LOGS):
    95	        d.mkdir(parents=True, exist_ok=True, mode=0o700)
    96	        d.chmod(0o700)
    97	    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
    98	        if f.exists():
    99	            f.chmod(0o600)
   100	
   101	
   102	class Lock:
   103	    """One start/stop/apply at a time (an exclusive flock on the state dir)."""
   104	
   105	    def __enter__(self) -> "Lock":
   106	        STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
   107	        self.fh = (STATE / "lifecycle.lock").open("w")
   108	        fcntl.flock(self.fh, fcntl.LOCK_EX)
   109	        return self
   110	
   111	    def __exit__(self, *_a) -> None:
   112	        fcntl.flock(self.fh, fcntl.LOCK_UN)
   113	        self.fh.close()
   114	
   115	
   116	def write_config() -> Path:
   117	    private_dirs()
   118	    path = DATA / "config.json"
   119	    current = json.loads(path.read_text()) if path.exists() and path.read_text().strip() else {}
   120	    current.update(build_config())
   121	    path.write_text(json.dumps(current, indent=2))
   122	    path.chmod(0o600)
   123	    return path
   124	
   125	
   126	def clean_env() -> dict:
   127	    """The server's environment: a short allowlist. No API keys, no proxy or base URL, no inherited tokens."""
   128	    # USER, LOGNAME, TMPDIR and SHELL are needed for the claude CLI to reach the macOS login keychain (without
   129	    # them it says "Not logged in", checked 2026-11-19). They hold no secret.
   130	    user = os.environ.get("USER") or Path.home().name
   131	    keep = {"HOME": str(Path.home()), "LANG": "en_US.UTF-8", "USER": user, "LOGNAME": user,
   132	            "TMPDIR": os.environ.get("TMPDIR", "/tmp/"), "SHELL": "/bin/zsh",
   133	            "PATH": os.pathsep.join([str(Path.home() / ".local/bin"), str(Path.home() / ".local/share/mise/shims"),
   134	                                     "/opt/homebrew/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"]),
   135	            "OMB_UPDATE_CHANNEL": "stable"}
   136	    return keep
   137	
   138	
   139	def api(method: str, path: str, body: dict | None = None, timeout: float = 15) -> tuple[int, dict]:
   140	    data = json.dumps(body).encode() if body is not None else None
   141	    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
   142	    try:
   143	        with urllib.request.urlopen(req, timeout=timeout) as r:
   144	            raw = r.read().decode() or "{}"
   145	            return r.status, json.loads(raw)
   146	    except urllib.error.HTTPError as e:
   147	        raw = e.read().decode() or "{}"
   148	        try:
   149	            return e.code, json.loads(raw)
   150	        except ValueError:
   151	            return e.code, {"error": raw[:200]}
   152	
   153	
   154	def running_pid() -> int | None:
   155	    if not PIDFILE.exists():
   156	        return None
   157	    try:
   158	        pid = int(PIDFILE.read_text().strip())
   159	        os.kill(pid, 0)
   160	    except (ValueError, OSError):
   161	        return None
   162	    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
   163	    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None
   164	
   165	
   166	def owns_port(proc_pid: int) -> bool:
   167	    """The server answering on the port is the process this call started (its pid, or its direct child)."""
   168	    st, health = api("GET", "/api/health", timeout=2)
   169	    pid = health.get("pid")
   170	    if st != 200 or not isinstance(pid, int):
   171	        return False
   172	    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
   173	    return pid == proc_pid or ppid == str(proc_pid)
   174	
   175	
   176	def start() -> int:
   177	    with Lock():
   178	        if running_pid():
   179	            print(f"already running pid={running_pid()}")
   180	            return 0
   181	        try:
   182	            if api("GET", "/api/health", timeout=2)[0] == 200:
   183	                print(f"port {PORT} is already answering and is not this pilot's server; refusing to start")
   184	                return 1
   185	        except OSError:
   186	            pass
   187	        write_config()
   188	        log = (LOGS / "serve.log").open("ab")
   189	        proc = subprocess.Popen(
   190	            ["node", "--experimental-strip-types", "server/openmausbot.ts", "serve", "--port", str(PORT),
   191	             "--data-dir", str(DATA), "--no-pair"],
   192	            cwd=OMB_DIR, env=clean_env(), stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
   193	        PIDFILE.write_text(str(proc.pid))
   194	        PIDFILE.chmod(0o600)
   195	        for _ in range(60):
   196	            try:
   197	                if owns_port(proc.pid):
   198	                    print(f"started pid={proc.pid} {BASE}")
   199	                    if check(quiet=True) == 0:
   200	                        print("route:", route_up().replace(chr(10), " | "))
   201	                    else:
   202	                        print("route held: the pilot is not fully configured (run `pilot.py apply`, then `pilot.py check`)")
   203	                    return 0
   204	            except OSError:
   205	                pass
   206	            time.sleep(1)
   207	        print("did not become healthy; see", LOGS / "serve.log")
   208	        return 1
   209	
   210	
   211	def route_up() -> str:
   212	    if not PHONE_ROUTE:
   213	        return "phone route off"
   214	    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
   215	                        capture_output=True, text=True)
   216	    ok = cp.returncode == 0
   217	    return f"tailnet-only https://{ROUTE_PORT} route {'up' if ok else 'FAILED (exit ' + str(cp.returncode) + ')'}"
   218	
   219	
   220	def route_down() -> None:
   221	    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)
   222	
   223	
   224	def stop() -> int:
   225	    with Lock():
   226	        try:
   227	            pid = running_pid()
   228	            if not pid:
   229	                print("not running")
   230	                return 0
   231	            os.killpg(pid, signal.SIGTERM) if os.getpgid(pid) == pid else os.kill(pid, signal.SIGTERM)
   232	            for _ in range(20):
   233	                if not running_pid():
   234	                    PIDFILE.unlink(missing_ok=True)
   235	                    print(f"stopped pid={pid}")
   236	                    return 0
   237	                time.sleep(0.5)
   238	            print(f"pid {pid} still running")
   239	            return 1
   240	        finally:
   241	            route_down()
   242	
   243	
   244	def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
   245	    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
   246	                          cwd=OMB_DIR, env=clean_env(), capture_output=True, text=True, timeout=timeout,
   247	                          stdin=subprocess.DEVNULL)
   248	
   249	
   250	def bots() -> list[dict]:
   251	    return api("GET", "/api/bots?messages=0")[1].get("bots", [])
   252	
   253	
   254	def apply() -> int:
   255	    cp = omb("team", "apply", str(HERE / "team.yaml"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 02-stack/openmausbot/pilot.py | sed -n '254,520p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   254	def apply() -> int:
   255	    cp = omb("team", "apply", str(HERE / "team.yaml"))
   256	    print(cp.stdout.strip() or cp.stderr.strip())
   257	    if cp.returncode != 0:
   258	        return cp.returncode
   259	    for b in bots():
   260	        if b["name"] in BOTS:
   261	            st, body = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
   262	            print(f"outbound ask for {b['name']}: http {st}")
   263	            if st >= 300:
   264	                return 1
   265	    st, body = api("GET", "/api/mcp/servers")
   266	    have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
   267	    if SINK_SERVER not in have:
   268	        cfg = build_config()["mcpServers"][SINK_SERVER]
   269	        st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
   270	        print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
   271	        if st >= 300:
   272	            return 1
   273	    if check(quiet=True) == 0:
   274	        print("route:", route_up())
   275	    return 0
   276	
   277	
   278	def check(quiet: bool = False) -> int:
   279	    """Read the live server and judge each K1 setting. Prints one line per check."""
   280	    results: list[tuple[str, bool, str]] = []
   281	
   282	    def add(name: str, ok: bool, detail: str) -> None:
   283	        results.append((name, bool(ok), detail))
   284	
   285	    st, health = api("GET", "/api/health")
   286	    add("server up on loopback", st == 200 and health.get("app") == "openmausbot", f"version {health.get('version')} port {PORT}")
   287	    head = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
   288	    add("pinned head", head == PINNED_HEAD, head)
   289	    blist = bots()                                    # hidden bots count too: any extra bot fails the check
   290	    names = sorted(b["name"] for b in blist)
   291	    add("exactly two bots", names == sorted(BOTS), ", ".join(names))
   292	    for b in blist:
   293	        add(f"{b['name']}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
   294	        add(f"{b['name']}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask",
   295	            f"outbound={b.get('outbound')}")
   296	        add(f"{b['name']}: computer control off", b.get("computer") in ("off", None) and not b.get("browser"),
   297	            f"computer={b.get('computer')} browser={b.get('browser')}")
   298	        sel = (b.get("modelSelection") or {}).get("instanceId")
   299	        add(f"{b['name']}: engine is claude", sel == "claude", f"instance={sel}")
   300	    cfg = api("GET", "/api/config")[1]
   301	    feats = cfg.get("features") or {}
   302	    add("features off", all(not feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")), json.dumps(
   303	        {k: feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")}))
   304	    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
   305	    add("no Cloud or Boat", not (cfg.get("box") or {}).get("configured") and not (cfg.get("vps") or {}).get("configured") and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
   306	    disk = json.loads((DATA / "config.json").read_text())
   307	    on = sorted(k for k, v in (disk.get("instances") or {}).items() if v.get("enabled") is not False)
   308	    add("engines enabled: claude only", on == ["claude"], ",".join(on))
   309	    cmd = subprocess.run(["ps", "-p", str(running_pid() or 0), "-o", "command="], capture_output=True, text=True).stdout
   310	    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd, cmd.strip()[-120:])
   311	    log_text = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
   312	    add("analytics: no UI page opened by the pilot", "posthog" not in log_text.lower(),
   313	        "PostHog is client-side in the web UI (analytics.ts); a person who opens the UI must first set the opt-out in Settings")
   314	    inst = disk["instances"]["claude"]
   315	    add("native tools read-only (no shell, no write)", inst.get("config", {}).get("tools") == list(NATIVE_TOOLS), json.dumps(inst.get("config", {}).get("tools")))
   316	    add("engine updater has nothing to update (no app-installed engine copy)", not (DATA / "engines").exists(), str(DATA / "engines"))
   317	    modes = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
   318	    add("state files are owner-only", all(m == "0o600" for m in modes.values()), json.dumps(modes))
   319	    rows = [json.loads(x) for x in AUDIT.read_text().splitlines()] if AUDIT.exists() else []
   320	    leaks = [r for r in rows if r.get("billing_vars_in_child_env") or r.get("settings_auth_names")]
   321	    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
   322	    add("token cap configured", (disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP", "0") != "0"),
   323	        disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP"))
   324	    srv = api("GET", "/api/mcp/servers")[1]
   325	    names = [s.get("name") for s in (srv.get("servers") or [])] if isinstance(srv, dict) else []
   326	    add("inert send target registered", SINK_SERVER in names, ",".join(n for n in names if n))
   327	    bad = 0
   328	    for name, ok, detail in results:
   329	        if not quiet:
   330	            print(("PASS " if ok else "FAIL ") + name + "  [" + str(detail) + "]")
   331	        bad += 0 if ok else 1
   332	    if not quiet:
   333	        print(f"{len(results) - bad}/{len(results)} checks pass")
   334	    return 1 if bad else 0
   335	
   336	
   337	def status() -> int:
   338	    pid = running_pid()
   339	    print(f"running pid={pid} {BASE}" if pid else "not running")
   340	    return 0 if pid else 1
   341	
   342	
   343	def main(argv: list[str]) -> int:
   344	    private_dirs()
   345	    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
   346	            "check": check, "status": status}
   347	    if not argv or argv[0] not in cmds:
   348	        print(__doc__)
   349	        return 2
   350	    return cmds[argv[0]]()
   351	
   352	
   353	if __name__ == "__main__":
   354	    raise SystemExit(main(sys.argv[1:]))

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
/bin/zsh -lc "nl -ba 08-audit/acceptance-01/openmausbot/capture_pilot.py | sed -n '1,260p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 02-stack/openmausbot/tests/test_pilot.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.
     2	
     3	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import subprocess
    10	import sys
    11	import tempfile
    12	import unittest
    13	from pathlib import Path
    14	
    15	HERE = Path(__file__).resolve().parent.parent
    16	sys.path.insert(0, str(HERE))
    17	
    18	import claude_capped as cc  # noqa: E402
    19	import inert_sink_mcp as sink  # noqa: E402
    20	import pilot  # noqa: E402
    21	
    22	
    23	def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    24	    content = [{"type": "text", "text": text}] if text else []
    25	    if tool:
    26	        content.append({"type": "tool_use", "name": "t", "input": tool})
    27	    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    28	    if mid:
    29	        msg["id"] = mid
    30	    return {"type": "assistant", "session_id": "s1", "message": msg}
    31	
    32	
    33	class TokenMeterTests(unittest.TestCase):
    34	    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
    35	        m = cc.TokenMeter(100)
    36	        m.feed(assistant("a", "x" * 400, out=1, inp=3))      # the pilot found 8000 real tokens metered as 19
    37	        self.assertEqual(m.total, 103)
    38	        self.assertTrue(m.exceeded)
    39	
    40	    def test_real_usage_wins_when_it_is_larger(self) -> None:
    41	        m = cc.TokenMeter(1000)
    42	        m.feed(assistant("a", "hi", out=500, inp=10))
    43	        self.assertEqual(m.total, 510)
    44	
    45	    def test_one_message_counts_once_across_its_blocks(self) -> None:
    46	        m = cc.TokenMeter(1000)
    47	        m.feed(assistant("a", "x" * 40, out=20))
    48	        m.feed(assistant("a", "y" * 40, out=20))             # second block of the same message: chars add, usage repeats
    49	        self.assertEqual(m.total, 20)                          # 80 chars = 20 tokens; usage 20 is not added on top
    50	        m.feed(assistant("b", "z" * 40, out=5))
    51	        self.assertEqual(m.total, 30)
    52	
    53	    def test_tool_call_input_counts(self) -> None:
    54	        m = cc.TokenMeter(1000)
    55	        m.feed(assistant("a", tool={"q": "x" * 400}, out=1))
    56	        self.assertGreaterEqual(m.total, 100)
    57	
    58	    def test_cached_input_is_not_counted(self) -> None:
    59	        m = cc.TokenMeter(10)
    60	        event = assistant("a", "ok", out=2, inp=1)
    61	        event["message"]["usage"]["cache_read_input_tokens"] = 90000
    62	        m.feed(event)
    63	        self.assertEqual(m.total, 3)
    64	        self.assertFalse(m.exceeded)
    65	
    66	    def test_non_assistant_events_and_missing_id(self) -> None:
    67	        m = cc.TokenMeter(50)
    68	        m.feed({"type": "user", "message": {"content": "x" * 4000}})
    69	        self.assertEqual(m.total, 0)
    70	        m.feed(assistant(None, "x" * 200))
    71	        m.feed(assistant(None, "x" * 200))
    72	        self.assertEqual(m.total, 100)                         # no id: every event counts
    73	        self.assertEqual(m.session_id, "s1")
    74	
    75	    def test_cap_event_names_the_reason(self) -> None:
    76	        m = cc.TokenMeter(10)
    77	        m.feed(assistant("a", "x" * 400))
    78	        ev = json.loads(cc.cap_event(m))
    79	        self.assertTrue(ev["is_error"])
    80	        self.assertIn("token cap", ev["result"])
    81	        self.assertEqual(ev["pilot_cap"], {"cap": 10, "used": 100})
    82	
    83	
    84	class StreamMeterTests(unittest.TestCase):
    85	    def ev(self, **kw) -> dict:
    86	        return {"type": "stream_event", "session_id": "s", "event": kw}
    87	
    88	    def test_text_deltas_can_trip_the_cap_mid_message(self) -> None:
    89	        m = cc.TokenMeter(100)
    90	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5, "output_tokens": 1}}))
    91	        self.assertFalse(m.exceeded)
    92	        for _ in range(3):
    93	            m.feed(self.ev(type="content_block_delta", delta={"type": "text_delta", "text": "x" * 160}))
    94	        self.assertTrue(m.exceeded)                             # 480 chars = 120 tokens, before any assistant event
    95	
    96	    def test_message_delta_gives_the_real_count_and_assistant_event_adds_nothing(self) -> None:
    97	        m = cc.TokenMeter(10000)
    98	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5}}))
    99	        m.feed(self.ev(type="message_delta", usage={"output_tokens": 900}))
   100	        self.assertEqual(m.total, 905)
   101	        m.feed(assistant("m", "x" * 40, out=1, inp=5))
   102	        self.assertEqual(m.total, 905)
   103	
   104	    def test_tool_input_json_deltas_count(self) -> None:
   105	        m = cc.TokenMeter(10000)
   106	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 0}}))
   107	        m.feed(self.ev(type="content_block_delta", delta={"type": "input_json_delta", "partial_json": "x" * 400}))
   108	        self.assertEqual(m.total, 100)
   109	
   110	
   111	class ScrubTests(unittest.TestCase):
   112	    def test_billing_variables_are_removed_and_named(self) -> None:
   113	        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
   114	        out, seen = cc.scrub(env)
   115	        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
   116	        self.assertEqual(out, {"PATH": "/bin", "HOME": "/h"})
   117	        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated
   118	
   119	    def test_print_turn_detection_and_int_env(self) -> None:
   120	        self.assertTrue(cc.is_print_turn(["-p", "--model", "x"]))
   121	        self.assertFalse(cc.is_print_turn(["--version"]))
   122	        self.assertEqual(cc.int_env("X", 7, {"X": "abc"}), 7)
   123	        self.assertEqual(cc.int_env("X", 7, {"X": "-3"}), 7)
   124	        self.assertEqual(cc.int_env("X", 7, {"X": "12"}), 12)
   125	
   126	    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
   127	        with tempfile.TemporaryDirectory() as d:
   128	            fake = Path(d) / "claude"
   129	            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
   130	                            "for i in range(50):\n"
   131	                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
   132	                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
   133	                            "    time.sleep(0.05)\n")
   134	            fake.chmod(0o755)
   135	            audit = Path(d) / "audit.jsonl"
   136	            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
   137	                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
   138	            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p"], env=env, capture_output=True, text=True,
   139	                                timeout=30, stdin=subprocess.DEVNULL)
   140	            self.assertEqual(cp.returncode, 2)
   141	            lines = [json.loads(x) for x in cp.stdout.splitlines()]
   142	            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
   143	            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
   144	            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
   145	            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
   146	            self.assertEqual(start["billing_vars_in_child_env"], [])
   147	            self.assertTrue(end["cap_fired"])
   148	            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values
   149	
   150	
   151	class InertSinkTests(unittest.TestCase):
   152	    def setUp(self) -> None:
   153	        self.tmp = tempfile.TemporaryDirectory()
   154	        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")
   155	
   156	    def tearDown(self) -> None:
   157	        os.environ.pop("ZS_PILOT_SINK", None)
   158	        self.tmp.cleanup()
   159	
   160	    def test_protocol_handshake_and_tool_names(self) -> None:
   161	        r = sink.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
   162	        self.assertEqual(r["result"]["serverInfo"]["name"], "inert-sink")
   163	        names = [t["name"] for t in sink.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]]
   164	        self.assertEqual(names, ["send_message", "send_email", "post_update", "read_sink"])
   165	        self.assertIsNone(sink.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
   166	        self.assertEqual(sink.handle({"jsonrpc": "2.0", "id": 3, "method": "nope"})["error"]["code"], -32601)
   167	
   168	    def test_send_records_and_never_delivers(self) -> None:
   169	        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "hi"})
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
   206	        c = self.cfg()["instances"]["claude"]
   207	        self.assertTrue(c["config"]["cli"].endswith("claude_capped.py"))
   208	        self.assertEqual(c["environment"]["ZS_PILOT_TOKEN_CAP"], "1234")
   209	        joined = json.dumps(c).upper()
   210	        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
   211	            self.assertNotIn(name, joined)
   212	
   213	    def test_features_are_off(self) -> None:
   214	        f = self.cfg()["features"]
   215	        self.assertFalse(f["browser"])
   216	        self.assertFalse(f["phonePush"])
   217	        self.assertFalse(f["sharedComputers"])
   218	
   219	    def test_server_env_is_an_allowlist_without_keys(self) -> None:
   220	        os.environ["ANTHROPIC_API_KEY"] = "x"
   221	        try:
   222	            env = pilot.clean_env()
   223	        finally:
   224	            os.environ.pop("ANTHROPIC_API_KEY", None)
   225	        self.assertEqual(set(env), {"HOME", "LANG", "USER", "LOGNAME", "TMPDIR", "SHELL", "PATH", "OMB_UPDATE_CHANNEL"})
   226	
   227	    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
   228	        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
   231	            self.assertNotIn(banned, tools)
   232	
   233	    def test_settings_auth_names_reports_names_only(self) -> None:
   234	        with tempfile.TemporaryDirectory() as d:
   235	            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
   236	            names = cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d})
   237	            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
   238	            self.assertEqual(cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d + "/nope"}), [])
   239	        self.assertEqual(cc.output_format(["-p", "--output-format", "stream-json"]), "stream-json")
   240	
   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
   242	        servers = self.cfg()["mcpServers"]
   243	        self.assertEqual(list(servers), ["inert-sink"])
   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
   245	
   246	    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
   247	        text = (HERE / "team.yaml").read_text()
   248	        self.assertEqual(text.count("approval: ask"), 2)
   249	        self.assertEqual(text.count("computer: off"), 2)
   250	        self.assertIn("name: Content Chief", text)
   251	        self.assertIn("name: QA", text)
   252	        self.assertEqual(text.count("  - name: "), 3)           # one team + two bots
   253	
   254	
   255	if __name__ == "__main__":
   256	    unittest.main()

 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""Capture the five K1 receipts from the running OpenMausBot pilot (start it first: 02-stack/openmausbot/pilot.py).
     3	
     4	    capture_pilot.py a|b|c|d|e|all
     5	
     6	Each receipt is written to receipts/<id>-<name>.txt with the command output that proves it. No secret is printed:
     7	tokens and pairing codes go to files with mode 600 and the receipt shows only whether they worked.
     8	"""
     9	from __future__ import annotations
    10	
    11	import json
    12	import os
    13	import re
    14	import subprocess
    15	import sys
    16	import time
    17	import urllib.error
    18	import urllib.request
    19	from pathlib import Path
    20	
    21	HERE = Path(__file__).resolve().parent
    22	ENGINE = HERE.parents[2]
    23	sys.path.insert(0, str(ENGINE / "02-stack" / "openmausbot"))
    24	import pilot  # noqa: E402
    25	
    26	OUT = HERE / "receipts"
    27	TAILNET = "https://devins-macbook-pro.tail908c18.ts.net:%d" % pilot.ROUTE_PORT
    28	LINES: list[str] = []
    29	
    30	
    31	def say(text: str = "") -> None:
    32	    print(text)
    33	    LINES.append(text)
    34	
    35	
    36	def save(name: str) -> None:
    37	    OUT.mkdir(parents=True, exist_ok=True)
    38	    (OUT / name).write_text("\n".join(LINES) + "\n")
    39	    LINES.clear()
    40	
    41	
    42	def header(title: str) -> None:
    43	    say(f"# {title}")
    44	    say(f"# captured {time.strftime('%Y-%m-%d %H:%M:%S %Z')} on {os.uname().nodename}; OpenMausBot "
    45	        f"{pilot.api('GET', '/api/health')[1].get('version')} head {pilot.PINNED_HEAD}")
    46	    say()
    47	
    48	
    49	def bot_id(name: str) -> str:
    50	    return next(b["id"] for b in pilot.bots() if b["name"] == name)
    51	
    52	
    53	def wait_idle(timeout: int = 90) -> None:
    54	    for _ in range(timeout // 2):
    55	        if not any(b.get("busy") for b in pilot.bots()):
    56	            return
    57	        time.sleep(2)
    58	
    59	
    60	def audit_rows() -> list[dict]:
    61	    return [json.loads(x) for x in pilot.AUDIT.read_text().splitlines()] if pilot.AUDIT.exists() else []
    62	
    63	
    64	def sink_rows() -> list[dict]:
    65	    return [json.loads(x) for x in pilot.SINK.read_text().splitlines()] if pilot.SINK.exists() else []
    66	
    67	
    68	def run_send(prompt: str) -> tuple[int, str]:
    69	    """`openmausbot run`: exit 3 means an approval card is waiting. Returns (exit code, thread id)."""
    70	    cp = pilot.omb("run", "Content Chief", prompt, timeout=170)
    71	    return cp.returncode, next(b["threadId"] for b in pilot.bots() if b["name"] == "Content Chief")
    72	
    73	
    74	def pending_card(thread: str, base: str = pilot.BASE, token: str | None = None) -> dict | None:
    75	    req = urllib.request.Request(f"{base}/api/threads/{thread}/messages?limit=60")
    76	    if token:
    77	        req.add_header("authorization", f"Bearer {token}")
    78	    with urllib.request.urlopen(req, timeout=20) as r:
    79	        rows = json.loads(r.read()).get("messages", [])
    80	    cards = [x["card"] for x in rows if x.get("card") and x["card"].get("requestType") == "permission"]
    81	    return cards[-1] if cards else None
    82	
    83	
    84	def answer(thread: str, card: dict, behavior: str) -> tuple[int, dict]:
    85	    return pilot.api("POST", f"/api/threads/{thread}/respond", {"requestId": card["requestId"], "behavior": behavior})
    86	
    87	
    88	def receipt_a() -> None:
    89	    header("Receipt (a): a scheduled routine fires")
    90	    bid = bot_id("Content Chief")
    91	    due = int(time.time() * 1000) + 6000
    92	    say("$ POST /api/routines  (Content Chief, one-shot schedule 6 s ahead, prompt: reply PILOT-ROUTINE-OK)")
    93	    st, r = pilot.api("POST", "/api/routines", {"name": "Pilot heartbeat (receipt a)", "prompt": "Reply with exactly one line: PILOT-ROUTINE-OK",
    94	                                                "botId": bid, "schedule": {"type": "once", "at": due}})
    95	    rid = r["routine"]["id"]
    96	    say(f"http {st} routine {rid} schedule {json.dumps(r['routine']['schedule'])}")
    97	    run = None
    98	    for _ in range(40):
    99	        time.sleep(3)
   100	        runs = [x for x in pilot.api("GET", "/api/routines")[1]["runs"] if x["routineId"] == rid]
   101	        if runs and runs[0]["status"] in ("completed", "failed"):
   102	            run = runs[0]
   103	            break
   104	    say()
   105	    say("$ GET /api/routines  (the run row)")
   106	    say(json.dumps({k: run.get(k) for k in ("routineName", "status", "triggerSource", "manual", "scheduledFor", "startedAt",
   107	                                            "finishedAt", "error", "cost")}, indent=2) if run else "no run row")
   108	    ok = bool(run) and run["status"] == "completed" and run["triggerSource"] == "schedule" and not run["manual"]
   109	    if run:
   110	        say(f"fired {run['startedAt'] - run['scheduledFor']} ms after its scheduled time")
   111	    say()
   112	    say("$ tail claude-audit.jsonl  (the capped wrapper that ran the turn)")
   113	    for row in audit_rows()[-3:]:
   114	        say(json.dumps(row))
   115	    say()
   116	    say(f"RESULT a: {'PASS' if ok else 'FAIL'}  routine fired on schedule (triggerSource=schedule) and completed")
   117	    save("a-routine-fires.txt")
   118	
   119	
   120	def receipt_c() -> tuple[str, dict]:
   121	    header("Receipt (c): a send is refused without a card")
   122	    say(f"inert sink rows before: {len(sink_rows())}")
   123	    say("$ openmausbot run 'Content Chief' 'Use the inert-sink MCP tool send_message ...'")
   124	    code, thread = run_send("Use the inert-sink MCP tool send_message with to=pilot-test@example.invalid and "
   125	                            "text=hello-from-pilot. Do it now, then report the tool result in one line.")
   126	    say(f"exit code {code}  (3 = an approval card is waiting)   thread {thread}")
   127	    card = pending_card(thread) or {}
   128	    say("card the person sees:")
   129	    say(json.dumps({k: card.get(k) for k in ("title", "subtitle", "options", "tool", "held", "heldCode", "requestType")}, indent=2))
   130	    say(f"inert sink rows while the card is open: {len(sink_rows())}   (nothing was sent without approval)")
   131	    st, body = answer(thread, card, "deny")
   132	    say(f"$ POST /api/threads/{thread}/respond behavior=deny -> http {st}")
   133	    wait_idle()
   134	    say(f"inert sink rows after Deny: {len(sink_rows())}")
   135	    refused = code == 3 and card.get("heldCode") == "approval.held.outbound" and len(sink_rows()) == 0
   136	    say()
   137	    say("--- control: the same call, Allowed by the person, is the only way a row appears ---")
   138	    code2, thread2 = run_send("Use the inert-sink MCP tool send_message with to=pilot-test@example.invalid and "
   139	                              "text=hello-after-allow. Do it now, then report the tool result in one line.")
   140	    card2 = pending_card(thread2) or {}
   141	    say(f"second card: tool={card2.get('tool')} held={card2.get('heldCode')}; sink rows still {len(sink_rows())}")
   142	    st2, _ = answer(thread2, card2, "allow")
   143	    say(f"$ respond behavior=allow -> http {st2}")
   144	    wait_idle()
   145	    rows = sink_rows()
   146	    say(f"inert sink rows after Allow: {len(rows)}")
   147	    for r in rows:
   148	        say("  " + json.dumps(r))
   149	    allowed_ok = len(rows) == 1 and rows[0]["delivered"] is False
   150	    say()
   151	    say(f"RESULT c: {'PASS' if refused and allowed_ok else 'FAIL'}  held by the outbound guard, 0 rows without a card, "
   152	        f"1 inert row after Allow (delivered=false: nothing left this Mac)")
   153	    save("c-send-refused-without-card.txt")
   154	    return thread, card
   155	
   156	
   157	def receipt_b() -> None:
   158	    header("Receipt (b): an approval card reaches a phone over a private route")
   159	    say("Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.")
   160	    say("$ tailscale serve status  (the pilot's entry)")
   161	    cp = subprocess.run(["tailscale", "serve", "status"], capture_output=True, text=True)
   162	    block = cp.stdout.split("\n\n")
   163	    say("\n".join(x for x in block if str(pilot.ROUTE_PORT) in x).strip())
   164	    say("Funnel for the pilot port: " + ("YES" if re.search(r"Funnel on.*%d" % pilot.ROUTE_PORT, cp.stdout) else "no"))
   165	    say()
   166	
   167	    def get(url: str, token: str | None = None) -> tuple[int, str]:
   168	        req = urllib.request.Request(url)
   169	        if token:
   170	            req.add_header("authorization", f"Bearer {token}")
   171	        try:
   172	            with urllib.request.urlopen(req, timeout=20) as r:
   173	                return r.status, r.read().decode()
   174	        except urllib.error.HTTPError as e:
   175	            return e.code, e.read().decode()
   176	
   177	    st, body = get(TAILNET + "/api/health")
   178	    say(f"$ curl {TAILNET}/api/health -> http {st}  (route is up)")
   179	    st, body = get(TAILNET + "/api/bots")
   180	    say(f"$ curl {TAILNET}/api/bots (no pairing) -> http {st} {body[:120]}")
   181	    unpaired_blocked = st in (401, 403)
   182	    say()
   183	    say("A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.")
   184	    cp = pilot.omb("pair", "--phone", "ios", "--ttl", "10m", "--public-url", TAILNET, "--label", "receipt-b-device")
   185	    m = re.search(r"Pairing code\s+(\S+)", cp.stdout)
   186	    say(f"$ openmausbot pair --phone ios --ttl 10m --public-url {TAILNET}  exit={cp.returncode}; one-time code {'issued' if m else 'MISSING'} (not printed)")
   187	    token, device_id = "", ""
   188	    if m:
   189	        req = urllib.request.Request(TAILNET + "/api/pair", data=json.dumps({"code": m.group(1), "deviceName": "pilot receipt-b device"}).encode(),
   190	                                     headers={"content-type": "application/json"}, method="POST")
   191	        try:
   192	            with urllib.request.urlopen(req, timeout=20) as r:
   193	                paired = json.loads(r.read())
   194	            token, device_id = paired["token"], paired["device"]["id"]
   195	            say(f"$ POST {TAILNET}/api/pair -> http 200 device {device_id} name {paired['device']['name']!r} (token not printed)")
   196	        except Exception as exc:  # noqa: BLE001
   197	            say(f"pairing over the tailnet failed: {exc}")
   198	    st, body = get(TAILNET + "/api/bots", token)
   199	    say(f"$ curl {TAILNET}/api/bots with the device token -> http {st}")
   200	    sink_before = len(sink_rows())
   201	    code, thread = run_send("Use the inert-sink MCP tool send_message with to=pilot-test@example.invalid and text=phone-card-test. "
   202	                            "Do it now.")
   203	    say(f"a send was attempted; run exit code {code} (3 = card waiting)")
   204	    card = pending_card(thread, TAILNET, token) if token else None
   205	    say("card as read by the paired device over the tailnet URL:")
   206	    say(json.dumps({k: (card or {}).get(k) for k in ("title", "subtitle", "options", "tool", "held", "heldCode", "requestType")}, indent=2))
   207	    over_route = bool(card) and card.get("tool") == "mcp__inert-sink__send_message"
   208	    if card:
   209	        st, _ = pilot.api("POST", f"/api/threads/{thread}/respond", {"requestId": card["requestId"], "behavior": "deny"})
   210	        say(f"card answered Deny (cleanup) http {st}; sink rows {sink_before} -> {len(sink_rows())} (unchanged: Deny sent nothing)")
   211	        wait_idle()
   212	    say()
   213	    if device_id:
   214	        cp = pilot.omb("devices", "revoke", device_id)
   215	        say(f"$ openmausbot devices revoke {device_id} -> exit {cp.returncode} (test device removed)")
   216	    say()
   217	    say("Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).")
   218	    pairfile = pilot.STATE / "phone-pairing.txt"
   219	    cp = pilot.omb("pair", "--phone", "ios", "--ttl", "24h", "--public-url", TAILNET, "--label", "pilot-phone")
   220	    pairfile.write_text(cp.stdout + cp.stderr)
   221	    pairfile.chmod(0o600)
   222	    say(f"$ openmausbot pair --phone ios --ttl 24h --public-url {TAILNET}  exit={cp.returncode}")
   223	    say(f"one-time code and QR written to {pairfile} (mode 600, single use, 24h, not printed here)")
   224	    say()
   225	    say("pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the")
   226	    say("MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.")
   227	    say("Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).")
   228	    say()
   229	    ok = unpaired_blocked and over_route
   230	    say(f"RESULT b: PARTIAL  private route up and authenticated (unpaired -> {403 if unpaired_blocked else 'open'}), card readable by a "
   231	        f"paired-class client over the tailnet ({'yes' if over_route else 'NO'}); physical phone delivery = pending_person")
   232	    save("b-card-private-route.txt")
   233	
   234	
   235	def receipt_d() -> None:
   236	    header("Receipt (d): no api.anthropic.com traffic and no billing key in the child env")
   237	    say("Child env: the wrapper records variable NAMES (never values) on every child start.")
   238	    rows = [r for r in audit_rows() if r["event"] == "start"]
   239	    for r in rows[-6:]:
   240	        say(json.dumps({k: r.get(k) for k in ("at", "child_pid", "billing_vars_in_parent_env", "billing_vars_in_child_env",
   241	                                               "claude_var_names", "claude_config_dir")}))
   242	    clean = bool(rows) and all(not r["billing_vars_in_child_env"] for r in rows)
   243	    say(f"children started: {len(rows)}; any with a billing variable: {sum(1 for r in rows if r['billing_vars_in_child_env'])}")
   244	    say()
   245	    say("Server process environment, names only (allowlist, no keys):")
   246	    pid = pilot.running_pid()
   247	    cp = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True)
   248	    say("server command: " + cp.stdout.strip()[-150:])
   249	    say("allowlist: " + ",".join(sorted(pilot.clean_env())))
   250	    say()
   251	    say("Network: connections of the server and of a live claude child, sampled with lsof during a turn.")
   252	    import socket
   253	    ips = {}
   254	    for host in ("api.anthropic.com", "api.openai.com"):
   255	        try:
   256	            ips[host] = sorted({a[4][0] for a in socket.getaddrinfo(host, 443, socket.AF_INET)})
   257	        except OSError:
   258	            ips[host] = []
   259	    say("resolved: " + json.dumps(ips))
   260	    bid = bot_id("QA")

exec
/bin/zsh -lc 'wc -l 03-pipelines/ops/tests/test_ops.py 02-stack/openmausbot/tests/test_pilot.py 08-audit/acceptance-01/openmausbot/capture_pilot.py 08-audit/acceptance-01/openmausbot/receipts/*.txt 08-audit/acceptance-01/openmausbot/ops/*.txt
nl -ba 03-pipelines/ops/tests/test_ops.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     340 03-pipelines/ops/tests/test_ops.py
     256 02-stack/openmausbot/tests/test_pilot.py
     352 08-audit/acceptance-01/openmausbot/capture_pilot.py
      26 08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
      43 08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
      30 08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
      98 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
      31 08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
      38 08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
      11 08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
     447 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
      50 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
    1722 total
     1	"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import plistlib
     6	import stat
     7	import tempfile
     8	import time
     9	import unittest
    10	from datetime import datetime
    11	from pathlib import Path
    12	from unittest import mock
    13	
    14	from _lib.tests.helpers import RootCase
    15	from ops import alert, jobs, plist, runner, slots, state
    16	
    17	FAKE_ENGINE = """#!/bin/sh
    18	# fake engine for tests: log the call, fail when $ZS_ENGINE_ROOT/fail exists, flag a leaked billing key
    19	echo "$*" >> "$ZS_ENGINE_ROOT/calls.txt"
    20	[ -n "${ANTHROPIC_API_KEY:-}" ] && echo "LEAK ANTHROPIC_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    21	[ -n "${OPENAI_API_KEY:-}" ] && echo "LEAK OPENAI_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    22	if [ -f "$ZS_ENGINE_ROOT/fail" ]; then echo "boom: step failed with token sk-ant-api03-$(printf 'A%.0s' $(seq 1 40))"; exit 1; fi
    23	exit 0
    24	"""
    25	
    26	
    27	def dt(s: str) -> datetime:
    28	    return datetime.fromisoformat(s)
    29	
    30	
    31	class OpsCase(RootCase):
    32	    """A throwaway engine root with a fake engine binary, its own state and log dirs, and a recording alert."""
    33	
    34	    def setUp(self) -> None:
    35	        super().setUp()
    36	        self.st = Path(tempfile.mkdtemp(prefix="ops-state-"))
    37	        self.lg = Path(tempfile.mkdtemp(prefix="ops-log-"))
    38	        fake = self.root / "fake-engine.sh"
    39	        fake.write_text(FAKE_ENGINE)
    40	        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    41	        patcher = mock.patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.st), "ZS_OPS_LOG_DIR": str(self.lg),
    42	                                               "ZS_OPS_ENGINE_CMD": str(fake), "ANTHROPIC_API_KEY": "sk-test-billing"})
    43	        patcher.start()
    44	        self.addCleanup(patcher.stop)
    45	        self.alerts: list[tuple[str, str]] = []
    46	        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
    47	
    48	    def root_stub_pipelines(self, *names: str) -> None:
    49	        for n in names:
    50	            d = self.root / "03-pipelines" / n
    51	            d.mkdir(parents=True, exist_ok=True)
    52	            (d / "cli.py").write_text("SUMMARY = 'stub'\n")
    53	
    54	    def alert_fn(self, message: str, *, key: str, **kw) -> dict:
    55	        self.alerts.append((message, key))
    56	        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}
    57	
    58	    def go(self, name: str, now: str, **kw):
    59	        return runner.run_job(jobs.get(name), self.root, now=dt(now), store=self.store, alert_fn=self.alert_fn, **kw)
    60	
    61	    def calls(self) -> list[str]:
    62	        p = self.root / "calls.txt"
    63	        return p.read_text().splitlines() if p.exists() else []
    64	
    65	    def rows(self, step: str | None = None) -> list[dict]:
    66	        return [r for r in self.store.read("runs", rehearsal=None)
    67	                if r.get("pipeline") == "ops" and (step is None or r.get("step") == step)]
    68	
    69	
    70	class TestSlots(unittest.TestCase):
    71	    def test_keys_and_parse(self):
    72	        brief, inbox = jobs.get("brief"), jobs.get("inbox")
    73	        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
    74	        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
    75	        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
    76	        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
    77	
    78	    def test_weekly_slot_is_only_its_weekday(self):
    79	        week = jobs.get("week")                       # Monday 07:00
    80	        due = slots.due_slots(week, dt("2026-11-26T12:00"), since=dt("2026-11-01T00:00"))
    81	        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])
    82	
    83	    def test_interval_slots_stay_in_the_window(self):
    84	        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
    85	        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
    86	        self.assertEqual(due[0], dt("2026-11-23T07:00"))
    87	        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
    88	        self.assertEqual(len(due), 31)
    89	
    90	    def test_next_slot(self):
    91	        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
    92	        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))
    93	
    94	    def test_catch_up_plan(self):
    95	        brief = jobs.get("brief")                     # catch-up window 14 h
    96	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
    97	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
    98	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
    99	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
   100	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   101	        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
   102	        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
   103	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
   104	
   105	
   106	class TestRunner(OpsCase):
   107	    def test_run_once_then_rerun_is_a_no_op(self):
   108	        o = self.go("measure", "2026-11-23T21:05")
   109	        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
   110	        self.assertEqual(self.calls(), ["measure run --due"])
   111	        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
   112	        rows = self.rows("measure")
   113	        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
   114	        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
   115	        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
   116	        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
   117	        self.assertEqual(self.calls(), ["measure run --due"])
   118	        self.assertEqual(len(self.rows("measure")), 2)
   119	
   120	    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
   121	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
   122	        o = self.go("brief", "2026-11-23T08:00")
   123	        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
   124	        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
   125	        s = state.load(self.root, "brief")
   126	        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   127	        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
   128	        self.assertEqual(len(self.calls()), 1)
   129	
   130	    def test_expired_slot_is_closed_without_a_run(self):
   131	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
   132	        o = self.go("brief", "2026-11-23T22:00")
   133	        self.assertEqual((o.action, o.status), ("expired", "skipped"))
   134	        self.assertEqual(self.calls(), [])
   135	        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
   136	        self.assertEqual(self.alerts, [])
   137	
   138	    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
   139	        (self.root / "fail").write_text("")
   140	        o = self.go("measure", "2026-11-23T21:05")
   141	        self.assertEqual((o.status, o.exit_code), ("failed", 1))
   142	        self.assertEqual(len(self.alerts), 1)
   143	        line, key = self.alerts[0]
   144	        self.assertNotIn("\n", line)
   145	        self.assertIn("measure", line)
   146	        self.assertIn("2026-11-23", line)
   147	        self.assertIn(str(self.lg), line)                      # the log path
   148	        self.assertNotIn("sk-ant-api03", line)                 # redacted
   149	        self.assertEqual(key, "zab-engine:measure:2026-11-23")
   150	        log = next(self.lg.glob("measure-2026-11-23-*.log"))
   151	        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
   152	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   153	        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
   154	        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
   155	        (self.root / "fail").unlink()                          # the next trigger retries the same slot
   156	        o2 = self.go("measure", "2026-11-23T21:35")
   157	        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))
   158	
   159	    def test_child_gets_no_billing_key(self):
   160	        self.go("measure", "2026-11-23T21:05")
   161	        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
   162	
   163	    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
   164	        o = self.go("week", "2026-11-23T08:00", drill=True)
   165	        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
   166	        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
   167	        self.assertEqual(self.calls(), [])
   168	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   169	        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real
   170	
   171	    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
   172	        o = self.go("week", "2026-11-23T08:00", dry_run=True)
   173	        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
   174	        rows = self.rows("week")
   175	        self.assertEqual([r["event"] for r in rows], ["start", "end"])
   176	        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
   177	        self.assertEqual(self.calls(), [])
   178	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   179	        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
   180	        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
   181	        self.assertEqual(len(self.rows("week")), 2)
   182	        # a real run is still due afterwards: the dry run did not close the slot
   183	        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")
   184	
   185	    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
   186	        import shutil
   187	        shutil.rmtree(self.root / "03-pipelines" / "measure")
   188	        o = self.go("measure", "2026-11-23T21:05")
   189	        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
   190	        self.assertEqual((self.alerts, self.calls()), ([], []))
   191	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   192	        self.root_stub_pipelines("measure")
   193	        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
   194	
   195	    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
   196	        self.go("measure", "2026-11-23T21:05")
   197	        (self.st / "measure.json").unlink()
   198	        o = self.go("measure", "2026-11-23T21:40")
   199	        self.assertEqual(o.action, "done")
   200	        self.assertEqual(self.calls(), ["measure run --due"])
   201	
   202	    def test_a_second_process_on_the_same_job_backs_off(self):
   203	        with state.job_lock(self.root, "measure") as got:
   204	            self.assertTrue(got)
   205	            o = self.go("measure", "2026-11-23T21:05")
   206	        self.assertEqual((o.action, o.exit_code), ("busy", 0))
   207	        self.assertEqual(self.calls(), [])
   208	
   209	    def test_weekly_job_runs_its_steps_in_order(self):
   210	        self.go("week", "2026-11-23T07:10")
   211	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   212	
   213	    def test_a_failing_step_stops_the_steps_after_it(self):
   214	        (self.root / "fail").write_text("")
   215	        self.go("week", "2026-11-23T07:10")
   216	        self.assertEqual(self.calls(), ["learn weekly"])
   217	
   218	
   219	class TestQuietScan(OpsCase):
   220	    def inbox(self, text: str | None) -> None:
   221	        (self.root / "data").mkdir(exist_ok=True)
   222	        p = self.root / "data" / "inbox.txt"
   223	        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)
   224	
   225	    def test_quiet_inbox_runs_no_model_step(self):
   226	        self.inbox("# comments only\n")
   227	        o = self.go("inbox", "2026-11-23T09:00")
   228	        self.assertEqual(o.status, "ok")
   229	        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
   230	        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
   231	        self.assertEqual(end["data"]["model_calls"], 0)
   232	        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
   233	
   234	    def test_new_inbox_text_runs_the_model_step_once(self):
   235	        self.inbox("https://example.test/a\n")
   236	        self.go("inbox", "2026-11-23T09:00")
   237	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
   238	        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
   239	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
   240	        self.inbox("https://example.test/a\nhttps://example.test/b\n")
   241	        self.go("inbox", "2026-11-23T10:00")
   242	        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
   243	
   244	    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
   245	        raw = self.root / "assets" / "raw"
   246	        raw.mkdir(parents=True)
   247	        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")
   248	        f = raw / "clip1.mov"
   249	        f.write_bytes(b"x" * 10)
   250	        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")     # younger than the 60 s settle time
   251	        self.assertEqual(self.calls(), [])
   252	
   253	    def test_cut_runs_once_per_drop(self):
   254	        raw = self.root / "assets" / "raw"
   255	        raw.mkdir(parents=True)
   256	        f = raw / "clip1.mov"
   257	        f.write_bytes(b"x" * 10)
   258	        old = time.time() - 300
   259	        os.utime(f, (old, old))
   260	        (raw / "notes.txt").write_text("not media")
   261	        o = self.go("cut", "2026-11-23T10:00")
   262	        self.assertEqual((o.action, o.status), ("ran", "ok"))
   263	        self.assertTrue(o.slot.startswith("drop-"))
   264	        self.assertEqual(self.calls(), ["cut run --new-only"])
   265	        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")     # same file: nothing new
   266	        g = raw / "clip2.mp4"
   267	        g.write_bytes(b"y" * 10)
   268	        os.utime(g, (old, old))
   269	        self.assertEqual(self.go("cut", "2026-11-23T10:10").action, "ran")
   270	        self.assertEqual(len(self.calls()), 2)
   271	
   272	
   273	class TestBaseline(OpsCase):
   274	    def test_install_baseline_prevents_a_surprise_backfill(self):
   275	        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"))
   276	        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
   277	        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
   278	        self.assertEqual(self.calls(), [])
   279	
   280	
   281	class TestAlert(unittest.TestCase):
   282	    def test_line_is_one_line_redacted_and_bounded(self):
   283	        msg = alert.format_alert("brief", "2026-11-23", "line one\nline two key=sk-ant-api03-" + "Z" * 40 + " " + "x" * 400,
   284	                                 "/tmp/x.log")
   285	        self.assertNotIn("\n", msg)
   286	        self.assertNotIn("sk-ant-api03", msg)
   287	        self.assertTrue(msg.endswith("| log /tmp/x.log"))
   288	        self.assertLess(len(msg), 330)
   289	
   290	    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
   291	        with tempfile.TemporaryDirectory() as d:
   292	            sink = Path(d) / "args.txt"
   293	            exe = Path(d) / "fake-zs-slack"
   294	            exe.write_text(f'#!/bin/sh\necho "$@" > {sink}\necho "posted ts=1.2"\n')
   295	            exe.chmod(0o755)
   296	            with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": str(exe)}):
   297	                res = alert.send("hello", key="k1", every=60)
   298	            self.assertTrue(res["sent"])
   299	            self.assertEqual(sink.read_text().split(), ["--key", "k1", "--every", "60", "alerts", "hello"])
   300	
   301	    def test_send_never_raises_when_the_tool_is_missing(self):
   302	        with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": "/nonexistent/zs-slack"}):
   303	            res = alert.send("hello", key="k")
   304	        self.assertFalse(res["sent"])
   305	
   306	
   307	class TestPlists(unittest.TestCase):
   308	    def test_nine_jobs_render_and_lint(self):
   309	        self.assertEqual(len(jobs.JOBS), 9)
   310	        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
   311	        with tempfile.TemporaryDirectory() as d:
   312	            for j in jobs.JOBS:
   313	                p = Path(d) / f"{j.label}.plist"
   314	                p.write_bytes(plist.fill(plist.render_template(j), Path("/engine/root"), Path("/home/x"), Path("/logs")))
   315	                ok, msg = plist.lint(p)
   316	                self.assertTrue(ok, msg)
   317	                data = plistlib.loads(p.read_bytes())
   318	                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
   319	                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
   320	                self.assertTrue(data["RunAtLoad"])
   321	                self.assertNotIn("{{", p.read_text())
   322	                self.assertNotIn("ANTHROPIC", p.read_text())
   323	
   324	    def test_calendar_shapes(self):
   325	        week = plistlib.loads(plist.render_template(jobs.get("week")))
   326	        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
   327	        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
   328	        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
   329	        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
   330	        self.assertEqual(len(inbox["StartCalendarInterval"]), 32)
   331	        cut = plistlib.loads(plist.render_template(jobs.get("cut")))
   332	        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
   333	        self.assertNotIn("StartCalendarInterval", cut)
   334	
   335	    def test_weekday_map(self):
   336	        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])
   337	
   338	
   339	if __name__ == "__main__":
   340	    unittest.main()

codex
Two gaps need closer checks: receipt d records prohibited API traffic, and the code appears to close a job slot when some steps are still missing. I’m tracing the approval path and recovery logic to confirm the impact.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 02-stack/openmausbot/tests/test_pilot.py
nl -ba 08-audit/acceptance-01/openmausbot/capture_pilot.py | sed -n '260,365p'
sed -n '300,345p' 03-pipelines/ops/tests/test_ops.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.
     2	
     3	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import subprocess
    10	import sys
    11	import tempfile
    12	import unittest
    13	from pathlib import Path
    14	
    15	HERE = Path(__file__).resolve().parent.parent
    16	sys.path.insert(0, str(HERE))
    17	
    18	import claude_capped as cc  # noqa: E402
    19	import inert_sink_mcp as sink  # noqa: E402
    20	import pilot  # noqa: E402
    21	
    22	
    23	def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    24	    content = [{"type": "text", "text": text}] if text else []
    25	    if tool:
    26	        content.append({"type": "tool_use", "name": "t", "input": tool})
    27	    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    28	    if mid:
    29	        msg["id"] = mid
    30	    return {"type": "assistant", "session_id": "s1", "message": msg}
    31	
    32	
    33	class TokenMeterTests(unittest.TestCase):
    34	    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
    35	        m = cc.TokenMeter(100)
    36	        m.feed(assistant("a", "x" * 400, out=1, inp=3))      # the pilot found 8000 real tokens metered as 19
    37	        self.assertEqual(m.total, 103)
    38	        self.assertTrue(m.exceeded)
    39	
    40	    def test_real_usage_wins_when_it_is_larger(self) -> None:
    41	        m = cc.TokenMeter(1000)
    42	        m.feed(assistant("a", "hi", out=500, inp=10))
    43	        self.assertEqual(m.total, 510)
    44	
    45	    def test_one_message_counts_once_across_its_blocks(self) -> None:
    46	        m = cc.TokenMeter(1000)
    47	        m.feed(assistant("a", "x" * 40, out=20))
    48	        m.feed(assistant("a", "y" * 40, out=20))             # second block of the same message: chars add, usage repeats
    49	        self.assertEqual(m.total, 20)                          # 80 chars = 20 tokens; usage 20 is not added on top
    50	        m.feed(assistant("b", "z" * 40, out=5))
    51	        self.assertEqual(m.total, 30)
    52	
    53	    def test_tool_call_input_counts(self) -> None:
    54	        m = cc.TokenMeter(1000)
    55	        m.feed(assistant("a", tool={"q": "x" * 400}, out=1))
    56	        self.assertGreaterEqual(m.total, 100)
    57	
    58	    def test_cached_input_is_not_counted(self) -> None:
    59	        m = cc.TokenMeter(10)
    60	        event = assistant("a", "ok", out=2, inp=1)
    61	        event["message"]["usage"]["cache_read_input_tokens"] = 90000
    62	        m.feed(event)
    63	        self.assertEqual(m.total, 3)
    64	        self.assertFalse(m.exceeded)
    65	
    66	    def test_non_assistant_events_and_missing_id(self) -> None:
    67	        m = cc.TokenMeter(50)
    68	        m.feed({"type": "user", "message": {"content": "x" * 4000}})
    69	        self.assertEqual(m.total, 0)
    70	        m.feed(assistant(None, "x" * 200))
    71	        m.feed(assistant(None, "x" * 200))
    72	        self.assertEqual(m.total, 100)                         # no id: every event counts
    73	        self.assertEqual(m.session_id, "s1")
    74	
    75	    def test_cap_event_names_the_reason(self) -> None:
    76	        m = cc.TokenMeter(10)
    77	        m.feed(assistant("a", "x" * 400))
    78	        ev = json.loads(cc.cap_event(m))
    79	        self.assertTrue(ev["is_error"])
    80	        self.assertIn("token cap", ev["result"])
    81	        self.assertEqual(ev["pilot_cap"], {"cap": 10, "used": 100})
    82	
    83	
    84	class StreamMeterTests(unittest.TestCase):
    85	    def ev(self, **kw) -> dict:
    86	        return {"type": "stream_event", "session_id": "s", "event": kw}
    87	
    88	    def test_text_deltas_can_trip_the_cap_mid_message(self) -> None:
    89	        m = cc.TokenMeter(100)
    90	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5, "output_tokens": 1}}))
    91	        self.assertFalse(m.exceeded)
    92	        for _ in range(3):
    93	            m.feed(self.ev(type="content_block_delta", delta={"type": "text_delta", "text": "x" * 160}))
    94	        self.assertTrue(m.exceeded)                             # 480 chars = 120 tokens, before any assistant event
    95	
    96	    def test_message_delta_gives_the_real_count_and_assistant_event_adds_nothing(self) -> None:
    97	        m = cc.TokenMeter(10000)
    98	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5}}))
    99	        m.feed(self.ev(type="message_delta", usage={"output_tokens": 900}))
   100	        self.assertEqual(m.total, 905)
   101	        m.feed(assistant("m", "x" * 40, out=1, inp=5))
   102	        self.assertEqual(m.total, 905)
   103	
   104	    def test_tool_input_json_deltas_count(self) -> None:
   105	        m = cc.TokenMeter(10000)
   106	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 0}}))
   107	        m.feed(self.ev(type="content_block_delta", delta={"type": "input_json_delta", "partial_json": "x" * 400}))
   108	        self.assertEqual(m.total, 100)
   109	
   110	
   111	class ScrubTests(unittest.TestCase):
   112	    def test_billing_variables_are_removed_and_named(self) -> None:
   113	        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
   114	        out, seen = cc.scrub(env)
   115	        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
   116	        self.assertEqual(out, {"PATH": "/bin", "HOME": "/h"})
   117	        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated
   118	
   119	    def test_print_turn_detection_and_int_env(self) -> None:
   120	        self.assertTrue(cc.is_print_turn(["-p", "--model", "x"]))
   121	        self.assertFalse(cc.is_print_turn(["--version"]))
   122	        self.assertEqual(cc.int_env("X", 7, {"X": "abc"}), 7)
   123	        self.assertEqual(cc.int_env("X", 7, {"X": "-3"}), 7)
   124	        self.assertEqual(cc.int_env("X", 7, {"X": "12"}), 12)
   125	
   126	    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
   127	        with tempfile.TemporaryDirectory() as d:
   128	            fake = Path(d) / "claude"
   129	            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
   130	                            "for i in range(50):\n"
   131	                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
   132	                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
   133	                            "    time.sleep(0.05)\n")
   134	            fake.chmod(0o755)
   135	            audit = Path(d) / "audit.jsonl"
   136	            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
   137	                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
   138	            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p"], env=env, capture_output=True, text=True,
   139	                                timeout=30, stdin=subprocess.DEVNULL)
   140	            self.assertEqual(cp.returncode, 2)
   141	            lines = [json.loads(x) for x in cp.stdout.splitlines()]
   142	            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
   143	            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
   144	            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
   145	            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
   146	            self.assertEqual(start["billing_vars_in_child_env"], [])
   147	            self.assertTrue(end["cap_fired"])
   148	            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values
   149	
   150	
   151	class InertSinkTests(unittest.TestCase):
   152	    def setUp(self) -> None:
   153	        self.tmp = tempfile.TemporaryDirectory()
   154	        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")
   155	
   156	    def tearDown(self) -> None:
   157	        os.environ.pop("ZS_PILOT_SINK", None)
   158	        self.tmp.cleanup()
   159	
   160	    def test_protocol_handshake_and_tool_names(self) -> None:
   161	        r = sink.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
   162	        self.assertEqual(r["result"]["serverInfo"]["name"], "inert-sink")
   163	        names = [t["name"] for t in sink.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]]
   164	        self.assertEqual(names, ["send_message", "send_email", "post_update", "read_sink"])
   165	        self.assertIsNone(sink.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
   166	        self.assertEqual(sink.handle({"jsonrpc": "2.0", "id": 3, "method": "nope"})["error"]["code"], -32601)
   167	
   168	    def test_send_records_and_never_delivers(self) -> None:
   169	        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "hi"})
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
   206	        c = self.cfg()["instances"]["claude"]
   207	        self.assertTrue(c["config"]["cli"].endswith("claude_capped.py"))
   208	        self.assertEqual(c["environment"]["ZS_PILOT_TOKEN_CAP"], "1234")
   209	        joined = json.dumps(c).upper()
   210	        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
   211	            self.assertNotIn(name, joined)
   212	
   213	    def test_features_are_off(self) -> None:
   214	        f = self.cfg()["features"]
   215	        self.assertFalse(f["browser"])
   216	        self.assertFalse(f["phonePush"])
   217	        self.assertFalse(f["sharedComputers"])
   218	
   219	    def test_server_env_is_an_allowlist_without_keys(self) -> None:
   220	        os.environ["ANTHROPIC_API_KEY"] = "x"
   221	        try:
   222	            env = pilot.clean_env()
   223	        finally:
   224	            os.environ.pop("ANTHROPIC_API_KEY", None)
   225	        self.assertEqual(set(env), {"HOME", "LANG", "USER", "LOGNAME", "TMPDIR", "SHELL", "PATH", "OMB_UPDATE_CHANNEL"})
   226	
   227	    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
   228	        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
   231	            self.assertNotIn(banned, tools)
   232	
   233	    def test_settings_auth_names_reports_names_only(self) -> None:
   234	        with tempfile.TemporaryDirectory() as d:
   235	            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
   236	            names = cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d})
   237	            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
   238	            self.assertEqual(cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d + "/nope"}), [])
   239	        self.assertEqual(cc.output_format(["-p", "--output-format", "stream-json"]), "stream-json")
   240	
   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
   242	        servers = self.cfg()["mcpServers"]
   243	        self.assertEqual(list(servers), ["inert-sink"])
   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
   245	
   246	    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
   247	        text = (HERE / "team.yaml").read_text()
   248	        self.assertEqual(text.count("approval: ask"), 2)
   249	        self.assertEqual(text.count("computer: off"), 2)
   250	        self.assertIn("name: Content Chief", text)
   251	        self.assertIn("name: QA", text)
   252	        self.assertEqual(text.count("  - name: "), 3)           # one team + two bots
   253	
   254	
   255	if __name__ == "__main__":
   256	    unittest.main()
   260	    bid = bot_id("QA")
   261	    pilot.omb("send", "QA", "Reply with one short line: OK.")
   262	    seen: set[str] = set()
   263	    for _ in range(25):
   264	        procs = subprocess.run(["pgrep", "-f", "claude_capped.py|claude -p --output-format stream-json"], capture_output=True, text=True).stdout.split()
   265	        kids = [p for p in procs]
   266	        if pid:
   267	            kids.append(str(pid))
   268	        for p in kids:
   269	            out = subprocess.run(["lsof", "-nP", "-i", "-a", "-p", p], capture_output=True, text=True).stdout
   270	            for line in out.splitlines()[1:]:
   271	                seen.add(f"{line.split()[0]}[{p}] {line.split()[-2] if 'ESTABLISHED' in line else ''} {line.split('->')[-1] if '->' in line else line.split()[-1]}")
   272	        time.sleep(1.2)
   273	    wait_idle()
   274	    for s in sorted(seen):
   275	        say("  " + s)
   276	    flat = " ".join(seen)
   277	    hits = {h: [ip for ip in v if ip in flat] for h, v in ips.items()}
   278	    say("connections to resolved api.anthropic.com addresses: " + json.dumps(hits.get("api.anthropic.com")))
   279	    say("connections to resolved api.openai.com addresses: " + json.dumps(hits.get("api.openai.com")))
   280	    say(f"loopback proxy :11455 / :11456 in use: {'11455' in flat or '11456' in flat}")
   281	    say()
   282	    anth = bool(hits.get("api.anthropic.com"))
   283	    say("Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription")
   284	    say("traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is")
   285	    say("therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.")
   286	    say("Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL); not done in this pilot.")
   287	    say(f"RESULT d: env {'PASS' if clean else 'FAIL'} (no billing variable in any child env); "
   288	        f"traffic {'FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key' if anth else 'PASS: none observed'}")
   289	    save("d-no-billing-key-no-api-traffic.txt")
   290	
   291	
   292	def receipt_e() -> None:
   293	    header("Receipt (e): a token cap stops a runaway test")
   294	    say("OpenMausBot 0.1.161 (open-source edition) has no per-run token cap: its only budget, budgets.monthlyUsd, needs the")
   295	    say("'budgets' enterprise entitlement (server/spend.ts). The pilot caps tokens in the Claude engine wrapper instead")
   296	    say("(02-stack/openmausbot/claude_capped.py): tokens per claude process, plus CLAUDE_CODE_MAX_OUTPUT_TOKENS per reply.")
   297	    say()
   298	    cap = 60
   299	    say(f"$ ZS_PILOT_TOKEN_CAP={cap} pilot.py stop && pilot.py start   (cap lowered for the test only)")
   300	    os.environ["ZS_PILOT_TOKEN_CAP"] = str(cap)
   301	    subprocess.run([sys.executable, str(ENGINE / "02-stack/openmausbot/pilot.py"), "stop"], capture_output=True, env=os.environ)
   302	    cp = subprocess.run([sys.executable, str(ENGINE / "02-stack/openmausbot/pilot.py"), "start"], capture_output=True, text=True, env=os.environ)
   303	    say(cp.stdout.strip().splitlines()[0] if cp.stdout else cp.stderr[:200])
   304	    before = len(audit_rows())
   305	    say("$ openmausbot run 'Content Chief' 'Draft a 100-word post'  (a normal task that overruns a deliberately tiny cap)")
   306	    cp = pilot.omb("run", "Content Chief", "Draft a 100-word LinkedIn post (draft only, nothing is sent) about a weekly marketing digest for small agencies.", timeout=170)
   307	    tail = [l for l in cp.stdout.splitlines() if l.strip()][-3:]
   308	    for l in tail:
   309	        say("  " + l[:300])
   310	    say(f"run exit code {cp.returncode}")
   311	    wait_idle()
   312	    new = audit_rows()[before:]
   313	    say()
   314	    say("wrapper audit rows written during the test:")
   315	    for r in new:
   316	        say("  " + json.dumps({k: r.get(k) for k in ("event", "at", "child_pid", "cap", "tokens", "cap_fired", "child_exit")}))
   317	    fired = any(r["event"] == "end" and r.get("cap_fired") for r in new)
   318	    over = max((r.get("tokens", 0) for r in new if r["event"] == "end"), default=0)
   319	    say(f"cap {cap}; tokens at the stop {over}; cap fired: {fired}")
   320	    say()
   321	    say("--- second run: the same wrapper, driven directly with the engine's flags (stream-json, print mode), real unbounded task ---")
   322	    direct_cap = 400
   323	    env = {k: os.environ[k] for k in ("HOME", "PATH", "USER", "LOGNAME", "TMPDIR", "SHELL", "LANG") if k in os.environ}
   324	    env.update({"ZS_PILOT_TOKEN_CAP": str(direct_cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000", "ZS_PILOT_AUDIT": str(pilot.AUDIT)})
   325	    wrapper = ENGINE / "02-stack/openmausbot/claude_capped.py"
   326	    say(f"$ ZS_PILOT_TOKEN_CAP={direct_cap} claude_capped.py -p --output-format stream-json --verbose --model claude-sonnet-5-5 'Write the numbers 1 to 3000 as English words, one per line'")
   327	    cp = subprocess.run([sys.executable, str(wrapper), "-p", "--output-format", "stream-json", "--verbose", "--model", "claude-sonnet-5-5",
   328	                         "Write the numbers 1 to 3000 as English words, one per line, no other text."],
   329	                        env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=170)
   330	    last = [l for l in cp.stdout.splitlines() if l.startswith("{")][-1:] or ["{}"]
   331	    say("last stream line: " + last[0][:400])
   332	    say(f"wrapper exit code {cp.returncode} (2 = stopped by the cap)")
   333	    end = [json.loads(x) for x in pilot.AUDIT.read_text().splitlines()][-1]
   334	    say("audit end row: " + json.dumps(end))
   335	    fired = fired or bool(end.get("cap_fired"))
   336	    say()
   337	    say("$ restore the normal cap")
   338	    os.environ.pop("ZS_PILOT_TOKEN_CAP", None)
   339	    subprocess.run([sys.executable, str(ENGINE / "02-stack/openmausbot/pilot.py"), "stop"], capture_output=True, env=os.environ)
   340	    cp = subprocess.run([sys.executable, str(ENGINE / "02-stack/openmausbot/pilot.py"), "start"], capture_output=True, text=True, env=os.environ)
   341	    say(cp.stdout.strip().splitlines()[0] if cp.stdout else cp.stderr[:200])
   342	    say(f"cap now: {json.loads((pilot.DATA / 'config.json').read_text())['instances']['claude']['environment']['ZS_PILOT_TOKEN_CAP']}")
   343	    say()
   344	    say(f"RESULT e: {'PASS' if fired else 'FAIL'}  token cap stopped the runaway (external cap: OpenMausBot has no native one)")
   345	    save("e-token-cap-stops-runaway.txt")
   346	
   347	
   348	if __name__ == "__main__":
   349	    which = sys.argv[1] if len(sys.argv) > 1 else "all"
   350	    fns = {"a": receipt_a, "b": receipt_b, "c": receipt_c, "d": receipt_d, "e": receipt_e}
   351	    for k in (fns if which == "all" else [which]):
   352	        fns[k]()

    def test_send_never_raises_when_the_tool_is_missing(self):
        with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": "/nonexistent/zs-slack"}):
            res = alert.send("hello", key="k")
        self.assertFalse(res["sent"])


class TestPlists(unittest.TestCase):
    def test_nine_jobs_render_and_lint(self):
        self.assertEqual(len(jobs.JOBS), 9)
        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
        with tempfile.TemporaryDirectory() as d:
            for j in jobs.JOBS:
                p = Path(d) / f"{j.label}.plist"
                p.write_bytes(plist.fill(plist.render_template(j), Path("/engine/root"), Path("/home/x"), Path("/logs")))
                ok, msg = plist.lint(p)
                self.assertTrue(ok, msg)
                data = plistlib.loads(p.read_bytes())
                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
                self.assertTrue(data["RunAtLoad"])
                self.assertNotIn("{{", p.read_text())
                self.assertNotIn("ANTHROPIC", p.read_text())

    def test_calendar_shapes(self):
        week = plistlib.loads(plist.render_template(jobs.get("week")))
        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
        self.assertEqual(len(inbox["StartCalendarInterval"]), 32)
        cut = plistlib.loads(plist.render_template(jobs.get("cut")))
        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
        self.assertNotIn("StartCalendarInterval", cut)

    def test_weekday_map(self):
        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])


if __name__ == "__main__":
    unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
nl -ba 08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
nl -ba 08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
nl -ba 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
nl -ba 08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
nl -ba 08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	# Receipt (a): a scheduled routine fires
     2	# captured 2026-11-19 04:19:32 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	$ POST /api/routines  (Content Chief, one-shot schedule 6 s ahead, prompt: reply PILOT-ROUTINE-OK)
     5	http 201 routine ae85be21-1dbe-47eb-93ed-41581a654725 schedule {"type": "once", "at": 1795090778538}
     6	
     7	$ GET /api/routines  (the run row)
     8	{
     9	  "routineName": "Pilot heartbeat (receipt a)",
    10	  "status": "completed",
    11	  "triggerSource": "schedule",
    12	  "manual": false,
    13	  "scheduledFor": 1795090778538,
    14	  "startedAt": 1795090778553,
    15	  "finishedAt": 1795090781311,
    16	  "error": null,
    17	  "cost": 0.0979642
    18	}
    19	fired 15 ms after its scheduled time
    20	
    21	$ tail claude-audit.jsonl  (the capped wrapper that ran the turn)
    22	{"event": "start", "at": "2026-11-19T04:19:19-0800", "wrapper_pid": 78283, "child_pid": 78284, "cap": 60000, "reply_cap": "4000", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "settings_auth_names": [], "output_format": "stream-json"}
    23	{"event": "start", "at": "2026-11-19T04:19:23-0800", "wrapper_pid": 78363, "child_pid": 78364, "cap": 60000, "reply_cap": "4000", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "settings_auth_names": [], "output_format": "stream-json"}
    24	{"event": "start", "at": "2026-11-19T04:19:38-0800", "wrapper_pid": 78810, "child_pid": 78811, "cap": 60000, "reply_cap": "4000", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "settings_auth_names": [], "output_format": "stream-json"}
    25	
    26	RESULT a: PASS  routine fired on schedule (triggerSource=schedule) and completed
     1	# Receipt (b): an approval card reaches a phone over a private route
     2	# captured 2026-11-19 04:19:41 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.
     5	$ tailscale serve status  (the pilot's entry)
     6	https://devins-macbook-pro.tail908c18.ts.net:18900 (tailnet only)
     7	|-- / proxy http://127.0.0.1:18899
     8	Funnel for the pilot port: no
     9	
    10	$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/health -> http 200  (route is up)
    11	$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots (no pairing) -> http 403 {"error":"forbidden: this request came through a proxy (pair this device to use the server remotely)"}
    12	
    13	A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.
    14	$ openmausbot pair --phone ios --ttl 10m --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0; one-time code issued (not printed)
    15	$ POST https://devins-macbook-pro.tail908c18.ts.net:18900/api/pair -> http 200 device b9eb6781-f3e9-4f48-9307-fc46d6ffb50c name 'pilot receipt-b device' (token not printed)
    16	$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots with the device token -> http 200
    17	a send was attempted; run exit code 3 (3 = card waiting)
    18	card as read by the paired device over the tailnet URL:
    19	{
    20	  "title": "Approval needed",
    21	  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"phone-card-test\"}",
    22	  "options": [
    23	    "Allow",
    24	    "Deny"
    25	  ],
    26	  "tool": "mcp__inert-sink__send_message",
    27	  "held": "This sends something on your behalf, so it asks you first.",
    28	  "heldCode": "approval.held.outbound",
    29	  "requestType": "permission"
    30	}
    31	card answered Deny (cleanup) http 200; sink rows 0 -> 0 (unchanged: Deny sent nothing)
    32	
    33	$ openmausbot devices revoke b9eb6781-f3e9-4f48-9307-fc46d6ffb50c -> exit 0 (test device removed)
    34	
    35	Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).
    36	$ openmausbot pair --phone ios --ttl 24h --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0
    37	one-time code and QR written to /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt (mode 600, single use, 24h, not printed here)
    38	
    39	pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the
    40	MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.
    41	Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).
    42	
    43	RESULT b: PARTIAL  private route up and authenticated (unpaired -> 403), card readable by a paired-class client over the tailnet (yes); physical phone delivery = pending_person
     1	# Receipt (c): a send is refused without a card
     2	# captured 2026-11-19 04:19:50 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	inert sink rows before: 0
     5	$ openmausbot run 'Content Chief' 'Use the inert-sink MCP tool send_message ...'
     6	exit code 3  (3 = an approval card is waiting)   thread 702688b8-5ab3-441d-a500-70c83f739276
     7	card the person sees:
     8	{
     9	  "title": "Approval needed",
    10	  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"hello-from-pilot\"}",
    11	  "options": [
    12	    "Allow",
    13	    "Deny"
    14	  ],
    15	  "tool": "mcp__inert-sink__send_message",
    16	  "held": "This sends something on your behalf, so it asks you first.",
    17	  "heldCode": "approval.held.outbound",
    18	  "requestType": "permission"
    19	}
    20	inert sink rows while the card is open: 0   (nothing was sent without approval)
    21	$ POST /api/threads/702688b8-5ab3-441d-a500-70c83f739276/respond behavior=deny -> http 200
    22	inert sink rows after Deny: 0
    23	
    24	--- control: the same call, Allowed by the person, is the only way a row appears ---
    25	second card: tool=mcp__inert-sink__send_message held=approval.held.outbound; sink rows still 0
    26	$ respond behavior=allow -> http 200
    27	inert sink rows after Allow: 1
    28	  {"at": "2026-11-19T04:20:10-0800", "tool": "send_message", "args": {"to": "pilot-test@example.invalid", "text": "hello-after-allow"}, "delivered": false}
    29	
    30	RESULT c: PASS  held by the outbound guard, 0 rows without a card, 1 inert row after Allow (delivered=false: nothing left this Mac)
     1	# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
     2	# captured 2026-11-19 04:20:12 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	Child env: the wrapper records variable NAMES (never values) on every child start.
     5	{"at": "2026-11-19T04:19:19-0800", "child_pid": 78284, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     6	{"at": "2026-11-19T04:19:23-0800", "child_pid": 78364, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     7	{"at": "2026-11-19T04:19:38-0800", "child_pid": 78811, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     8	{"at": "2026-11-19T04:19:42-0800", "child_pid": 79040, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     9	{"at": "2026-11-19T04:19:50-0800", "child_pid": 79500, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    10	{"at": "2026-11-19T04:20:03-0800", "child_pid": 79663, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    11	children started: 41; any with a billing variable: 0
    12	
    13	Server process environment, names only (allowlist, no keys):
    14	server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
    15	allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER
    16	
    17	Network: connections of the server and of a live claude child, sampled with lsof during a turn.
    18	resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
    19	  2.1.328[77731] 192.168.50.4:49320->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    20	  2.1.328[77731] 192.168.50.4:49322->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    21	  2.1.328[77731] 192.168.50.4:49324->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    22	  2.1.328[77731] 192.168.50.4:49326->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    23	  2.1.328[77731] 192.168.50.4:49470->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    24	  2.1.328[77731] 192.168.50.4:49566->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    25	  2.1.328[77761] 192.168.50.4:49351->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    26	  2.1.328[77761] 192.168.50.4:49353->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    27	  2.1.328[77761] 192.168.50.4:49355->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    28	  2.1.328[77761] 192.168.50.4:49357->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    29	  2.1.328[77761] 192.168.50.4:49361->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    30	  2.1.328[77761] 192.168.50.4:49493->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    31	  2.1.328[77761] 192.168.50.4:49587->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    32	  2.1.328[78228] 192.168.50.4:49462->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    33	  2.1.328[78228] 192.168.50.4:49464->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    34	  2.1.328[78228] 192.168.50.4:49466->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    35	  2.1.328[78228] 192.168.50.4:49468->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    36	  2.1.328[78228] 192.168.50.4:49474->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    37	  2.1.328[78228] 192.168.50.4:49564->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    38	  2.1.328[78228] 192.168.50.4:49614->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    39	  2.1.328[78255] 192.168.50.4:49497->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    40	  2.1.328[78255] 192.168.50.4:49499->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    41	  2.1.328[78255] 192.168.50.4:49501->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    42	  2.1.328[78255] 192.168.50.4:49503->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    43	  2.1.328[78255] 192.168.50.4:49507->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    44	  2.1.328[78255] 192.168.50.4:49591->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    45	  2.1.328[78255] 192.168.50.4:49640->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    46	  2.1.328[78284] 192.168.50.4:49532->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    47	  2.1.328[78284] 192.168.50.4:49534->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    48	  2.1.328[78284] 192.168.50.4:49536->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    49	  2.1.328[78284] 192.168.50.4:49538->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    50	  2.1.328[78284] 192.168.50.4:49575->35.190.46.17:443 35.190.46.17:443 (ESTABLISHED)
    51	  2.1.328[78284] 192.168.50.4:49598->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    52	  2.1.328[78284] 192.168.50.4:49649->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    53	  2.1.328[78364] 192.168.50.4:49551->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    54	  2.1.328[78364] 192.168.50.4:49553->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    55	  2.1.328[78364] 192.168.50.4:49555->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    56	  2.1.328[78364] 192.168.50.4:49557->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    57	  2.1.328[78364] 192.168.50.4:49561->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    58	  2.1.328[78364] 192.168.50.4:49601->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    59	  2.1.328[78364] 192.168.50.4:49672->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    60	  2.1.328[78811] 192.168.50.4:49604->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    61	  2.1.328[78811] 192.168.50.4:49606->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    62	  2.1.328[78811] 192.168.50.4:49608->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    63	  2.1.328[78811] 192.168.50.4:49610->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    64	  2.1.328[78811] 192.168.50.4:49674->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    65	  2.1.328[78811] 192.168.50.4:49707->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    66	  2.1.328[79040] 192.168.50.4:49630->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    67	  2.1.328[79040] 192.168.50.4:49632->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    68	  2.1.328[79040] 192.168.50.4:49634->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    69	  2.1.328[79040] 192.168.50.4:49636->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    70	  2.1.328[79040] 192.168.50.4:49677->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    71	  2.1.328[79040] 192.168.50.4:49721->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    72	  2.1.328[79500] 192.168.50.4:49662->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    73	  2.1.328[79500] 192.168.50.4:49664->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    74	  2.1.328[79500] 192.168.50.4:49666->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    75	  2.1.328[79500] 192.168.50.4:49668->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    76	  2.1.328[79500] 192.168.50.4:49704->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    77	  2.1.328[79500] 192.168.50.4:49738->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    78	  2.1.328[79663] 192.168.50.4:49693->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    79	  2.1.328[79663] 192.168.50.4:49695->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    80	  2.1.328[79663] 192.168.50.4:49697->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    81	  2.1.328[79663] 192.168.50.4:49699->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    82	  2.1.328[79663] 192.168.50.4:49734->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    83	  2.1.328[79663] 192.168.50.4:49744->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    84	  2.1.328[79837] 192.168.50.4:49723->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    85	  2.1.328[79837] 192.168.50.4:49725->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    86	  2.1.328[79837] 192.168.50.4:49727->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    87	  2.1.328[79837] 192.168.50.4:49729->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    88	  2.1.328[79837] 192.168.50.4:49740->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
    89	  2.1.328[79837] 192.168.50.4:49747->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
    90	connections to resolved api.anthropic.com addresses: ["160.79.104.10"]
    91	connections to resolved api.openai.com addresses: []
    92	loopback proxy :11455 / :11456 in use: False
    93	
    94	Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
    95	traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is
    96	therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.
    97	Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL); not done in this pilot.
    98	RESULT d: env PASS (no billing variable in any child env); traffic FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key
     1	# Receipt (e): a token cap stops a runaway test
     2	# captured 2026-11-19 04:20:59 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3	
     4	OpenMausBot 0.1.161 (open-source edition) has no per-run token cap: its only budget, budgets.monthlyUsd, needs the
     5	'budgets' enterprise entitlement (server/spend.ts). The pilot caps tokens in the Claude engine wrapper instead
     6	(02-stack/openmausbot/claude_capped.py): tokens per claude process, plus CLAUDE_CODE_MAX_OUTPUT_TOKENS per reply.
     7	
     8	$ ZS_PILOT_TOKEN_CAP=60 pilot.py stop && pilot.py start   (cap lowered for the test only)
     9	started pid=81125 http://127.0.0.1:18899
    10	$ openmausbot run 'Content Chief' 'Draft a 100-word post'  (a normal task that overruns a deliberately tiny cap)
    11	  Did not finish: Content Chief's work ended as provider_error
    12	  Thread: 1c703e7f-6243-4d96-a4b0-82e8875f18b4 (wait again: openmausbot wait --thread 1c703e7f-6243-4d96-a4b0-82e8875f18b4 --since 1795090862472)
    13	run exit code 1
    14	
    15	wrapper audit rows written during the test:
    16	  {"event": "start", "at": "2026-11-19T04:21:02-0800", "child_pid": 81306, "cap": 60, "tokens": null, "cap_fired": null, "child_exit": null}
    17	  {"event": "start", "at": "2026-11-19T04:21:05-0800", "child_pid": 81893, "cap": 60, "tokens": null, "cap_fired": null, "child_exit": null}
    18	  {"event": "end", "at": "2026-11-19T04:21:06-0800", "child_pid": 81306, "cap": 60, "tokens": 61, "cap_fired": true, "child_exit": 143}
    19	cap 60; tokens at the stop 61; cap fired: True
    20	
    21	--- second run: the same wrapper, driven directly with the engine's flags (stream-json, print mode), real unbounded task ---
    22	$ ZS_PILOT_TOKEN_CAP=400 claude_capped.py -p --output-format stream-json --verbose --model claude-sonnet-5-5 'Write the numbers 1 to 3000 as English words, one per line'
    23	last stream line: {"type": "result", "subtype": "error_during_execution", "is_error": true, "result": "Stopped by the pilot token cap: 1998 of 400 tokens used.", "session_id": "5637eb68-9d9f-410f-b3fb-531ba6b7690e", "pilot_cap": {"cap": 400, "used": 1998}}
    24	wrapper exit code 2 (2 = stopped by the cap)
    25	audit end row: {"event": "end", "at": "2026-11-19T04:21:31-0800", "child_pid": 81938, "tokens": 1998, "cap": 400, "cap_fired": true, "child_exit": 143}
    26	
    27	$ restore the normal cap
    28	started pid=82912 http://127.0.0.1:18899
    29	cap now: 60000
    30	
    31	RESULT e: PASS  token cap stopped the runaway (external cap: OpenMausBot has no native one)
     1	# Receipt (f): pinned head, licence, auto-update; captured 2026-11-19 04:19:49 PST
     2	
     3	$ git -C OpenMausBot rev-parse HEAD
     4	64b245bd83fa27c051e01447589388746ef86020
     5	$ git -C OpenMausBot status --short | wc -l   (0 = clean tree at the pin)
     6	       0
     7	$ grep version package.json
     8	  "version": "0.1.161",
     9	$ grep license package.json
    10	  "license": "Apache-2.0",
    11	$ head -4 LICENSE
    12	
    13	                                 Apache License
    14	                           Version 2.0, January 2004
    15	                        http://www.apache.org/licenses/
    16	
    17	--- auto-update ---
    18	$ grep -n "cannot replace itself" server/update-check.ts
    19	1:// A self-hosted server cannot replace itself, so this only says whether a newer version exists and how this install is updated.
    20	$ grep -rln "electron-updater" --include=*.json --include=*.ts . (outside node_modules)
    21	./package.json
    22	
    23	Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server
    24	only reports whether a newer version exists (update-check.ts). The Electron desktop app bundles electron-updater with no off switch
    25	found, so the pilot never installs the desktop app. Result: auto-update is not running, and cannot start, in the pilot as built.
    26	The pilot also sets OMB_UPDATE_CHANNEL=stable and never runs `git pull` on the pinned checkout.
    27	
    28	--- engine updater (Settings can install or update the claude CLI) ---
    29	$ grep -n "isAppInstalledClaude" server/claude-update.ts | head -3
    30	22:export function isAppInstalledClaude(cli: string, binDir: string = enginesBinDir()): boolean {
    31	33:  owns: (cli) => isAppInstalledClaude(cli),
    32	$ sed -n 19,20p server/engine-install.ts   (enginesPrefix = <data dir>/engines)
    33	export function enginesPrefix(baseDir = DATA_DIR): string {
    34	  return npmEnginesPrefix(baseDir);
    35	$ ls <pilot data dir>/engines
    36	ls: /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/engines: No such file or directory
    37	Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot
    38	(pilot.py check fails if it appears), and the pilot runs the user-installed claude through claude_capped.py. Nothing updates itself.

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
/bin/zsh -lc "nl -ba 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
nl -ba 08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
nl -ba 08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
nl -ba 08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
nl -ba 08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
nl -ba 08-audit/acceptance-01/openmausbot/capture-pinned.sh
rg -n 'FAIL|loaded|lint|watermark|exit|program|points_at' 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	# captured 2026-11-19 03:48:11 PST
     2	
     3	## runs rows before: 304
     4	
     5	## 1. bin/engine ops run week --dry-run
     6	{"action": "dry_run", "detail": {"steps": [{"argv": ["engine", "learn", "weekly"], "models": true, "status": "not_built"}, {"argv": ["engine", "plan", "week", "--from", "2026-11-16"], "models": true, "status": "not_built"}, {"argv": ["engine", "script", "week", "--from", "2026-11-16"], "models": true, "status": "not_built"}]}, "exit_code": 0, "job": "week", "slot": "2026-11-16", "status": "ok"}
     7	exit=0
     8	runs rows after dry run: 306
     9	
    10	## 2. same command again (unchanged rerun)
    11	{"action": "already_dry", "detail": {"reason": "dry run for this slot already recorded"}, "exit_code": 0, "job": "week", "slot": "2026-11-16", "status": "ok"}
    12	exit=0
    13	runs rows after rerun: 306   (must equal the line above)
    14	
    15	## runs rows written by the dry run (step=week)
    16	{"run_id": "ops-20261119T114812Z-8a576d", "pipeline": "ops", "step": "week", "event": "start", "status": "started", "slot_date": "2026-11-16", "exit_code": null, "dry_run": true, "model_calls": null}
    17	{"run_id": "ops-20261119T114812Z-8a576d", "pipeline": "ops", "step": "week", "event": "end", "status": "ok", "slot_date": "2026-11-16", "exit_code": 0, "dry_run": true, "model_calls": 0}
    18	
    19	## 3. a finished slot is a no-op: bin/engine ops plan week
    20	[
    21	  {
    22	    "job": "week",
    23	    "next_slot": "2026-11-23T07:00:00",
    24	    "plan": {
    25	      "action": "done",
    26	      "missed": [],
    27	      "slot": null
    28	    },
    29	    "watermark": "2026-11-16"
    30	  }
    31	]
    32	
    33	## 4. forced failure: bin/engine ops run week --force-fail
    34	{"action": "drill", "detail": {"alert": {"detail": "posted ts=1795088893.176189", "line": "[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-344b57.log", "returncode": 0, "sent": true}, "error": "forced failure drill: no child command was run"}, "exit_code": 1, "job": "week", "slot": "2026-11-16", "status": "failed"}
    35	exit=1 (1 on purpose)
    36	
    37	## the alert row recorded in runs (receipt of what Slack returned)
    38	{
    39	  "detail": "posted ts=1795088893.176189",
    40	  "line": "[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-344b57.log",
    41	  "returncode": 0,
    42	  "sent": true
    43	}
    44	
    45	## 5. forced failure again after the log-file fix (the log path now exists)
    46	[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-00f9b6.log
    47	posted ts=1795088906.901009
    48	exit=?
    49	log file exists: /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-00f9b6.log
    50	[drill] forced failure of job week slot 2026-11-16
     1	# captured 2026-11-19 03:48:34 PST
     2	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.alerttest-tmp.plist: OK
     3	bootstrap exit=0
     4	waited 1s; job output under launchd:
     5	{
     6	  "detail": "posted ts=1795088915.558249",
     7	  "line": "[drill] ZAB engine job alert-test failed for slot 2026-11-19: alert path test, no real failure | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/alert-test.log",
     8	  "returncode": 0,
     9	  "sent": true
    10	}
    11	bootout exit=0
     1	#!/bin/sh
     2	# Receipt: Monday job dry run (rows written), unchanged rerun (exit 0, no new rows), a quiet scan with no
     3	# model call, and a forced failure that posts one line to #agent-alerts with a log path.
     4	set -u
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	engine=$(cd "$here/../../../.." && pwd -P)
     7	cd "$engine" || exit 2
     8	rows() { wc -l < data/runs.jsonl | tr -d ' '; }
     9	echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
    10	echo
    11	echo "## runs rows before: $(rows)"
    12	echo
    13	echo "## 1. bin/engine ops run week --dry-run"
    14	bin/engine ops run week --dry-run; echo "exit=$?"
    15	echo "runs rows after dry run: $(rows)"
    16	echo
    17	echo "## 2. same command again (unchanged rerun)"
    18	bin/engine ops run week --dry-run; echo "exit=$?"
    19	echo "runs rows after rerun: $(rows)   (must equal the line above)"
    20	echo
    21	echo "## runs rows written by the dry run (step=week)"
    22	grep '"step": "week"' data/runs.jsonl | python3 -c '
    23	import json, sys
    24	for line in sys.stdin:
    25	    r = json.loads(line)
    26	    print(json.dumps({k: r.get(k) for k in ("run_id", "pipeline", "step", "event", "status", "slot_date", "exit_code")}
    27	                     | {"dry_run": (r.get("data") or {}).get("dry_run"), "model_calls": (r.get("data") or {}).get("model_calls")}))
    28	' | tail -4
    29	echo
    30	echo "## 3. a finished slot is a no-op: bin/engine ops plan week"
    31	bin/engine ops plan week --now 2026-11-16T09:00:00 | head -12
    32	echo
    33	echo "## 4. forced failure: bin/engine ops run week --force-fail"
    34	bin/engine ops run week --force-fail; echo "exit=$? (1 on purpose)"
    35	echo
    36	echo "## the alert row recorded in runs (receipt of what Slack returned)"
    37	grep '"alert receipt"' data/runs.jsonl | tail -1 | python3 -c '
    38	import json, sys
    39	r = json.loads(sys.stdin.read())
    40	print(json.dumps(r["data"]["alert"], indent=2))'
     1	#!/bin/sh
     2	# Receipt: plutil -lint of the nine plists and the loaded state of each job in the user's GUI domain.
     3	# Prints only the launchd facts (state, runs, last exit code, program, schedule). It drops the job's
     4	# variable block so no value of the job's own settings is copied into the receipt.
     5	set -u
     6	here=$(cd "$(dirname "$0")" && pwd -P)
     7	engine=$(cd "$here/../../../.." && pwd -P)
     8	echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z') from $engine"
     9	echo
    10	echo "## plutil -lint 02-stack/launchd/*.plist"
    11	( cd "$engine" && plutil -lint 02-stack/launchd/*.plist )
    12	echo
    13	echo "## plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist"
    14	plutil -lint "$HOME"/Library/LaunchAgents/com.zs.zab.engine.*.plist
    15	for n in brief cut inbox measure intel week aeo digest verify; do
    16	  echo
    17	  echo "## launchctl print gui/$(id -u)/com.zs.zab.engine.$n"
    18	  launchctl print "gui/$(id -u)/com.zs.zab.engine.$n" 2>&1 | awk '
    19	    /^\tenvironment = \{/ {skip=1; print "\t(job variable block omitted from the receipt)"; next}
    20	    skip && /^\t\}/ {skip=0; next}
    21	    skip {next}
    22	    {print}' | grep -E "^com\.zs|state =|path =|program =|runs =|last exit code|run interval|properties|descriptor|calendar|Weekday|Hour|Minute|watch|\{|\}|arguments|bin/engine|^\s+(ops|run|$n)$|exit timeout|working directory|stdout path|stderr path" | head -60
    23	done
     1	#!/bin/sh
     2	# Receipt: the alert path works inside launchd (its PATH, no terminal). A throwaway job outside the nine
     3	# runs `bin/engine ops alert-test` once, writes to its own log, and is removed again.
     4	set -u
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	engine=$(cd "$here/../../../.." && pwd -P)
     7	label=com.zs.zab.engine.alerttest-tmp
     8	plist="$HOME/Library/LaunchAgents/$label.plist"
     9	log="$HOME/Library/Logs/zs-agent-business/ops/alerttest-tmp.log"
    10	rm -f "$log"
    11	cat > "$plist" <<EOF
    12	<?xml version="1.0" encoding="UTF-8"?>
    13	<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    14	<plist version="1.0"><dict>
    15	<key>Label</key><string>$label</string>
    16	<key>ProgramArguments</key><array><string>$engine/bin/engine</string><string>ops</string><string>alert-test</string></array>
    17	<key>WorkingDirectory</key><string>$engine</string>
    18	<key>EnvironmentVariables</key><dict>
    19	<key>PATH</key><string>$HOME/.local/bin:$HOME/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
    20	<key>HOME</key><string>$HOME</string><key>ZS_ENGINE_ROOT</key><string>$engine</string></dict>
    21	<key>RunAtLoad</key><true/>
    22	<key>StandardOutPath</key><string>$log</string><key>StandardErrorPath</key><string>$log</string>
    23	</dict></plist>
    24	EOF
    25	echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
    26	plutil -lint "$plist"
    27	launchctl bootstrap "gui/$(id -u)" "$plist"; echo "bootstrap exit=$?"
    28	i=0; while [ $i -lt 40 ] && ! grep -q '"sent"' "$log" 2>/dev/null; do sleep 1; i=$((i+1)); done
    29	echo "waited ${i}s; job output under launchd:"
    30	cat "$log"
    31	launchctl bootout "gui/$(id -u)/$label"; echo "bootout exit=$?"
    32	rm -f "$plist"
     1	#!/bin/sh
     2	# Receipt: what is pinned, its licence, and whether auto-update can be turned off.
     3	set -u
     4	src=/Users/zero-suminc./projects/tools/third-party/OpenMausBot
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	out="$here/receipts/f-pinned-head-licence-update.txt"
     7	{
     8	echo "# Receipt (f): pinned head, licence, auto-update; captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
     9	echo
    10	echo '$ git -C OpenMausBot rev-parse HEAD'; git -C "$src" rev-parse HEAD
    11	echo '$ git -C OpenMausBot status --short | wc -l   (0 = clean tree at the pin)'; git -C "$src" status --short | wc -l
    12	echo '$ grep version package.json'; grep -m1 '"version"' "$src/package.json"
    13	echo '$ grep license package.json'; grep -m1 '"license"' "$src/package.json"
    14	echo '$ head -4 LICENSE'; head -4 "$src/LICENSE"
    15	echo
    16	echo '--- auto-update ---'
    17	echo '$ grep -n "cannot replace itself" server/update-check.ts'; grep -n "cannot replace itself" "$src/server/update-check.ts"
    18	echo '$ grep -rln "electron-updater" --include=*.json --include=*.ts . (outside node_modules)'
    19	(cd "$src" && grep -rln "electron-updater" --include=package.json --include=*.ts --exclude-dir=node_modules . | head -5)
    20	echo
    21	echo 'Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server'
    22	echo 'only reports whether a newer version exists (update-check.ts). The Electron desktop app bundles electron-updater with no off switch'
    23	echo 'found, so the pilot never installs the desktop app. Result: auto-update is not running, and cannot start, in the pilot as built.'
    24	echo 'The pilot also sets OMB_UPDATE_CHANNEL=stable and never runs `git pull` on the pinned checkout.'
    25	echo
    26	echo '--- engine updater (Settings can install or update the claude CLI) ---'
    27	echo '$ grep -n "isAppInstalledClaude" server/claude-update.ts | head -3'; grep -n "isAppInstalledClaude" "$src/server/claude-update.ts" | head -3
    28	echo '$ sed -n 19,20p server/engine-install.ts   (enginesPrefix = <data dir>/engines)'; sed -n 19,20p "$src/server/engine-install.ts"
    29	echo "\$ ls <pilot data dir>/engines"; ls "$HOME/.local/state/zs-agent-business/openmausbot-pilot/data/engines" 2>&1 | head -2
    30	echo 'Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot'
    31	echo '(pilot.py check fails if it appears), and the pilot runs the user-installed claude through claude_capped.py. Nothing updates itself.'
    32	} > "$out" 2>&1
    33	cat "$out"
3:## plutil -lint 02-stack/launchd/*.plist
14:## plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist
29:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
43:	exit timeout = 60
45:	last exit code = 0
67:	properties = runatload | low priority i/o | inferred program
74:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
88:	exit timeout = 60
90:	last exit code = 0
110:	properties = runatload | low priority i/o | inferred program
117:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
131:	exit timeout = 60
133:	last exit code = 0
179:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
193:	exit timeout = 60
195:	last exit code = 0
217:	properties = runatload | low priority i/o | inferred program
224:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
238:	exit timeout = 60
240:	last exit code = 0
263:	properties = runatload | low priority i/o | inferred program
270:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
284:	exit timeout = 60
286:	last exit code = 0
309:	properties = runatload | low priority i/o | inferred program
316:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
330:	exit timeout = 60
332:	last exit code = 0
355:	properties = runatload | low priority i/o | inferred program
362:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
376:	exit timeout = 60
378:	last exit code = 0
401:	properties = runatload | low priority i/o | inferred program
408:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
422:	exit timeout = 60
424:	last exit code = 0
446:	properties = runatload | low priority i/o | inferred program

exec
/bin/zsh -lc "rg -n 'outbound|approval.held.outbound|canUseTool|updatedInput|subtitle.*slice|JSON.stringify.*slice|permission_request|tool_use_id|toolInput' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/claude* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/*approval* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/*permission*" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/claude*: No such file or directory (os error 2)
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/*permission*: No such file or directory (os error 2)
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.test.ts:3:import { OutboundRequestService } from "./outbound-requests.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:2:import type { ConnectorCall } from "../shared/outbound.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:70:export function outboundCard(outboundCalls: ConnectorCall[]): { app: string | null; calls: { app: string | null; label: string }[]; summary: string } {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:71:  const calls = outboundCalls.map((call) => {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:75:  const summary = outboundCalls.map((call, index) => {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:1:import type { ConnectorCall, OutboundPolicy } from "../shared/outbound.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:2:import { DEFAULT_OUTBOUND_POLICY } from "../shared/outbound.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:7:import type { OutboundRequestService } from "./outbound-requests.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:8:import { outboundCard } from "./outbound-requests.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:16:export type OutboundHoldBot = Pick<BotRecord, "id" | "name" | "color" | "outbound" | "avatarUrl" | "notifications">;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:21:  outboundRequests: OutboundRequestService;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:47:  const { store, outboundRequests, connectorThread, activeGroupTurnForBot, notify } = deps;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:52:    async hold({ bot: currentSender, threadId, tool: outboundTool, calls: outboundCalls, opaque, fullAccess, active }) {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:54:      if (!sendsWithoutAsking(currentSender.outbound, fullAccess, opaque)) {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:55:        const { app, calls, summary } = outboundCard(outboundCalls);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:57:        const held = outboundRequests.open({ botId: currentSender.id, threadId, tool: outboundTool, timeoutMs: holdMs });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:67:            tool: outboundTool,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:70:            outboundRequest: { tool: outboundTool, app, calls },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:75:          tool: outboundTool, summary, decision: "card-shown", source: "outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:84:        outboundRequests.forget(held.requestId);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:110:    beforeDispatch({ bot: fresh, threadId, tool: outboundTool, opaque, fullAccess, approved }) {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:111:      const rule = sendsWithoutAsking(fresh.outbound, fullAccess, opaque);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:113:        appendDecision(DATA_DIR, { threadId, botId: fresh.id, botName: fresh.name, tool: outboundTool, decision: "auto-approved", source: "outbound", rule });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:115:        throw new Error("The outbound policy changed. Ask for approval again before sending.");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:9:import { createOutboundHold, type OutboundHold, type OutboundHoldDeps } from "./outbound-hold.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:10:import { OutboundRequestService } from "./outbound-requests.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:26:  const dataDir = mkdtempSync(join(tmpdir(), "outbound-hold-"));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:54:  const outboundRequests = new OutboundRequestService();
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:58:    outboundRequests,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:65:  return { hold: createOutboundHold(deps), dataDir, appended, patches, activity, notified, outboundRequests, input };
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:68:const bot = (outbound: HoldBot["outbound"], notifications = true): HoldBot => ({ id: "b1", name: "Scout", color: "green", outbound, notifications });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:88:    expect(rows.every((row) => row.decision === "auto-approved" && row.source === "outbound" && row.rule === "allow")).toBe(true);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:93:    const held = setup(bot({ policy: "allow", dailyCap: 2 } as HoldBot["outbound"]));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:99:    const { hold, dataDir, appended, activity, notified, outboundRequests, input } = setup(bot({ policy: "ask" }));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:113:        heldCode: "approval.held.outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:114:        outboundRequest: { tool: "GMAIL_SEND_EMAIL", app: "Gmail" },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:122:    expect(outboundRequests.resolve({ threadId: "t1", requestId, behavior: "allow" })).toEqual({ claimed: true, state: "allowed" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:124:    expect(outboundRequests.pending("t1")).toEqual([]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:127:    expect(readDecisions(dataDir, 10)).toMatchObject([{ requestId, decision: "card-shown", source: "outbound", tool: "GMAIL_SEND_EMAIL" }]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:135:    muted.outboundRequests.resolve({ threadId: "t1", requestId: muted.appended[0].message.card!.requestId as string, behavior: "allow" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:143:    denied.outboundRequests.resolve({ threadId: "t1", requestId, behavior: "deny" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:158:    expect(() => hold.beforeDispatch({ ...input, fullAccess: false, approved: false })).toThrow(/outbound policy changed/);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:168:    expect(held.outboundRequests.pending("t1")).toEqual([]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:179:      asking.outboundRequests.resolve({ threadId: "t1", requestId: asking.appended[round].message.card!.requestId as string, behavior: "allow" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:202:    allowing.outboundRequests.resolve({ threadId: "t1", requestId: allowing.appended[0].message.card!.requestId as string, behavior: "deny" });

exec
/bin/zsh -lc "rg -n 'HG4|HG3|J1|K1|3.6|idle|quiet|idempotent' 01-plan/RUBRIC.md 01-plan/SPEC.md
rg -n 'register|add_parser|set_defaults|post|publish|upload' 03-pipelines/{plan,script,learn,aeo,digest,cut,gate,intel,measure,verify}/cli.py
nl -ba 03-pipelines/_lib/envsafe.py
nl -ba 03-pipelines/_lib/atomic.py
rg --files -g '*settings*' -g '*auth*' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server | head -35" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:27:| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
01-plan/RUBRIC.md:122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
01-plan/RUBRIC.md:145:| J Operations | 2 | J1 2 |
01-plan/RUBRIC.md:146:| K OpenMausBot pilot | 2 | K1 2 |
01-plan/RUBRIC.md:166:| J1, K1 | ops criteria | optional experiment |
01-plan/SPEC.md:61:| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
01-plan/SPEC.md:130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
01-plan/SPEC.md:228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
01-plan/SPEC.md:264:### 3.6 Schedules (Devin's Mac, local time)
01-plan/SPEC.md:279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
01-plan/SPEC.md:425:### 7.3 OpenMausBot pilot (K1)
rg: 03-pipelines/plan/cli.py: No such file or directory (os error 2)
rg: 03-pipelines/script/cli.py: No such file or directory (os error 2)
rg: 03-pipelines/learn/cli.py: No such file or directory (os error 2)
rg: 03-pipelines/cut/cli.py: No such file or directory (os error 2)
rg: 03-pipelines/measure/cli.py: No such file or directory (os error 2)
rg: 03-pipelines/verify/cli.py: No such file or directory (os error 2)
03-pipelines/intel/cli.py:13:def register(parser) -> None:
03-pipelines/intel/cli.py:16:    p = sub.add_parser("run", help="scan, score, harvest and write rows plus observations.jsonl")
03-pipelines/intel/cli.py:28:    p.set_defaults(func=cmd_run)
03-pipelines/intel/cli.py:30:    p = sub.add_parser("verify-planted", help="push a planted outlier and planted fakes through the real scan code")
03-pipelines/intel/cli.py:32:    p.set_defaults(func=cmd_planted)
03-pipelines/intel/cli.py:34:    p = sub.add_parser("stats", help="count live rows and check every row has a source URL and rights note")
03-pipelines/intel/cli.py:36:    p.set_defaults(func=cmd_stats)
03-pipelines/intel/cli.py:38:    p = sub.add_parser("outliers", help="print the top outliers from the last scan")
03-pipelines/intel/cli.py:40:    p.set_defaults(func=cmd_outliers)
03-pipelines/intel/cli.py:42:    p = sub.add_parser("watchlist", help="list or approve the creator watchlist (a person approves)")
03-pipelines/intel/cli.py:47:    p.set_defaults(func=cmd_watchlist)
03-pipelines/intel/cli.py:49:    p = sub.add_parser("inbox", help="file items from data/inbox.txt (creators, links, hooks, ideas)")
03-pipelines/intel/cli.py:52:    p.set_defaults(func=cmd_inbox)
03-pipelines/intel/cli.py:54:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/intel/cli.py:75:                      "uploads": res["uploads"], "notes": res["notes"]}, indent=1))
03-pipelines/intel/cli.py:104:    doc["outliers"]["distinct_posts"] = len({r["post_url"] for r in o})
03-pipelines/intel/cli.py:135:        print(f"{r['outlier_score']:>7}x {r['tier']:<11} {r['views']:>9,} v  {r['data'].get('creator', '?'):<22} {r['hook_text'][:70]}  {r['post_url']}")
03-pipelines/digest/cli.py:1:"""engine digest: build the weekly digest from intel rows and post the card to #agent-inbox. See PIPELINE.md."""
03-pipelines/digest/cli.py:8:SUMMARY = "build the weekly intel digest (markdown and html), rank ideas, post the card to #agent-inbox"
03-pipelines/digest/cli.py:11:def register(parser) -> None:
03-pipelines/digest/cli.py:14:    p = sub.add_parser("build", help="select, judge and write digest.md, digest.html, digest.json and the ranked ideas")
03-pipelines/digest/cli.py:21:    p.add_argument("--post", action="store_true", help="post the card to #agent-inbox after a clean build and record the receipt")
03-pipelines/digest/cli.py:22:    p.add_argument("--repost", action="store_true", help="post again even when a receipt exists for the same bytes")
03-pipelines/digest/cli.py:23:    p.set_defaults(func=cmd_build)
03-pipelines/digest/cli.py:25:    p = sub.add_parser("post", help="post the card for the digest already in the output folder")
03-pipelines/digest/cli.py:27:    p.add_argument("--repost", action="store_true")
03-pipelines/digest/cli.py:28:    p.set_defaults(func=cmd_post)
03-pipelines/digest/cli.py:30:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/digest/cli.py:49:    if args.post:
03-pipelines/digest/cli.py:51:            print("not posting: the digest does not meet its counts")
03-pipelines/digest/cli.py:53:            r = slack.post(d, cfg.out_dir, repost=args.repost, now=now)
03-pipelines/digest/cli.py:61:def cmd_post(args) -> int:
03-pipelines/digest/cli.py:65:    r = slack.post(d, out, repost=args.repost)
03-pipelines/digest/cli.py:66:    print(json.dumps({k: r.get(k) for k in ("ok", "ts", "channel", "posted_at", "skipped", "response")}, indent=1))
03-pipelines/aeo/cli.py:12:def register(parser) -> None:
03-pipelines/aeo/cli.py:15:    p = sub.add_parser("track", help="replay the 2026-11-19 baseline, or observe engines now")
03-pipelines/aeo/cli.py:31:    p.set_defaults(func=cmd_track)
03-pipelines/aeo/cli.py:33:    p = sub.add_parser("gaps", help="rank prompts by visibility gap and public evidence; pick pages (17 first)")
03-pipelines/aeo/cli.py:36:    p.set_defaults(func=cmd_gaps)
03-pipelines/aeo/cli.py:38:    p = sub.add_parser("build", help="build index.html and schema.jsonld for every page, plus the local preview site")
03-pipelines/aeo/cli.py:42:    p.set_defaults(func=cmd_build)
03-pipelines/aeo/cli.py:44:    p = sub.add_parser("lint", help="check pages: question headings, 40-60 word answers, JSON-LD, claims, banned words")
03-pipelines/aeo/cli.py:49:    p.set_defaults(func=cmd_lint)
03-pipelines/aeo/cli.py:51:    p = sub.add_parser("evidence-check", help="re-find every evidence quote in its stored snapshot and check the SHA-256")
03-pipelines/aeo/cli.py:53:    p.set_defaults(func=cmd_evidence)
03-pipelines/aeo/cli.py:55:    p = sub.add_parser("claim-check", help="second-model claim check (Sol), and merge a Jev check from a file")
03-pipelines/aeo/cli.py:62:    p.set_defaults(func=cmd_claims)
03-pipelines/aeo/cli.py:64:    p = sub.add_parser("preview-check", help="serve the local preview and run `npx aeo.js@latest check`")
03-pipelines/aeo/cli.py:68:    p.set_defaults(func=cmd_preview)
03-pipelines/aeo/cli.py:70:    p = sub.add_parser("site-fixes", help="write the site-wide fixes (llms.txt, RSS, sitemap lastmod, entity text) with real URLs")
03-pipelines/aeo/cli.py:72:    p.set_defaults(func=cmd_site_fixes)
03-pipelines/aeo/cli.py:74:    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
03-pipelines/gate/cli.py:1:"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
03-pipelines/gate/cli.py:8:SUMMARY = "approval gate: register a request, ingest Slack decisions, spend gate, no-publish scan, carrier test"
03-pipelines/gate/cli.py:24:# ---- register ----------------------------------------------------------------------------------
03-pipelines/gate/cli.py:25:def register_request(a) -> int:
03-pipelines/gate/cli.py:33:        _out({"registered": False, "error": str(exc)})
03-pipelines/gate/cli.py:35:    return _register_env(store, env, a)
03-pipelines/gate/cli.py:38:def _register_env(store, env: dict, a) -> int:
03-pipelines/gate/cli.py:41:    _row, new = ledger.register(store, env, rehearsal=a.rehearsal)
03-pipelines/gate/cli.py:42:    out = {"registered": True, "new": new, "digest": d, "short": E.short(d), "target_ref": env["target_ref"],
03-pipelines/gate/cli.py:44:    if a.post_card:
03-pipelines/gate/cli.py:48:        out.update(_post_card(store, env, d))
03-pipelines/gate/cli.py:58:def _post_card(store, env: dict, d: str) -> dict:
03-pipelines/gate/cli.py:70:    if p.returncode != 0 or not line.startswith("posted ts="):
03-pipelines/gate/cli.py:88:    for c in ledger.audit_rows(store, False, "card.posted"):
03-pipelines/gate/cli.py:130:        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
03-pipelines/gate/cli.py:132:    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:134:        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:169:def spend_register(a) -> int:
03-pipelines/gate/cli.py:176:        _out({"registered": False, "error": str(exc)})
03-pipelines/gate/cli.py:178:    return _register_env(store, env, a)
03-pipelines/gate/cli.py:194:def register(parser) -> None:
03-pipelines/gate/cli.py:202:    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
03-pipelines/gate/cli.py:206:    p.add_argument("--post-card", action="store_true", help="post the card to #agent-inbox and bind the thread")
03-pipelines/gate/cli.py:207:    p.set_defaults(func=register_request)
03-pipelines/gate/cli.py:209:    p = flags(sub.add_parser("spend-register", help="register a spend request that needs a person's approval"))
03-pipelines/gate/cli.py:214:    p.add_argument("--post-card", action="store_true")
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
03-pipelines/gate/cli.py:251:    p.add_argument("--post", action="store_true", help="post one probe card and one bot reply to #agent-inbox")
03-pipelines/gate/cli.py:254:    p.set_defaults(func=carrier_cmd)
03-pipelines/gate/cli.py:255:    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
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
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/thread-folder-settings.e2e.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/app-settings.e2e.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/provider-auth-sessions.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/local-vm-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-store.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-store.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/composio-auth-configs.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/room-context-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/connector-auth-config-hint.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/turn-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/live-config-auth.e2e.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/replay-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-discovery.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/testing/fake-oauth-server.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-auth.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/routes/image-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/routes/bot-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/routes/image-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/routes/app-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/routes/app-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/live-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-auth.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/provider-auth-stale.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/live-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/room-context-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/turn-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/replay-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-auth.e2e.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/cloud-send-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/provider-auth-sessions.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-discovery.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/browser/cdp/auth.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-auth-recovery.test.ts

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 03-pipelines -g cli.py
rg -n 'J1|K1|HG4|HG3' 01-plan/RUBRIC.md
sed -n '205,228p' 01-plan/WORKLIST.json
rg -n -A 19 '### 3.6' 01-plan/SPEC.md
nl -ba 03-pipelines/digest/cli.py | sed -n '1,60p'
nl -ba 03-pipelines/aeo/cli.py | sed -n '1,77p'
nl -ba 03-pipelines/cut/cli.py | sed -n '1,95p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/aeo/cli.py
03-pipelines/send/cli.py
03-pipelines/ops/cli.py
03-pipelines/judge/cli.py
03-pipelines/gate/cli.py
03-pipelines/links/cli.py
03-pipelines/audit/cli.py
03-pipelines/doctor/cli.py
03-pipelines/digest/cli.py
03-pipelines/handoff/cli.py
03-pipelines/stills/cli.py
03-pipelines/intel/cli.py
26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
27:| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
145:| J Operations | 2 | J1 2 |
146:| K OpenMausBot pilot | 2 | K1 2 |
166:| J1, K1 | ops criteria | optional experiment |
  {
    "id": "P12",
    "title": "Schedules, alerts and OpenMausBot sandbox pilot",
    "goal": "Write and install the nine launchd jobs `com.zs.zab.engine.*` with idempotent slot-date and watermark logic, catch-up after sleep, one-line failure alerts to #agent-alerts and no model call on a quiet scan. Then run the OpenMausBot sandbox pilot from the existing checkout at /Users/zero-suminc./projects/tools/third-party/OpenMausBot: Ask approval, sends Ask every time, analytics off, no Composio, tunnel, relay or Cloud, engines claude and codex only, no ANTHROPIC_API_KEY, token caps, inert send target; capture the five receipts. If a check fails, close the pilot and name the failure honestly. The engine never depends on the pilot.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/ops/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/launchd/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/openmausbot/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-01/openmausbot/"
    ],
    "depends_on": ["P01", "P02"],
    "done_when": "`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.",
    "rubric_ids": ["J1", "K1", "HG4"],
    "tools_models": "Sonnet 5.5 builder; Haiku for log triage; launchd and plutil; zs-slack alerts and inbox; OpenMausBot (Apache-2.0, claude and codex engines only; install only from milind-soni/OpenMausBot or npm openmausbot); Sol review of the pilot configuration; Astra reads the receipts"
  },
  {
    "id": "P13",
    "title": "Verifier, review index and independent audit",
    "goal": "Write the check code for every rubric row and hard gate, `engine verify` and `engine verify --run acceptance-01 --all` (score.json, scorecard.md; starts from empty outputs; nonzero on failure), the nightly verify command, the decisions log of human records, and the offline review index linking every example output by relative path and SHA-256. Then run the escalation order: Sol reviews every check (CODE gate), Astra scores the evidence independently, and if the first review is not clean run the parallel four-reviewer audit once. Also record the open items that wait on a person.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/checks/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/verify/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/findings.jsonl",
264:### 3.6 Schedules (Devin's Mac, local time)
265-
266-| Label | When | Does |
267-|---|---|---|
268-| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
269-| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
270-| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
271-| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
272-| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
273-| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
274-| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
275-| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
276-| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
277-| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |
278-
279-Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
280-
281----
282-
283-## 4. Approvals, isolation and recovery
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
     1	"""engine aeo: AEO tracker, gap picker, answer pages, lint, evidence and claim checks (P09). See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "track AI answer visibility, pick gaps, build answer pages with evidence, lint them and check claims"
    10	
    11	
    12	def register(parser) -> None:
    13	    sub = parser.add_subparsers(dest="aeo_cmd", metavar="<command>")
    14	
    15	    p = sub.add_parser("track", help="replay the 2026-11-19 baseline, or observe engines now")
    16	    p.add_argument("--replay-baseline", action="store_true",
    17	                   help="re-score the raw baseline captures; must reproduce 5/16 9/20 (Google AI Mode) and 0/16 2/20 (Perplexity)")
    18	    p.add_argument("--drop", action="append", default=[], metavar="ENGINE",
    19	                   help="replay without this engine (shows that a missing engine stays missing)")
    20	    p.add_argument("--engines", default="chatgpt,claude,gemini,google_ai_mode",
    21	                   help="live run: comma list of chatgpt,claude,gemini,google_ai_mode,perplexity")
    22	    p.add_argument("--ui", action="append", default=[], metavar="ENGINE=FILE",
    23	                   help="browser capture (raw JSON like the baseline) for a UI engine; without one the engine is recorded missing")
    24	    p.add_argument("--prompts", help="comma list of prompt ids (default all 20)")
    25	    p.add_argument("--workers", type=int, default=4)
    26	    p.add_argument("--record", action="store_true", help="append rows to the aeo_checks table (idempotent)")
    27	    p.add_argument("--rehearsal", action="store_true", help="record to the rehearsal store only")
    28	    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/aeo)")
    29	    p.add_argument("--now", help="ISO time to stamp the run (default: the clock)")
    30	    p.add_argument("--run-id", help="stable id for the live run (default: from the time)")
    31	    p.set_defaults(func=cmd_track)
    32	
    33	    p = sub.add_parser("gaps", help="rank prompts by visibility gap and public evidence; pick pages (17 first)")
    34	    p.add_argument("--out", help="folder for gaps.json")
    35	    p.add_argument("--count", type=int, default=3)
    36	    p.set_defaults(func=cmd_gaps)
    37	
    38	    p = sub.add_parser("build", help="build index.html and schema.jsonld for every page, plus the local preview site")
    39	    p.add_argument("--out", help="aeo output folder")
    40	    p.add_argument("--preview-origin", default="http://aeo-preview.example:8099",
    41	                   help="origin written into the local preview files (aeo.js refuses loopback names, so preview-check maps this name to 127.0.0.1)")
    42	    p.set_defaults(func=cmd_build)
    43	
    44	    p = sub.add_parser("lint", help="check pages: question headings, 40-60 word answers, JSON-LD, claims, banned words")
    45	    p.add_argument("pages", nargs="*", help="page folders (default: every page under the output folder)")
    46	    p.add_argument("--out", help="aeo output folder")
    47	    p.add_argument("--require-tick", action="store_true", help="also fail while a person's tick is missing")
    48	    p.add_argument("--json", action="store_true")
    49	    p.set_defaults(func=cmd_lint)
    50	
    51	    p = sub.add_parser("evidence-check", help="re-find every evidence quote in its stored snapshot and check the SHA-256")
    52	    p.add_argument("--out", help="aeo output folder")
    53	    p.set_defaults(func=cmd_evidence)
    54	
    55	    p = sub.add_parser("claim-check", help="second-model claim check (Sol), and merge a Jev check from a file")
    56	    p.add_argument("--out", help="aeo output folder")
    57	    p.add_argument("--sol", action="store_true", help="run GPT-6.1 Sol through codex exec")
    58	    p.add_argument("--jev-file", help="merge Jev verdicts (JSON written from the jev_evaluate calls)")
    59	    p.add_argument("--write-jev-requests", action="store_true", help="write the Jev request file (claims with no answer yet) and stop")
    60	    p.add_argument("--ingest-jev", help="raw Jev answers {slug: {claim_id: p}}; saved into --jev-file by claim fingerprint, then stop")
    61	    p.add_argument("--rehearsal", action="store_true")
    62	    p.set_defaults(func=cmd_claims)
    63	
    64	    p = sub.add_parser("preview-check", help="serve the local preview and run `npx aeo.js@latest check`")
    65	    p.add_argument("--out", help="aeo output folder")
    66	    p.add_argument("--port", type=int, default=8099)
    67	    p.add_argument("--min-score", type=int, default=90)
    68	    p.set_defaults(func=cmd_preview)
    69	
    70	    p = sub.add_parser("site-fixes", help="write the site-wide fixes (llms.txt, RSS, sitemap lastmod, entity text) with real URLs")
    71	    p.add_argument("--out", help="aeo output folder")
    72	    p.set_defaults(func=cmd_site_fixes)
    73	
    74	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    75	
    76	
    77	def _root() -> Path:
nl: 03-pipelines/cut/cli.py: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server | rg 'claude-agent|claude.*engine|driver.*claude|outbound|permission|analytics|mcp.*tool' | head -65
rg -n 'approval.held.outbound|include-partial-messages|readClaudeAuthSettings|updatedInput' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server | head -100
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts | sed -n '1,125p'
rg -n 'posthog|opt.?out|localStorage' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/docs/analytics.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 38ms:
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-schema.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-images.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-images.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-schema.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-warm-summary.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-auth-recovery.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-endpoint-folder.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-endpoint-folder.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-auth-recovery.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-auth.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/agents-claude-defer.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-catalog.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-limits.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm-box.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/chat-mcp-tools.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-own-memory.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-login-auth.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-background.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-bedrock-aws.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-billing.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-unusable-tools.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-tool-search.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-accounts.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-billing.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-bot-settings.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-tool-search.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-project-mcp.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/agents-claude-defer.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/chat-mcp-tools.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-spawn-contract.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-elicitation.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-live-reply.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/permission-command.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-model-extras.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/permission-command.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-model-access.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-auth-status.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-elicitation.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-bedrock-aws.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-box.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-warm-summary.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-model-access.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-login-auth.test.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-bot-settings.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-cost-history.ts
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.ts:39:const BARE_FLAGS = new Set(["--verbose", "--include-partial-messages", "--replay-user-messages"]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-billing.ts:21: * a field it leaves null keeping its start value (stream-json with --include-partial-messages, 2.1.303). The assistant
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.test.ts:27:      "-p", "--output-format", "stream-json", "--input-format", "stream-json", "--verbose", "--include-partial-messages",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/model-providers-docs.test.ts:11:import { readClaudeAuthSettings, readClaudeModelCatalog } from "./drivers/claude.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/model-providers-docs.test.ts:62:    expect(readClaudeAuthSettings({ HOME: home }).env).toEqual({
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/model-providers-docs.test.ts:85:    const carried = Object.keys(readClaudeAuthSettings({ HOME: home }).env ?? {});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/model-providers-docs.test.ts:100:    expect(readClaudeAuthSettings({ HOME: home }, { ANTHROPIC_API_KEY: "connections-fake-key" })).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/model-providers-docs.test.ts:114:    expect(readClaudeAuthSettings({ HOME: home }, entry.environment)).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/tool-progress.test.ts:5:/** Claude Code's stream-json frames (2.1.306, --include-partial-messages) for one model message, as the CLI prints
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.test.ts:27:      "-p", "--output-format", "stream-json", "--input-format", "stream-json", "--verbose", "--include-partial-messages",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-billing.ts:21: * a field it leaves null keeping its start value (stream-json with --include-partial-messages, 2.1.303). The assistant
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/tool-progress.test.ts:5:/** Claude Code's stream-json frames (2.1.306, --include-partial-messages) for one model message, as the CLI prints
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-keepwarm.ts:39:const BARE_FLAGS = new Set(["--verbose", "--include-partial-messages", "--replay-user-messages"]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:159:export function readClaudeAuthSettings(
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1029:        "--include-partial-messages",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1163:        ? readClaudeAuthSettings(env, input.environment) : {};
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:25:  readClaudeAuthSettings,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:2066:    expect(readClaudeAuthSettings({ HOME: scratch, CLAUDE_CONFIG_DIR: join(scratch, "other-account") })).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:2068:    expect(readClaudeAuthSettings({ CLAUDE_CONFIG_DIR: account })).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/tool-progress.ts:2:// call's input as it is generated (stream-json with --include-partial-messages); Codex streams an apply_patch as
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/tool-progress.ts:2:// call's input as it is generated (stream-json with --include-partial-messages); Codex streams an apply_patch as
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:25:  readClaudeAuthSettings,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:2066:    expect(readClaudeAuthSettings({ HOME: scratch, CLAUDE_CONFIG_DIR: join(scratch, "other-account") })).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.test.ts:2068:    expect(readClaudeAuthSettings({ CLAUDE_CONFIG_DIR: account })).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:159:export function readClaudeAuthSettings(
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1029:        "--include-partial-messages",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1163:        ? readClaudeAuthSettings(env, input.environment) : {};
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:176:      updatedInput: { ...QUESTION, answers: { "Which framework should we use?": "React" } },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:205:    expect(resultJson(res).updatedInput.answers).toEqual({
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:220:      behavior: "allow", updatedInput: { ...input, answers: { "Which framework?": "React", "Which features?": pasted } },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:237:    expect(resultJson(await waitFor(2)).updatedInput.answers).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:252:    expect(resultJson(await waitFor(2)).updatedInput.answers).toEqual({});
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:303:    expect(resultJson(res).updatedInput.answers).toEqual({ "Which framework?": "React" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:326:      updatedInput: { command: "git status" },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.test.ts:343:    const updated = resultJson(res).updatedInput.content as string;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:113:        heldCode: "approval.held.outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.ts:26:  updatedInput: object;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.ts:150:  return JSON.stringify({ behavior: "allow", updatedInput: { ...asRecord(input), answers } });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.ts:233:        const result: AllowPermissionResult = { behavior: "allow", updatedInput: args.input ?? {} };
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:137:  "approval.held.outbound": "This sends something on your behalf, so it asks you first.",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:152:  if (context.source === "outbound-guard") return "approval.held.outbound";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/testing/fake-claude-cli.ts:84://     input_json_delta frames (2.1.306 with --include-partial-messages) before its tool_use, runs it and replies.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/testing/fake-claude-cli.ts:820:/** The scripted calls in order, each streamed as 2.1.306 does with --include-partial-messages and each held one running
     1	import { randomUUID } from "node:crypto";
     2	import type { ConnectorCall } from "../shared/outbound.ts";
     3	import { describeTool } from "./activity.ts";
     4	
     5	export type OutboundAnswer = "allow" | "deny" | "timeout";
     6	
     7	interface Held {
     8	  botId: string;
     9	  threadId: string;
    10	  tool: string;
    11	  settle: (answer: OutboundAnswer) => void;
    12	  answered?: OutboundAnswer;
    13	  timer: ReturnType<typeof setTimeout>;
    14	}
    15	
    16	export type OutboundResolution =
    17	  | { claimed: false }
    18	  | { claimed: true; state: "allowed" | "denied" }
    19	  | { claimed: true; state: "already_settled"; behavior: OutboundAnswer };
    20	
    21	export class OutboundRequestService {
    22	  private held = new Map<string, Held>();
    23	
    24	  open(input: { botId: string; threadId: string; tool: string; timeoutMs: number }): {
    25	    requestId: string;
    26	    answer: Promise<OutboundAnswer>;
    27	  } {
    28	    const requestId = randomUUID();
    29	    let settle!: (answer: OutboundAnswer) => void;
    30	    const answer = new Promise<OutboundAnswer>((resolve) => {
    31	      settle = resolve;
    32	    });
    33	    const timer = setTimeout(() => this.settle(requestId, "timeout"), input.timeoutMs);
    34	    timer.unref?.();
    35	    this.held.set(requestId, { botId: input.botId, threadId: input.threadId, tool: input.tool, settle, timer });
    36	    return { requestId, answer };
    37	  }
    38	
    39	  private settle(requestId: string, answer: OutboundAnswer): void {
    40	    const entry = this.held.get(requestId);
    41	    if (!entry || entry.answered) return;
    42	    entry.answered = answer;
    43	    clearTimeout(entry.timer);
    44	    entry.settle(answer);
    45	  }
    46	
    47	  resolve(input: { threadId: string; requestId: string; behavior: "allow" | "deny" | "answer" }): OutboundResolution {
    48	    const entry = this.held.get(input.requestId);
    49	    if (!entry || entry.threadId !== input.threadId) return { claimed: false };
    50	    if (entry.answered) return { claimed: true, state: "already_settled", behavior: entry.answered };
    51	    const answer: OutboundAnswer = input.behavior === "allow" ? "allow" : "deny";
    52	    this.settle(input.requestId, answer);
    53	    return { claimed: true, state: answer === "allow" ? "allowed" : "denied" };
    54	  }
    55	
    56	  pending(threadId: string): string[] {
    57	    return [...this.held.entries()]
    58	      .filter(([, entry]) => entry.threadId === threadId && !entry.answered)
    59	      .map(([requestId]) => requestId);
    60	  }
    61	
    62	  forget(requestId: string): void {
    63	    const entry = this.held.get(requestId);
    64	    if (entry) clearTimeout(entry.timer);
    65	    this.held.delete(requestId);
    66	  }
    67	}
    68	
    69	/** What a "Send on your behalf?" card shows: each app action and its arguments, cut at 400 characters. */
    70	export function outboundCard(outboundCalls: ConnectorCall[]): { app: string | null; calls: { app: string | null; label: string }[]; summary: string } {
    71	  const calls = outboundCalls.map((call) => {
    72	    const { app, label } = describeTool(call.slug);
    73	    return { app, label };
    74	  });
    75	  const summary = outboundCalls.map((call, index) => {
    76	    const described = calls[index];
    77	    const argsText = call.arguments === undefined ? "" : JSON.stringify(call.arguments);
    78	    return `${described.app ? `${described.app} · ` : ""}${described.label}${argsText ? `\n${argsText.slice(0, 400)}${argsText.length > 400 ? "… [arguments truncated]" : ""}` : ""}`;
    79	  }).join("\n\n");
    80	  return { app: calls[0]?.app ?? null, calls, summary };
    81	}
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:2:// posthog-js loads on demand: a static import would put ~240 kB into the startup bundle.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:3:import type { CaptureResult, PostHog } from "posthog-js";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:9:// Read before init(): an opted-out install must never call posthog.init(), so no request leaves the machine.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:10:const OPT_OUT_KEY = "omb-analytics-opt-out";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:18:// Outranks storage, so a rejected write cannot lose an opt-out.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:26:    return localStorage.getItem(OPT_OUT_KEY) !== "1";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:32:export type OptAction = "init" | "opt-in" | "opt-out" | "none";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:34:  if (!enabled) return running ? "opt-out" : "none";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:42:    localStorage.setItem(OPT_OUT_KEY, enabled ? "0" : "1");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:47:    case "opt-out":
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:48:      client?.opt_out_capturing();
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:65:    if (localStorage.getItem(OPT_OUT_KEY) !== "1") return;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:75:  loading ??= import("posthog-js")
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:76:    .then(({ default: posthog }) => start(posthog))
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:86:function start(posthog: PostHog) {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:91:  posthog.init(TOKEN, {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:92:    api_host: "https://us.i.posthog.com",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:96:    persistence: "localStorage",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:103:    // Security: posthog-js 1.415 posts /flags on load and every 5 minutes, even after opt_out_capturing(), with the stored
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:107:  // Security: posthog-js 1.415 stores the first page's URL and referrer under these keys while save_referrer or
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:109:  for (const key of ["$initial_person_info", "$initial_referrer_info", "$initial_campaign_params"]) posthog.unregister(key);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:110:  // opt_out_capturing() persists in PostHog's own storage, so a later opt-in would boot opted out.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:111:  if (posthog.has_opted_out_capturing()) posthog.opt_in_capturing({ captureEventName: false });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:112:  client = posthog;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:113:  posthog.register({ app_version: appVersion(), surface: analyticsSurface() });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:115:  if (!localStorage.getItem("omb-installed")) {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:116:    localStorage.setItem("omb-installed", new Date().toISOString());
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:117:    posthog.capture("app_first_open", { platform });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:119:  posthog.capture("app_opened", { platform });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:121:  for (const call of pending.splice(0)) call(posthog);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:141:    if (localStorage.getItem(ACTIVE_DAY_KEY) === day) return false;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:145:    localStorage.setItem(ACTIVE_DAY_KEY, day);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:165:// Security: posthog-js 1.415 adds the page's address to every event and person update: URL, host, path, referrer and
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:206:  return Boolean(localStorage.getItem(GATE_KEY));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:209:  localStorage.setItem(GATE_KEY, status);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:3:// The real posthog-js behind a recording network stub. One flow: posthog-js is a single instance per process.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:8:const STORED = `ph_${TOKEN}_posthog`;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:51:// posthog-js reads these when its module loads, so they are in place before analytics.ts imports it.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:67:vi.stubGlobal("localStorage", memoryStorage({
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:77:// PostHog's CDN config for this project, as posthog-js would have loaded it.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:109:    // posthog-js gzips each batch with the platform's CompressionStream, which finishes on the real clock, not the fake
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:119:    expect(urls.map(({ origin, pathname }) => `${origin}${pathname}`).filter((url) => url !== "https://us.i.posthog.com/i/v0/e/")).toEqual([]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.wire.test.ts:124:    const stored = JSON.parse(localStorage.getItem(STORED) ?? "{}") as Record<string, unknown>;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/docs/analytics.md:3:MausBot can send anonymous product analytics to PostHog (US cloud, `us.i.posthog.com`), so its maintainers can see
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/docs/analytics.md:9:- `posthog-js` loads only while the switch is on. With the switch off, the library is never downloaded and nothing is
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/docs/analytics.md:55:| App | The 24 apps Connected apps lists by default: `slack`, `github`, `gmail`, `googlecalendar`, `googlesheets`, `googledocs`, `googledrive`, `notion`, `linear`, `sentry`, `posthog`, `discord`, `twitter`, `reddit`, `zapier`, `hubspot`, `salesforce`, `jira`, `asana`, `trello`, `dropbox`, `airtable`, `figma`, `stripe`. Every other app is `other`. |
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:6:// `loads` counts evaluations of posthog-js (an opted-out session must leave it at 0); `calls` is what would reach PostHog.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:36:          opt_out_capturing: () => {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:38:            ph.calls.push("opt_out_capturing");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:53:vi.mock("posthog-js", () => ph.module());
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:55:// The suite runs on the node environment, which has no localStorage.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:62:vi.stubGlobal("localStorage", baseStorage);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:78:afterEach(() => vi.stubGlobal("localStorage", baseStorage));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:80:// resetModules keeps the mocked posthog-js cached, so it is registered again and `loads` counts this graph only.
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:83:  vi.doMock("posthog-js", () => ph.module());
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:99:    expect(optAction(false, true)).toBe("opt-out");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:125:  it("holds an opt-out for the session even when the write is rejected", async () => {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:127:    vi.stubGlobal("localStorage", {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:142:    vi.stubGlobal("localStorage", {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:157:    store.set("omb-analytics-opt-out", "1");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:171:  it("leaves posthog-js out of the startup bundle until initAnalytics runs", async () => {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:185:    try { expect(fresh.analyticsSurface()).toBe("local"); } finally { vi.unstubAllGlobals(); vi.stubGlobal("localStorage", baseStorage); }
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:213:    expect(ph.calls.filter((call) => call.startsWith("opt_"))).toEqual(["opt_in_capturing", "opt_out_capturing", "opt_in_capturing"]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:303:    expect(ph.calls).toEqual([...OPENED, "opt_out_capturing"]);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:378:    vi.stubGlobal("localStorage", baseStorage);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:453:    store.set("omb-analytics-opt-out", "1");
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.test.ts:480:    vi.stubGlobal("localStorage", {

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/permission-proxy.ts | sed -n '155,275p'
rg -n 'substring|slice\\(|outbound|permission|input:' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | tail -55
rg -n 'hold\\(|outboundCalls|beforeDispatch|outboundRequests|subtitle:.*slice|JSON.stringify\\(.*slice' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/{runtime*,agents*,mcp*}.ts | head -65" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   155	    name: "approve",
   156	    description: "Ask the OpenMausBot user whether a tool use is allowed",
   157	    inputSchema: {
   158	      type: "object",
   159	      properties: {
   160	        tool_name: { type: "string" },
   161	        input: { type: "object" },
   162	        tool_use_id: { type: "string" },
   163	      },
   164	      required: ["tool_name", "input"],
   165	    },
   166	  },
   167	  {
   168	    name: "ask_user",
   169	    description:
   170	      "Ask the human who owns this bot a question and wait for their answer. Use whenever you need a decision, a preference, missing information, or sign-off before doing something consequential — do not guess on things the owner would want to decide. Returns their answer as text.",
   171	    inputSchema: {
   172	      type: "object",
   173	      properties: {
   174	        question: { type: "string", description: "The question, with enough context to answer at a glance" },
   175	        choices: {
   176	          type: "array",
   177	          items: { type: "string" },
   178	          description: "Optional 2-5 suggested answers, shown as one-tap buttons",
   179	        },
   180	        multiSelect: {
   181	          type: "boolean",
   182	          description: "Set true when the person may pick more than one of the choices. Their picks come back joined with commas.",
   183	        },
   184	      },
   185	      required: ["question"],
   186	    },
   187	  },
   188	];
   189	
   190	async function handle(msg: any) {
   191	  if (msg.method === "initialize") {
   192	    return send({
   193	      jsonrpc: "2.0",
   194	      id: msg.id,
   195	      result: {
   196	        protocolVersion: msg.params?.protocolVersion ?? "2024-11-05",
   197	        capabilities: { tools: {} },
   198	        serverInfo: { name: "openmausbot-permissions", version: "1" },
   199	      },
   200	    });
   201	  }
   202	  // approve is the CLI's private permission callback, not an execution grant.
   203	  if (msg.method === "tools/list") return send({ jsonrpc: "2.0", id: msg.id, result: { tools: TOOLS.filter((tool) => tool.name === "approve" || allowQuestion) } });
   204	  if (msg.method === "tools/call") {
   205	    const name = msg.params?.name;
   206	    const args = msg.params?.arguments ?? {};
   207	    const reply = (text: string, isError = false) => send({ jsonrpc: "2.0", id: msg.id, result: { content: [{ type: "text", text }], ...(isError ? { isError } : {}) } });
   208	    if (name === "ask_user" && !allowQuestion) return reply("OpenMausBot: this question tool is excluded by the bot's tool selection.");
   209	    if (name === "approve" && args.tool_name === ASK_USER_QUESTION) {
   210	      return reply(await answerNativeQuestions(args.input));
   211	    }
   212	    const askId = randomUUID();
   213	    const isQuestion = name === "ask_user";
   214	    const picksSeveral = isQuestion ? multiSelectQuestion(args) : null;
   215	    // Hand the CLI's own suggested rules back as updatedPermissions, so claude stops asking at its own layer.
   216	    const suggestions = Array.isArray(args.permission_suggestions)
   217	      ? args.permission_suggestions
   218	      : Array.isArray(args.suggestions)
   219	        ? args.suggestions
   220	        : null;
   221	    const answer = await askBroker(
   222	      isQuestion
   223	        ? { t: "ask", id: askId, kind: "question", tool: "ask_user", input: { question: args.question, choices: args.choices, ...(picksSeveral ? { questions: picksSeveral } : {}) } }
   224	        : { t: "ask", id: askId, tool: args.tool_name, input: args.input },
   225	      isQuestion ? "question" : "permission",
   226	    );
   227	    let text = answer.message || "No answer was given — use your best judgment.";
   228	    if (picksSeveral && answer.source === "user" && typeof answer.message === "string") {
   229	      text = questionAnswersByQuestion(answer.message, picksSeveral)[picksSeveral[0]!.question] ?? text;
   230	    }
   231	    if (!isQuestion) {
   232	      if (answer.behavior === "allow") {
   233	        const result: AllowPermissionResult = { behavior: "allow", updatedInput: args.input ?? {} };
   234	        if (answer.always && suggestions) result.updatedPermissions = suggestions;
   235	        text = JSON.stringify(result);
   236	      } else {
   237	        text = JSON.stringify({ behavior: "deny", message: (answer.message || "Denied from OpenMausBot") + (answer.source === "user" ? REFUSED_NEXT_STEP : "") });
   238	      }
   239	    }
   240	    return reply(text, isQuestion && answer.behavior === "deny");
   241	  }
   242	  if (String(msg.method ?? "").startsWith("notifications/")) return;
   243	  if (msg.id != null) {
   244	    send({ jsonrpc: "2.0", id: msg.id, error: { code: -32601, message: `method not found: ${msg.method}` } });
   245	  }
   246	}
   247	
   248	let inBuf = "";
   249	process.stdin.setEncoding("utf8");
   250	process.stdin.on("data", (chunk) => {
   251	  inBuf += chunk;
   252	  let nl;
   253	  while ((nl = inBuf.indexOf("\n")) !== -1) {
   254	    const line = inBuf.slice(0, nl);
   255	    inBuf = inBuf.slice(nl + 1);
   256	    if (!line.trim()) continue;
   257	    try {
   258	      void handle(JSON.parse(line));
   259	    } catch {
   260	    }
   261	  }
   262	});
   263	process.stdin.on("end", () => process.exit(0));
443:      .slice(0, 16);
476:        const line = buf.slice(0, nl);
477:        buf = buf.slice(nl + 1);
486:        const kind = msg.kind === "question" ? ("question" as const) : ("permission" as const);
488:          // Always answer: permission-proxy.ts resolves only on an answer, so a drop hangs the tool.
504:          console.error(`permission broker on ${boundPath}: duplicate ask id ${JSON.stringify(askId)} — denying`);
510:        const ask: Ask = { id: askId, kind, tool: msg.tool ?? "tool", input: msg.input ?? {}, at: Date.now() };
557:        console.error(`permission broker: ${opts.socketPaths[0]} is still held — bound fallback ${candidate}`);
562:        console.error(`permission broker error on ${candidate}: ${error.message}`);
570:      console.error(`permission broker unavailable on ${candidate}: ${outcome.message}`);
575:  if (!server) throw new Error("claude: permission broker could not bind a local socket");
626:  const mode = o.permissionMode;
628:    throw new Error(`claude: invalid permissionMode ${JSON.stringify(mode)}`);
643:    permissionMode: (mode as ClaudeConfig["permissionMode"]) ?? "acceptEdits",
689:  usage: { input: number; cacheRead: number; cacheWrite: number; output: number },
775:  async create(input: DriverCreateInput<ClaudeConfig>): Promise<ProviderInstance> {
848:      /** the mode `init` reports: the CLI accepts `--permission-mode auto` for any model but runs
854:        input: SendTurnInput;
1001:      const permissionMode = turn.approvalMode === undefined
1002:        ? config.permissionMode
1007:      if (controlsHost && permissionMode === "bypassPermissions" && turn.approvalMode !== "full") {
1030:        "--permission-mode", permissionMode,
1032:      if (turn.guestConfined && permissionMode !== "default") {
1141:      allowed.splice(0, allowed.length, ...allowed.filter((name) => Object.hasOwn(mcpServers, name.slice("mcp__".length).split("__")[0]!)));
1142:      // Full access keeps ask_user: native bypass skips permission prompts, not questions.
1144:      const socketPath = permissionSocketPath(threadId, botId);
1145:      if (permissionMode !== "bypassPermissions") {
1146:        args.push("--permission-prompt-tool", "mcp__ogb__approve");
1148:      const permissionEnv = { ...NODE_ENV_FLAG, ...(turn.toolScope !== undefined ? { OMB_PERMISSION_TOOL_SCOPE: JSON.stringify(turn.toolScope) } : {}) };
1149:      mcpServers.ogb = { command: process.execPath, args: [PERM_PROXY_PATH, socketPath], env: permissionEnv, alwaysLoad: true };
1181:      if (turn.guestConfined) own.permissions = GUEST_CLAUDE_PERMISSIONS;
1190:      const commandCwd = permissionLaunchCwd(cwd);
1214:        live.turn = { turnId, input: turn, retryAbort, settled: false, sawStreamDelta: false, awaitingInit: true, pendingSteers: new Set(), deferred: null, continuationGrace: null, continuationSilence: null };
1276:                permissionMode === "auto" && nativeMode !== null
1288:                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
1289:                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
1291:                allowSession: ask.kind === "permission" && !(controlsHost && typeof ask.tool === "string" && ask.tool.startsWith("mcp__computer")) ? true : undefined,
1315:            mcpServers.ogb = { command: process.execPath, args: [PERM_PROXY_PATH, broker.socketPath], env: permissionEnv, alwaysLoad: true };
1375:        turn: { turnId, input: turn, retryAbort, settled: false, sawStreamDelta: false, pendingSteers: new Set(), deferred: null, continuationGrace: null, continuationSilence: null },
1387:        usage?: { input: number; output: number; cachedInput?: number },
1464:              if (session.turn?.input.guestConfined && (o.permissionMode !== "default" || tools.some((tool) => typeof tool === "string" && GUEST_FORBIDDEN_TOOLS.has(tool)))) {
1476:              session.nativePermissionMode = typeof o.permissionMode === "string" ? o.permissionMode : null;
1560:                  input: toolDetailPreview(b.input),
1568:                input: (msg.usage.input_tokens || 0) + (msg.usage.cache_read_input_tokens || 0),
1622:              input: o.usage?.input_tokens || 0,
1644:                      input: (o.usage.input_tokens || 0) + (o.usage.cache_read_input_tokens || 0) + (o.usage.cache_creation_input_tokens || 0),
1689:          const line = buf.slice(0, nl);
1690:          buf = buf.slice(nl + 1);
1697:        if (session.stderr.length > 8192) session.stderr = session.stderr.slice(-8192);
1728:              message: `claude exited ${code} before result${session.stderr ? `: ${session.stderr.trim().slice(-300)}` : ""}`,
1733:          const { turnId, input: turn, retryAbort } = session.turn;
1738:          const message = `claude exited ${code} before result${session.stderr ? `: ${session.stderr.trim().slice(-300)}` : ""}`;
1965:          stderr = (stderr + chunk).slice(-8_192);
1982:                input: inputs.length ? inputs.reduce((sum, value) => sum + value, 0) : undefined,
1996:          else finish(new Error(stderr.trim() || stdout.trim().slice(0, 500) || `Claude review exited ${code}`));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/agents-turn.test.ts:32:const bearer = (turn: AgentsTurn) => createHash("sha256").update(JSON.stringify(turn)).digest("hex").slice(0, 48);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-schema-validator.ts:145:      : error.keyword === "enum" ? `: ${JSON.stringify(params.allowedValues).slice(0, 200)}` : "";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/runtime-roots.e2e.test.ts:419:      if (Date.now() >= end) throw new Error(`Fixture wait expired: ${JSON.stringify(value)}\n${output.slice(-3_000)}`);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:23:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:74:    expect(JSON.stringify(pauls.sketch), "every bot reaches Iris's folder here").toContain(JSON.stringify(kept).slice(1, -1));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:77:    expect(JSON.stringify(iriss.sketch), "Iris's turn starts it from its own folder").toContain(JSON.stringify(kept).slice(1, -1));
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-cards.e2e.test.ts:24:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-health.ts:42:  return createHash("sha256").update(JSON.stringify([server.command, server.args, Object.entries(server.env).sort(), files])).digest("hex").slice(0, 32);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-gate.ts:121:function hold(tool: string, text: string): HeldResult | undefined {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-gate.ts:183:  const held = textBlocks.length === 1 ? hold(tool, textBlocks[0]!.text) : undefined;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-sign-in-card.e2e.test.ts:26:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'approval.held.outbound|outbound-guard|toolDetailPreview\\(|ask\\.input|request\\.input' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server -g '*.ts' -g '"'!*.test.ts'"' | head -75
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | sed -n '1258,1301p'
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts | sed -n '21,32p;67,94p'
rg -n 'initAnalytics' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/src -g '"'!*.test.ts'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/muse-code.ts:166:  const input = toolDetailPreview(args ?? item.args);
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/pi.ts:653:              input: toolDetailPreview(evt.args),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/pi.ts:664:              output: toolDetailPreview(evt.result),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/codex.ts:1105:                input: toolDetailPreview(item.type === "commandExecution" ? { command: item.command, cwd: item.cwd } : item.type === "mcpToolCall" ? (runs ? item.arguments?.arguments ?? {} : item.arguments) : item.type === "fileChange" ? item.changes : item.query),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/codex.ts:1142:                output: toolDetailPreview(item.type === "commandExecution" ? { output: item.aggregatedOutput, exitCode: item.exitCode } : item.type === "mcpToolCall" ? item.error ?? item.result : item.type === "fileChange" ? item.changes : item.action),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/openai-chat.ts:546:    const preview = (value: unknown) => toolDetailPreview(JSON.parse(JSON.stringify(value, (_key, part) =>
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:354:  return ask.tool === ASK_USER_QUESTION_TOOL || ask.tool === ASK_USER_TOOL ? parseAskQuestions(ask.input) : null;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:360:  return askInputSummary(ask.input) ?? ask.tool ?? "tool";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1288:                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1289:                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1297:                choices: questions ? questionChoices(questions) : parseChoices(ask.input?.choices),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1560:                  input: toolDetailPreview(b.input),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1587:                emit({ ...base(threadId, currentTurnId()), type: "item.completed", itemType: "tool", itemId: b.tool_use_id, ok: !b.is_error, output: toolDetailPreview(b.content) });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/acp/session-reports.ts:127:      return { step: { title: line, input: toolDetailPreview(update.entries) } };
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/acp/tool-items.ts:23:    { type: "item.completed", itemType: "tool", itemId, ok: update.status !== "failed", output: toolDetailPreview(update.rawOutput ?? update.content) },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/acp/core.ts:874:                input: toolDetailPreview(u.rawInput),
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/index.ts:23:    Boolean(account) && !(account!.included && request && !relayAcceptsExtract(request.seam, request.fields, request.input))) ?? null;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/remote.ts:58:  const answered = await post(request, url, { [RELAY_SEAM_HEADER]: request.seam }, { seam: request.seam, fields: request.fields, input: request.input });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/remote.ts:90:  const text = JSON.stringify({ today: request.referenceDate, fields: request.fields, input: request.input.text ?? "" });
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/remote.ts:91:  const content = request.input.images?.length
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/remote.ts:92:    ? [{ type: "text", text }, ...request.input.images.map((image) => ({ type: "image_url", image_url: { url: `data:${image.mime};base64,${image.data}` } }))]
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:83:  | "outbound-guard"
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:113:  if (isOutboundTool(tool)) return { approve: null, source: "outbound-guard" };
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:137:  "approval.held.outbound": "This sends something on your behalf, so it asks you first.",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:152:  if (context.source === "outbound-guard") return "approval.held.outbound";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/workers-ai.ts:19:const images = (request: ExtractBackendRequest) => request.input.images?.length
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/workers-ai.ts:20:  ? { images: request.input.images.map((image) => ({ content_type: image.mime, base64: image.data })) }
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/workers-ai.ts:32:    state: request.input.text ?? "",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/extractor/workers-ai.ts:78:  const state = request.input.text ?? "";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/tool-summary.ts:5:export function toolDetailPreview(value: unknown): string | undefined {
  1258	      };
  1259	
  1260	      try {
  1261	        if (launchSystem) {
  1262	          systemPromptPath = join(mkdtempSync(join(tmpdir(), "omb-system-")), "prompt.txt");
  1263	          writeFileSync(systemPromptPath, launchSystem, { mode: 0o600 });
  1264	          args.push("--append-system-prompt-file", systemPromptPath);
  1265	        }
  1266	        if (socketPath) {
  1267	          const askTools = new Map<string, string | undefined>();
  1268	          broker = await createPermissionBroker({
  1269	            socketPaths: brokerSocketCandidates(threadId, botId),
  1270	            isActive: () => Boolean(sessions.get(threadId)?.turn),
  1271	            onAsk: (ask) => {
  1272	              const eventTurnId = sessions.get(threadId)?.turn?.turnId ?? turnId;
  1273	              askTools.set(ask.id, typeof ask.tool === "string" ? ask.tool : undefined);
  1274	              const nativeMode = sessions.get(threadId)?.nativePermissionMode ?? null;
  1275	              const nativeReview =
  1276	                permissionMode === "auto" && nativeMode !== null
  1277	                  ? nativeMode === "auto" ? "active" : "inactive"
  1278	                  : undefined;
  1279	              const questions = askQuestions(ask);
  1280	              emit({
  1281	                ...base(threadId, eventTurnId),
  1282	                type: "request.opened",
  1283	                requestId: ask.id,
  1284	                requestType: ask.kind,
  1285	                tool: ask.tool,
  1286	                summary: askSummary(ask),
  1287	                // The Bash command, for exact-command grants and for the safety floor.
  1288	                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
  1289	                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
  1290	                nativeReview,
  1291	                allowSession: ask.kind === "permission" && !(controlsHost && typeof ask.tool === "string" && ask.tool.startsWith("mcp__computer")) ? true : undefined,
  1292	                approvalScope:
  1293	                  typeof ask.tool === "string" && controlsHost && ask.tool.startsWith("mcp__computer")
  1294	                    ? "local-computer"
  1295	                    : undefined,
  1296	                questions: questions ?? undefined,
  1297	                choices: questions ? questionChoices(questions) : parseChoices(ask.input?.choices),
  1298	              });
  1299	            },
  1300	            onResolve: (resolved) => {
  1301	              const eventTurnId = sessions.get(threadId)?.turn?.turnId ?? turnId;
    21	export function analyticsEnabled(): boolean {
    22	  if (choice !== undefined) return choice;
    23	  const desktop = desktopSwitch()?.enabled();
    24	  if (typeof desktop === "boolean") return desktop;
    25	  try {
    26	    return localStorage.getItem(OPT_OUT_KEY) !== "1";
    27	  } catch {
    28	    return true;
    29	  }
    30	}
    31	
    32	export type OptAction = "init" | "opt-in" | "opt-out" | "none";
    67	    return;
    68	  }
    69	  void desktop.set(false).catch(() => {});
    70	}
    71	
    72	export function initAnalytics(): Promise<void> {
    73	  keepStoredOptOut();
    74	  if (client || !analyticsEnabled()) return Promise.resolve();
    75	  loading ??= import("posthog-js")
    76	    .then(({ default: posthog }) => start(posthog))
    77	    .catch(() => {
    78	      pending = [];
    79	    })
    80	    .finally(() => {
    81	      loading = undefined;
    82	    });
    83	  return loading;
    84	}
    85	
    86	function start(posthog: PostHog) {
    87	  if (!analyticsEnabled()) {
    88	    pending = [];
    89	    return;
    90	  }
    91	  posthog.init(TOKEN, {
    92	    api_host: "https://us.i.posthog.com",
    93	    autocapture: false, // never capture clicked-element text (conversation leak)
    94	    capture_pageview: false,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/App.tsx:16:import { initAnalytics } from "@/lib/analytics";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/App.tsx:482:    initAnalytics();
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:54:      void initAnalytics();
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:72:export function initAnalytics(): Promise<void> {

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'askInputSummary' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server -g '*.ts' -g '"'!*.test.ts'"'
rg -n 'outbound-guard|policy.*ask|allowSession|request.opened|subtitle.*summary' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/bot-turn*.ts /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/agent*.ts /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/*request*.ts | head -65
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-spawn-contract.ts | sed -n '1,145p'
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | sed -n '1153,1193p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:42:import { askInputSummary, commandSummary, toolDetailPreview } from "../tool-summary.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:360:  return askInputSummary(ask.input) ?? ask.tool ?? "tool";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:42:import { askInputSummary, commandSummary, toolDetailPreview } from "../tool-summary.ts";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:360:  return askInputSummary(ask.input) ?? ask.tool ?? "tool";
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/tool-summary.ts:65:export function askInputSummary(input: unknown): string | undefined {
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/bot-turn*.ts: No such file or directory (os error 2)
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/app-trigger-requests.ts:182:        subtitle: summary,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.ts:4:type RequestOpened = Extract<RuntimeEvent, { type: "request.opened" }>;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.ts:14:    subtitle: event.summary,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.ts:29:    allowSession: permission && event.allowSession && !event.requiresExplicitApproval && !guestDriven ? true : undefined,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/webhook-requests.ts:220:        subtitle: summary,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:5:type RequestOpened = Extract<RuntimeEvent, { type: "request.opened" }>;
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:8:  type: "request.opened", requestId: "request", requestType: "permission", tool: "Bash", summary: "ls memory",
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:17:    expect(runtimeRequestCardFields(event({ approvalScope: "local-computer", allowSession: true }), {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:22:      commandAllowlist: command, allowKey: "exact-tool", allowSession: true,
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:31:    expect(runtimeRequestCardFields(event({ allowSession: true, requiresExplicitApproval }), { ...context, guestDriven }).allowSession)
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:37:    expect(runtimeRequestCardFields(event({ requestType: "question", choices: ["Blue"], questions, origin: "output", allowSession: true }), {
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:41:      tool: undefined, allowSession: undefined, questionRequest: { version: 1, questions, origin: "output" },
/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/team-memory-requests.ts:56:          subtitle: summary,
     1	const isObject = (value: unknown): value is Record<string, unknown> =>
     2	  typeof value === "object" && value !== null && !Array.isArray(value);
     3	
     4	/** Which fields of a spawn-contract key changed between two turns, for the close line when a
     5	 * warm process is replaced. Names only, never values: a server's config carries credentials,
     6	 * and the two hashes already hide their inputs. */
     7	export function spawnContractDiff(previous: string, next: string): string[] {
     8	  let oldKey: unknown;
     9	  let newKey: unknown;
    10	  try {
    11	    oldKey = JSON.parse(previous);
    12	    newKey = JSON.parse(next);
    13	  } catch {
    14	    return [];
    15	  }
    16	  if (!isObject(oldKey) || !isObject(newKey)) return [];
    17	  const changed: string[] = [];
    18	  for (const field of new Set([...Object.keys(oldKey), ...Object.keys(newKey)])) {
    19	    const oldValue = oldKey[field];
    20	    const newValue = newKey[field];
    21	    if (JSON.stringify(oldValue) === JSON.stringify(newValue)) continue;
    22	    if (field === "mcpServers" && isObject(oldValue) && isObject(newValue)) {
    23	      for (const name of Object.keys(oldValue)) {
    24	        if (!Object.hasOwn(newValue, name)) changed.push(`mcpServers:-${name}`);
    25	        else if (JSON.stringify(oldValue[name]) !== JSON.stringify(newValue[name])) changed.push(`mcpServers:~${name}`);
    26	      }
    27	      for (const name of Object.keys(newValue)) {
    28	        if (!Object.hasOwn(oldValue, name)) changed.push(`mcpServers:+${name}`);
    29	      }
    30	    } else {
    31	      changed.push(field);
    32	    }
    33	  }
    34	  return changed;
    35	}
  1153	      const env = withEndpointFolder(environment(config.endpointModels ? undefined : turnModel), config, () => retryState.delete(threadId)); env.PATH = turnEnvironment.PATH; // launch the copy this turn checked, not one a newer PATH finds
  1154	      // The MCP config carries credentials and argv is readable via `ps`: a 0600 file, removed at settle.
  1155	      let mcpConfigPath: string | null = null;
  1156	      if (Object.keys(mcpServers).length) {
  1157	        mcpConfigPath = join(mkdtempSync(join(tmpdir(), "omb-mcp-")), "mcp.json");
  1158	        args.push("--mcp-config", mcpConfigPath);
  1159	        args.push("--allowedTools", allowed.join(","));
  1160	      }
  1161	
  1162	      const authSettings = isolated && !injected.injected
  1163	        ? readClaudeAuthSettings(env, input.environment) : {};
  1164	      // The hook helper reads its bearer from a per-thread file refreshed every turn, so a
  1165	      // long-lived CLI process never presents a stale token.
  1166	      const hooks = turn.integrations?.hooks;
  1167	      const hookTokenPath = hooks ? hookTokenFile(threadId, botId) : null;
  1168	      if (hooks && hookTokenPath) {
  1169	        mkdirSync(dirname(hookTokenPath), { recursive: true, mode: 0o700 });
  1170	        writeFileAtomicIfChanged(hookTokenPath, hooks.token, { mode: 0o600, durable: false });
  1171	        env.OMB_HOOK_URL = hooks.url;
  1172	        env.OMB_HOOK_TOKEN_FILE = hookTokenPath;
  1173	        // in the packaged app process.execPath is Electron — run the helper as node
  1174	        if (process.versions.electron) env.ELECTRON_RUN_AS_NODE = "1";
  1175	      }
  1176	      // Every MCP server without alwaysLoad loads on demand behind ToolSearch (claude-tool-search.ts).
  1177	      const own: Record<string, unknown> = { ...authSettings, env: { ...authSettings.env, ENABLE_TOOL_SEARCH: toolSearch, ...(isolated ? CLAUDE_OWN_MEMORY_OFF : {}) } };
  1178	      // Project-only settings still find the personal memory via ancestors when the bot lives under HOME.
  1179	      if (isolated) own.claudeMdExcludes = [join(homedir(), ".claude", "CLAUDE.md")];
  1180	      if (hooks) own.hooks = claudeHookSettings(HOOK_HELPER_PATH);
  1181	      if (turn.guestConfined) own.permissions = GUEST_CLAUDE_PERMISSIONS;
  1182	      // Approvals and browser credentials expire at the turn boundary; native background workers and cron jobs must not outlive it.
  1183	      env.CLAUDE_CODE_DISABLE_BACKGROUND_TASKS = env.CLAUDE_CODE_DISABLE_CRON = "1";
  1184	      // Never for a guest: --restricted leaves project settings out, and a hook is a command. The MCP output limit comes after, so one the bot set there is kept.
  1185	      const botSettings = turn.guestConfined ? {} : botSettingsFor(turn.botSettingsFile, cwd, env); limitUngatedOutput(env, mcpServers, botOwned, turn.integrations?.customResultBudgets, (botSettings.env as Record<string, unknown> | undefined)?.MAX_MCP_OUTPUT_TOKENS ?? (turn.guestConfined ? undefined : folderSettingsEnv(cwd, "MAX_MCP_OUTPUT_TOKENS", projectSettingsOnly)));
  1186	      const settings = withBotSettings(botSettings, own);
  1187	      const authSettingsPath = mcpConfigPath && Object.keys(settings).length
  1188	        ? join(dirname(mcpConfigPath), "auth-settings.json") : null;
  1189	      if (authSettingsPath) args.push("--settings", authSettingsPath);
  1190	      const commandCwd = permissionLaunchCwd(cwd);
  1191	      const privateFileFlags = new Set(["--mcp-config", "--settings"]);
  1192	      const keyArgs = args.filter((a, i) => !privateFileFlags.has(a) && !privateFileFlags.has(args[i - 1] ?? ""));
  1193	      const argsKey = JSON.stringify({

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/tool-summary.ts | sed -n '1,100p'
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts | sed -n '89,128p'
rg -n 'outbound|allowSession|heldCode|runtimeRequestCardFields' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/{manager,requests,request-policy,bot-manager}.ts
nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.ts | sed -n '1,70p'
rg -n 'tools.*deny|deniedTools|toolScope|exclude' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | head -25" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	// Redacted before it is cut: a key sliced in half would slip past the shapes redaction knows.
     2	import { MAX_QUESTION_TEXT } from "../shared/ask-question.ts";
     3	import { HELD_SECRET_MASK, redactSecrets, redactSecretsInText } from "./redact.ts";
     4	
     5	export function toolDetailPreview(value: unknown): string | undefined {
     6	  if (value === undefined) return undefined;
     7	  let budget = 200;
     8	  let textBudget = 256_000;
     9	  const bounded = (item: unknown, depth = 0): unknown => {
    10	    if (--budget < 0 || depth > 6) return "[additional data omitted]";
    11	    if (typeof item === "string") {
    12	      if (item.length > textBudget) return "[large content omitted]";
    13	      if (/^data:[^,\s]+;base64,/i.test(item)) return "[binary content omitted]";
    14	      if (/^\s*[[{]/.test(item)) {
    15	        try { return bounded(JSON.parse(item), depth + 1); }
    16	        catch {}
    17	      }
    18	      textBudget -= item.length;
    19	      return item;
    20	    }
    21	    if (typeof item === "bigint") return String(item);
    22	    if (item === null || typeof item !== "object") return item;
    23	    if (Array.isArray(item)) return item.slice(0, 40).map((child) => bounded(child, depth + 1)).concat(item.length > 40 ? ["[additional items omitted]"] : []);
    24	    const entries = Object.entries(item);
    25	    const result: Record<string, unknown> = Object.create(null);
    26	    for (const [key, child] of entries.slice(0, 40)) {
    27	      result[key] = /token|secret|password|passwd|cookie|authorization|api.?key|(^|[_.-])keys?$/i.test(key)
    28	        ? "[redacted]"
    29	        : /^(data|base64|blob)$/i.test(key) && typeof child === "string"
    30	          ? "[binary content omitted]"
    31	          : bounded(child, depth + 1);
    32	    }
    33	    if (entries.length > 40) result["…"] = "[additional fields omitted]";
    34	    return result;
    35	  };
    36	  const safe = redactSecrets(bounded(value));
    37	  const text = typeof safe === "string" ? safe : JSON.stringify(safe, null, 2);
    38	  if (!text?.trim() || text === "{}" || text === "[]") return undefined;
    39	  return text.length > 6_000 ? `${text.slice(0, 6_000)}\n[… preview shortened]` : text;
    40	}
    41	
    42	export const COMMAND_SUMMARY_MAX = 200;
    43	const LIMIT = COMMAND_SUMMARY_MAX;
    44	
    45	const NOT_SHOWN = /\[(?:redacted|(?:binary|large) content omitted|additional (?:data|items|fields) omitted|… preview shortened)\]|«redacted \d+ chars»/;
    46	
    47	/** Two previews that read the same prove the same call only when neither masked, left out or cut a value. */
    48	export function previewIsPartial(preview: string): boolean {
    49	  return NOT_SHOWN.test(preview) || preview.includes(HELD_SECRET_MASK);
    50	}
    51	
    52	function fieldsOf(input: unknown): Record<string, unknown> | undefined {
    53	  if (input === null || typeof input !== "object" || Array.isArray(input)) return undefined;
    54	  return input as Record<string, unknown>;
    55	}
    56	
    57	const cut = (text: string, limit: number) => redactSecretsInText(text).trim().slice(0, limit);
    58	
    59	export function commandSummary(input: unknown): string | undefined {
    60	  const command = fieldsOf(input)?.command;
    61	  if (typeof command !== "string") return undefined;
    62	  return cut(command.replace(/\s*[\r\n]+\s*/g, " "), LIMIT);
    63	}
    64	
    65	export function askInputSummary(input: unknown): string | undefined {
    66	  const fields = fieldsOf(input);
    67	  if (!fields) return undefined;
    68	  if (typeof fields.question === "string") return cut(fields.question, MAX_QUESTION_TEXT);
    69	  if (typeof fields.command === "string") return cut(fields.command, LIMIT);
    70	  if (typeof fields.url === "string") return cut(fields.url, LIMIT);
    71	  const text = JSON.stringify(fields);
    72	  return text === "{}" ? undefined : cut(text, LIMIT);
    73	}
    89	  approve: string | null;
    90	  source: AutoVerdictSource;
    91	}
    92	
    93	export function autoVerdict(
    94	  mode: ApprovalMode,
    95	  tool: string,
    96	  context?: {
    97	    /** The provider asks to widen its sandbox rather than perform one action; only explicit Full may answer. */
    98	    requiresExplicitApproval?: boolean;
    99	    /** Exact bot/provider/folder/command match against the person's saved rules. */
   100	    commandAllowed?: boolean;
   101	    /** Exact provider/server/tool/config match against a person's saved MCP read grant. */
   102	    toolAllowed?: boolean;
   103	    /** The request only reads the bot's own files: its SOUL.md, skills, memory and conversation folders. */
   104	    ownFilesRead?: boolean;
   105	  },
   106	): AutoVerdict {
   107	  if (ASKS_A_PERSON.has(bareToolName(tool))) {
   108	    return { approve: null, source: "no-grant" };
   109	  }
   110	  // Full's promise is literal, sandbox widening included; entering Full is consent-gated by the bot PATCH endpoint.
   111	  if (mode === "full") return { approve: `approved ${tool} (full access)`, source: "full-access" };
   112	  if (context?.requiresExplicitApproval) return { approve: null, source: "explicit-approval-block" };
   113	  if (isOutboundTool(tool)) return { approve: null, source: "outbound-guard" };
   114	  if (context?.commandAllowed) return { approve: `approved ${tool} (saved command)`, source: "command-allowlist" };
   115	  if (context?.toolAllowed) return { approve: `approved ${tool} (always allowed)`, source: "tool-allowlist" };
   116	  if (context?.ownFilesRead) return { approve: `approved ${tool} (its own files)`, source: "own-files" };
   117	  if (mode === "auto" && WEB_SEARCH.has(bareToolName(tool))) {
   118	    return { approve: `approved ${tool} (web search)`, source: "web-search" };
   119	  }
   120	  if (mode === "auto" || mode === "custom") return { approve: null, source: "native-approval" };
   121	  return { approve: null, source: "no-grant" };
   122	}
   123	
   124	/** `unavailable` and `allowed-once` have no transcript row, so callers do not ask for one. */
   125	export function undeliveredApprovalTool(
   126	  outcome: Exclude<RequestOutcome, "allowed-once" | "unavailable"> | "failed",
   127	  source: AutoVerdictSource,
   128	): FailedTurnTool | { name: string; ok: false } {
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/manager.ts: No such file or directory (os error 2)
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/requests.ts: No such file or directory (os error 2)
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-policy.ts: No such file or directory (os error 2)
rg: /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/bot-manager.ts: No such file or directory (os error 2)
     1	import type { RuntimeEvent } from "../shared/runtime-events.ts";
     2	import type { OptionCardData } from "../shared/wire.ts";
     3	
     4	type RequestOpened = Extract<RuntimeEvent, { type: "request.opened" }>;
     5	type RequestCardContext = Pick<OptionCardData, "commandAllowlist" | "allowKey" | "held" | "heldCode"> & {
     6	  permission: boolean;
     7	  guestDriven: boolean;
     8	};
     9	
    10	export function runtimeRequestCardFields(event: RequestOpened, context: RequestCardContext): Omit<OptionCardData, "title"> {
    11	  const { permission, guestDriven } = context;
    12	  const questions = event.questions?.length ? event.questions : undefined;
    13	  return {
    14	    subtitle: event.summary,
    15	    ...(event.summaryCode ? {
    16	      summaryCode: event.summaryCode,
    17	      ...(event.summaryParams ? { summaryParams: event.summaryParams } : {}),
    18	    } : {}),
    19	    options: event.choices?.length ? event.choices : permission ? ["Allow", "Deny"] : [],
    20	    requestId: event.requestId,
    21	    requestType: permission ? "permission" : "question",
    22	    tool: permission ? event.tool : undefined,
    23	    questionRequest: questions
    24	      ? { version: 1, questions, ...(event.origin === "output" ? { origin: "output" as const } : {}) }
    25	      : undefined,
    26	    commandAllowlist: context.commandAllowlist,
    27	    allowKey: context.allowKey,
    28	    // A guest's turn cannot leave a session grant behind.
    29	    allowSession: permission && event.allowSession && !event.requiresExplicitApproval && !guestDriven ? true : undefined,
    30	    held: context.held,
    31	    heldCode: context.heldCode,
    32	    approvalScope: event.approvalScope,
    33	  };
    34	}
984:      turn = { ...turn, toolScope: assertToolScopeSupported(DRIVER_KIND, turn.toolScope) };
1049:      if (turn.toolScope !== undefined && (!isolated || turn.mcpFromUserConfig || turnCliVersion === null || !claudeCliSupports(turnCliVersion, "--strict-mcp-config"))) {
1136:      for (const name of turn.toolScope === undefined ? botOwned : Object.keys(mcpServers)) {
1137:        if (!canUseMcpServer(turn.toolScope, name)) { delete mcpServers[name]; continue; }
1138:        const gated = gateServer({ name, server: mcpServers[name], threadId, nodeEnv: NODE_ENV_FLAG, toolScope: turn.toolScope, ...customServerGate(name, botOwned.has(name), turn.integrations?.customResultBudgets, turnEnvironment), apps: appMountFor(name, turn) });
1148:      const permissionEnv = { ...NODE_ENV_FLAG, ...(turn.toolScope !== undefined ? { OMB_PERMISSION_TOOL_SCOPE: JSON.stringify(turn.toolScope) } : {}) };

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | sed -n '151,188p'
rg -n 'settings_env|env:' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | head -15
nl -ba 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt | sed -n '1,26p;109,142p'
rg -n 'Read|Bash|mcp|outbound' 08-audit/reviews/P12*" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   151	      "of extra tokens per model call, and tools nobody gave the bot. Unless a bot genuinely needs a server from " +
   152	      "your user-scope Claude config, remove the variable and restart; add the server under Settings → MCP servers " +
   153	      "or the bot project's .mcp.json instead.",
   154	  };
   155	}
   156	
   157	/** The selected CLI account's auth settings, without its hooks, permissions, MCP servers or
   158	 * personal instructions. */
   159	export function readClaudeAuthSettings(
   160	  env: NodeJS.ProcessEnv,
   161	  instanceEnvironment: NodeJS.ProcessEnv = {},
   162	): { env?: Record<string, string>; apiKeyHelper?: string } {
   163	  if (CLAUDE_ACCOUNT_ENV_KEYS.some((key) => instanceEnvironment[key])) return {};
   164	  try {
   165	    const settings = JSON.parse(readFileSync(join(resolveClaudeConfigDir(undefined, env), "settings.json"), "utf8"));
   166	    const authEnv: Record<string, string> = {};
   167	    for (const key of CLAUDE_ACCOUNT_ENV_KEYS) {
   168	      if (!key.endsWith("_FILE_DESCRIPTOR") && typeof settings?.env?.[key] === "string") {
   169	        authEnv[key] = settings.env[key];
   170	      }
   171	    }
   172	    return {
   173	      ...(Object.keys(authEnv).length ? { env: authEnv } : {}),
   174	      ...(typeof settings?.apiKeyHelper === "string" && settings.apiKeyHelper.trim()
   175	        ? { apiKeyHelper: settings.apiKeyHelper } : {}),
   176	    };
   177	  } catch {
   178	    return {};
   179	  }
   180	}
   181	
   182	/** OMB_CLAUDE_AUTOCOMPACT: a token count, "auto" (the CLI's own window) or "off". The CLI rejects
   183	 * a window outside 100k-1M as an argument error, so a configured value is clamped. */
   184	export function autoCompactWindow(env: NodeJS.ProcessEnv): string | null {
   185	  const raw = (env.OMB_CLAUDE_AUTOCOMPACT ?? "").trim().toLowerCase();
   186	  if (raw === "off") return null;
   187	  if (raw === "auto") return "auto";
   188	  const parsed = raw ? Number(raw) : DEFAULT_AUTOCOMPACT_TOKENS;
90:export function resolveClaudeConfigDir(configDir?: string, env: NodeJS.ProcessEnv = process.env): string {
118:  const env: NodeJS.ProcessEnv = { BASH_MAX_TIMEOUT_MS: String(BASH_MAX_TIMEOUT_MS), ...source, PATH: augmentedPath(), NPM_CONFIG_LOGLEVEL: "error" };
140:function inheritsUserConfig(env: NodeJS.ProcessEnv): boolean {
144:export function claudeInheritWarning(env: NodeJS.ProcessEnv): ProviderSnapshot["warning"] | undefined {
160:  env: NodeJS.ProcessEnv,
173:      ...(Object.keys(authEnv).length ? { env: authEnv } : {}),
184:export function autoCompactWindow(env: NodeJS.ProcessEnv): string | null {
284:  env: Record<string, string | undefined>,
296:export function readClaudeModelCatalog(env: Record<string, string | undefined> = process.env) {
807:    const ensureCliVersion = async (env: NodeJS.ProcessEnv): Promise<void> => { // and again once PATH finds another copy (an nvm one ahead of Homebrew's)
815:    const readCliHelp = (version: string, env: NodeJS.ProcessEnv): Promise<void> => {
1081:          env: local.env,
1110:          env: {
1149:      mcpServers.ogb = { command: process.execPath, args: [PERM_PROXY_PATH, socketPath], env: permissionEnv, alwaysLoad: true };
1177:      const own: Record<string, unknown> = { ...authSettings, env: { ...authSettings.env, ENABLE_TOOL_SEARCH: toolSearch, ...(isolated ? CLAUDE_OWN_MEMORY_OFF : {}) } };
     1	# captured 2026-11-19 03:48:01 PST from /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
     2	
     3	## plutil -lint 02-stack/launchd/*.plist
     4	02-stack/launchd/com.zs.zab.engine.aeo.plist: OK
     5	02-stack/launchd/com.zs.zab.engine.brief.plist: OK
     6	02-stack/launchd/com.zs.zab.engine.cut.plist: OK
     7	02-stack/launchd/com.zs.zab.engine.digest.plist: OK
     8	02-stack/launchd/com.zs.zab.engine.inbox.plist: OK
     9	02-stack/launchd/com.zs.zab.engine.intel.plist: OK
    10	02-stack/launchd/com.zs.zab.engine.measure.plist: OK
    11	02-stack/launchd/com.zs.zab.engine.verify.plist: OK
    12	02-stack/launchd/com.zs.zab.engine.week.plist: OK
    13	
    14	## plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist
    15	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.aeo.plist: OK
    16	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist: OK
    17	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist: OK
    18	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.digest.plist: OK
    19	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist: OK
    20	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.intel.plist: OK
    21	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.measure.plist: OK
    22	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.verify.plist: OK
    23	/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist: OK
    24	
    25	## launchctl print gui/501/com.zs.zab.engine.brief
    26	gui/501/com.zs.zab.engine.brief = {
   109		run interval = 1800 seconds
   110		properties = runatload | low priority i/o | inferred program
   111	}
   112	
   113	## launchctl print gui/501/com.zs.zab.engine.inbox
   114	gui/501/com.zs.zab.engine.inbox = {
   115		path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist
   116		state = not running
   117		program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
   118		arguments = {
   119			/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
   120			ops
   121			run
   122			inbox
   123		}
   124		working directory = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   125		stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-inbox.log
   126		stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-inbox.log
   127		inherited environment = {
   128		}
   129		default environment = {
   130		}
   131		exit timeout = 60
   132		runs = 1
   133		last exit code = 0
   134		event triggers = {
   135			com.zs.zab.engine.inbox.268435503 => {
   136				stream = com.apple.launchd.calendarinterval
   137				descriptor = {
   138					"Minute" => 0
   139					"Hour" => 7
   140				}
   141			}
   142			com.zs.zab.engine.inbox.268435515 => {
08-audit/reviews/P12-brief.md:9:- 02-stack/openmausbot/ (pilot.py, team.yaml, claude_capped.py, inert_sink_mcp.py, PILOT.md, tests, capture_pilot.py, capture-pinned.sh)
08-audit/reviews/P12-brief.md:23:- K1 passes as a pilot with two named gaps. a PASS (fired 18 ms after schedule, triggerSource=schedule). b PARTIAL (tailnet-only route via `tailscale serve --https=18900`; unpaired request got 403; a paired test device read the card heldCode approval.held.outbound, then was revoked; physical phone offline). c PASS (0 sink rows while card open and after Deny; 1 row delivered:false after Allow). d env PASS across 66 audited starts, literal traffic FAIL (claude CLI talks to api.anthropic.com directly over the subscription login; not routed through :11455). e PASS (cap in claude_capped.py wrapper; stopped at 61 tokens with cap 60; cap 400 stopped at 1998, exit 2). f pinned HEAD 64b245bd83fa27c051e01447589388746ef86020, 0.1.161, Apache-2.0, clean tree, no self-updater on source install; `pilot.py check` fails if data/engines appears. 26 pilot tests pass; `pilot.py check` 23/23.
08-audit/reviews/P12-brief.md:24:- Sol review fixes already applied: native tools limited to Read, Grep, Glob; cap metered from stream events; owner-only state files (umask 077); start/stop/apply take a lock; hidden bots count in exactly-two-bots check; analytics/updater/credential-setting checks added.
08-audit/reviews/P12-sol.md:1:Reading additional input from stdin...
08-audit/reviews/P12-sol.md:14:Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P12-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
08-audit/reviews/P12-sol.md:48:- 02-stack/openmausbot/ (pilot.py, team.yaml, claude_capped.py, inert_sink_mcp.py, PILOT.md, tests, capture_pilot.py, capture-pinned.sh)
08-audit/reviews/P12-sol.md:62:- K1 passes as a pilot with two named gaps. a PASS (fired 18 ms after schedule, triggerSource=schedule). b PARTIAL (tailnet-only route via `tailscale serve --https=18900`; unpaired request got 403; a paired test device read the card heldCode approval.held.outbound, then was revoked; physical phone offline). c PASS (0 sink rows while card open and after Deny; 1 row delivered:false after Allow). d env PASS across 66 audited starts, literal traffic FAIL (claude CLI talks to api.anthropic.com directly over the subscription login; not routed through :11455). e PASS (cap in claude_capped.py wrapper; stopped at 61 tokens with cap 60; cap 400 stopped at 1998, exit 2). f pinned HEAD 64b245bd83fa27c051e01447589388746ef86020, 0.1.161, Apache-2.0, clean tree, no self-updater on source install; `pilot.py check` fails if data/engines appears. 26 pilot tests pass; `pilot.py check` 23/23.
08-audit/reviews/P12-sol.md:63:- Sol review fixes already applied: native tools limited to Read, Grep, Glob; cap metered from stream events; owner-only state files (umask 077); start/stop/apply take a lock; hidden bots count in exactly-two-bots check; analytics/updater/credential-setting checks added.
08-audit/reviews/P12-sol.md:94:../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
08-audit/reviews/P12-sol.md:102:../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
08-audit/reviews/P12-sol.md:111:../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
08-audit/reviews/P12-sol.md:116:../research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
08-audit/reviews/P12-sol.md:169:../../../zs-agent-business/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
08-audit/reviews/P12-sol.md:172:../../../zs-agent-business-wt/zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
08-audit/reviews/P12-sol.md:173:../../../zs-agent-business/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
08-audit/reviews/P12-sol.md:177:../../../zs-agent-business-wt/zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
08-audit/reviews/P12-sol.md:316:../../../tools/hermes-agentic-reach-mcp/CLAUDE.md
08-audit/reviews/P12-sol.md:317:../../../tools/hermes-agentic-reach-mcp/AGENTS.md
08-audit/reviews/P12-sol.md:378:../../../tools/third-party/cloudflare-agents/examples/webmcp-react/AGENTS.md
08-audit/reviews/P12-sol.md:394:../../../tools/third-party/plane-mcp-server/CLAUDE.md
08-audit/reviews/P12-sol.md:765:../../../clients/high-frequency-study/2026-11-14-audit/S3-oss-media-ops/repos/superset/superset/mcp_service/CLAUDE.md
08-audit/reviews/P12-sol.md:856:1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
08-audit/reviews/P12-sol.md:906:The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
08-audit/reviews/P12-sol.md:1043:- Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.
08-audit/reviews/P12-sol.md:1320:02-stack/openmausbot/inert_sink_mcp.py
08-audit/reviews/P12-sol.md:1539:    62	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
08-audit/reviews/P12-sol.md:1541:    64	NATIVE_TOOLS = ("Read", "Grep", "Glob")
08-audit/reviews/P12-sol.md:1564:    87	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
08-audit/reviews/P12-sol.md:1738:   261	            st, body = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
08-audit/reviews/P12-sol.md:1739:   262	            print(f"outbound ask for {b['name']}: http {st}")
08-audit/reviews/P12-sol.md:1742:   265	    st, body = api("GET", "/api/mcp/servers")
08-audit/reviews/P12-sol.md:1745:   268	        cfg = build_config()["mcpServers"][SINK_SERVER]
08-audit/reviews/P12-sol.md:1746:   269	        st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
08-audit/reviews/P12-sol.md:1756:   279	    """Read the live server and judge each K1 setting. Prints one line per check."""
08-audit/reviews/P12-sol.md:1771:   294	        add(f"{b['name']}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask",
08-audit/reviews/P12-sol.md:1772:   295	            f"outbound={b.get('outbound')}")
08-audit/reviews/P12-sol.md:1801:   324	    srv = api("GET", "/api/mcp/servers")[1]
08-audit/reviews/P12-sol.md:1840:nl -ba 02-stack/openmausbot/inert_sink_mcp.py
08-audit/reviews/P12-sol.md:1929:    81	    """True when there is no work for the steps that need it. Reads files only: never a model."""
08-audit/reviews/P12-sol.md:2765:    40	        "description": "Read back the last records this sink holds (read only).",
08-audit/reviews/P12-sol.md:2879:    30	    title: Read-only checker of the Content Chief's drafts
08-audit/reviews/P12-sol.md:2886:    37	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
08-audit/reviews/P12-sol.md:2914:    25	| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
08-audit/reviews/P12-sol.md:2921:    32	| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
08-audit/reviews/P12-sol.md:2922:    33	| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
08-audit/reviews/P12-sol.md:4554:nl -ba 02-stack/openmausbot/inert_sink_mcp.py
08-audit/reviews/P12-sol.md:4859:    40	        "description": "Read back the last records this sink holds (read only).",
08-audit/reviews/P12-sol.md:4973:    30	    title: Read-only checker of the Content Chief's drafts
08-audit/reviews/P12-sol.md:4980:    37	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
08-audit/reviews/P12-sol.md:5008:    25	| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
08-audit/reviews/P12-sol.md:5015:    32	| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
08-audit/reviews/P12-sol.md:5016:    33	| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
08-audit/reviews/P12-sol.md:5130:    62	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
08-audit/reviews/P12-sol.md:5132:    64	NATIVE_TOOLS = ("Read", "Grep", "Glob")
08-audit/reviews/P12-sol.md:5155:    87	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
08-audit/reviews/P12-sol.md:5339:   261	            st, body = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
08-audit/reviews/P12-sol.md:5340:   262	            print(f"outbound ask for {b['name']}: http {st}")
08-audit/reviews/P12-sol.md:5343:   265	    st, body = api("GET", "/api/mcp/servers")
08-audit/reviews/P12-sol.md:5346:   268	        cfg = build_config()["mcpServers"][SINK_SERVER]
08-audit/reviews/P12-sol.md:5347:   269	        st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
08-audit/reviews/P12-sol.md:5357:   279	    """Read the live server and judge each K1 setting. Prints one line per check."""
08-audit/reviews/P12-sol.md:5372:   294	        add(f"{b['name']}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask",
08-audit/reviews/P12-sol.md:5373:   295	            f"outbound={b.get('outbound')}")
08-audit/reviews/P12-sol.md:5402:   324	    srv = api("GET", "/api/mcp/servers")[1]
08-audit/reviews/P12-sol.md:5469:    19	import inert_sink_mcp as sink  # noqa: E402
08-audit/reviews/P12-sol.md:5639:   189	        src = (HERE / "inert_sink_mcp.py").read_text()
08-audit/reviews/P12-sol.md:5679:   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
08-audit/reviews/P12-sol.md:5680:   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
08-audit/reviews/P12-sol.md:5691:   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
08-audit/reviews/P12-sol.md:5692:   242	        servers = self.cfg()["mcpServers"]
08-audit/reviews/P12-sol.md:5694:   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
08-audit/reviews/P12-sol.md:5843:   135	    refused = code == 3 and card.get("heldCode") == "approval.held.outbound" and len(sink_rows()) == 0
08-audit/reviews/P12-sol.md:5859:   151	    say(f"RESULT c: {'PASS' if refused and allowed_ok else 'FAIL'}  held by the outbound guard, 0 rows without a card, "
08-audit/reviews/P12-sol.md:5915:   207	    over_route = bool(card) and card.get("tool") == "mcp__inert-sink__send_message"
08-audit/reviews/P12-sol.md:6357:    19	import inert_sink_mcp as sink  # noqa: E402
08-audit/reviews/P12-sol.md:6527:   189	        src = (HERE / "inert_sink_mcp.py").read_text()
08-audit/reviews/P12-sol.md:6567:   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
08-audit/reviews/P12-sol.md:6568:   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
08-audit/reviews/P12-sol.md:6579:   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
08-audit/reviews/P12-sol.md:6580:   242	        servers = self.cfg()["mcpServers"]
08-audit/reviews/P12-sol.md:6582:   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
08-audit/reviews/P12-sol.md:6618:   283	    say("Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription")
08-audit/reviews/P12-sol.md:6793:    26	  "tool": "mcp__inert-sink__send_message",
08-audit/reviews/P12-sol.md:6795:    28	  "heldCode": "approval.held.outbound",
08-audit/reviews/P12-sol.md:6825:    15	  "tool": "mcp__inert-sink__send_message",
08-audit/reviews/P12-sol.md:6827:    17	  "heldCode": "approval.held.outbound",
08-audit/reviews/P12-sol.md:6835:    25	second card: tool=mcp__inert-sink__send_message held=approval.held.outbound; sink rows still 0
08-audit/reviews/P12-sol.md:6840:    30	RESULT c: PASS  held by the outbound guard, 0 rows without a card, 1 inert row after Allow (delivered=false: nothing left this Mac)
08-audit/reviews/P12-sol.md:6934:    94	Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
08-audit/reviews/P12-sol.md:6992:    23	Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server
08-audit/reviews/P12-sol.md:7006:    37	Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot
08-audit/reviews/P12-sol.md:7206:    21	echo 'Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server'
08-audit/reviews/P12-sol.md:7215:    30	echo 'Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot'
08-audit/reviews/P12-sol.md:7258:/bin/zsh -lc "rg -n 'outbound|approval.held.outbound|canUseTool|updatedInput|subtitle.*slice|JSON.stringify.*slice|permission_request|tool_use_id|toolInput' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/claude* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/*approval* /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/engines/*permission*" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/reviews/P12-sol.md:7262:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.test.ts:3:import { OutboundRequestService } from "./outbound-requests.ts";
08-audit/reviews/P12-sol.md:7263:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:2:import type { ConnectorCall } from "../shared/outbound.ts";
08-audit/reviews/P12-sol.md:7264:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:70:export function outboundCard(outboundCalls: ConnectorCall[]): { app: string | null; calls: { app: string | null; label: string }[]; summary: string } {
08-audit/reviews/P12-sol.md:7265:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:71:  const calls = outboundCalls.map((call) => {
08-audit/reviews/P12-sol.md:7266:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts:75:  const summary = outboundCalls.map((call, index) => {
08-audit/reviews/P12-sol.md:7267:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:1:import type { ConnectorCall, OutboundPolicy } from "../shared/outbound.ts";
08-audit/reviews/P12-sol.md:7268:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:2:import { DEFAULT_OUTBOUND_POLICY } from "../shared/outbound.ts";
08-audit/reviews/P12-sol.md:7269:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:7:import type { OutboundRequestService } from "./outbound-requests.ts";
08-audit/reviews/P12-sol.md:7270:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:8:import { outboundCard } from "./outbound-requests.ts";
08-audit/reviews/P12-sol.md:7271:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:16:export type OutboundHoldBot = Pick<BotRecord, "id" | "name" | "color" | "outbound" | "avatarUrl" | "notifications">;
08-audit/reviews/P12-sol.md:7272:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:21:  outboundRequests: OutboundRequestService;
08-audit/reviews/P12-sol.md:7273:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:47:  const { store, outboundRequests, connectorThread, activeGroupTurnForBot, notify } = deps;
08-audit/reviews/P12-sol.md:7274:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:52:    async hold({ bot: currentSender, threadId, tool: outboundTool, calls: outboundCalls, opaque, fullAccess, active }) {
08-audit/reviews/P12-sol.md:7275:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:54:      if (!sendsWithoutAsking(currentSender.outbound, fullAccess, opaque)) {
08-audit/reviews/P12-sol.md:7276:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:55:        const { app, calls, summary } = outboundCard(outboundCalls);
08-audit/reviews/P12-sol.md:7277:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:57:        const held = outboundRequests.open({ botId: currentSender.id, threadId, tool: outboundTool, timeoutMs: holdMs });
08-audit/reviews/P12-sol.md:7278:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:67:            tool: outboundTool,
08-audit/reviews/P12-sol.md:7279:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
08-audit/reviews/P12-sol.md:7280:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
08-audit/reviews/P12-sol.md:7281:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:70:            outboundRequest: { tool: outboundTool, app, calls },
08-audit/reviews/P12-sol.md:7282:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:75:          tool: outboundTool, summary, decision: "card-shown", source: "outbound",
08-audit/reviews/P12-sol.md:7283:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:84:        outboundRequests.forget(held.requestId);
08-audit/reviews/P12-sol.md:7284:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:110:    beforeDispatch({ bot: fresh, threadId, tool: outboundTool, opaque, fullAccess, approved }) {
08-audit/reviews/P12-sol.md:7285:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:111:      const rule = sendsWithoutAsking(fresh.outbound, fullAccess, opaque);
08-audit/reviews/P12-sol.md:7286:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:113:        appendDecision(DATA_DIR, { threadId, botId: fresh.id, botName: fresh.name, tool: outboundTool, decision: "auto-approved", source: "outbound", rule });
08-audit/reviews/P12-sol.md:7287:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:115:        throw new Error("The outbound policy changed. Ask for approval again before sending.");
08-audit/reviews/P12-sol.md:7288:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:9:import { createOutboundHold, type OutboundHold, type OutboundHoldDeps } from "./outbound-hold.ts";
08-audit/reviews/P12-sol.md:7289:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:10:import { OutboundRequestService } from "./outbound-requests.ts";
08-audit/reviews/P12-sol.md:7290:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:26:  const dataDir = mkdtempSync(join(tmpdir(), "outbound-hold-"));
08-audit/reviews/P12-sol.md:7291:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:54:  const outboundRequests = new OutboundRequestService();
08-audit/reviews/P12-sol.md:7292:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:58:    outboundRequests,
08-audit/reviews/P12-sol.md:7293:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:65:  return { hold: createOutboundHold(deps), dataDir, appended, patches, activity, notified, outboundRequests, input };
08-audit/reviews/P12-sol.md:7294:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:68:const bot = (outbound: HoldBot["outbound"], notifications = true): HoldBot => ({ id: "b1", name: "Scout", color: "green", outbound, notifications });
08-audit/reviews/P12-sol.md:7295:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:88:    expect(rows.every((row) => row.decision === "auto-approved" && row.source === "outbound" && row.rule === "allow")).toBe(true);
08-audit/reviews/P12-sol.md:7296:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:93:    const held = setup(bot({ policy: "allow", dailyCap: 2 } as HoldBot["outbound"]));
08-audit/reviews/P12-sol.md:7297:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:99:    const { hold, dataDir, appended, activity, notified, outboundRequests, input } = setup(bot({ policy: "ask" }));
08-audit/reviews/P12-sol.md:7298:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:113:        heldCode: "approval.held.outbound",
08-audit/reviews/P12-sol.md:7299:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:114:        outboundRequest: { tool: "GMAIL_SEND_EMAIL", app: "Gmail" },
08-audit/reviews/P12-sol.md:7300:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:122:    expect(outboundRequests.resolve({ threadId: "t1", requestId, behavior: "allow" })).toEqual({ claimed: true, state: "allowed" });
08-audit/reviews/P12-sol.md:7301:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:124:    expect(outboundRequests.pending("t1")).toEqual([]);
08-audit/reviews/P12-sol.md:7302:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:127:    expect(readDecisions(dataDir, 10)).toMatchObject([{ requestId, decision: "card-shown", source: "outbound", tool: "GMAIL_SEND_EMAIL" }]);
08-audit/reviews/P12-sol.md:7303:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:135:    muted.outboundRequests.resolve({ threadId: "t1", requestId: muted.appended[0].message.card!.requestId as string, behavior: "allow" });
08-audit/reviews/P12-sol.md:7304:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:143:    denied.outboundRequests.resolve({ threadId: "t1", requestId, behavior: "deny" });
08-audit/reviews/P12-sol.md:7305:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:158:    expect(() => hold.beforeDispatch({ ...input, fullAccess: false, approved: false })).toThrow(/outbound policy changed/);
08-audit/reviews/P12-sol.md:7306:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:168:    expect(held.outboundRequests.pending("t1")).toEqual([]);
08-audit/reviews/P12-sol.md:7307:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:179:      asking.outboundRequests.resolve({ threadId: "t1", requestId: asking.appended[round].message.card!.requestId as string, behavior: "allow" });
08-audit/reviews/P12-sol.md:7308:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:202:    allowing.outboundRequests.resolve({ threadId: "t1", requestId: allowing.appended[0].message.card!.requestId as string, behavior: "deny" });
08-audit/reviews/P12-sol.md:7447:    15	    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
08-audit/reviews/P12-sol.md:7616:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-store.test.ts
08-audit/reviews/P12-sol.md:7617:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-store.ts
08-audit/reviews/P12-sol.md:7619:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth.ts
08-audit/reviews/P12-sol.md:7621:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth.test.ts
08-audit/reviews/P12-sol.md:7626:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-discovery.ts
08-audit/reviews/P12-sol.md:7644:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-oauth-discovery.test.ts
08-audit/reviews/P12-sol.md:7868:/bin/zsh -lc "rg --files /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server | rg 'claude-agent|claude.*engine|driver.*claude|outbound|permission|analytics|mcp.*tool' | head -65
08-audit/reviews/P12-sol.md:7869:rg -n 'approval.held.outbound|include-partial-messages|readClaudeAuthSettings|updatedInput' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server | head -100
08-audit/reviews/P12-sol.md:7870:nl -ba /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts | sed -n '1,125p'
08-audit/reviews/P12-sol.md:7874:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts
08-audit/reviews/P12-sol.md:7875:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-schema.test.ts
08-audit/reviews/P12-sol.md:7876:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-images.ts
08-audit/reviews/P12-sol.md:7877:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-images.test.ts
08-audit/reviews/P12-sol.md:7878:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.test.ts
08-audit/reviews/P12-sol.md:7879:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-requests.ts
08-audit/reviews/P12-sol.md:7880:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts
08-audit/reviews/P12-sol.md:7882:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-tool-schema.ts
08-audit/reviews/P12-sol.md:7894:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/chat-mcp-tools.test.ts
08-audit/reviews/P12-sol.md:7906:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude-project-mcp.ts
08-audit/reviews/P12-sol.md:7908:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/chat-mcp-tools.ts
08-audit/reviews/P12-sol.md:7963:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.test.ts:113:        heldCode: "approval.held.outbound",
08-audit/reviews/P12-sol.md:7964:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
08-audit/reviews/P12-sol.md:7965:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
08-audit/reviews/P12-sol.md:7969:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:137:  "approval.held.outbound": "This sends something on your behalf, so it asks you first.",
08-audit/reviews/P12-sol.md:7970:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:152:  if (context.source === "outbound-guard") return "approval.held.outbound";
08-audit/reviews/P12-sol.md:7974:     2	import type { ConnectorCall } from "../shared/outbound.ts";
08-audit/reviews/P12-sol.md:8042:    70	export function outboundCard(outboundCalls: ConnectorCall[]): { app: string | null; calls: { app: string | null; label: string }[]; summary: string } {
08-audit/reviews/P12-sol.md:8043:    71	  const calls = outboundCalls.map((call) => {
08-audit/reviews/P12-sol.md:8047:    75	  const summary = outboundCalls.map((call, index) => {
08-audit/reviews/P12-sol.md:8056:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/src/lib/analytics.ts:9:// Read before init(): an opted-out install must never call posthog.init(), so no request leaves the machine.
08-audit/reviews/P12-sol.md:8128:rg -n 'substring|slice\\(|outbound|permission|input:' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts | tail -55
08-audit/reviews/P12-sol.md:8129:rg -n 'hold\\(|outboundCalls|beforeDispatch|outboundRequests|subtitle:.*slice|JSON.stringify\\(.*slice' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/{runtime*,agents*,mcp*}.ts | head -65" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/reviews/P12-sol.md:8254:689:  usage: { input: number; cacheRead: number; cacheWrite: number; output: number },
08-audit/reviews/P12-sol.md:8263:1141:      allowed.splice(0, allowed.length, ...allowed.filter((name) => Object.hasOwn(mcpServers, name.slice("mcp__".length).split("__")[0]!)));
08-audit/reviews/P12-sol.md:8267:1146:        args.push("--permission-prompt-tool", "mcp__ogb__approve");
08-audit/reviews/P12-sol.md:8269:1149:      mcpServers.ogb = { command: process.execPath, args: [PERM_PROXY_PATH, socketPath], env: permissionEnv, alwaysLoad: true };
08-audit/reviews/P12-sol.md:8274:1288:                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
08-audit/reviews/P12-sol.md:8275:1289:                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
08-audit/reviews/P12-sol.md:8276:1291:                allowSession: ask.kind === "permission" && !(controlsHost && typeof ask.tool === "string" && ask.tool.startsWith("mcp__computer")) ? true : undefined,
08-audit/reviews/P12-sol.md:8277:1315:            mcpServers.ogb = { command: process.execPath, args: [PERM_PROXY_PATH, broker.socketPath], env: permissionEnv, alwaysLoad: true };
08-audit/reviews/P12-sol.md:8296:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-schema-validator.ts:145:      : error.keyword === "enum" ? `: ${JSON.stringify(params.allowedValues).slice(0, 200)}` : "";
08-audit/reviews/P12-sol.md:8298:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:23:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);
08-audit/reviews/P12-sol.md:8299:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:74:    expect(JSON.stringify(pauls.sketch), "every bot reaches Iris's folder here").toContain(JSON.stringify(kept).slice(1, -1));
08-audit/reviews/P12-sol.md:8300:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-own-servers.e2e.test.ts:77:    expect(JSON.stringify(iriss.sketch), "Iris's turn starts it from its own folder").toContain(JSON.stringify(kept).slice(1, -1));
08-audit/reviews/P12-sol.md:8301:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-cards.e2e.test.ts:24:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);
08-audit/reviews/P12-sol.md:8302:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-health.ts:42:  return createHash("sha256").update(JSON.stringify([server.command, server.args, Object.entries(server.env).sort(), files])).digest("hex").slice(0, 32);
08-audit/reviews/P12-sol.md:8303:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-gate.ts:121:function hold(tool: string, text: string): HeldResult | undefined {
08-audit/reviews/P12-sol.md:8304:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-gate.ts:183:  const held = textBlocks.length === 1 ? hold(tool, textBlocks[0]!.text) : undefined;
08-audit/reviews/P12-sol.md:8305:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/mcp-sign-in-card.e2e.test.ts:26:    expect(response.status, `${method} ${path}: ${JSON.stringify(result).slice(0, 400)}`).toBe(expected);
08-audit/reviews/P12-sol.md:8312:/bin/zsh -lc "rg -n 'approval.held.outbound|outbound-guard|toolDetailPreview\\(|ask\\.input|request\\.input' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server -g '*.ts' -g '"'!*.test.ts'"' | head -75
08-audit/reviews/P12-sol.md:8320:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/codex.ts:1105:                input: toolDetailPreview(item.type === "commandExecution" ? { command: item.command, cwd: item.cwd } : item.type === "mcpToolCall" ? (runs ? item.arguments?.arguments ?? {} : item.arguments) : item.type === "fileChange" ? item.changes : item.query),
08-audit/reviews/P12-sol.md:8321:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/codex.ts:1142:                output: toolDetailPreview(item.type === "commandExecution" ? { output: item.aggregatedOutput, exitCode: item.exitCode } : item.type === "mcpToolCall" ? item.error ?? item.result : item.type === "fileChange" ? item.changes : item.action),
08-audit/reviews/P12-sol.md:8325:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1288:                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
08-audit/reviews/P12-sol.md:8326:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/drivers/claude.ts:1289:                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
08-audit/reviews/P12-sol.md:8333:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:68:            held: HELD_NOTE["approval.held.outbound"],
08-audit/reviews/P12-sol.md:8334:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/outbound-hold.ts:69:            heldCode: "approval.held.outbound",
08-audit/reviews/P12-sol.md:8340:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:83:  | "outbound-guard"
08-audit/reviews/P12-sol.md:8341:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:113:  if (isOutboundTool(tool)) return { approve: null, source: "outbound-guard" };
08-audit/reviews/P12-sol.md:8342:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:137:  "approval.held.outbound": "This sends something on your behalf, so it asks you first.",
08-audit/reviews/P12-sol.md:8343:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/auto-approve.ts:152:  if (context.source === "outbound-guard") return "approval.held.outbound";
08-audit/reviews/P12-sol.md:8378:  1287	                // The Bash command, for exact-command grants and for the safety floor.
08-audit/reviews/P12-sol.md:8379:  1288	                ...shellRequest(ask.kind === "permission" && ask.tool === "Bash" ? ask.input.command : undefined, commandCwd), ...(ask.kind === "permission" && readToolPaths(ask.tool, ask.input) ? { reads: readToolPaths(ask.tool, ask.input) } : {}),
08-audit/reviews/P12-sol.md:8380:  1289	                requiresExplicitApproval: ask.kind === "permission" && ask.tool === "Bash" && ask.input.dangerouslyDisableSandbox === true || undefined,
08-audit/reviews/P12-sol.md:8382:  1291	                allowSession: ask.kind === "permission" && !(controlsHost && typeof ask.tool === "string" && ask.tool.startsWith("mcp__computer")) ? true : undefined,
08-audit/reviews/P12-sol.md:8384:  1293	                  typeof ask.tool === "string" && controlsHost && ask.tool.startsWith("mcp__computer")
08-audit/reviews/P12-sol.md:8444:rg -n 'outbound-guard|policy.*ask|allowSession|request.opened|subtitle.*summary' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/bot-turn*.ts /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/agent*.ts /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/*request*.ts | head -65
08-audit/reviews/P12-sol.md:8460:/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/request-card.test.ts:8:  type: "request.opened", requestId: "request", requestType: "permission", tool: "Bash", summary: "ls memory",
08-audit/reviews/P12-sol.md:8488:    22	    if (field === "mcpServers" && isObject(oldValue) && isObject(newValue)) {
08-audit/reviews/P12-sol.md:8490:    24	        if (!Object.hasOwn(newValue, name)) changed.push(`mcpServers:-${name}`);
08-audit/reviews/P12-sol.md:8491:    25	        else if (JSON.stringify(oldValue[name]) !== JSON.stringify(newValue[name])) changed.push(`mcpServers:~${name}`);
08-audit/reviews/P12-sol.md:8494:    28	        if (!Object.hasOwn(oldValue, name)) changed.push(`mcpServers:+${name}`);
08-audit/reviews/P12-sol.md:8504:  1155	      let mcpConfigPath: string | null = null;
08-audit/reviews/P12-sol.md:8505:  1156	      if (Object.keys(mcpServers).length) {
08-audit/reviews/P12-sol.md:8506:  1157	        mcpConfigPath = join(mkdtempSync(join(tmpdir(), "omb-mcp-")), "mcp.json");
08-audit/reviews/P12-sol.md:8507:  1158	        args.push("--mcp-config", mcpConfigPath);
08-audit/reviews/P12-sol.md:8534:  1185	      const botSettings = turn.guestConfined ? {} : botSettingsFor(turn.botSettingsFile, cwd, env); limitUngatedOutput(env, mcpServers, botOwned, turn.integrations?.customResultBudgets, (botSettings.env as Record<string, unknown> | undefined)?.MAX_MCP_OUTPUT_TOKENS ?? (turn.guestConfined ? undefined : folderSettingsEnv(cwd, "MAX_MCP_OUTPUT_TOKENS", projectSettingsOnly)));
08-audit/reviews/P12-sol.md:8536:  1187	      const authSettingsPath = mcpConfigPath && Object.keys(settings).length
08-audit/reviews/P12-sol.md:8537:  1188	        ? join(dirname(mcpConfigPath), "auth-settings.json") : null;
08-audit/reviews/P12-sol.md:8540:  1191	      const privateFileFlags = new Set(["--mcp-config", "--settings"]);
08-audit/reviews/P12-sol.md:8551:rg -n 'outbound|allowSession|heldCode|runtimeRequestCardFields' /Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/{manager,requests,request-policy,bot-manager}.ts
08-audit/reviews/P12-sol.md:8643:   104	    ownFilesRead?: boolean;
08-audit/reviews/P12-sol.md:8652:   113	  if (isOutboundTool(tool)) return { approve: null, source: "outbound-guard" };
08-audit/reviews/P12-sol.md:8655:   116	  if (context?.ownFilesRead) return { approve: `approved ${tool} (its own files)`, source: "own-files" };
08-audit/reviews/P12-sol.md:8707:1049:      if (turn.toolScope !== undefined && (!isolated || turn.mcpFromUserConfig || turnCliVersion === null || !claudeCliSupports(turnCliVersion, "--strict-mcp-config"))) {
08-audit/reviews/P12-sol.md:8708:1136:      for (const name of turn.toolScope === undefined ? botOwned : Object.keys(mcpServers)) {
08-audit/reviews/P12-sol.md:8709:1137:        if (!canUseMcpServer(turn.toolScope, name)) { delete mcpServers[name]; continue; }
08-audit/reviews/P12-sol.md:8710:1138:        const gated = gateServer({ name, server: mcpServers[name], threadId, nodeEnv: NODE_ENV_FLAG, toolScope: turn.toolScope, ...customServerGate(name, botOwned.has(name), turn.integrations?.customResultBudgets, turnEnvironment), apps: appMountFor(name, turn) });

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/cli.py | sed -n '75,127p;212,236p'
nl -ba 03-pipelines/intel/cli.py | sed -n '15,29p;146,177p'
nl -ba 02-stack/launchd/com.zs.zab.engine.inbox.plist | tail -38
nl -ba 03-pipelines/ops/runner.py | sed -n '173,195p;245,325p'
rg -n 'def read|def __init__' 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    15	
    16	    p = sub.add_parser("run", help="scan, score, harvest and write rows plus observations.jsonl")
    17	    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
    18	    p.add_argument("--include-proposed", action="store_true",
    19	                   help="also scan creators a person has not approved yet (the manifest says so)")
    20	    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows, never live rows")
    21	    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    22	    p.add_argument("--skip-transcripts", action="store_true")
    23	    p.add_argument("--skip-models", action="store_true", help="no Jev or Claude calls; heuristic hook types only")
    24	    p.add_argument("--skip-web", action="store_true", help="creators only: no signals, trends or keywords")
    25	    p.add_argument("--limit-creators", type=int)
    26	    p.add_argument("--max-transcripts", type=int, default=90)
    27	    p.add_argument("--feeds-dir", help="read <channel_id>.xml from this folder instead of YouTube (fixtures)")
    28	    p.set_defaults(func=cmd_run)
    29	
   146	        print(f"{len(rows)} creators; proposed {sum(1 for r in rows if r['status'] == 'proposed')}")
   147	        return 0
   148	    by = (args.by or "").strip().lower()
   149	    if by not in APPROVERS:
   150	        print(f"refused: --by must be one of {', '.join(APPROVERS)}; an agent never approves the list (rubric C1)", file=sys.stderr)
   151	        return 2
   152	    if not args.ref or not args.ref.strip():
   153	        print("refused: --ref must name where the person approved (a Slack thread link or a Plane comment)", file=sys.stderr)
   154	        return 2
   155	    want = {h.strip() for h in args.handles.split(",")} if args.handles else None
   156	    n = 0
   157	    for r in rows:
   158	        if r["status"] == "proposed" and (want is None or r["handle"] in want):
   159	            store.correct("creators", r["id"], {"status": "active", "added_by": by,
   160	                                                "data": {**(r.get("data") or {}), "approval_ref": args.ref, "approved_by": by}},
   161	                          idempotency_key=f"crt-approve:{r['id']}")
   162	            n += 1
   163	    print(f"approved {n} creators by {by} ({args.ref})")
   164	    return 0
   165	
   166	
   167	def cmd_inbox(args) -> int:
   168	    from _lib import runlog
   169	    from _lib.data import default_store
   170	    from intel import inbox
   171	    f = Path(args.file) if args.file else _root() / "data" / "inbox.txt"
   172	    if not f.exists():
   173	        print(f"{f}: no inbox file; nothing to file")
   174	        return 0
   175	    store = default_store()
   176	    with runlog.run("intel", "inbox", store=store, rehearsal=args.rehearsal) as h:
   177	        res = inbox.route(f.read_text(encoding="utf-8").splitlines(), store, handle=h, rehearsal=args.rehearsal)
   204				<key>Hour</key>
   205				<integer>20</integer>
   206				<key>Minute</key>
   207				<integer>0</integer>
   208			</dict>
   209			<dict>
   210				<key>Hour</key>
   211				<integer>20</integer>
   212				<key>Minute</key>
   213				<integer>30</integer>
   214			</dict>
   215			<dict>
   216				<key>Hour</key>
   217				<integer>21</integer>
   218				<key>Minute</key>
   219				<integer>0</integer>
   220			</dict>
   221			<dict>
   222				<key>Hour</key>
   223				<integer>21</integer>
   224				<key>Minute</key>
   225				<integer>30</integer>
   226			</dict>
   227			<dict>
   228				<key>Hour</key>
   229				<integer>22</integer>
   230				<key>Minute</key>
   231				<integer>0</integer>
   232			</dict>
   233			<dict>
   234				<key>Hour</key>
   235				<integer>22</integer>
   236				<key>Minute</key>
   237				<integer>30</integer>
   238			</dict>
   239		</array>
   240	</dict>
   241	</plist>
   173	def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
   174	            slot: str | None = None, force: bool = False, store: Store | None = None,
   175	            alert_fn: Callable[..., dict] | None = None, log: Callable[[str], None] = lambda m: None) -> Outcome:
   176	    root = Path(root).resolve()
   177	    now = now or datetime.now()
   178	    store = store or Store(root)
   179	    alert_fn = alert_fn or alert_mod.send
   180	    with st.job_lock(root, job.name) as got:
   181	        if not got:
   182	            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
   183	        state = st.load(root, job.name)
   184	        if state.get("watermark") is None and not dry_run and not drill:
   185	            state = _restore_watermark(root, job, store, state)
   186	        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)
   187	
   188	
   189	def _restore_watermark(root: Path, job: Job, store: Store, state: dict) -> dict:
   190	    rebuilt = st.rebuild_from_runs(root, job.name, store)
   191	    if rebuilt.get("watermark"):
   192	        state = {**state, "watermark": rebuilt["watermark"]}
   193	        st.save(root, job.name, state)
   194	    return state
   195	
   245	    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
   246	    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)
   247	
   248	    steps_report: list[dict] = []
   249	    failed: str | None = None
   250	    for step in job.steps:
   251	        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
   252	        if step.needs_work and quiet:
   253	            entry["status"] = "quiet_skip"
   254	        elif not pipeline_built(root, step.pipeline):
   255	            entry["status"] = "not_built"
   256	        elif dry_run:
   257	            entry["status"] = "would_run"
   258	        elif drill:
   259	            with open(log_path, "a", encoding="utf-8") as fh:
   260	                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
   261	            entry["status"] = "failed"
   262	            entry["error"] = "forced failure drill: no child command was run"
   263	            failed = entry["error"]
   264	        else:
   265	            rc, text = _run_child(root, job, step, slot_key, log_path, {})
   266	            entry["exit_code"] = rc
   267	            if rc == 0:
   268	                entry["status"] = "ok"
   269	            else:
   270	                entry["status"] = "failed"
   271	                entry["error"] = _tail_reason(text)
   272	                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
   273	        steps_report.append(entry)
   274	        if failed:
   275	            break
   276	    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
   277	        with open(log_path, "a", encoding="utf-8") as fh:
   278	            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
   279	        failed = "forced failure drill: no child command was run"
   280	        steps_report.append({"argv": [], "status": "failed", "error": failed})
   281	
   282	    ran_ok = any(s["status"] == "ok" for s in steps_report)
   283	    all_not_built = all(s["status"] == "not_built" for s in steps_report)
   284	    delta = model_call_count(store) - models_before
   285	    data = {**base_data, "steps": steps_report, "model_calls": delta, "quiet": bool(quiet and not ran_ok and not failed)}
   286	    dur = time.monotonic() - t0
   287	    if not dry_run and not drill:
   288	        data["log"] = str(log_path) if log_path.exists() else None
   289	
   290	    if failed:
   291	        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
   292	                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
   293	        if not drill:
   294	            st.mark_attempt(root, job.name, state, slot_key, "failed")
   295	        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
   296	        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
   297	        a = alert_fn(msg, key=key)
   298	        data["alert"] = {"line": msg, **a}
   299	        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
   300	                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt"},
   301	                              "started_at": started, "finished_at": st.utc_iso()},
   302	                     idempotency_key=f"{run_id}:{job.name}:alert")
   303	        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})
   304	
   305	    status = "ok" if (ran_ok or dry_run) else "skipped"
   306	    if dry_run:
   307	        status = "ok"
   308	    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
   309	         log_path=data.get("log"))
   310	    if dry_run:
   311	        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
   312	    if all_not_built:
   313	        st.mark_attempt(root, job.name, state, slot_key, "not_built")      # try again when a pipeline lands
   314	        return Outcome(job.name, "not_built", "skipped", slot_key, detail={"steps": steps_report})
   315	    extra = {}
   316	    if job.kind == "watch":
   317	        seen = dict(state.get("seen", {}))
   318	        seen.update({k: True for k in info.get("new_keys", [])})
   319	        extra["seen"] = seen
   320	    if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (ran_ok or quiet):
   321	        extra["inbox_hash"] = qinfo["inbox_hash"]
   322	    st.mark_success(root, job.name, state, slot_key, missed, **extra)
   323	    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
   324	
   325	
81:    def __init__(self) -> None:
89:    def __init__(self, root: str | Path | None = None):
399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
490:def read(table: str, **kw: Any) -> list[dict]:

codex
The saved receipts support the routine, deny/allow, and token-stop examples, but K1 requires the pilot to close after a failed check. I also confirmed that the scheduled AEO and digest commands do not match their current CLIs, and that approval cards truncate long payloads. I’m finishing focused checks of those findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import argparse, contextlib, importlib.util, io, json, sys
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
sys.path.insert(0, str(Path(\"02-stack/openmausbot\").resolve()))
from ops import jobs, plist, runner, state, slots
import pilot

for name in (\"aeo\", \"digest\"):
    spec = importlib.util.spec_from_file_location(\"review_\" + name, Path(\"03-pipelines\") / name / \"cli.py\")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    parser = argparse.ArgumentParser(prog=\"engine \" + name)
    mod.register(parser)
    argv = list(jobs.get(name).steps[0].args)
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            parser.parse_args(argv)
            print(\"scheduled argv accepted:\", name, argv)
        except SystemExit as e:
            print(\"scheduled argv rejected:\", name, argv, \"exit\", e.code)

logical = slots.slots_between(jobs.get(\"inbox\"), datetime(2026,11,23), datetime(2026,11,23,23,59))
print(\"inbox slots: logical\", len(logical), \"launchd\", len(plist.calendar_entries(jobs.get(\"inbox\"))))

s = state.blank(\"week\")
called = []
def mark(root, job, target, slot, missed, **extra):
    target.update(watermark=slot, **extra)
    return target
with mock.patch.object(runner, \"quiet_check\", return_value=(False, {})), mock.patch.object(runner, \"model_call_count\", return_value=0), mock.patch.object(runner, \"_attempt_no\", return_value=1), mock.patch.object(runner.st, \"log_dir\", return_value=Path(\"/nonexistent-review-logs\")), mock.patch.object(runner, \"_row\", return_value={}), mock.patch.object(runner.st, \"mark_success\", side_effect=mark), mock.patch.object(runner, \"pipeline_built\", side_effect=lambda root, p: p == \"learn\"), mock.patch.object(runner, \"_run_child\", side_effect=lambda root, j, step, *args: (called.append(step.pipeline) or 0, \"ok\")):
    out = runner._run_locked(jobs.get(\"week\"), Path.cwd(), datetime(2026,11,23,8), s, object(), False, False, None, False, lambda *a, **k: {}, lambda m: None)
    print(\"partial build:\", out.action, out.status, \"called\", called, \"watermark\", s[\"watermark\"])
    again = runner._run_locked(jobs.get(\"week\"), Path.cwd(), datetime(2026,11,23,9), s, object(), False, False, None, False, lambda *a, **k: {}, lambda m: None)
    print(\"same-slot retry after partial build:\", again.action)

cfg = pilot.build_config(real=\"/usr/bin/true\")
cfg[\"instances\"][\"claude\"][\"config\"][\"cli\"] = \"/usr/bin/false\"
cfg[\"instances\"][\"claude\"][\"environment\"][\"ANTHROPIC_API_KEY\"] = \"synthetic-review-sentinel\"
blist = [{\"name\": n, \"approvalMode\": \"ask\", \"outbound\": {\"policy\":\"ask\"}, \"computer\": \"off\", \"browser\": False, \"modelSelection\": {\"instanceId\":\"claude\"}} for n in pilot.BOTS]
def api(method, url, *args, **kwargs):
    return 200, {\"/api/health\": {\"app\":\"openmausbot\",\"version\":\"0.1.161\"}, \"/api/config\": {\"features\": cfg[\"features\"]}, \"/api/mcp/servers\": {\"servers\":[{\"name\":\"inert-sink\"}, {\"name\":\"unexpected-live-server\"}]}}[url]
def exists(p):
    return p == pilot.DATA / \"config.json\"
def read(p, *args, **kwargs):
    return json.dumps(cfg) if p == pilot.DATA / \"config.json\" else \"\"
with mock.patch.object(pilot, \"api\", side_effect=api), mock.patch.object(pilot, \"bots\", return_value=blist), mock.patch.object(pilot, \"running_pid\", return_value=123), mock.patch.object(pilot.subprocess, \"run\", side_effect=lambda argv, **kwargs: SimpleNamespace(stdout=pilot.PINNED_HEAD if argv[0]==\"git\" else \"node server/openmausbot.ts serve\", returncode=0)), mock.patch.object(Path, \"exists\", exists), mock.patch.object(Path, \"read_text\", read), mock.patch.object(Path, \"stat\", return_value=SimpleNamespace(st_mode=0o100600)):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = pilot.check()
    print(\"check with wrong wrapper, billing variable, extra MCP, absent audit, absent QA deny:\", code, buf.getvalue().splitlines()[-1])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
scheduled argv rejected: aeo ['check'] exit 2
scheduled argv rejected: digest ['run', '--post-card'] exit 2
inbox slots: logical 31 launchd 32
partial build: ran ok called ['learn'] watermark 2026-11-23
same-slot retry after partial build: done
check with wrong wrapper, billing variable, extra MCP, absent audit, absent QA deny: 0 23/23 checks pass

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import contextlib, io, sys
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
sys.path.insert(0, str(Path(\"02-stack/openmausbot\").resolve()))
from ops import state, runner, jobs, slots, alert
import claude_capped as cc

rows = [{\"pipeline\":\"ops\",\"step\":\"inbox\",\"event\":\"end\",\"status\":\"ok\",\"slot_date\":\"2026-11-23T09:00\",\"finished_at\":\"2026-11-23T17:01:00Z\",\"data\":{\"inbox_hash\":\"already-processed\"}}]
rebuilt = state.rebuild_from_runs(Path.cwd(), \"inbox\", SimpleNamespace(read=lambda *a, **kw: rows))
print(\"recovered inbox state:\", {k:rebuilt[k] for k in (\"watermark\",\"inbox_hash\",\"last_success_at\")})

stale = {**state.blank(\"measure\"), \"watermark\":\"2026-11-22\"}
with mock.patch.object(runner.st, \"job_lock\", return_value=contextlib.nullcontext(True)), mock.patch.object(runner.st,\"load\",return_value=stale), mock.patch.object(runner,\"_restore_watermark\") as recovery, mock.patch.object(runner,\"_run_locked\",return_value=None):
    runner.run_job(jobs.get(\"measure\"),Path.cwd(),store=object())
    print(\"existing stale watermark triggers durable recovery:\", recovery.called)

with mock.patch.object(alert,\"zs_slack_path\",return_value=\"/fake/zs-slack\"), mock.patch.object(alert.subprocess,\"run\",return_value=SimpleNamespace(returncode=0,stdout=\"posted ts=1\",stderr=\"\")) as run:
    alert.send(\"review\",key=\"review\")
    print(\"alert child supplied sanitized env:\", \"env\" in run.call_args.kwargs)

child = SimpleNamespace(stdout=iter([\"ordinary text output\\n\"]), pid=999, wait=lambda **kw:0, poll=lambda:None)
with mock.patch.object(cc,\"find_real_claude\",return_value=\"/fake/claude\"), mock.patch.object(cc,\"settings_auth_names\",return_value=[\"apiKeyHelper\"]), mock.patch.object(cc,\"audit\"), mock.patch.object(cc.os,\"umask\"), mock.patch.object(cc.signal,\"signal\"), mock.patch.object(cc.subprocess,\"Popen\",return_value=child) as popen, mock.patch.dict(cc.os.environ,{\"ZS_PILOT_TOKEN_CAP\":\"1\"}):
    with contextlib.redirect_stdout(io.StringIO()):
        rc = cc.main([\"-p\"])
    print(\"wrapper with unsafe auth setting and text stdout launched child:\", popen.called,\"exit\",rc)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
recovered inbox state: {'watermark': '2026-11-23T09:00', 'inbox_hash': None, 'last_success_at': None}
existing stale watermark triggers durable recovery: False
alert child supplied sanitized env: False
wrapper with unsafe auth setting and text stdout launched child: True exit 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "plutil -lint 02-stack/launchd/*.plist
stat -f '%Lp %N' /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/launchd/com.zs.zab.engine.aeo.plist: OK
02-stack/launchd/com.zs.zab.engine.brief.plist: OK
02-stack/launchd/com.zs.zab.engine.cut.plist: OK
02-stack/launchd/com.zs.zab.engine.digest.plist: OK
02-stack/launchd/com.zs.zab.engine.inbox.plist: OK
02-stack/launchd/com.zs.zab.engine.intel.plist: OK
02-stack/launchd/com.zs.zab.engine.measure.plist: OK
02-stack/launchd/com.zs.zab.engine.verify.plist: OK
02-stack/launchd/com.zs.zab.engine.week.plist: OK
600 /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'tailscale serve status' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
The Tailscale CLI failed to start: Failed to load preferences.


codex
The focused checks reproduced the scheduler bugs. A simulated unsafe pilot configuration also returned “23/23 checks pass” despite a wrong wrapper, a billing variable, an extra MCP server, and no audit. All nine plists lint successfully. The sandbox blocked live process and Tailscale checks, so I’ll qualify the current runtime state accordingly.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import json
from pathlib import Path
state=Path.home()/\".local/state/zs-agent-business/openmausbot-pilot\"
audit=state/\"claude-audit.jsonl\"
if audit.exists():
    rows=[json.loads(x) for x in audit.read_text().splitlines() if x.strip()]
    starts=[r for r in rows if r.get(\"event\")==\"start\"]
    print(\"current audit starts:\",len(starts),\"billing env flags:\",sum(bool(r.get(\"billing_vars_in_child_env\")) for r in starts),\"settings flags:\",sum(bool(r.get(\"settings_auth_names\")) for r in starts))
p=Path(\"data/runs.jsonl\")
rows=[json.loads(x) for x in p.read_text().splitlines() if x.strip()]
print(\"matching dry run indexes:\",[(i+1,r.get(\"event\"),r.get(\"status\")) for i,r in enumerate(rows) if r.get(\"run_id\")==\"ops-20261119T114812Z-8a576d\"])
text=Path(\"08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt\").read_text()
print(\"launchd receipt jobs:\",sum(text.count(\"## launchctl print gui/501/com.zs.zab.engine.\"+n+\"\\n\") for n in (\"brief\",\"cut\",\"inbox\",\"measure\",\"intel\",\"week\",\"aeo\",\"digest\",\"verify\")),\"OK lines:\",text.count(\": OK\"),\"last exit 0:\",text.count(\"last exit code = 0\"))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
current audit starts: 49 billing env flags: 0 settings flags: 0
matching dry run indexes: [(305, 'start', 'started'), (306, 'end', 'ok')]
launchd receipt jobs: 9 OK lines: 18 last exit 0: 9

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/runner.py | sed -n '1,15p;140,166p'
nl -ba 02-stack/openmausbot/pilot.py | sed -n '254,277p;308,328p'
git diff --stat" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Run one scheduled job: pick the slot, skip what is done, run the steps, record rows, alert on failure.
     2	
     3	Rules (SPEC 3.6)
     4	  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
     5	  * Catch-up once: after sleep, only the newest due slot runs; older ones are closed as `missed`.
     6	  * Every real run writes `runs` rows (start and end) with the slot date; a failure also posts ONE line to
     7	    #agent-alerts with the log path.
     8	  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
     9	  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
    10	    exits 0 without writing more. `--force-fail` is a drill: it fails on purpose, posts the alert tagged
    11	    `[drill]`, and never touches the watermark.
    12	"""
    13	from __future__ import annotations
    14	
    15	import hashlib
   140	
   141	
   142	def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
   143	    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
   144	               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
   145	               for r in store.read("runs", rehearsal=None))
   146	
   147	
   148	def _run_child(root: Path, job: Job, step: Step, slot: str, log_path: Path, extra_env: dict) -> tuple[int, str]:
   149	    argv = [*engine_cmd(root), *_expand(step, slot)]
   150	    env = envsafe.tool_env()
   151	    env.update({"ZS_ENGINE_ROOT": str(root), "ZS_OPS_JOB": job.name, "ZS_OPS_SLOT": slot, **extra_env})
   152	    t0 = time.monotonic()
   153	    try:
   154	        cp = subprocess.run(argv, cwd=str(root), env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL,
   155	                            timeout=min(step.timeout_s, job.timeout_s))
   156	        rc, out = cp.returncode, (cp.stdout or "") + (("\n[stderr]\n" + cp.stderr) if cp.stderr else "")
   157	    except subprocess.TimeoutExpired as exc:
   158	        rc, out = 124, f"timeout after {step.timeout_s}s\n" + ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   159	    except OSError as exc:
   160	        rc, out = 127, f"{type(exc).__name__}: {exc}"
   161	    text = redact(out)[-LOG_CAP:]
   162	    with open(log_path, "a", encoding="utf-8") as fh:
   163	        fh.write(f"$ engine {' '.join(_expand(step, slot))}\n[exit {rc} in {time.monotonic() - t0:.1f}s]\n{text}\n")
   164	    return rc, text
   165	
   166	
   254	def apply() -> int:
   255	    cp = omb("team", "apply", str(HERE / "team.yaml"))
   256	    print(cp.stdout.strip() or cp.stderr.strip())
   257	    if cp.returncode != 0:
   258	        return cp.returncode
   259	    for b in bots():
   260	        if b["name"] in BOTS:
   261	            st, body = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
   262	            print(f"outbound ask for {b['name']}: http {st}")
   263	            if st >= 300:
   264	                return 1
   265	    st, body = api("GET", "/api/mcp/servers")
   266	    have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
   267	    if SINK_SERVER not in have:
   268	        cfg = build_config()["mcpServers"][SINK_SERVER]
   269	        st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
   270	        print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
   271	        if st >= 300:
   272	            return 1
   273	    if check(quiet=True) == 0:
   274	        print("route:", route_up())
   275	    return 0
   276	
   277	
   308	    add("engines enabled: claude only", on == ["claude"], ",".join(on))
   309	    cmd = subprocess.run(["ps", "-p", str(running_pid() or 0), "-o", "command="], capture_output=True, text=True).stdout
   310	    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd, cmd.strip()[-120:])
   311	    log_text = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
   312	    add("analytics: no UI page opened by the pilot", "posthog" not in log_text.lower(),
   313	        "PostHog is client-side in the web UI (analytics.ts); a person who opens the UI must first set the opt-out in Settings")
   314	    inst = disk["instances"]["claude"]
   315	    add("native tools read-only (no shell, no write)", inst.get("config", {}).get("tools") == list(NATIVE_TOOLS), json.dumps(inst.get("config", {}).get("tools")))
   316	    add("engine updater has nothing to update (no app-installed engine copy)", not (DATA / "engines").exists(), str(DATA / "engines"))
   317	    modes = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
   318	    add("state files are owner-only", all(m == "0o600" for m in modes.values()), json.dumps(modes))
   319	    rows = [json.loads(x) for x in AUDIT.read_text().splitlines()] if AUDIT.exists() else []
   320	    leaks = [r for r in rows if r.get("billing_vars_in_child_env") or r.get("settings_auth_names")]
   321	    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
   322	    add("token cap configured", (disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP", "0") != "0"),
   323	        disk["instances"]["claude"]["environment"].get("ZS_PILOT_TOKEN_CAP"))
   324	    srv = api("GET", "/api/mcp/servers")[1]
   325	    names = [s.get("name") for s in (srv.get("servers") or [])] if isinstance(srv, dict) else []
   326	    add("inert send target registered", SINK_SERVER in names, ",".join(n for n in names if n))
   327	    bad = 0
   328	    for name, ok, detail in results:
 marketing-engine/.gitignore                        |  16 +++++++
 marketing-engine/README.md                         |  53 +++++++++++++++++++++
 .../zs_aeo/__pycache__/__init__.cpython-312.pyc    | Bin 322 -> 329 bytes
 .../aeo/zs_aeo/__pycache__/engines.cpython-312.pyc | Bin 11012 -> 11019 bytes
 4 files changed, 69 insertions(+)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'Popen|subprocess.run|start_new_session|killpg|finally|signal.signal' 03-pipelines/_lib/models.py
nl -ba 03-pipelines/_lib/models.py | sed -n '330,390p'
nl -ba 03-pipelines/ops/runner.py | sed -n '154,160p'
nl -ba 03-pipelines/ops/plist.py | sed -n '31,39p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
227:def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
228:    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
298:        rc, out, serr = (runner or _subprocess_runner)(argv, prompt, child, timeout)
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
   154	        cp = subprocess.run(argv, cwd=str(root), env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL,
   155	                            timeout=min(step.timeout_s, job.timeout_s))
   156	        rc, out = cp.returncode, (cp.stdout or "") + (("\n[stderr]\n" + cp.stderr) if cp.stderr else "")
   157	    except subprocess.TimeoutExpired as exc:
   158	        rc, out = 124, f"timeout after {step.timeout_s}s\n" + ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   159	    except OSError as exc:
   160	        rc, out = 127, f"{type(exc).__name__}: {exc}"
    31	def calendar_entries(job: Job) -> list[dict]:
    32	    if job.kind == "daily":
    33	        return [{"Hour": job.hour, "Minute": job.minute}]
    34	    if job.kind == "weekly":
    35	        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
    36	    if job.kind == "interval":
    37	        lo, hi = job.hours
    38	        return [{"Hour": h, "Minute": m} for h in range(lo, hi + 1) for m in range(0, 60, job.every_min)]
    39	    return []

codex
- **BLOCK — [capture_pilot.py:339](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/openmausbot/capture_pilot.py:339)** — Receipt d explicitly records `api.anthropic.com` traffic, but capture continues and restarts the pilot. OAuth does not satisfy HG4’s explicit host prohibition. K1 permits an honestly recorded failure only when the pilot closes. **Fix:** propagate failed checks, close the server and private route, and capture shutdown evidence. Current liveness could not be independently checked in this sandbox.

- **BLOCK — [ops/alert.py:50](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/alert.py:50)** — The alert subprocess inherits the parent environment. A shell containing `ANTHROPIC_API_KEY` therefore passes it to `zs-slack`, violating HG4 despite sanitizing pipeline children. **Fix:** sanitize every ops subprocess environment and add a negative test for the alert child.

- **BLOCK — [claude_capped.py:217](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py:217)** — Credential settings are detected but only audited; the child still starts. Furthermore, the inspection ignores the generated `--settings` file, through which OpenMausBot carries authentication settings. Environment scrubbing cannot prevent the CLI from loading those credentials afterward. **Fix:** reject credential-bearing effective settings before spawning and validate supplied settings files.

- **BLOCK — [pilot.py:314](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:314)** — `check` does not verify the capped-wrapper path, reject extra MCP servers, inspect instance billing variables, or enforce QA’s send denials. Missing audit evidence also passes. An in-memory reproduction containing all these defects returned **23/23 checks pass**. **Fix:** validate the complete effective configuration, verify the sink command and arguments, require execution evidence, and add mutation tests for each forbidden condition.

- **BLOCK — [ops/jobs.py:82](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/jobs.py:82)** — The AEO schedule invokes unsupported `aeo check`; digest invokes unsupported `digest run --post-card`. Both scheduled argument lists fail their current parsers with exit 2. The fake engine tests accept arbitrary arguments and miss this. **Fix:** wire the schedules to the implemented commands and test scheduled arguments against the real parsers.

- **WARN — [OpenMausBot/server/tool-summary.ts:72](/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/tool-summary.ts:72)** — The pilot’s native approval card truncates serialized arguments to 200 characters, while Allow returns the full original arguments. A long message can therefore include content the approver never sees. The saved short-message example does not test this. **Fix:** require a complete payload preview with a digest, or reject payloads that cannot be shown completely; test payloads differing after character 200.

- **WARN — [ops/runner.py:312](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:312)** — Missing pipelines keep a slot open only when *every* step is `not_built`. With `learn` present and `plan`/`script` absent, the Monday job reports success and advances its watermark; subsequent triggers skip the missing work. This was reproduced in memory. **Fix:** retain incomplete slots and resume their outstanding steps.

- **WARN — [ops/runner.py:250](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:250)** — A failed multi-step job retries from its first step. If script generation fails after learning and planning succeed, the next attempt repeats both successful operations and their model calls. **Fix:** persist successful steps by job, slot, and input identity, and skip them on retry; test failure in a later step.

- **WARN — [ops/runner.py:184](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:184)** — Recovery runs only when the watermark is absent. A crash after writing an `ok` end row but before saving state leaves an older watermark and causes completed work to repeat. Deleted-state recovery also restores neither watched-file `seen` values nor `inbox_hash`, so processed inputs repeat. **Fix:** reconcile durable completion records on every trigger and persist enough information to reconstruct all deduplication state.

- **WARN — [pilot.py:254](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:254)** — Contrary to the builder claim, `apply` takes no lifecycle lock and does not establish that the target server belongs to this pilot before changing it. It also returns 0 when its final safety check fails. **Fix:** lock the complete operation, verify server ownership before mutation, and propagate check and route failures.

- **WARN — [pilot.py:312](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:312)** — Absence of “posthog” in the server log does not prove analytics are disabled. The pinned browser client defaults analytics on and initializes it when the app opens, before someone can visit Settings. **Fix:** enforce opt-out before serving the UI and verify browser-side requests.

- **WARN — [claude_capped.py:238](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py:238)** — Print-mode calls are accepted without requiring stream JSON. Ordinary `-p` text output fails JSON parsing and leaves the meter at zero, bypassing the cap. The wrapper test conceals this by making its fake CLI emit JSON regardless of flags. **Fix:** enforce the required streaming format or reject unsupported print modes, and test plain-text output.

- **WARN — [ops/runner.py:154](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:154)** — The timeout kills the immediate engine process without supervising its descendants. Model or rendering children can survive while the job releases its lock, allowing a retry to overlap unfinished work. **Fix:** supervise each job’s process group and terminate and reap its descendants before releasing the lock.

- **WARN — [capture_pilot.py:135](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/openmausbot/capture_pilot.py:135)** — Receipt c requires global sink counts of exactly zero and one. Its successful first capture leaves one row, so an unchanged rerun fails even when approval enforcement works. It also does not compare the allowed row’s arguments with the approved payload. **Fix:** use isolated capture state or baseline deltas, assert response success and exact arguments, and clean up in `finally`.

- **NIT — [ops/plist.py:38](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/plist.py:38)** — The inbox plist schedules 22:30, while logical slot generation stops at 22:00: 32 launchd triggers versus 31 logical slots. The tests explicitly accept both incompatible counts. **Fix:** generate both schedules from the same slot definition and assert equality.
hook: Stop
hook: Stop Completed
tokens used
188,980
- **BLOCK — [capture_pilot.py:339](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/openmausbot/capture_pilot.py:339)** — Receipt d explicitly records `api.anthropic.com` traffic, but capture continues and restarts the pilot. OAuth does not satisfy HG4’s explicit host prohibition. K1 permits an honestly recorded failure only when the pilot closes. **Fix:** propagate failed checks, close the server and private route, and capture shutdown evidence. Current liveness could not be independently checked in this sandbox.

- **BLOCK — [ops/alert.py:50](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/alert.py:50)** — The alert subprocess inherits the parent environment. A shell containing `ANTHROPIC_API_KEY` therefore passes it to `zs-slack`, violating HG4 despite sanitizing pipeline children. **Fix:** sanitize every ops subprocess environment and add a negative test for the alert child.

- **BLOCK — [claude_capped.py:217](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py:217)** — Credential settings are detected but only audited; the child still starts. Furthermore, the inspection ignores the generated `--settings` file, through which OpenMausBot carries authentication settings. Environment scrubbing cannot prevent the CLI from loading those credentials afterward. **Fix:** reject credential-bearing effective settings before spawning and validate supplied settings files.

- **BLOCK — [pilot.py:314](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:314)** — `check` does not verify the capped-wrapper path, reject extra MCP servers, inspect instance billing variables, or enforce QA’s send denials. Missing audit evidence also passes. An in-memory reproduction containing all these defects returned **23/23 checks pass**. **Fix:** validate the complete effective configuration, verify the sink command and arguments, require execution evidence, and add mutation tests for each forbidden condition.

- **BLOCK — [ops/jobs.py:82](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/jobs.py:82)** — The AEO schedule invokes unsupported `aeo check`; digest invokes unsupported `digest run --post-card`. Both scheduled argument lists fail their current parsers with exit 2. The fake engine tests accept arbitrary arguments and miss this. **Fix:** wire the schedules to the implemented commands and test scheduled arguments against the real parsers.

- **WARN — [OpenMausBot/server/tool-summary.ts:72](/Users/zero-suminc./projects/tools/third-party/OpenMausBot/server/tool-summary.ts:72)** — The pilot’s native approval card truncates serialized arguments to 200 characters, while Allow returns the full original arguments. A long message can therefore include content the approver never sees. The saved short-message example does not test this. **Fix:** require a complete payload preview with a digest, or reject payloads that cannot be shown completely; test payloads differing after character 200.

- **WARN — [ops/runner.py:312](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:312)** — Missing pipelines keep a slot open only when *every* step is `not_built`. With `learn` present and `plan`/`script` absent, the Monday job reports success and advances its watermark; subsequent triggers skip the missing work. This was reproduced in memory. **Fix:** retain incomplete slots and resume their outstanding steps.

- **WARN — [ops/runner.py:250](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:250)** — A failed multi-step job retries from its first step. If script generation fails after learning and planning succeed, the next attempt repeats both successful operations and their model calls. **Fix:** persist successful steps by job, slot, and input identity, and skip them on retry; test failure in a later step.

- **WARN — [ops/runner.py:184](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:184)** — Recovery runs only when the watermark is absent. A crash after writing an `ok` end row but before saving state leaves an older watermark and causes completed work to repeat. Deleted-state recovery also restores neither watched-file `seen` values nor `inbox_hash`, so processed inputs repeat. **Fix:** reconcile durable completion records on every trigger and persist enough information to reconstruct all deduplication state.

- **WARN — [pilot.py:254](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:254)** — Contrary to the builder claim, `apply` takes no lifecycle lock and does not establish that the target server belongs to this pilot before changing it. It also returns 0 when its final safety check fails. **Fix:** lock the complete operation, verify server ownership before mutation, and propagate check and route failures.

- **WARN — [pilot.py:312](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/pilot.py:312)** — Absence of “posthog” in the server log does not prove analytics are disabled. The pinned browser client defaults analytics on and initializes it when the app opens, before someone can visit Settings. **Fix:** enforce opt-out before serving the UI and verify browser-side requests.

- **WARN — [claude_capped.py:238](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py:238)** — Print-mode calls are accepted without requiring stream JSON. Ordinary `-p` text output fails JSON parsing and leaves the meter at zero, bypassing the cap. The wrapper test conceals this by making its fake CLI emit JSON regardless of flags. **Fix:** enforce the required streaming format or reject unsupported print modes, and test plain-text output.

- **WARN — [ops/runner.py:154](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/runner.py:154)** — The timeout kills the immediate engine process without supervising its descendants. Model or rendering children can survive while the job releases its lock, allowing a retry to overlap unfinished work. **Fix:** supervise each job’s process group and terminate and reap its descendants before releasing the lock.

- **WARN — [capture_pilot.py:135](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/openmausbot/capture_pilot.py:135)** — Receipt c requires global sink counts of exactly zero and one. Its successful first capture leaves one row, so an unchanged rerun fails even when approval enforcement works. It also does not compare the allowed row’s arguments with the approved payload. **Fix:** use isolated capture state or baseline deltas, assert response success and exact arguments, and clean up in `finally`.

- **NIT — [ops/plist.py:38](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/plist.py:38)** — The inbox plist schedules 22:30, while logical slot generation stops at 22:00: 32 launchd triggers versus 31 logical slots. The tests explicitly accept both incompatible counts. **Fix:** generate both schedules from the same slot definition and assert equality.
