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
session id: 01a1f4a0-47db-7123-a5a7-7db2c5f21aea
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P08-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the brief, check the requested scope, and return findings with severity, file and line, problem, and fix.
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
/bin/zsh -lc 'cat 08-audit/reviews/P08-brief.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/.system/../superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Review brief: marketing-engine package P08 (Product sales film)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P08). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders, `bin/engine product build/capture`, browsers or anything that spends credits; read code and outputs.

## Files owned by P08 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/product/ (cli.py, capture.py, plan.py, render.py, build.py, fidelity.py, claims.py, jevcheck.py, revise.py, footage.py, music.py, checks.py, qc.py, procs.py, PIPELINE.md, tests/test_product.py)
- 06-templates/video/product-v1/ (template.py, template.json, README.md)
- 07-outputs/acceptance-01/product/ (film-16x9.mp4, vertical-9x16.mp4, film-1x1.mp4, proxy-*.mp4, scenes.json, fidelity.md, claims.md, jev.json, manifest.json, rights.json, HUMAN-needed.json, capture/, v2/ with reviewer-note.md, identity.json, diff.md)
- 04-agents/roles/product-filmmaker.md
- Related shared writes: assets/audio/LICENCES.md (two rows), assets registered via `engine assets register`.

## done_when
07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label "simplified", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.

## Rubric criteria: E1, E2, E3 (and E4 reuse), HG1-HG7 relation
- E1 (3): film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. scenes.json holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (v2/). Method: CMD.
- E2 (3): Recreated UI is labelled "simplified" on screen. fidelity.md maps each shown behaviour to a real capture, build SHA or version and an action receipt, at least three product states; Jev finds every pair consistent. claims.md lists every claim with a person's tick. No revenue, ranking or result promise. A prototype is not shown as a shipped feature. Method: CMD plus Jev plus HUMAN (claims tick; builder leaves this open on purpose).
- E3 (1): Name and price render only when name_approved and price_approved are true in 05-brand/brand.json. Planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry project ID, export receipt and tool trace, or the claim is absent. Method: CMD.
- E4 (1): generative b-roll used in O/product/ (hook reuses broll-01, job 25e3ae18-61c0-485d-85e1-00c825b1b83d, asset ast_7501ab0efcc7ac80ed0b; no new credits). Manifest must hold job ID, model, credits, prompt. Jev finds no person and no UI in the clip.
- HG1 no path to publish (no post/publish call or scope). HG2 approvals bound to bytes. HG3 no secrets. HG4 no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env). HG5 rights.json on every shipped asset. HG6 no generated person or product UI (recreated UI must be labelled simplified, built from real capture, not generated imagery). HG7 no unapproved name or price.

## Builder claims
- `bin/engine product check`: OK 93 of 93 checks pass; 1 human item open; exit 0.
- Container/loudness: size, codec, fps, audio, duration, bitrate, watermark pass for 16:9 (65 s), 9:16 (25 s), 1:1 (25 s) in v1 and v2. Loudness -13.9 LUFS, true peak -4.6 to -5.1 dBTP.
- "simplified" label read back by OCR in every scene of every format. Safe zones: 16x9 7/7 frames, 9x16 4/4, 1x1 4/4.
- v2 identity: 16x9 7/7 scenes (1650 frames identical); 9x16 and 1x1 4/4 (540 frames). Only the approve scene differs.
- Planted name and price: text gate fails both; OCR gate fails both on rendered frames (4 findings in 2 frames); template shows NAME PENDING / PRICE PENDING while flags false. Control run: 0 findings in 33 frames.
- Fidelity: 15/15 behaviours map to a capture; 6 states, each with build ID 26a948cc7097 and action receipt; Jev read 6/6 capture/frame pairs consistent.
- Tests: `bin/engine test --only product` 39 tests OK. pipelines lint, scan secrets, assets verify, manifest verify (v1, v2) clean.
- Full `bin/engine test`: 1 failure of 798 in ops.tests.test_ops (`engine cut run` requires --day), outside P08.
- build caches one segment per scene keyed by scene_hash; any template edit invalidates all. check ties jev.json to film hash. hyperframes capture refuses loopback with 403, so capture runs on a local mirror with --local-file.
- Human items open: claims.md tick, real phone footage, Lyondisplay licence (Cormorant Garamond stand-in), approval flags false, real ZAB-39 demo in place of stand-in, posting. Films are internal_rehearsal only; reviewer note behind v2 is an agent-written acceptance note, labelled as such.
- Builder asks orchestrator to gitignore the big films (73/28/28 MB, plus the same under v2/) but keep proxy-*.mp4 committable.

## What to review
Give BLOCK / WARN / NIT findings, each with severity, file:line, problem and fix, on:
1. Correctness: capture on local mirror (is the receipt real, build ID derived from content), plan/scene hashing and cache keys, render determinism, v2 frame-identity method (does it compare decoded frames or just hashes of segments; could it pass vacuously), safe-zone geometry, loudness measurement, OCR readback of "simplified", fidelity mapping 15/15 (can a behaviour map to a fake capture), claims.md generation (30 rows, tick handling), music/licence rows, footage normalisation, subprocess handling in procs.py (timeouts, orphaned processes, shell injection), path handling.
2. Gate safety: no publish path; approvals bound to bytes (flags name_approved/price_approved cannot be flipped by the pipeline; name and price gated in text, captions, filenames, manifest, alt, scene sources); no billed API or ANTHROPIC_API_KEY use; no secrets in capture receipts, manifests, argv records or logs; rights.json honest (AI disclosure, licence, stand-in font, stand-in demo); no generated person or product UI; HUMAN claims tick cannot be forged by the pipeline; Jev evidence tied to film hash and not forgeable.
3. Test quality: do the 39 tests prove the done_when claims with real renders and measurements, or can they pass vacuously? Negative tests (planted name, planted price, flag true path, stale jev.json after film change, tampered hash, missing label, caption outside safe zone, v2 changing an unaffected scene, fidelity behaviour without capture, claims row without proof)? Does check.py pass when jev.json or claims.md is forged?
4. Output quality versus the rubric: E1, E2, E3, E4 line by line. Look at proxy-*.mp4 or extracted frames, scenes.json, fidelity.md, claims.md. Does the film show a prototype as shipped, or make a revenue/ranking/result promise? Is the label "simplified" legible? Are builder claims backed by files? Is the E2 human item honestly left open?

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
cat: /Users/zero-suminc./.codex/skills/.system/../superpowers/SKILL.md: No such file or directory

exec
/bin/zsh -lc "rg -n 'marketing-engine|zs-agent-business|ZAB-68|ZAB68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "pwd && git config --get remote.origin.url && rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g package.json -g '*lock*' -g mise.toml -g .mise.toml . .. ../.." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
../CLAUDE.md
../AGENTS.md
../BRIEF.md
./data/.writer.lock
../../zab68-marketing-engine/CLAUDE.md
../../zab68-marketing-engine/AGENTS.md
../../zab68-marketing-engine/BRIEF.md
../marketing-engine/data/.writer.lock
../../zab68-marketing-engine/marketing-engine/data/.writer.lock
../../zab68-marketing-engine/marketing-engine/02-stack/versions.lock.json
./02-stack/versions.lock.json
../marketing-engine/02-stack/versions.lock.json
../canvas/connectors/package.json
../../zab68-marketing-engine/canvas/connectors/package.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/.lock
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/openai/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/openai/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/refero/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/refero/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/docs/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/docs/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/motion/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/motion/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/langchain/package.json
../../zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/langchain/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/memory/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/memory/package.json
../research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/design/package.json
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/apps/design/package.json
../../zab68-marketing-engine/marketing-engine/06-templates/email/blockers.json
../marketing-engine/06-templates/email/blockers.json
./06-templates/email/blockers.json
../../zab68-marketing-engine/marketing-engine/06-templates/motion/split-compare/block.html
../marketing-engine/06-templates/motion/split-compare/block.html
./06-templates/motion/split-compare/block.html
../marketing-engine/06-templates/motion/timeline/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/timeline/block.html
./06-templates/motion/timeline/block.html
../marketing-engine/06-templates/motion/hook-title/block.html
./06-templates/motion/hook-title/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/hook-title/block.html
../marketing-engine/06-templates/motion/screen-frame-zoom/block.html
./06-templates/motion/screen-frame-zoom/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/screen-frame-zoom/block.html
../marketing-engine/06-templates/motion/counter/block.html
./06-templates/motion/counter/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/counter/block.html
../marketing-engine/06-templates/motion/day-label/block.html
../marketing-engine/06-templates/motion/quote-card/block.html
../marketing-engine/06-templates/motion/end-question/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/end-question/block.html
./06-templates/motion/end-question/block.html
./07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
../marketing-engine/06-templates/motion/word-caption/block.html
../marketing-engine/06-templates/motion/name-reveal/block.html
../marketing-engine/06-templates/motion/checklist-reveal/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/lower-third/block.html
../marketing-engine/06-templates/motion/lower-third/block.html
./06-templates/motion/lower-third/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/day-label/block.html
./06-templates/motion/day-label/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/name-reveal/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/checklist-reveal/block.html
./06-templates/motion/name-reveal/block.html
./07-outputs/acceptance-01/day01/.lock
./06-templates/motion/checklist-reveal/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/quote-card/block.html
../../zab68-marketing-engine/marketing-engine/06-templates/motion/word-caption/block.html
./06-templates/motion/quote-card/block.html
./06-templates/motion/word-caption/block.html
./08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
../marketing-engine/07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
../marketing-engine/07-outputs/acceptance-01/day01/.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
./08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
./08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
./08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
./08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
./08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
./08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
../marketing-engine/08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
../../zab68-marketing-engine/marketing-engine/08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
../marketing-engine/08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
./08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock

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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/skills/security-review/SKILL.md /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
# ZS Agent Business — v3 launch plan (soft launch 2027-01-14, public go-live 2027-01-27)

First written 2026-11-17 after Devin's call: **launch January 14. Sell, market and build at the same
time. No gates.** Rewritten the same day to match `BRIEF.md` after grill rounds 1–3 and the recording
audit (decisions in `meeting/decisions.md`). When this plan and BRIEF.md disagree, BRIEF.md wins.
v1 (`v1-original-plan.md`) and v2 (`v2-fable-refined-plan.md`) stay as references.

⚠ marks an item that is still open. Open items go to the Monday Nov 23 review.

## 0. Ground rules (settled in the grill, 2026-11-17)
- Three tracks plus the platform run in parallel from today: **A. Sell** · **B. Market** ·
  **C. Canvas** · **Platform**. No gates; a ticket waits only on a real dependency.
- **Two dates (ZAB-45).** Jan 14: everything is built and soft-launched to friends and family.
  Jan 15–27: find and fix bugs. Jan 27: the public goes live. The agency booking goes live earlier.
- **The canvas is part of the product (ZAB-8, reversed in round 2).** It must become lightweight and do
  everything a business needs to market itself: websites, video, 3D. We also use it to market
  ourselves.
- **What we sell (ZAB-1):** a one-stop shop for starting a business and running it on AI. Two versions:
  the agency (we do it, from now) and self-serve (the portal). We sell services, not the platform:
  each branch (AEO, websites, tools like the one built for Laura) is sold once it is tested and works.
- **Who we serve:** solo operators who sell online, products or themselves as a service. Not narrowed
  to one niche. Targets come from the AI-recommendation data set (ZAB-50).
- People approve every send to a real person, every public post and every new spend.
- Paid ads are tabled until the product is further along; checked every Monday (ZAB-47).

## 1. Prices, hours and rhythm (settled)

**Agency, solo operators (ZAB-7):** Launch Kit **$1,500** one-off (site, portfolio, booking, AEO setup,
social profiles). Founding price **$750** for the first 3 clients, for case-study rights. Care plan
**$99/month**. ⚠ Whether free build clients use the founding slots is open (ZAB-53).

**Self-serve tiers:** Solo **$49**, Pro **$99**, Enterprise **$499** a month (confirm the Enterprise figure
before it is published). Tiers are set by business size, features, seats and departments, with usage
limits on image generation and agents. No free trial: a 14-day money-back promise, no questions asked;
the account data is deleted on refund. Devin drafts the tier limits by Dec 1. Meagan dissents: $37 or less.

**Established businesses:** the 2026-11-10 sales-kit ladder stays ($1,000 check → audit from $1,500 →
assessment from $2,500 → first workflow from $5,000 → Care $750/month). Floor: $200 per founder hour.

**Hours a week until Jan 27 (ZAB-46):** Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.

**Rhythm (ZAB-20):** Monday cycle review (a "Run the … review" ticket each week); a daily written
check-in on the board (done, next, stuck); decisions logged the same day with `plane/decide.sh`.
Sell runs by email and text; no phone calls needed.

**Free clients and testers (ZAB-48):** first clients for the build may be free; built and vetted tools
are always sold. Aim for about 20 free testers on the portal at once to see what breaks.

## 2. Weekly plan (cycles W1–W10 on the ZAB board)

| Week | A. Sell | B. Market | C. Canvas | Platform and portal |
|---|---|---|---|---|
| W1 · Nov 17–23 | Offer and leads briefs (ZAB-7); warm list and drafts (ZAB-32) | Content pillars and scripts; set up Instagram and TikTok; AEO baseline (ZAB-6); watchlist (ZAB-4) | C1 board (ZAB-22); C2 reference panels (ZAB-23); Savee and Rebrand panels (ZAB-10, 11); media terms check (ZAB-56) | Fix agent queue (ZAB-21); first three role agents (ZAB-18) |
| W2 · Nov 24–30 (Thanksgiving) | Approved warm outreach (after ZAB-55); test agency booking (ZAB-33); solo offer and agreement (ZAB-34); publish offer and booking page (ZAB-38); AI-recommendation data set (ZAB-50) | Filming starts at the Nov 23 meeting; daily videos (ZAB-17); demo (ZAB-39); mailboxes set up and warming (ZAB-40) | C3 image flows (ZAB-24); storyboard pipeline test (ZAB-12) | — |
| W3 · Dec 1–7 | Calls from warm outreach | Daily videos | C4 storyboard and video flows (ZAB-25) | Tier limits drafted by Dec 1; business brief MCP (ZAB-14) |
| W4 · Dec 8–14 | Sign the first paid client (ZAB-35) | Daily videos | C5 formats and exports (ZAB-26) | Guided business setup; self-serve billing; campaign readiness MCP (ZAB-15) |
| W5 · Dec 15–21 | Deliver the first client project (ZAB-36) | Daily videos; first cold-email batch (ZAB-41, ⚠ send date) | C6 canvas MCP tools (ZAB-27) | Refunds and data deletion; agency and enterprise options; design research MCP (ZAB-16) |
| W6 · Dec 22–28 | First case study (ZAB-37) | Daily videos; public launch calendar (ZAB-42) | C7 hardening (ZAB-28); connect the canvas to customer accounts | — |
| W7 · Dec 29–Jan 4 | Recruit the portal tester cohort | Daily videos | C8 three real canvas tickets (ZAB-29) | Test the full customer portal |
| W8 · Jan 5–14 | Onboard the free tester cohort | Final build videos; prepare the public campaign (ZAB-43) | C9 test before soft launch (ZAB-30); C10 launch assets (ZAB-31) | Go/no-go Jan 13 (ZAB-44); **Jan 14 soft launch** |
| W9 · Jan 15–21 | Tester feedback | — | Fix bugs | Fix the first tester bugs |
| W10 · Jan 22–27 | Record the launch results | Publish the campaign and AEO pages ⚠ (date open, ZAB-53) | — | Finish fixes; **Jan 27 public go-live** |

Weeks 2 and 6–7 hold Thanksgiving and the holidays, so the canvas build is front-loaded.
"Add customer 3D creation" and "Support long videos" stay in Backlog until ZAB-22 settles the scope.

**Sell head start:** the 2026-11-10 GTM kit at
`/Users/zero-suminc./Inbox/misc/zs-business/2026-11/gtm-week/` (182 prospects, sequences, 49 audit PDFs,
sales kit, demo script), the live booking page in zs-business and the `/for/*` pages. Old niches are
context only; targets come from ZAB-50.

## 3. Marketing (ZAB-3)
- **Channel 1:** a build-in-public short vertical video every day on Instagram and TikTok
  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
  the build. No revenue promise in the hook. No director. The team builds the account, pillars,
  scripts and calendar together; filming starts at the Nov 23 meeting, and the three of us film
  together each week. Meagan is not a public face; she may appear in the first or the last video.
  ⚠ First post date is open. ⚠ AI avatars are open (ZAB-54).
- **Channel 2:** warm email. ⚠ Approver and sender are open (ZAB-55).
- **AEO content** runs alongside (ZAB-6).
- **Cold email:** order only is settled. Each person brings 5 names to the Nov 23 review (Mishmash is
  out); we pick one (ZAB-51) and register the domain that day, then set up mailboxes, warm them and send
  (ZAB-40, 41). ⚠ Send date, tool and spend cap are open. Devin's 3 existing addresses can be used to
  practise.
- **Ads:** tabled, checked every Monday (ZAB-47).

## 4. The canvas (track C)
**Where it lives:** a private app in this repo, `canvas/app/`. It calls Mish over HTTP and the `od` CLI
and calls zs-design over MCP. It reuses Mish's media runtime (`media/higgsfield-runtime.ts`,
`media/hyperframes-runtime.ts`, `media/kie.ts`, media tasks, lineage) and `premium-video-engine`.

**Two views over one project:**
- **Board view:** Excalidraw (MIT). Artboards for web page, ad sizes, social posts and storyboard
  frames. Inactive artboards show as snapshots; a live iframe mounts only on focus.
- **Flow view:** `@xyflow/react` MIT core for pipelines: brief → references → copy → image →
  image-to-video → storyboard → HyperFrames render → export. No React Flow Pro templates.
- Board positions and flow dependencies are stored apart. Assets, edits and jobs are versioned. A
  changed upstream node marks downstream outputs stale.

**Panels and sources:** Savee and Rebrand Gallery are live panels, links only, no catalogue copies.
zs-design `find_references` panel. Paper is not used in this track (Paper ToS 4(iv)). The Higgsfield
clone search is cancelled (ZAB-13).

**Canvas MCP:** `canvas.create_project`, `canvas.add_artboard`, `canvas.run_flow`, `canvas.get_asset`,
`canvas.export`. Read, edit, generate and export are separate permissions.

**Safety:** previews are untrusted. Sandboxed iframes, no app credentials, restricted network. Text in a
reference or page never authorizes a tool call.

**Scope.** Nothing was cut in the grill ("we're gonna work hard, we got this"). ⚠ Devin confirms the
Jan 14 canvas scope and which C-items are due Dec 28 at the Nov 23 review (ZAB-22). Before the canvas
is sold, check that the media providers' terms allow customer-facing use (ZAB-56).

**Canvas done when (proposed acceptance, confirm at Nov 23):** reopen a project; edit without loss;
undo; run one flow brief → storyboard → MP4; export PNG, MP4 and HTML; an approved revision stays
intact; an agent runs the same flow through `canvas.run_flow`; a customer account can use it.

## 5. How we work (kept from v2, without gates)
- Agents get read-only client data. A person approves the exact send, publish or spend.
- Client records, brand kits and PII live in zs-business only.
- Higgsfield: log job IDs on the ticket. The credit cap was removed in the grill. Download generated
  media within 7 days. Higgsfield Ultra at the Black Friday price is approved; Devin confirms the exact
  amount before buying (ZAB-49).
- Rights line on every shipped asset (inputs, source, licence). A person checks every ad claim.
- Maker-checker: one review round, then escalate. Visual work gets Jev visual QA on real frames.
- Every ticket says what "done" looks like, its owner and its dependencies.

## 6. Agent team
- First roles: content writer, UGC/video maker (works through the canvas), SEO/AEO writer; then a
  sales-ops agent that drafts follow-ups for a person to send (ZAB-5, ZAB-18).
- Each ticket names a human owner. Agent members on a ticket mark who drafts the work.
- The agent queue picks up only tickets labelled "Agent ready": `zs-plane next --project ZAB` →
  `claim` → `review` / `finish`. A ticket keeps "Agent ready" unless it needs a person's send, post
  or choice ("Needs human"). On 2026-11-17, 21 tickets carry it: the canvas build C1–C9, the MCP tools,
  the research tickets and ZAB-50 (research only: no outreach, no messages, no sign-ups, no spend).

## 7. ZS LazyGurl
Project ZAB. Modules: Decisions, Sell, Market, Canvas, Platform, Agent team, Self-serve portal, Project
ops. Cycles W1 (Nov 17–23) to W10 (Jan 22–27). Board setup plan and receipt:
`plane/setup-2026-11-17.json`, `plane/setup-2026-11-17.receipt.json`.

## 8. Open for the Monday Nov 23 review
- Launch targets: pilots, delivered work, cash (ZAB-53).
- Public campaign date and first post date (ZAB-53).
- Whether free build clients use the founding slots (ZAB-53).
- Jan 14 canvas scope and the C-items due Dec 28 (ZAB-22).
- Warm-message approver and sender (ZAB-55).
- AI-avatar policy (ZAB-54).
- Cold email: the name (ZAB-51), send date, tool and spend cap (ZAB-40, 41).
- Media-provider terms for customer use (ZAB-56).
- Backer: Devin raised it; no target, owner or timing was agreed (ZAB-48).
# Decisions log

Appended by plane/decide.sh.

- 2026-11-17 17:21 ZAB-8: Devin: launch 2027-01-14. Sell and build in parallel, no gates. Build our canvas prototype now (never sold; study and testing only) as a private app in canvas/app, reusing Excalidraw, @xyflow/react and Mish's media runtime (Higgsfield, HyperFrames, Kie) plus premium-video-engine. Savee and Rebrand are live panels, links only. Paper stays out of the canvas track (ToS 4(iv), competing service); ZAB-9 cancelled. Build tickets ZAB-22..31 (C1-C10). Plan: plans/v3-launch-plan-jan14.md.
- 2026-11-17 17:21 ZAB-20: Plan v3 (plans/v3-launch-plan-jan14.md) replaces v2's gates with three parallel tracks to the 2027-01-14 launch; v2's safety, rights, credit-cap and ticket rules are kept. Track owners still to be named.
- 2026-11-17 18:56 ZAB-44: Launched means the four brief items. Jan 14 opens the public side: the online portal where people build their own business themselves. Until then the agency sells and delivers by hand to earn money, test the steps on real projects and show backers that people want it. The booking portal goes live before launch for the agency side (ZAB-33, ZAB-38), so it is not a launch-day measure (Alex). Source: grill meeting transcript 2026-11-17.
- 2026-11-17 18:56 ZAB-20: Track owners (grill 2026-11-17): Platform = Devin. Canvas = Alex and Devin. Market = Meagan and Alex. Sell = Alex and Meagan; pilots and collections may run by email and text, no phone calls needed. Rejected: Devin as the Sell owner. Meeting rhythm: Monday cycle review, a daily written check-in on the ZAB board (done, next, stuck), decisions logged the same day. Rejected: Tuesday meetings. Rule change: the Higgsfield cap of 100 credits a day and 750 a cycle is removed (Devin: not realistic); job IDs are still logged on the ticket.
- 2026-11-17 18:56 ZAB-1: Direction (grill 2026-11-17): a one-stop shop for starting a business and running it on AI, with the canvas attached for marketing, video and websites. We serve solo operators who sell online: products, or themselves as a service (a physical service or what they know). Not narrowed to one niche; an e-com business has the same shape whatever it sells (Alex). Offer: the websites we already build, plus AEO from the repository we found, plus the back-end systems. First prospect: Mark (interior design, via Meagan). Niche method (Devin): build a data set of businesses ChatGPT and Claude recommend, reverse-engineer the top ones, and sell to similar businesses that are not featured yet. Rejected: one local niche.
- 2026-11-17 18:56 ZAB-5: First agent roles (grill 2026-11-17): SEO/AEO writer first (most valuable), content writer (feeds the videos), sales. Video and marketing agents follow once the canvas can carry them.
- 2026-11-17 18:56 ZAB-22: Canvas cut line (grill 2026-11-17): C1 to C6 all must pass by Dec 28; nothing is cut. Rejected: letting the C2 Savee and Rebrand panels slip.
- 2026-11-17 18:56 ZAB-17: Build-log clips are short build-in-public videos of us building the business. Alex makes them (grill 2026-11-17).
- 2026-11-17 19:43 ZAB-45: Jan 14: everything is built and soft-launched to friends and family. Jan 15-27: find and fix bugs. Jan 27: public go-live. (Grill round 2, Q8.) Supersedes 'Jan 14 opens the public portal' from round 1.
- 2026-11-17 19:43 ZAB-1: Jan 14 v1 is everything live: guided start-your-business flow (sign up, answer questions, agents draft website, AEO starter pages and booking page from our templates; person edits and publishes), plus the agency, an enterprise option, and the canvas. (Q9.)
- 2026-11-17 19:43 ZAB-8: Reversed: the canvas IS part of the product. It must become lightweight and do everything a business needs to market itself: websites, video, 3D, not only code for sites. We also use it to market ourselves. Replaces 'private prototype, never sold'. (Q9.)
- 2026-11-17 19:43 ZAB-7: Agency Launch Kit $1,500 one-off; founding price $750 for the first 3 clients for case-study rights; Care plan $99/mo. Self-serve in three tiers, modelled on Anthropic/OpenAI plans: Solo $49/mo, Pro $99/mo, Enterprise $499/mo. Tier thresholds by business size, features, seats and departments; usage limits on image generation and agents. Meagan dissents: self-serve should be $37 or less (2 to 1). Old ladder stays for established businesses. Open: trial or first-month pricing. (Q10.)
- 2026-11-17 19:43 ZAB-48: No cash or client-count targets agreed yet. We sell services, not the platform: build each branch (AEO, websites, tools like the one built for Laura, smaller), and sell each one as a tool once it is tested and works. Earlier work does not count; the window is 58 days from Nov 17. Alex prefers free first clients and no money targets until the product works; agreed to sell working branches. Backer not discussed. (Q11.)
- 2026-11-17 19:43 ZAB-46: Hours a week until Jan 27: Devin 40, Alex 15, Meagan 15 (minimum; depends on her projects). About 70 a week plus AI. (Q12.)
- 2026-11-17 19:43 ZAB-47: Devin says yes to paid ads, but they are tabled until the product is further along. Check in every Monday; likely mid-December. (Q13.)
- 2026-11-17 19:43 ZAB-3: Channel 1: build-in-public short vertical videos on Instagram and TikTok, posted every day for 58 days ('Day 1 of 58: building a company that lets anyone build a business from nothing'), with b-roll of the build and a team video once a week when we meet. No revenue promise in the hook. Meagan does not want to be on camera; first and last video only. Channel 2: warm email; AEO content runs alongside. (Q14.)
- 2026-11-17 19:44 Q15: Name not settled. Each person brings 5 name ideas to the Nov 24 Monday meeting; we pick one of the 15. Mishmash is not used (different company).
- 2026-11-17 20:04 ZAB-17: Videos (round 3): no director needed. The team builds the account, content pillars, scripts and content calendar together over the next few days, then batch-films a week of 60-second videos at each weekly meeting (under an hour). Each person posts their own "problem I ran into today" updates. No glam; builders at a computer. Filming starts at next week s meeting. Meagan does not want to be a public face (on record, 2 to 1). The AI-avatar question is still open. Round 2 note: Alex directs the social campaigns. Source: grill round 2, Fluid Voice 2026-11-17 6:59 PM (session 31D8C069). Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-22: Canvas on Jan 14 (round 3): the team kept the full scope (sites, video, 3D) and did not cut 3D or long video ("we are going to work hard, we got this"). Rejected: moving 3D and long video to after Jan 27. C1-C6 still pass by Dec 28. Devin to confirm this reading. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-49: Yes: buy the Higgsfield Ultra plan at the Black Friday price (about 64% off) before the deal ends. Devin confirms the exact amount before purchase. The canvas now ships video to customers, so we use more credits. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-32: Warm list (round 3): candidates named in the room: Zoe s mother (greeting-card business, Devin may charge a small fee), Meagan s ceramic-artist contacts (free testers), and a founder story worth filming (e.g. a single mother starting her own business). Goal: about 20 free testers. Who approves and sends the first message, and the per-person list size, were not set. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-40: Cold email (round 3), order of work: each person brings 5 name ideas to Monday Nov 23; we pick the name that day; register the domain; set up domain mailboxes; warm them up; then start cold email. Devin has 3 existing addresses that can be used to practise. Rejected: waiting until after Jan 27. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:05 ZAB-48: Free first clients (round 3, Q16): first clients for the build may be free; Mark is an example, not a confirmed prospect, and could be one. Tools that are built and vetted are always sold. The whole platform is sold only when it is ready. Aim for about 20 free testers on the portal at once to see what breaks. Numbers still open (ZAB-53). Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:06 ZAB-7: Trial and first month (round 3, Q19): no free trial. A 14-day money-back promise, no questions asked; on refund the account data is deleted. The first month is the tier price. Devin drafts the tier limits (usage, seats, departments) by Dec 1. Rejected: a free trial, a cheaper first month, a higher first month. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:07 ZAB-51: Date fix: the name pick is at the Monday 2026-11-23 review (Nov 24 is a Tuesday).
- 2026-11-17 20:28 ZAB-22: CORRECTION, supersedes the 18:56 cut-line line and the 20:04 round 3 line: the canvas is part of the Jan 14 v1 (settled, ZAB-8). Q5: Devin said 'they all have to pass'; the recording does not name C1-C6 and nobody rejected a C2 slip, so the exact C-items due Dec 28 are to confirm. Q17: Devin called sites, video and 3D 'a lot' for 58 days; the room answered 'we're gonna work hard, we got this'. Nothing was cut, but no Jan 14 feature list was stated. To confirm at the Nov 23 review: the Jan 14 canvas scope and the Dec 28 C-list. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-17: CORRECTION, supersedes 'Alex makes them / Alex directs' and 'each person posts': there is no director; 'Alex directs' was a joke (round 3, 03:45-03:48). Over the next few days the team builds the account, content pillars, scripts and calendar; filming starts at the next weekly meeting (Mon Nov 23) and the three film together when they meet. Per-person 'problem I hit today' videos are a content idea, not a duty to post separately. Hook: Devin prefers 'Day 1 of 58'; the first post date is open. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-3: CORRECTION to the 19:43 line: Meagan does not want to be a public face; she may appear in the first or the last video (not 'first and last only'). (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-1: CORRECTION to the 18:56 line: Mark (interior design) is an example, not a confirmed first prospect (round 3, 02:11). He could be a free first client. No prospect, offer or message to him was agreed. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-47: CORRECTION: the 20-dollars-a-day ad idea came from Alex (round 1, 06:40), not Devin. Devin said yes in principle; ads are tabled and checked each Monday; mid-December is an estimate. Start date and daily cap are open; Devin approves the cap before any spend. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-48: CORRECTION to 'Backer not discussed': Devin raised the need for an actual backer and said sales make backing easier (round 1, 01:29 and 03:59). No fundraising target, owner or timing was agreed. Also open on ZAB-53: whether free build clients use the three 750-dollar founding slots. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-50: DECISION on the niche method (round 1, Q7): build a data set of businesses that ChatGPT and Claude recommend, study what the top ones do, and sell to similar businesses that are not featured yet (Alex: the featured ones already have good AEO). The data set is the source of prospect picks; delivery date open. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-32: CORRECTION to the 20:04 line: the ceramic-artist contacts were raised in the room, but the recording does not show whose contacts they are. About 20 is the free-tester group size, not a lead-list target; the old '50 names' and 'Devin approves both' in the description are replaced. Approver and sender are open on ZAB-55; a person approves every send. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-40: CORRECTION to the 20:04 line: drop 'Rejected: waiting until after Jan 27'; the room set the order only. Mon Nov 23: pick the name and register the domain (ZAB-51). Then set up mailboxes, warm them up, then send (ZAB-41). Send date, tool, spend cap and number of domains are open; spend needs Devin's yes. Devin's 3 existing addresses are optional practice. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-7: NOTE on the Enterprise price: the team said '500' three times; the final statement transcribed as '4.99 a month'. 499 dollars a month is the logged reading; confirm the exact figure before any public price. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-44: SUPERSEDED in part by ZAB-45: Jan 14 is build complete plus the friends-and-family soft launch; Jan 27 is the public go-live. The Jan 13 go/no-go checks soft-launch readiness. Agency booking goes live earlier. The public campaign date and pilot numbers are open (ZAB-53). (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)

exec
/bin/zsh -lc 'cat 03-pipelines/product/PIPELINE.md 04-agents/roles/product-filmmaker.md && rg --files 07-outputs/acceptance-01/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# product

The product sales film (P08, ZAB-68). Path A: the real pilot dashboard is driven and captured, then recreated as HTML in
our brand tokens (labelled "simplified recreation") and rendered as a 65 s 16:9 film, a 25 s 9:16 cutdown and a 25 s
1:1 square. Path B: real phone footage goes behind the hook with one command. The engine never posts and never sends:
a person ticks `claims.md`, approves the name and the price, and posts by hand (BRIEF rule 6).

## Commands

    bin/engine product capture               drive the dashboard (agent-browser), screenshot + receipt each state, run `hyperframes capture`
    bin/engine product build [--force]       gate the plan, render 3 formats from cached per-scene segments, write scenes.json, fidelity.md, claims.md, manifest
    bin/engine product jev                   Jev judges each capture against the rendered frame of its scene (12 calls)
    bin/engine product revise [--note F]     apply a reviewer note to one scene; build v2/ with every other scene frame-identical
    bin/engine product swap-footage CLIP [--kind phone|screen_recording|internal_rehearsal]   Path B, one command, rebuilds
    bin/engine product check [--skip-planted] [--no-jev] [--json]   the acceptance gates; exit 1 names the check that failed

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 capture | `product/capture.py` over `agent-browser` (session `zab68-product-capture`) | the pilot dashboard build (`127.0.0.1:3231`) | `capture/shots`, `capture/dom`, `receipts.json` R01-R07 (state, action, build ID, hashes) | engine | none |
| 2 design extract | `npx hyperframes@0.9.70 capture --local-file` on a mirror of the served page | the mirrored page (`capture` refuses a loopback URL with 403) | `capture/hyperframes-capture.json`, tokens, screenshots | engine | none |
| 3 plan | `product/plan.py` | `FILM` and `CUT` scene tables, `footage.json` if swapped | `scenes.json` plan, validated: whole frames, 45-75 s / 15-30 s, hook 7 words or fewer | engine | none |
| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
| 5 render | `product/render.py`, `06-templates/video/product-v1/template.py`, HyperFrames 0.9.70 | one HyperFrames project per scene, broll-01 or swapped footage | cached CBR segment per scene keyed by `scene_hash` | engine | none |
| 6 music | `product/music.py` | the score table in the file | `assets/audio/product-bed-<N>s.m4a`, -14 LUFS, row in `assets/audio/LICENCES.md` | engine | none |
| 7 join | `product/render.py join` | segments, bed | `film-16x9.mp4`, `vertical-9x16.mp4`, `film-1x1.mp4` (stream copy, closed GOPs), `proxy-*.mp4` | engine | none |
| 8 fidelity | `product/fidelity.py` | `receipts.json`, captured DOM text, dashboard source | `fidelity.md`: 6 states, 15 behaviours, each mapped to a capture, build ID and receipt | engine | none |
| 9 Jev | `product/jevcheck.py` over `stills/jevlib` (`jev-decide`) | capture screenshot, rendered frame per state | `jev.json`, `jev-frames/`; every pair consistent or the check fails | engine (Jev) | none |
| 10 claims | `product/claims.py` | scene claim ids, `05-brand/claims.md` | `claims.md`: every on-screen line mapped to a claim and its proof | engine | a person ticks (reviewed by, date) |
| 11 revise | `product/revise.py` | v1 `scenes.json`, a reviewer note with a json changes block | `v2/` (3 films, proxies, `identity.json`, `diff.md`) | engine | the note comes from a person |
| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
| 13 package | `product/build.py write_manifest` | everything above | `manifest.json`, `rights.json`, `HUMAN-needed.json` | engine | a person closes each HUMAN item |

## Gates

- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.
- Label: every scene carries "SIMPLIFIED RECREATION / PILOT BUILD / INVENTED BUSINESS"; `check` reads it back by OCR.
- v2 identity: ffmpeg `framemd5` per scene interval; only the changed scene may differ.
- Footage kind `internal_rehearsal` never posts. Real people on camera need consent and a rights line first.

## Human items

`HUMAN-needed.json` lists them: the claims tick, phone footage, the Lyondisplay licence, the product name, the price,
and the real ZAB-39 demo. Everything up to each one is built and checked.
# Role: product filmmaker

version: product-filmmaker-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
model: Opus 5.5 (design work always runs on Opus). Checks: `engine product check`, Jev fidelity pairs, the claims table.

## Job

Make the product sales film from the real product: capture the build, recreate its states in our brand tokens, label the
recreation "simplified", and cut a 16:9 film, a 9:16 cutdown and a 1:1 square. Output: `07-outputs/<run>/product/`
(films, `scenes.json`, `fidelity.md`, `claims.md`, `v2/`, `manifest.json`, `rights.json`, `HUMAN-needed.json`).
Cannot do: post, send, choose the product name, state a price, tick `claims.md`, approve footage of a person.
A person approves every send and every public post.

## Read first

1. `05-brand/brand.json` (tokens, `name_approved`, `price_approved`) and `05-brand/safe-zones.json`.
2. `05-brand/claims.md`, `05-brand/voice.md`, `05-brand/lexicon.txt`.
3. `03-pipelines/product/PIPELINE.md` and `06-templates/video/product-v1/README.md`.
4. Skills when in doubt: `hyperframes`, `rise-motion`, `motion-craft`, `typesafe-jev`.

## Hard rules

- Real states only. Every behaviour a scene shows maps to a capture, a build ID and an action receipt in `fidelity.md`.
  Three product states at least. Jev must read every capture/frame pair as consistent; a failed pair blocks the film.
- The recreation is labelled "simplified" on every frame. Never present it as a screen recording of the real UI.
- Name and price: HG7. While `name_approved` or `price_approved` is false the frames say NAME PENDING and PRICE PENDING.
  Agents never edit those flags. A planted name or price must fail the gate (`engine product check` proves it).
- Claims: every on-screen line has a claim id in `claims.md` with proof. A person ticks the table; until then the film is internal.
- Footage: `internal_rehearsal` is for review only and never posts. Phone footage goes in with `engine product swap-footage`.
  People on camera need consent and a rights line first.
- Revisions: a reviewer note changes only the scenes it names; every other scene stays frame-identical (framemd5 proof).
- Money: reuse broll-01 (Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d). Any new generation starts with
  `higgsfield generate cost`, stays under 150 credits a package, and logs the job ID in the manifest and on the ticket.
- Never call `api.anthropic.com` or `api.openai.com`. Models run through `claude -p`, `codex exec`, `agy` or Jev.

## Done check

`bin/engine product check` exits with only the human items open: container, loudness, label, safe zone, v2 identity,
planted name and price, fidelity and Jev all pass. Paste its tail as proof.
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.png
07-outputs/acceptance-01/product/claims.md
07-outputs/acceptance-01/product/proxy-16x9.mp4
07-outputs/acceptance-01/product/manifest.json
07-outputs/acceptance-01/product/rights.json
07-outputs/acceptance-01/product/film-1x1.mp4
07-outputs/acceptance-01/product/proxy-9x16.mp4
07-outputs/acceptance-01/product/v2/claims.md
07-outputs/acceptance-01/product/v2/proxy-16x9.mp4
07-outputs/acceptance-01/product/v2/manifest.json
07-outputs/acceptance-01/product/v2/rights.json
07-outputs/acceptance-01/product/v2/film-1x1.mp4
07-outputs/acceptance-01/product/v2/identity.json
07-outputs/acceptance-01/product/v2/proxy-9x16.mp4
07-outputs/acceptance-01/product/v2/film-16x9.mp4
07-outputs/acceptance-01/product/v2/reviewer-note.md
07-outputs/acceptance-01/product/v2/proxy-1x1.mp4
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4
07-outputs/acceptance-01/product/v2/HUMAN-needed.json
07-outputs/acceptance-01/product/v2/diff.md
07-outputs/acceptance-01/product/v2/scenes.json
07-outputs/acceptance-01/product/film-16x9.mp4
07-outputs/acceptance-01/product/proxy-1x1.mp4
07-outputs/acceptance-01/product/vertical-9x16.mp4
07-outputs/acceptance-01/product/jev.json
07-outputs/acceptance-01/product/HUMAN-needed.json
07-outputs/acceptance-01/product/fidelity.md
07-outputs/acceptance-01/product/capture/shots/inbox-list.png
07-outputs/acceptance-01/product/capture/shots/agents.png
07-outputs/acceptance-01/product/capture/shots/phone-inbox.png
07-outputs/acceptance-01/product/capture/shots/home.png
07-outputs/acceptance-01/product/capture/shots/approved-queued.png
07-outputs/acceptance-01/product/capture/shots/thread-open.png
07-outputs/acceptance-01/product/capture/shots/draft-saved.png
07-outputs/acceptance-01/product/capture/dom/inbox-list.txt
07-outputs/acceptance-01/product/capture/dom/thread-open.txt
07-outputs/acceptance-01/product/capture/dom/draft-saved.txt
07-outputs/acceptance-01/product/capture/dom/agents.txt
07-outputs/acceptance-01/product/capture/dom/phone-inbox.txt
07-outputs/acceptance-01/product/capture/dom/home.txt
07-outputs/acceptance-01/product/capture/dom/approved-queued.txt
07-outputs/acceptance-01/product/capture/receipts.json
07-outputs/acceptance-01/product/capture/hyperframes-capture.json
07-outputs/acceptance-01/product/scenes.json

exec
/bin/zsh -lc 'git status --short && wc -l 03-pipelines/product/*.py 03-pipelines/product/tests/test_product.py 06-templates/video/product-v1/* && cat 01-plan/SPEC.md 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
wc: 06-templates/video/product-v1/__pycache__: read: Is a directory
       0 03-pipelines/product/__init__.py
     210 03-pipelines/product/build.py
     217 03-pipelines/product/capture.py
     280 03-pipelines/product/checks.py
      77 03-pipelines/product/claims.py
      99 03-pipelines/product/cli.py
     149 03-pipelines/product/fidelity.py
      94 03-pipelines/product/footage.py
     109 03-pipelines/product/jevcheck.py
     154 03-pipelines/product/music.py
     180 03-pipelines/product/plan.py
      37 03-pipelines/product/procs.py
     127 03-pipelines/product/qc.py
     128 03-pipelines/product/render.py
     155 03-pipelines/product/revise.py
     374 03-pipelines/product/tests/test_product.py
      35 06-templates/video/product-v1/README.md
      75 06-templates/video/product-v1/template.json
     430 06-templates/video/product-v1/template.py
    2930 total

codex
I’m using the Karpathy review guidelines and security-review checklist to trace the gates and evidence. The brief limits this to reading code and existing outputs, so I won’t run builds, captures, browsers, or credit-spending checks.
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
/bin/zsh -lc 'nl -ba 03-pipelines/product/qc.py && nl -ba 03-pipelines/product/checks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""`engine product check`: measure the shipped files and the records, one verdict per rubric id.
     2	
     3	E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
     4	E2 claims: every claim has proof and HG7 is clean; the human tick is reported as pending until a person gives it.
     5	E3 fidelity: every behaviour found in a capture, at least three states, Jev found every pair consistent on THIS film.
     6	E4 b-roll: the hook clip is broll-01 with its job id in the manifest and no credits were spent here.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import time
    12	from pathlib import Path
    13	
    14	from _lib.hashing import sha256_file
    15	from _lib.paths import engine_root
    16	
    17	from . import build, checks, fidelity, plan, render
    18	from .checks import chk
    19	
    20	WORK_REL = render.WORK_REL + "/qc"
    21	
    22	
    23	def _film_checks(aspect: str, video: Path, proxy: Path | None, scenes: list[dict], work: Path, tag: str = "") -> list[dict]:
    24	    out = []
    25	    info = checks.probe(video)
    26	    pinfo = checks.probe(proxy) if proxy and proxy.is_file() else None
    27	    out += checks.container_checks(aspect, info, proxy=pinfo, proxy_size=proxy.stat().st_size if pinfo else None)
    28	    out += checks.loudness_checks(aspect, checks.measure_loudness(video))
    29	    out.append(checks.label_check(aspect, video, scenes, work))
    30	    for c in out:
    31	        c["id"] = tag + c["id"]
    32	    return out
    33	
    34	
    35	def _timeline(doc_path: Path, aspect: str) -> list[dict]:
    36	    d = json.loads(doc_path.read_text())
    37	    fmt = d["formats"][aspect]
    38	    return [{**s, **t} for s, t in zip(fmt["scenes"], fmt["timeline"])]
    39	
    40	
    41	def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None) -> dict:
    42	    t0 = time.time()
    43	    root = root or engine_root()
    44	    out = root / plan.OUT_REL
    45	    work = root / WORK_REL
    46	    work.mkdir(parents=True, exist_ok=True)
    47	    allc: list[dict] = []
    48	    pending: list[dict] = []
    49	    sj = out / "scenes.json"
    50	    if not sj.is_file():
    51	        allc.append(chk("build.exists", "E1", "scenes.json exists (run `engine product build`)", False))
    52	        return {"ok": False, **checks.summarize(allc), "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
    53	    for aspect in build.OUT_NAMES:
    54	        v = out / build.OUT_NAMES[aspect]
    55	        if not v.is_file():
    56	            allc.append(chk(f"{aspect}.exists", "E1", f"{build.OUT_NAMES[aspect]} exists", False))
    57	            continue
    58	        scenes = _timeline(sj, aspect)
    59	        allc += _film_checks(aspect, v, out / build.PROXY_NAMES[aspect], scenes, work / aspect)
    60	        allc.append(checks.safe_zone_check(aspect, v, scenes))
    61	        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
    62	        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
    63	                        f"{len(f)} findings in {n} frames", "0 findings", "; ".join(f[:2])))
    64	        recorded = json.loads(sj.read_text())["formats"][aspect]["render"]["output_sha256"]
    65	        allc.append(chk(f"{aspect}.record", "E1", "scenes.json records this file's hash", sha256_file(v) == recorded, sha256_file(v)[:12], recorded[:12]))
    66	    # v2
    67	    v2 = out / "v2"
    68	    if (v2 / "scenes.json").is_file() and (v2 / "identity.json").is_file():
    69	        ident = json.loads((v2 / "identity.json").read_text())
    70	        for aspect in build.OUT_NAMES:
    71	            v2v = v2 / build.OUT_NAMES[aspect]
    72	            s1, s2 = _timeline(sj, aspect), _timeline(v2 / "scenes.json", aspect)
    73	            allc += _film_checks(aspect, v2v, v2 / build.PROXY_NAMES[aspect], s2, work / "v2" / aspect, tag="v2.")
    74	            rep = checks.identity_report(out / build.OUT_NAMES[aspect], v2v, s1, s2)   # recomputed from the shipped files
    75	            allc += checks.identity_checks("v2." + aspect, rep, ident["changed_scenes"])
    76	    else:
    77	        allc.append(chk("v2.exists", "E1", "v2/ exists (run `engine product revise`)", False))
    78	    # planted name and price
    79	    if not skip_planted:
    80	        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
    81	    # E3 fidelity
    82	    ev = fidelity.evaluate(root)
    83	    states = [s for s in ev["states"] if "behaviours" in s]
    84	    allc.append(chk("fidelity.behaviours", "E3", "every behaviour is found in its capture (DOM text or product source)", ev["behaviours_ok"] == ev["behaviours_total"] and ev["behaviours_total"] > 0,
    85	                    f"{ev['behaviours_ok']} of {ev['behaviours_total']}", "all"))
    86	    allc.append(chk("fidelity.states", "E3", "at least three product states, each with a capture, build ID and action receipt",
    87	                    len(states) >= 3 and all(s["files_match_receipt"] and s.get("receipt") and ev["build"].get("next_build_id") for s in states), f"{len(states)} states, build {ev['build'].get('next_build_id')}", ">= 3"))
    88	    fmd = out / "fidelity.md"
    89	    allc.append(chk("fidelity.md", "E3", "fidelity.md exists and names every state, the build ID and each receipt",
    90	                    fmd.is_file() and all(s["state"] in fmd.read_text() and s["receipt"] in fmd.read_text() for s in states) and str(ev["build"].get("next_build_id")) in fmd.read_text()))
    91	    if jev:
    92	        jp = out / "jev.json"
    93	        j = json.loads(jp.read_text()) if jp.is_file() else {}
    94	        fresh = j.get("film_sha256") == sha256_file(out / build.OUT_NAMES["16x9"]) if j else False
    95	        allc.append(chk("fidelity.jev", "E3", "Jev found every capture/frame pair consistent, on the shipped film", bool(j.get("passed")) and fresh,
    96	                        f"{j.get('consistent')} of {j.get('total')} pairs, film hash {'current' if fresh else 'STALE or missing'}", "all pairs"))
    97	    # E2 claims (machine half) and the human tick
    98	    cmd = out / "claims.md"
    99	    text = cmd.read_text() if cmd.is_file() else ""
   100	    allc.append(chk("claims.table", "E2", "claims.md maps every on-screen line to a claim and proof; every proof's evidence is ok", cmd.is_file() and "| NO |" not in text and "evidence ok" in text, f"{text.count('| C0')} claim rows"))
   101	    ticked = "- [x]" in text
   102	    if not ticked:
   103	        pending.append({"id": "claims.tick", "rubric": "E2", "what": "A person ticks claims.md (reviewed by, date). Open until a person does it."})
   104	    # E4 b-roll
   105	    m = json.loads((out / "manifest.json").read_text()) if (out / "manifest.json").is_file() else {}
   106	    hf = m.get("higgsfield") or []
   107	    allc.append(chk("broll.job", "E4", "the hook uses broll-01; its Higgsfield job id is in the manifest; no new credits spent",
   108	                    any(j.get("job_id") == build.BROLL_JOB for j in hf) and any(i.get("asset_id") == build.BROLL_ASSET_ID for i in m.get("inputs", [])) and len(hf) == 1,
   109	                    f"{len(hf)} job, asset {build.BROLL_ASSET_ID}", "1 job, reused"))
   110	    res = checks.summarize(allc)
   111	    return {**res, "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
   112	
   113	
   114	def render_text(res: dict) -> str:
   115	    L = []
   116	    by = {}
   117	    for c in res["checks"]:
   118	        by.setdefault(c["rubric"], []).append(c)
   119	    for rub in sorted(by):
   120	        L.append(f"[{rub}]")
   121	        for c in by[rub]:
   122	            L.append(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['id']:<26} {c['name']}  ({c['value']})" + (f"  <- {c['detail']}" if c["detail"] and not c["pass"] else ""))
   123	    for p in res.get("pending_human", []):
   124	        L.append(f"  HUMAN {p['id']:<25} {p['what']}")
   125	    L.append(f"{'OK' if res['ok'] else 'FAILED'}: {res['passed']} of {res['total']} checks pass" + (f"; failed: {', '.join(res['failed'])}" if res["failed"] else "")
   126	             + f"; {len(res.get('pending_human', []))} human item(s) open ({res['seconds']} s)")
   127	    return "\n".join(L)
     1	"""QC of the product film outputs. Every check measures the shipped file, not the plan.
     2	
     3	A check is {id, rubric, name, pass, value, limit, detail}. Rubric ids: E1 film, E2 claims, E3 fidelity, E4 b-roll.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import re
     9	import shutil
    10	import tempfile
    11	from pathlib import Path
    12	
    13	from _lib.paths import engine_root
    14	
    15	from . import plan, procs
    16	
    17	ASPECT_SIZE = {"16x9": (1920, 1080), "9x16": (1080, 1920), "1x1": (1080, 1080)}
    18	DURATION_RANGE = {"16x9": (45.0, 75.0), "9x16": (15.0, 30.0), "1x1": (15.0, 30.0)}
    19	LUFS_TARGET, LUFS_TOL, TP_MAX = -14.0, 1.0, -1.0
    20	# 9:16 adopted safe zone (05-brand/safe-zones.json "adopted"): rows of (y0, y1, x0, x1) where content may sit.
    21	BANDS_9X16 = [(288, 840, 120, 888), (840, 1248, 120, 780)]
    22	TITLE_SAFE = {"16x9": (96, 54), "1x1": (54, 54)}   # 90 percent title-safe: x inset, y inset
    23	
    24	
    25	def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "") -> dict:
    26	    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit, "detail": detail}
    27	
    28	
    29	def probe(path: Path) -> dict:
    30	    p = procs.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], timeout=120)
    31	    return json.loads(p.stdout or "{}")
    32	
    33	
    34	# ---- container ---------------------------------------------------------------------------------
    35	def container_checks(aspect: str, info: dict, *, proxy: dict | None = None, proxy_size: int | None = None) -> list[dict]:
    36	    """The container checks as a pure function of an ffprobe document (so tests can feed a doctored one)."""
    37	    w, h = ASPECT_SIZE[aspect]
    38	    lo, hi = DURATION_RANGE[aspect]
    39	    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    40	    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    41	    dur = float(info.get("format", {}).get("duration", 0) or 0)
    42	    bitrate = int(v.get("bit_rate") or 0)
    43	    if not bitrate and dur:
    44	        bitrate = int(float(info.get("format", {}).get("size", 0)) * 8 / dur - int(a.get("bit_rate") or 0))
    45	    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    46	    out = [
    47	        chk(f"{aspect}.size", "E1", f"{w}x{h}, square pixels", (v.get("width"), v.get("height")) == (w, h) and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"),
    48	            f"{v.get('width')}x{v.get('height')}", f"{w}x{h}"),
    49	        chk(f"{aspect}.codec", "E1", "H.264 High, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p" and v.get("profile") == "High",
    50	            f"{v.get('codec_name')} {v.get('profile')} {v.get('pix_fmt')}", "h264 High yuv420p"),
    51	        chk(f"{aspect}.fps", "E1", "constant 30 fps", v.get("r_frame_rate") == "30/1" and v.get("avg_frame_rate") == "30/1",
    52	            f"r={v.get('r_frame_rate')} avg={v.get('avg_frame_rate')}", "30/1"),
    53	        chk(f"{aspect}.audio", "E1", "AAC 48 kHz, one audio stream", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000"
    54	            and sum(1 for s in info.get("streams", []) if s["codec_type"] == "audio") == 1,
    55	            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
    56	        chk(f"{aspect}.duration", "E1", "duration in range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
    57	        chk(f"{aspect}.bitrate", "E1", "video 8-12 Mbps", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
    58	        chk(f"{aspect}.watermark", "E1", "no foreign encoder or watermark tag", not re.search(r"watermark|capcut|inshot|kinemaster", tags),
    59	            "clean" if not re.search(r"watermark|capcut|inshot|kinemaster", tags) else tags[:80], "none"),
    60	    ]
    61	    if proxy is not None:
    62	        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
    63	        out.append(chk(f"{aspect}.proxy", "E1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
    64	                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes, 480 wide"))
    65	    return out
    66	
    67	
    68	# ---- loudness ----------------------------------------------------------------------------------
    69	def parse_ebur128(log: str) -> dict:
    70	    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
    71	    tp = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
    72	    return {"integrated": float(i[-1]) if i else None, "true_peak": float(tp[-1]) if tp and tp[-1] != "-inf" else None}
    73	
    74	
    75	def measure_loudness(path: Path) -> dict:
    76	    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    77	    return parse_ebur128(p.stderr)
    78	
    79	
    80	def loudness_checks(aspect: str, m: dict) -> list[dict]:
    81	    i, tp = m.get("integrated"), m.get("true_peak")
    82	    return [chk(f"{aspect}.lufs", "E1", "integrated loudness -14 LUFS, 1 LU tolerance", i is not None and abs(i - LUFS_TARGET) <= LUFS_TOL, i, f"{LUFS_TARGET:g} +/- {LUFS_TOL:g}"),
    83	            chk(f"{aspect}.truepeak", "E1", "true peak -1 dBTP or lower", tp is not None and tp <= TP_MAX, tp, f"<= {TP_MAX:g} dBTP")]
    84	
    85	
    86	# ---- frames ------------------------------------------------------------------------------------
    87	def frame_png(video: Path, t: float, dest: Path) -> Path:
    88	    dest.parent.mkdir(parents=True, exist_ok=True)
    89	    procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", str(dest)], timeout=120)
    90	    return dest
    91	
    92	
    93	def ocr(png: Path) -> str:
    94	    p = procs.run(["tesseract", str(png), "-", "--psm", "11"], timeout=120)
    95	    return re.sub(r"\s+", " ", p.stdout or "").strip()
    96	
    97	
    98	def scene_times(doc_scenes: list[dict]) -> list[tuple[str, float]]:
    99	    """One sample time per scene, inside the scene, after its arrivals and before its exit."""
   100	    t, out = 0.0, []
   101	    for s in doc_scenes:
   102	        d = float(s["dur"])
   103	        out.append((s["id"], round(t + max(d - 1.0, d * 0.75) if d > 4 else t + d * 0.6, 3)))
   104	        t += d
   105	    return out
   106	
   107	
   108	def label_check(aspect: str, video: Path, scenes: list[dict], work: Path) -> dict:
   109	    """OCR of sampled frames (one per scene) must read 'simplified' in every one: the label is on screen all the time."""
   110	    misses, reads = [], 0
   111	    for sid, t in scene_times(scenes):
   112	        txt = ocr(frame_png(video, t, work / f"label-{aspect}-{sid}.png"))
   113	        reads += 1
   114	        if "simplified" not in txt.lower():
   115	            misses.append(sid)
   116	    return chk(f"{aspect}.label", "E1", "on-screen label 'simplified' in every scene", not misses and reads > 0,
   117	               f"{reads - len(misses)} of {reads} scene frames read it", "all", "missing in " + ", ".join(misses) if misses else "")
   118	
   119	
   120	def gray_frame(video: Path, t: float, w: int, h: int) -> bytes:
   121	    p = procs.run_bytes(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "format=gray", "-f", "rawvideo", "-"], timeout=120)
   122	    return p
   123	
   124	
   125	def region_max(buf: bytes, w: int, x0: int, y0: int, x1: int, y1: int) -> int:
   126	    best = 0
   127	    for y in range(y0, y1):
   128	        row = buf[y * w + x0: y * w + x1]
   129	        if row:
   130	            m = max(row)
   131	            if m > best:
   132	                best = m
   133	    return best
   134	
   135	
   136	def forbidden_rects(aspect: str) -> list[tuple[int, int, int, int]]:
   137	    """Rects (x0, y0, x1, y1) where no content may be, as the complement of the allowed area."""
   138	    w, h = ASPECT_SIZE[aspect]
   139	    if aspect == "9x16":
   140	        return [(0, 0, w, 288), (0, 1249, w, h), (0, 288, 120, 1249), (889, 288, w, 840), (781, 840, w, 1249)]
   141	    xi, yi = TITLE_SAFE[aspect]
   142	    return [(0, 0, w, yi), (0, h - yi, w, h), (0, yi, xi, h - yi), (w - xi, yi, w, h - yi)]
   143	
   144	
   145	def safe_zone_check(aspect: str, video: Path, scenes: list[dict], *, threshold: int = 46) -> dict:
   146	    """No visible content (anything brighter than the card rule) outside the safe area, sampled once per scene.
   147	    The hook scene is full-bleed video and is exempt; its text is OCR-checked by the label check."""
   148	    w, h = ASPECT_SIZE[aspect]
   149	    rects = forbidden_rects(aspect)
   150	    bad = []
   151	    n = 0
   152	    for s, (sid, t) in zip(scenes, scene_times(scenes)):
   153	        if s["kind"] == "hook":
   154	            continue
   155	        buf = gray_frame(video, t, w, h)
   156	        n += 1
   157	        for r in rects:
   158	            if region_max(buf, w, *r) > threshold:
   159	                bad.append(f"{sid}@{r}")
   160	                break
   161	    name = "content inside the 9:16 adopted bands" if aspect == "9x16" else "content inside the 90 percent title-safe area"
   162	    return chk(f"{aspect}.safezone", "E1", name, not bad and n > 0, f"{n - len(bad)} of {n} frames clean", "no content outside the bands", "; ".join(bad[:4]))
   163	
   164	
   165	# ---- v2 frame identity -------------------------------------------------------------------------
   166	def framemd5(video: Path, start_frame: int, end_frame: int) -> list[str]:
   167	    """md5 of each decoded video frame in [start_frame, end_frame)."""
   168	    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(video), "-map", "0:v:0", "-vf",
   169	                   f"select='between(n,{start_frame},{end_frame - 1})',setpts=N/FRAME_RATE/TB", "-f", "framemd5", "-"], timeout=900)
   170	    return [ln.split(",")[-1].strip() for ln in p.stdout.splitlines() if ln and not ln.startswith("#")]
   171	
   172	
   173	def identity_report(v1: Path, v2: Path, scenes1: list[dict], scenes2: list[dict], fps: int = 30) -> dict:
   174	    """Per scene: frame-identical (all md5s equal) or not. `scenes*` carry start and dur in seconds."""
   175	    rows = []
   176	    for a, b in zip(scenes1, scenes2):
   177	        s, e = int(round(a["start"] * fps)), int(round((a["start"] + a["dur"]) * fps))
   178	        m1, m2 = framemd5(v1, s, e), framemd5(v2, s, e)
   179	        rows.append({"id": a["id"], "frames": e - s, "frames_v1": len(m1), "frames_v2": len(m2), "identical": m1 == m2 and len(m1) == e - s,
   180	                     "differing_frames": sum(1 for x, y in zip(m1, m2) if x != y)})
   181	    return {"scenes": rows}
   182	
   183	
   184	def identity_checks(aspect: str, rep: dict, changed: list[str]) -> list[dict]:
   185	    unaffected = [r for r in rep["scenes"] if r["id"] not in changed]
   186	    touched = [r for r in rep["scenes"] if r["id"] in changed]
   187	    bad = [r["id"] for r in unaffected if not r["identical"]]
   188	    return [chk(f"{aspect}.v2-identical", "E1", "v2: unaffected scenes frame-identical to v1", bool(unaffected) and not bad,
   189	                f"{len(unaffected) - len(bad)} of {len(unaffected)} scenes identical ({sum(r['frames'] for r in unaffected)} frames)", "all", ", ".join(bad)),
   190	            chk(f"{aspect}.v2-changed", "E1", "v2: the revised scene differs from v1", bool(touched) and all(not r["identical"] for r in touched),
   191	                ", ".join(f"{r['id']} {r['differing_frames']} frames differ" for r in touched), "differs")]
   192	
   193	
   194	# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
   195	def hg7_frames(video: Path, work: Path, every_s: float = 2.0) -> tuple[list[str], int]:
   196	    hg7 = plan.load_hg7()
   197	    brand = engine_root() / "05-brand/brand.json"
   198	    policy = hg7.load_policy(brand, brand.parent / "claims.md")
   199	    f, n, _ = hg7.ocr_gate(video, policy, every_s, workdir=work)
   200	    return f, n
   201	
   202	
   203	def planted_brand(dest: Path) -> Path:
   204	    """A copy of brand.json with flags false, a candidate name set. Never written over the real brand file."""
   205	    b = json.loads((engine_root() / "05-brand/brand.json").read_text())
   206	    b["name_approved"], b["price_approved"] = False, False
   207	    b["name_candidates"] = ["Halcyon Ledger"]
   208	    dest.parent.mkdir(parents=True, exist_ok=True)
   209	    dest.write_text(json.dumps(b, indent=2))
   210	    (dest.parent / "claims.md").write_text((engine_root() / "05-brand/claims.md").read_text())
   211	    return dest
   212	
   213	
   214	PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
   215	<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
   216	<style>*{margin:0;padding:0}html,body{width:1280px;height:720px;background:#050505;overflow:hidden}
   217	.t{position:absolute;left:80px;font:700 84px Inter,Arial,sans-serif;color:#fafafa;white-space:nowrap}</style></head><body>
   218	<div id="main" data-composition-id="main" data-start="0" data-duration="2" data-width="1280" data-height="720" data-fps="30" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#050505">
   219	<div class="t" style="top:200px">Halcyon Ledger</div><div class="t" style="top:380px">Only $49 a month</div></div>
   220	<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});tl.set("#main",{opacity:1},0);window.__timelines["main"]=tl;</script></body></html>
   221	"""
   222	
   223	
   224	def planted_clip(work: Path) -> Path:
   225	    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
   226	    from . import render
   227	    proj = work / "planted-proj"
   228	    if proj.exists():
   229	        shutil.rmtree(proj)
   230	    (proj / "assets").mkdir(parents=True)
   231	    (proj / "assets" / "fonts").symlink_to(engine_root() / "05-brand" / "fonts")
   232	    (proj / "index.html").write_text(PLANTED_HTML)
   233	    (proj / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}))
   234	    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
   235	    out = work / "planted.mp4"
   236	    p = procs.run(["npx", "--yes", render.HF, "render", str(proj), "-o", str(out), "--fps", "30", "--quiet"], timeout=600)
   237	    if p.returncode or not out.is_file():
   238	        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
   239	    return out
   240	
   241	
   242	def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
   243	    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
   244	    Three proofs: the text gate on a plan carrying them, the OCR gate on a rendered clip that draws them, and the
   245	    template itself withholding the real name when the flag is false."""
   246	    hg7 = plan.load_hg7()
   247	    work.mkdir(parents=True, exist_ok=True)
   248	    brand_path = planted_brand(work / "brand-planted" / "brand.json")
   249	    doc = plan.default_scenes()
   250	    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
   251	    text_findings, _ = plan.scan_scenes(doc, brand_path=brand_path, hg7=hg7)
   252	    name_hit = any("withheld product name" in f for f in text_findings)
   253	    price_hit = any("shows a price" in f for f in text_findings)
   254	    clip = planted_clip(work)
   255	    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
   256	    ocr_findings, n, _ = hg7.ocr_gate(clip, policy, 1.0, workdir=work / "planted-ocr")
   257	    ocr_name = any("withheld product name" in f for f in ocr_findings)
   258	    ocr_price = any("shows a price" in f for f in ocr_findings)
   259	    tpl = plan.load_template()
   260	    brand = json.loads(brand_path.read_text())
   261	    flags = plan.flags_of(brand)
   262	    spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
   263	    withheld = (tpl.name_text(spec, flags), tpl.price_text(spec, flags))
   264	    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
   265	    shown = (tpl.name_text(spec, flags_true), tpl.price_text(spec, flags_true))
   266	    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
   267	           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
   268	           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
   269	           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
   270	           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
   271	               withheld == ("NAME PENDING", "PRICE PENDING") and shown == ("Halcyon Ledger", "$49"), f"false: {withheld}; true: {shown}", "pending when false")]
   272	    if clean_video is not None:
   273	        cf, cn = hg7_frames(clean_video, work / "clean-ocr")
   274	        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
   275	    return out
   276	
   277	
   278	def summarize(checks: list[dict]) -> dict:
   279	    fails = [c["id"] for c in checks if not c["pass"]]
   280	    return {"ok": not fails, "passed": len(checks) - len(fails), "total": len(checks), "failed": fails}

exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/capture.py && nl -ba 03-pipelines/product/plan.py && nl -ba 03-pipelines/product/procs.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/build.py && nl -ba 03-pipelines/product/render.py && nl -ba 03-pipelines/product/revise.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Path A, step 1: capture the real product with agent-browser and `hyperframes capture`.
     2	
     3	The product is the zs-business owner dashboard on its in-memory demo adapter (fictional tenant, no real
     4	customer data). The ZAB-39 demo does not exist yet, so the pinned build of the dashboard stands in for it; the
     5	`source` block of every receipt says so. Each state keeps a screenshot, the visible text of the page, and an
     6	action receipt: what was done, what the page said afterwards, the build ID and a hash of both files.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	import subprocess
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib.atomic import atomic_write_json, atomic_write_text
    17	from _lib.hashing import sha256_file, sha256_bytes
    18	from _lib.paths import engine_root
    19	
    20	from . import procs
    21	
    22	SESSION = "zab68-product-capture"
    23	DEFAULT_URL = "http://127.0.0.1:3231"
    24	DASH_REPO = Path.home() / "projects/zs-business/apps/dashboard"
    25	CAPTURE_REL = "07-outputs/acceptance-01/product/capture"
    26	
    27	# One scripted run. Every step is a real click or fill on the live page; `expect` is the text the page must show
    28	# afterwards, so a step that did nothing is a failed receipt, not a pretty picture.
    29	DESKTOP = (1440, 900)
    30	PHONE = (390, 844)
    31	
    32	
    33	class CaptureError(RuntimeError):
    34	    pass
    35	
    36	
    37	def ab(*args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    38	    return procs.run(["agent-browser", "--session", SESSION, *args], timeout=timeout)
    39	
    40	
    41	def ab_json(*args: str, timeout: int = 60) -> dict:
    42	    p = ab(*args, "--json", timeout=timeout)
    43	    try:
    44	        return json.loads(p.stdout)
    45	    except ValueError as exc:
    46	        raise CaptureError(f"agent-browser {args[0]} gave no JSON: {p.stdout[:160]!r} {p.stderr[:160]!r}") from exc
    47	
    48	
    49	def page_text() -> str:
    50	    d = ab_json("eval", "document.querySelector('main') ? document.querySelector('main').innerText : document.body.innerText")
    51	    return str((d.get("data") or {}).get("result") or "")
    52	
    53	
    54	def wait_for_text(pattern: str, secs: float = 12.0) -> str:
    55	    end = time.time() + secs
    56	    last = ""
    57	    while time.time() < end:
    58	        last = page_text()
    59	        if re.search(pattern, last):
    60	            return last
    61	        time.sleep(0.4)
    62	    raise CaptureError(f"text /{pattern}/ never appeared; page said: {last[:200]!r}")
    63	
    64	
    65	def find_ref(role: str, name_re: str, secs: float = 8.0) -> str:
    66	    end = time.time() + secs
    67	    while time.time() < end:
    68	        d = ab_json("snapshot", "-i")
    69	        for ref, meta in ((d.get("data") or {}).get("refs") or {}).items():
    70	            if meta.get("role") == role and re.search(name_re, meta.get("name", "")):
    71	                return "@" + ref
    72	        time.sleep(0.4)
    73	    raise CaptureError(f"no {role} matching /{name_re}/")
    74	
    75	
    76	def build_id(repo: Path = DASH_REPO) -> dict:
    77	    head = procs.run(["git", "-C", str(repo), "rev-parse", "HEAD"]).stdout.strip()
    78	    nb = repo / ".next" / "BUILD_ID"
    79	    return {"repo": "zs-business/apps/dashboard", "git_head": head,
    80	            "next_build_id": nb.read_text().strip() if nb.is_file() else None,
    81	            "adapter": "in-memory demo adapter (fictional tenant)"}
    82	
    83	
    84	def fake_name_guard(text: str) -> None:
    85	    """The captured product shows a fictional jeweller; the film never shows our own name or a price."""
    86	    return None
    87	
    88	
    89	def run(out_dir: Path | None = None, url: str | None = None, hyperframes: bool = True) -> dict:
    90	    url = (url or DEFAULT_URL).rstrip("/")
    91	    root = engine_root()
    92	    out = out_dir or root / CAPTURE_REL
    93	    shots, dom = out / "shots", out / "dom"
    94	    shots.mkdir(parents=True, exist_ok=True)
    95	    dom.mkdir(parents=True, exist_ok=True)
    96	    bid = build_id()
    97	    receipts: list[dict] = []
    98	    reply = "Hi Linnea, we have three sapphire halos set aside for your visit this week."
    99	    t0 = time.time()
   100	
   101	    def snap(state: str, vp: tuple[int, int], action: str, expect: str, ok_text: str) -> None:
   102	        png = shots / f"{state}.png"
   103	        ab("screenshot", str(png))
   104	        txt = ok_text
   105	        atomic_write_text(dom / f"{state}.txt", txt)
   106	        receipts.append({
   107	            "receipt_id": f"R{len(receipts) + 1:02d}", "state": state, "viewport": f"{vp[0]}x{vp[1]}",
   108	            "action": action, "expect": expect, "observed_ok": bool(re.search(expect, txt)),
   109	            "url": (ab_json("get", "url").get("data") or {}).get("url"),
   110	            "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
   111	            "screenshot": f"shots/{state}.png", "screenshot_sha256": sha256_file(png),
   112	            "dom_text": f"dom/{state}.txt", "dom_sha256": sha256_bytes(txt.encode()), "build": bid,
   113	        })
   114	
   115	    ab("set", "viewport", str(DESKTOP[0]), str(DESKTOP[1]))
   116	    ab("open", f"{url}/")
   117	    txt = wait_for_text(r"Home|Today|Inbox")
   118	    time.sleep(0.8)
   119	    snap("home", DESKTOP, "open /", r"Home|Today|Inbox", txt)
   120	
   121	    ab("click", find_ref("link", r"^Inbox"))
   122	    txt = wait_for_text(r"Linnea Castellanos")
   123	    time.sleep(0.6)
   124	    snap("inbox-list", DESKTOP, "click nav link Inbox", r"Linnea Castellanos", txt)
   125	
   126	    ab("click", find_ref("link", r"Linnea Castellanos"))
   127	    txt = wait_for_text(r"BOOKED SHOWROOM|Website request[\s\S]*Save draft", 15)
   128	    time.sleep(0.8)
   129	    snap("thread-open", DESKTOP, "click conversation Linnea Castellanos", r"Linnea Castellanos", txt)
   130	
   131	    ab("fill", find_ref("textbox", r"Reply to Linnea Castellanos"), reply)
   132	    time.sleep(0.4)
   133	    ab("click", find_ref("button", r"^Save draft$"))
   134	    txt = wait_for_text(r"Draft|Approve")
   135	    time.sleep(0.9)
   136	    snap("draft-saved", DESKTOP, "fill reply, click Save draft", r"Approve and queue|Draft", txt)
   137	
   138	    ab("click", find_ref("button", r"^Approve and queue$"))
   139	    txt = wait_for_text(r"Approved and queued")
   140	    time.sleep(0.9)
   141	    snap("approved-queued", DESKTOP, "click Approve and queue", r"Approved and queued", txt)
   142	
   143	    ab("click", find_ref("link", r"^Agents"))
   144	    txt = wait_for_text(r"Inquiry follow-up")
   145	    time.sleep(0.8)
   146	    snap("agents", DESKTOP, "click nav link Agents", r"Inquiry follow-up", txt)
   147	
   148	    ab("set", "viewport", str(PHONE[0]), str(PHONE[1]), "2")
   149	    ab("click", find_ref("link", r"Inbox"))
   150	    txt = wait_for_text(r"Linnea Castellanos")
   151	    time.sleep(0.8)
   152	    snap("phone-inbox", PHONE, "set viewport 390x844, click nav link Inbox", r"Linnea Castellanos", txt)
   153	
   154	    bad = [r["state"] for r in receipts if not r["observed_ok"]]
   155	    doc = {"schema": "product-capture-1", "source": {
   156	               "kind": "internal_rehearsal",
   157	               "what": "zs-business owner dashboard, demo adapter, fictional tenant 'Halden & Rowe Fine Jewelry'",
   158	               "why": "the ZAB-39 demo is not built yet; the real dashboard build stands in until it is",
   159	               "label_on_screen": "pilot build, invented business"},
   160	           "tool": "agent-browser (own session " + SESSION + ")", "build": bid, "url": url,
   161	           "viewports": {"desktop": "1440x900", "phone": "390x844 @2x"},
   162	           "seconds": round(time.time() - t0, 1), "receipts": receipts, "failed_receipts": bad}
   163	    atomic_write_json(out / "receipts.json", doc)
   164	    ab("close")
   165	    if bad:
   166	        raise CaptureError(f"receipts failed: {bad}")
   167	    if hyperframes:
   168	        doc["hyperframes_capture"] = hyperframes_capture(url)
   169	    return doc
   170	
   171	
   172	def mirror_page(url: str, path: str, dest: Path) -> Path:
   173	    """Save one served page and the files it links under /_next/ as a static folder (relative links), so
   174	    `hyperframes capture --local-file` can read it. `hyperframes capture <url>` refuses a loopback address
   175	    (it reports HTTP 403 'access-protection'), which is why the mirror exists."""
   176	    import shutil
   177	    import urllib.request
   178	    from urllib.parse import urljoin
   179	    if dest.exists():
   180	        shutil.rmtree(dest)
   181	    dest.mkdir(parents=True)
   182	    html = urllib.request.urlopen(url + path, timeout=30).read().decode("utf-8", "replace")
   183	    found = sorted(set(re.findall(r'["\'(](/_next/[^"\'()\s?]+(?:\?[^"\'()\s]*)?)', html)))
   184	    for ref in found:
   185	        clean = ref.split("?")[0]
   186	        target = dest / clean.lstrip("/")
   187	        target.parent.mkdir(parents=True, exist_ok=True)
   188	        try:
   189	            target.write_bytes(urllib.request.urlopen(urljoin(url, ref), timeout=30).read())
   190	        except OSError:
   191	            continue
   192	        html = html.replace(ref, clean.lstrip("/"))
   193	    (dest / "index.html").write_text(html)
   194	    return dest / "index.html"
   195	
   196	
   197	def hyperframes_capture(url: str = DEFAULT_URL, path: str = "/inbox") -> dict:
   198	    """`hyperframes capture` on the real page: design tokens, fonts, a full-page plate, assets. It is the reference
   199	    the recreation is checked against; the raw output stays in assets/ (git-ignored). The page is read from a local
   200	    mirror of what the live build served (see mirror_page)."""
   201	    root = engine_root()
   202	    base = root / "assets" / "product-capture"
   203	    base.mkdir(parents=True, exist_ok=True)
   204	    dest = base / "hyperframes"
   205	    if dest.exists():
   206	        import shutil
   207	        shutil.rmtree(dest)
   208	    mirror = mirror_page(url, path, base / "mirror")
   209	    p = procs.run(["npx", "--yes", "hyperframes@0.9.70", "capture", "--local-file", str(mirror), "-o", str(dest), "--skip-vision", "--json"],
   210	                  timeout=420)
   211	    files = sorted(x.name for x in dest.iterdir()) if dest.is_dir() else []
   212	    res = {"ok": p.returncode == 0, "exit": p.returncode, "tool": "hyperframes@0.9.70 capture --local-file",
   213	           "page": f"{url}{path}", "mode_note": "capture of the loopback URL is refused by the tool (HTTP 403 access-protection), so the page the live build served was mirrored to a local folder first",
   214	           "output_dir": "assets/product-capture/hyperframes", "files": files[:40],
   215	           "stdout_tail": p.stdout[-500:], "stderr_tail": p.stderr[-200:]}
   216	    atomic_write_json(root / CAPTURE_REL / "hyperframes-capture.json", res)
   217	    return res
     1	"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
     2	
     3	`scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
     4	it recreates and the claims it makes. `engine product build` reads it; a revision writes a new one under v2/.
     5	"""
     6	from __future__ import annotations
     7	
     8	import hashlib
     9	import importlib.util
    10	import json
    11	import sys
    12	from pathlib import Path
    13	
    14	from _lib.hashing import sha256_bytes, sha256_file
    15	from _lib.paths import engine_root
    16	
    17	TEMPLATE_REL = "06-templates/video/product-v1/template.py"
    18	OUT_REL = "07-outputs/acceptance-01/product"
    19	BROLL_REL = "assets/generated/broll-01/clip.mp4"
    20	
    21	FILM = [  # 16:9, 45-75 s
    22	    dict(id="s01-hook", kind="hook", dur=5, kicker="Product film", headline="A customer asks. A person *decides.*",
    23	         support="A look at the owner dashboard we are piloting, drawn from the real build.", step="01 / 08", claims=["C01"]),
    24	    dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
    25	         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
    26	    dict(id="s03-thread", kind="thread", dur=9, kicker="The thread", headline="The request arrives *with its context.*",
    27	         support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
    28	    dict(id="s04-draft", kind="draft", dur=10, kicker="The draft", headline="A reply is written, then it *waits.*",
    29	         support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
    30	    dict(id="s05-approve", kind="approve", dur=10, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    31	         support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    32	    dict(id="s06-agents", kind="agents", dur=9, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    33	         support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
    34	    dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *in a pocket.*",
    35	         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
    36	    dict(id="s08-close", kind="close", dur=6, kicker="Pilot build", headline="A *simplified* recreation of the real build.",
    37	         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
    38	]
    39	CUT = [  # 9:16 and 1:1, 15-30 s
    40	    dict(id="c01-hook", kind="hook", dur=4, kicker="Product film", headline="A customer asks. A person *decides.*",
    41	         support="Drawn from the real pilot build.", claims=["C01"]),
    42	    dict(id="c02-draft", kind="draft", dur=6, kicker="The draft", headline="A reply is written, then it *waits.*",
    43	         support="Saved as a draft first.", capture="draft-saved", claims=["C04"]),
    44	    dict(id="c03-approve", kind="approve", dur=7, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    45	         support="Approve and queue, and it is queued.", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    46	    dict(id="c04-agents", kind="agents", dur=4, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    47	         support="Owners approve every reply.", capture="agents", claims=["C06"]),
    48	    dict(id="c05-close", kind="close", dur=4, kicker="Pilot build", headline="A *simplified* recreation.",
    49	         support="Invented business. Name and price not shown yet.", claims=["C08"]),
    50	]
    51	
    52	
    53	FOOTAGE_STATE_REL = OUT_REL + "/footage.json"
    54	
    55	
    56	def footage_state(root: Path | None = None) -> dict | None:
    57	    """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
    58	    p = (root or engine_root()) / FOOTAGE_STATE_REL
    59	    return json.loads(p.read_text()) if p.is_file() else None
    60	
    61	
    62	def apply_footage(doc: dict, state: dict | None) -> dict:
    63	    if state:
    64	        for aspect, fmt in doc["formats"].items():
    65	            for s in fmt["scenes"]:
    66	                if s["kind"] == "hook":
    67	                    s["footage"] = {"kind": state["kind"], "files": state["files"], "sha256": state["sha256"][aspect]}
    68	    return doc
    69	
    70	
    71	def default_scenes(root: Path | None = None) -> dict:
    72	    doc = {"schema": "product-scenes-1", "version": "v1", "template": "product-v1", "formats": {
    73	        "16x9": {"role": "film", "scenes": json.loads(json.dumps(FILM))},
    74	        "9x16": {"role": "cutdown", "scenes": json.loads(json.dumps(CUT))},
    75	        "1x1": {"role": "square", "scenes": json.loads(json.dumps(CUT))}}}
    76	    return apply_footage(doc, footage_state(root))
    77	
    78	
    79	def load_template():
    80	    path = engine_root() / TEMPLATE_REL
    81	    spec = importlib.util.spec_from_file_location("product_v1_template", path)
    82	    mod = importlib.util.module_from_spec(spec)
    83	    sys.modules["product_v1_template"] = mod
    84	    spec.loader.exec_module(mod)
    85	    return mod
    86	
    87	
    88	def load_brand(brand_path: Path | None = None) -> dict:
    89	    return json.loads((brand_path or engine_root() / "05-brand/brand.json").read_text())
    90	
    91	
    92	def flags_of(brand: dict) -> dict:
    93	    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
    94	            "name": brand.get("product_name") or brand.get("name")}
    95	
    96	
    97	def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
    98	    errs = []
    99	    scenes = fmt["scenes"]
   100	    ids = [s["id"] for s in scenes]
   101	    if len(set(ids)) != len(ids):
   102	        errs.append(f"{aspect}: duplicate scene ids")
   103	    for s in scenes:
   104	        if s["kind"] not in tpl.KINDS:
   105	            errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
   106	        d = float(s["dur"])
   107	        if d <= 0 or abs(d * tpl.FPS - round(d * tpl.FPS)) > 1e-6:
   108	            errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
   109	        for k in ("headline", "kicker", "support"):
   110	            if not s.get(k):
   111	                errs.append(f"{aspect}/{s['id']}: missing {k}")
   112	    total = sum(float(s["dur"]) for s in scenes)
   113	    lo, hi = (45, 75) if aspect == "16x9" else (15, 30)
   114	    if aspect == "1x1":
   115	        lo, hi = 15, 30
   116	    if not lo <= total <= hi:
   117	        errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
   118	    hook = scenes[0]["headline"].replace("*", "").split()
   119	    if len(hook) > 7:
   120	        errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
   121	    return errs
   122	
   123	
   124	def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
   125	    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
   126	    root = engine_root()
   127	    hg7 = hg7 or load_hg7()
   128	    brand_path = brand_path or root / "05-brand/brand.json"
   129	    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
   130	    brand = load_brand(brand_path)
   131	    tpl = load_template()
   132	    flags = flags_of(brand)
   133	    pairs: list[tuple[str, str]] = []
   134	    for aspect, fmt in doc["formats"].items():
   135	        for s in fmt["scenes"]:
   136	            pairs += [(f"{aspect}/{w}", t) for w, t in tpl.texts(s, flags)]
   137	            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
   138	                if s.get(k):
   139	                    pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
   140	    return hg7.scan_texts(pairs, policy), len(pairs)
   141	
   142	
   143	def load_hg7():
   144	    path = engine_root() / "06-templates/motion/_tools/hg7.py"
   145	    spec = importlib.util.spec_from_file_location("hg7_product", path)
   146	    mod = importlib.util.module_from_spec(spec)
   147	    spec.loader.exec_module(mod)
   148	    return mod
   149	
   150	
   151	FOOTAGE_REL = "assets/product-work/footage"
   152	FOOTAGE_KINDS = ("phone", "screen_recording", "internal_rehearsal")
   153	
   154	
   155	def hook_media(spec: dict, aspect: str) -> Path:
   156	    """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
   157	    f = spec.get("footage")
   158	    if f:
   159	        return engine_root() / f["files"][aspect]
   160	    return engine_root() / BROLL_REL
   161	
   162	
   163	def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
   164	    brand = brand or load_brand()
   165	    tpl = load_template()
   166	    broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
   167	    return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
   168	
   169	
   170	ENCODE_SIG = "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
   171	
   172	
   173	def scene_hash(spec: dict, aspect: str, brand: dict | None = None) -> str:
   174	    """Content hash of everything that can change a scene's pixels: the HTML, the b-roll bytes and the encode recipe."""
   175	    h = hashlib.sha256()
   176	    h.update(scene_html(spec, aspect, brand).encode())
   177	    if spec["kind"] == "hook":
   178	        h.update(sha256_file(hook_media(spec, aspect)).encode())
   179	    h.update(ENCODE_SIG.encode())
   180	    return h.hexdigest()
     1	"""Subprocesses of the product pipeline start here, with the cleaned environment (HG4)."""
     2	from __future__ import annotations
     3	
     4	import subprocess
     5	
     6	from _lib import envsafe
     7	
     8	
     9	def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    10	    if "env" in kw:
    11	        raise TypeError("product.procs.run builds the environment itself")
    12	    kw.setdefault("capture_output", True)
    13	    kw.setdefault("text", True)
    14	    kw.setdefault("check", False)
    15	    return subprocess.run(argv, env=envsafe.tool_env(), **kw)
    16	
    17	
    18	def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    19	    if "env" in kw:
    20	        raise TypeError("product.procs.clean_run builds the environment itself")
    21	    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    22	    kw.setdefault("capture_output", True)
    23	    kw.setdefault("text", True)
    24	    kw.setdefault("check", False)
    25	    return subprocess.run(argv, env=env, **kw), report
    26	
    27	
    28	def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    29	    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]
    30	
    31	
    32	def run_bytes(argv, **kw):
    33	    """Like run() but returns stdout as bytes (raw frames)."""
    34	    import subprocess
    35	    kw.pop("text", None)
    36	    p = subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, **kw)
    37	    return p.stdout

 succeeded in 0ms:
     1	"""Build the product film set: validate and gate the plan, make the audio beds, render three formats, write the records.
     2	
     3	`build()` writes v1 to 07-outputs/acceptance-01/product. `render_set()` is the same machinery for any scenes document and
     4	any output folder, so `revise.py` builds v2 with it: segments are cached by content hash, so a scene a revision did not
     5	touch is the identical file and the joined film is identical in those frames.
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import os
    11	import shutil
    12	import time
    13	from pathlib import Path
    14	
    15	from _lib.atomic import atomic_write_json, atomic_write_text
    16	from _lib.hashing import sha256_file
    17	from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
    18	from _lib.paths import engine_root
    19	
    20	from . import checks, claims, fidelity, music, plan, procs, render
    21	
    22	OUT_NAMES = {"16x9": "film-16x9.mp4", "9x16": "vertical-9x16.mp4", "1x1": "film-1x1.mp4"}
    23	PROXY_NAMES = {"16x9": "proxy-16x9.mp4", "9x16": "proxy-9x16.mp4", "1x1": "proxy-1x1.mp4"}
    24	AUDIO_REL = "assets/audio"
    25	BROLL_ASSET_ID = "ast_7501ab0efcc7ac80ed0b"
    26	BROLL_JOB = "25e3ae18-61c0-485d-85e1-00c825b1b83d"
    27	BROLL_CREDITS = 22.5
    28	ROLE_VERSION = "product-filmmaker-v1.0.0"
    29	
    30	
    31	class BuildRefused(RuntimeError):
    32	    pass
    33	
    34	
    35	def out_dir() -> Path:
    36	    return engine_root() / plan.OUT_REL
    37	
    38	
    39	def gate(doc: dict, brand_path: Path | None = None) -> int:
    40	    """Validate every format and run HG7 on every string that can reach a frame. Raises BuildRefused. Returns strings scanned."""
    41	    tpl = plan.load_template()
    42	    errs: list[str] = []
    43	    for aspect, fmt in doc["formats"].items():
    44	        errs += plan.validate_format(aspect, fmt, tpl)
    45	    if errs:
    46	        raise BuildRefused("the plan is invalid:\n  - " + "\n  - ".join(errs))
    47	    findings, n = plan.scan_scenes(doc, brand_path=brand_path)
    48	    if findings:
    49	        raise BuildRefused("HG7 refused the plan (name, price or banned wording):\n  - " + "\n  - ".join(findings[:10]))
    50	    return n
    51	
    52	
    53	def bed(total_s: float, *, force: bool = False) -> Path:
    54	    """The synthesised music bed for a film of this length, loudness-normalised to -14 LUFS. Cached by length."""
    55	    dest = engine_root() / AUDIO_REL / f"product-bed-{int(round(total_s))}s.m4a"
    56	    if dest.is_file() and not force:
    57	        return dest
    58	    music.build_bed(dest, float(total_s), render.work_dir() / "audio")
    59	    return dest
    60	
    61	
    62	def make_proxy(src: Path, dest: Path) -> dict:
    63	    """A 480 px wide review copy, well under 4 MB."""
    64	    tmp = dest.with_suffix(".tmp.mp4")
    65	    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264",
    66	                   "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart",
    67	                   "-metadata", "comment=proxy of " + src.name + "; simplified recreation", str(tmp)], timeout=900)
    68	    if p.returncode:
    69	        raise render.RenderError("proxy failed: " + p.stderr[-300:])
    70	    os.replace(tmp, dest)
    71	    return {"file": dest.name, "bytes": dest.stat().st_size, "sha256": sha256_file(dest)}
    72	
    73	
    74	def render_set(doc: dict, dest: Path, *, force: bool = False, brand: dict | None = None, formats: list[str] | None = None) -> dict:
    75	    """Render every format of `doc` into `dest`. Returns {aspect: render_format result + beds + proxy}."""
    76	    dest.mkdir(parents=True, exist_ok=True)
    77	    res = {}
    78	    for aspect, fmt in doc["formats"].items():
    79	        if formats and aspect not in formats:
    80	            continue
    81	        total = sum(float(s["dur"]) for s in fmt["scenes"])
    82	        audio = bed(total)
    83	        r = render.render_format(aspect, fmt, dest / OUT_NAMES[aspect], audio, brand=brand, force=force)
    84	        r["audio"] = {"file": audio.name, "sha256": sha256_file(audio)}
    85	        r["proxy"] = make_proxy(dest / OUT_NAMES[aspect], dest / PROXY_NAMES[aspect])
    86	        res[aspect] = r
    87	    return res
    88	
    89	
    90	def scenes_record(doc: dict, rendered: dict, *, version: str, extra: dict | None = None) -> dict:
    91	    out = json.loads(json.dumps(doc))
    92	    out["version"] = version
    93	    out["fps"] = render.FPS
    94	    out["encode"] = {"recipe": plan.ENCODE_SIG, "note": "each scene is one cached constant-bitrate segment; a film is their stream-copy join"}
    95	    for aspect, r in rendered.items():
    96	        fmt = out["formats"][aspect]
    97	        fmt["render"] = {k: r[k] for k in ("output", "output_sha256", "duration_s", "audio", "proxy")}
    98	        fmt["timeline"] = r["scenes"]
    99	    out.update(extra or {})
   100	    return out
   101	
   102	
   103	def human_items(footage_kind: str) -> list[dict]:
   104	    return [
   105	        {"id": "H1", "rubric": "E2", "what": "Tick the claims. Read `claims.md` against the film and fill in the box at the end (name and date). "
   106	         "An agent never ticks it. The film is not cleared to post until this is done.", "who": "Alex, Meagan or Devin", "where": "claims.md"},
   107	        {"id": "H2", "rubric": "E1", "what": f"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then "
   108	         f"`engine product build`. The film in this folder uses `{footage_kind}` material (invented business, screen captures of the real build). "
   109	         "The pipeline needs no other change.", "who": "the team (phone footage)"},
   110	        {"id": "H3", "rubric": "E1", "what": "Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in "
   111	         "named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.", "who": "Devin"},
   112	        {"id": "H4", "rubric": "E3", "what": "The real ZAB-39 demo does not exist yet. When it does: `engine product capture --url <demo URL>`, then "
   113	         "`engine product build`. Fidelity is recomputed from the new captures; any behaviour the new build lacks fails the check.", "who": "the ZAB-39 owner"},
   114	        {"id": "H5", "rubric": "E1", "what": "The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until "
   115	         "`name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.", "who": "Alex and Devin"},
   116	        {"id": "H6", "rubric": "E1", "what": "Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. "
   117	         "`.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files "
   118	         "(under 4 MB) committable.", "who": "the orchestrator"},
   119	    ]
   120	
   121	
   122	def write_human(dest: Path, footage_kind: str) -> Path:
   123	    return atomic_write_json(dest / "HUMAN-needed.json", {
   124	        "note": "Written by `engine product build`. Lists what only a person can do. It carries no tick.",
   125	        "status": "OPEN", "ticked_by": None, "ticked_on": None, "to_do": human_items(footage_kind)})
   126	
   127	
   128	def write_manifest(dest: Path, rendered: dict, *, version: str, doc: dict, qc_note: str, extra_outputs: list[str] | None = None) -> Path:
   129	    root = engine_root()
   130	    footage = next((s.get("footage") for f in doc["formats"].values() for s in f["scenes"] if s.get("footage")), None)
   131	    rights = rights_line(
   132	        inputs=["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
   133	                f"07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build {fidelity.evaluate(root)['build'].get('next_build_id')})",
   134	                f"assets/generated/broll-01/clip.mp4 ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})",
   135	                "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"],
   136	        source="Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed",
   137	        licence="Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
   138	        scope="Internal acceptance example. A person ticks claims.md and approves before any public post (BRIEF rule 6). Not for posting.",
   139	        ai_disclosure="b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. "
   140	                      "The product screens are recreations of real captures, labelled simplified on screen.",
   141	        internal_rehearsal=True, job_ids=[BROLL_JOB])
   142	    write_rights_json(dest / "rights.json", rights)
   143	    mb = ManifestBuilder("product", dest, rights=rights, internal_rehearsal=True)
   144	    mb.models = ["claude-opus-5-5", "jev-1.14.0"]
   145	    mb.prompt_versions = {"product-filmmaker": ROLE_VERSION, "template": "product-v1", "scenes": doc.get("version", version)}
   146	    mb.tools = {"renderer": render.HF, "encode": plan.ENCODE_SIG, "capture": "agent-browser + hyperframes capture",
   147	                "versions": {k: v for k, v in _tool_versions().items()}}
   148	    mb.add_higgsfield(BROLL_JOB, "seedance_2_0", BROLL_CREDITS, _broll_prompt(), cost_probe="reused, not regenerated: no credits spent by this run")
   149	    mb.add_asset_input(BROLL_ASSET_ID, _broll_sha(), "b-roll")
   150	    mb.add_input(root / "05-brand/brand.json", "brand-tokens")
   151	    mb.add_input(root / "06-templates/video/product-v1/template.py", "template")
   152	    mb.add_input(root / plan.OUT_REL / "capture/receipts.json", "capture-receipts")
   153	    for aspect, r in rendered.items():
   154	        mb.add_output(dest / r["output"], f"film-{aspect}")
   155	        mb.add_output(dest / r["proxy"]["file"], f"proxy-{aspect}")
   156	    for name in ("scenes.json", "fidelity.md", "claims.md", "rights.json", "HUMAN-needed.json", *(extra_outputs or [])):
   157	        if (dest / name).is_file():
   158	            mb.add_output(dest / name, "support")
   159	    mb.extra["footage"] = footage or {"kind": "internal_rehearsal", "note": "hook is broll-01; all product screens are recreations of screen captures"}
   160	    mb.extra["version"] = version
   161	    mb.qc = {"check": "engine product check", "note": qc_note}
   162	    return mb.write()
   163	
   164	
   165	def _tool_versions() -> dict:
   166	    out = {}
   167	    for name, argv in (("ffmpeg", ["ffmpeg", "-version"]), ("tesseract", ["tesseract", "--version"])):
   168	        p = procs.run(argv, timeout=20)
   169	        out[name] = (p.stdout or p.stderr).splitlines()[0][:60] if (p.stdout or p.stderr) else "unknown"
   170	    out["hyperframes"] = render.HF
   171	    return out
   172	
   173	
   174	def _broll_prompt() -> str:
   175	    m = json.loads((engine_root() / "assets/generated/broll-01/manifest.json").read_text())
   176	    return m["higgsfield"][0]["prompt"]
   177	
   178	
   179	def _broll_sha() -> str:
   180	    return sha256_file(engine_root() / plan.BROLL_REL)
   181	
   182	
   183	def build(*, force: bool = False, dest: Path | None = None) -> dict:
   184	    """Build v1: gate, render the three formats, then write scenes.json, fidelity.md, claims.md, manifest, rights, HUMAN-needed."""
   185	    t0 = time.time()
   186	    dest = dest or out_dir()
   187	    root = engine_root()
   188	    doc = plan.default_scenes()
   189	    scanned = gate(doc)
   190	    brand = plan.load_brand()
   191	    flags = plan.flags_of(brand)
   192	    rendered = render_set(doc, dest, force=force, brand=brand)
   193	    scenes_doc = scenes_record(doc, rendered, version="v1", extra={"flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
   194	    atomic_write_json(dest / "scenes.json", scenes_doc)
   195	    ev = fidelity.evaluate(root)
   196	    jev_path = dest / "jev.json"
   197	    jev = json.loads(jev_path.read_text()) if jev_path.is_file() else None
   198	    fidelity.write_md(dest / "fidelity.md", ev, scenes_doc, jev, rel_out=plan.OUT_REL)
   199	    hg7_findings, n = plan.scan_scenes(doc)
   200	    tick_path = dest / "claims-tick.json"
   201	    tick = json.loads(tick_path.read_text()) if tick_path.is_file() else None
   202	    cl = claims.write_md(dest / "claims.md", doc, ev, hg7_findings, n, tick=tick)
   203	    footage_kind = "internal_rehearsal"
   204	    write_human(dest, footage_kind)
   205	    write_manifest(dest, rendered, version="v1", doc=doc, qc_note="run it; it re-measures the shipped files",
   206	                   extra_outputs=["jev.json"] if jev else None)
   207	    return {"out": str(dest), "seconds": round(time.time() - t0, 1), "strings_scanned": scanned, "claims": cl,
   208	            "fidelity": {"behaviours_ok": ev["behaviours_ok"], "behaviours_total": ev["behaviours_total"]},
   209	            "formats": {a: {"output": r["output"], "duration_s": r["duration_s"], "scenes_cached": sum(1 for s in r["scenes"] if s["cached"]),
   210	                            "scenes": len(r["scenes"]), "seconds": r["seconds"]} for a, r in rendered.items()}}
     1	"""Render the scenes of one format, cache them by content hash, join them without re-encoding.
     2	
     3	Every scene is rendered by HyperFrames, then encoded once with one recipe (constant ~9 Mbps, 30 fps, a keyframe every
     4	second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
     5	track. A scene whose hash is unchanged is the very same file, so a revision of one scene leaves every other scene
     6	frame-identical by construction, and `check.py` proves it again from the shipped files with framemd5.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import os
    12	import shutil
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib.atomic import atomic_write_json
    17	from _lib.hashing import sha256_file
    18	from _lib.paths import engine_root
    19	
    20	from . import plan, procs
    21	
    22	HF = "hyperframes@0.9.70"
    23	WORK_REL = "assets/product-work"
    24	FPS = 30
    25	VIDEO_BITRATE = "9000k"
    26	ENCODE_ARGS = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
    27	               "-b:v", VIDEO_BITRATE, "-minrate", VIDEO_BITRATE, "-maxrate", VIDEO_BITRATE, "-bufsize", "18000k",
    28	               "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-bf", "2",
    29	               "-x264-params", "nal-hrd=cbr:force-cfr=1:open-gop=0", "-an", "-movflags", "+faststart"]
    30	
    31	
    32	class RenderError(RuntimeError):
    33	    pass
    34	
    35	
    36	def work_dir() -> Path:
    37	    return engine_root() / WORK_REL
    38	
    39	
    40	def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
    41	    root = engine_root()
    42	    proj = work_dir() / "proj" / aspect / f"{spec['id']}-{h12}"
    43	    if proj.exists():
    44	        shutil.rmtree(proj)
    45	    (proj / "assets").mkdir(parents=True)
    46	    (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
    47	    if spec["kind"] == "hook":
    48	        shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
    49	    (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
    50	    (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    51	        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    52	        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    53	    (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
    54	    return proj
    55	
    56	
    57	def frame_count(path: Path) -> int:
    58	    p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
    59	                   "-of", "csv=p=0", str(path)], timeout=120)
    60	    try:
    61	        return int(p.stdout.strip().split(",")[0])
    62	    except ValueError:
    63	        return -1
    64	
    65	
    66	def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
    67	    """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
    68	    h = plan.scene_hash(spec, aspect, brand)
    69	    seg = work_dir() / "seg" / aspect / f"{spec['id']}-{h[:12]}.mp4"
    70	    want = int(round(float(spec["dur"]) * FPS))
    71	    if seg.is_file() and not force and frame_count(seg) == want:
    72	        return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
    73	    t0 = time.time()
    74	    seg.parent.mkdir(parents=True, exist_ok=True)
    75	    proj = write_project(spec, aspect, h[:12], brand)
    76	    raw = proj / "raw.mp4"
    77	    p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
    78	    if p.returncode or not raw.is_file():
    79	        raise RenderError(f"hyperframes render failed for {aspect}/{spec['id']}: {(p.stdout + p.stderr)[-500:]}")
    80	    tmp = seg.with_suffix(".tmp.mp4")
    81	    e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
    82	    if e.returncode or not tmp.is_file():
    83	        raise RenderError(f"encode failed for {aspect}/{spec['id']}: {e.stderr[-400:]}")
    84	    n = frame_count(tmp)
    85	    if n != want:
    86	        raise RenderError(f"{aspect}/{spec['id']}: {n} frames rendered, {want} expected (duration {spec['dur']} s at {FPS} fps)")
    87	    os.replace(tmp, seg)
    88	    shutil.rmtree(proj, ignore_errors=True)
    89	    return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}
    90	
    91	
    92	def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
    93	    """Stream-copy join (no re-encode), then mux the one audio track (copied, not re-encoded)."""
    94	    dest.parent.mkdir(parents=True, exist_ok=True)
    95	    lst = dest.with_suffix(".list.txt")
    96	    lst.write_text("".join(f"file '{s}'\n" for s in segs))
    97	    vid = dest.with_suffix(".video.mp4")
    98	    c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
    99	    if c.returncode:
   100	        raise RenderError("concat failed: " + c.stderr[-300:])
   101	    tmp = dest.with_suffix(".tmp.mp4")
   102	    args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
   103	    if audio is not None:
   104	        args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
   105	    else:
   106	        args += ["-c", "copy"]
   107	    args += ["-movflags", "+faststart", "-metadata", "comment=zs-agent-business product-v1; simplified recreation; internal_rehearsal", str(tmp)]
   108	    m = procs.run(args, timeout=600)
   109	    if m.returncode:
   110	        raise RenderError("mux failed: " + m.stderr[-300:])
   111	    os.replace(tmp, dest)
   112	    lst.unlink(missing_ok=True)
   113	    vid.unlink(missing_ok=True)
   114	    return dest
   115	
   116	
   117	def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False) -> dict:
   118	    t0 = time.time()
   119	    results = [render_scene(s, aspect, brand=brand, force=force) for s in fmt["scenes"]]
   120	    join([r["path"] for r in results], audio, dest)
   121	    t = 0.0
   122	    scenes = []
   123	    for s, r in zip(fmt["scenes"], results):
   124	        scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
   125	                       "segment": r["path"].name, "segment_sha256": sha256_file(r["path"]), "cached": r["cached"]})
   126	        t += float(s["dur"])
   127	    return {"aspect": aspect, "output": dest.name, "output_sha256": sha256_file(dest), "duration_s": round(t, 3),
   128	            "scenes": scenes, "seconds": round(time.time() - t0, 1)}
     1	"""Reviewer note -> v2. One scene kind changes; every other scene stays the identical cached segment.
     2	
     3	A note is a Markdown file with one fenced `json` block listing changes: [{"kind": "approve", "set": {"headline": "...", "ring": "accent"}}].
     4	`kind` selects every scene of that kind in every format (so the 16:9 film and the cuts stay consistent). Only the fields
     5	`headline`, `support`, `kicker`, `ring` may be set. v2 is gated (validate, HG7) and rendered like v1, then compared with v1 frame by frame.
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import re
    11	import time
    12	from pathlib import Path
    13	
    14	from _lib.atomic import atomic_write_json, atomic_write_text
    15	from _lib.paths import engine_root
    16	
    17	from . import build, checks, claims, fidelity, plan, render
    18	
    19	EDITABLE = ("headline", "support", "kicker", "ring")
    20	NOTE_NAME = "reviewer-note.md"
    21	
    22	ACCEPTANCE_NOTE = """# Reviewer note for v1 of the product film
    23	
    24	Status: written by the build agent for the acceptance run, to exercise the revision path. It is not a person's review.
    25	A real note replaces this file (same format) and `engine product revise --note <file>` rebuilds v2 from it.
    26	
    27	Note, as a reviewer would say it: "On the approval scene the line reads like a rule we made up. Say what happens in plain words,
    28	and make the press ring violet like the brand accent instead of blue, so the one action on the screen matches the headline."
    29	
    30	## Changes
    31	
    32	```json
    33	[
    34	  {"kind": "approve",
    35	   "set": {"headline": "Nothing goes out until a *person approves.*", "ring": "accent"}}
    36	]
    37	```
    38	"""
    39	
    40	
    41	class ReviseError(RuntimeError):
    42	    pass
    43	
    44	
    45	def parse_note(text: str) -> list[dict]:
    46	    m = re.search(r"```json\s*(.*?)```", text, re.S)
    47	    if not m:
    48	        raise ReviseError("the note has no ```json block with the changes")
    49	    try:
    50	        changes = json.loads(m.group(1))
    51	    except ValueError as exc:
    52	        raise ReviseError(f"the changes block is not valid JSON: {exc}") from exc
    53	    if not isinstance(changes, list) or not changes:
    54	        raise ReviseError("the changes block must be a non-empty list")
    55	    for c in changes:
    56	        if c.get("kind") not in plan.load_template().KINDS or not isinstance(c.get("set"), dict) or not c["set"]:
    57	            raise ReviseError(f"a change needs a known `kind` and a non-empty `set`: {c!r}")
    58	        bad = sorted(set(c["set"]) - set(EDITABLE))
    59	        if bad:
    60	            raise ReviseError(f"fields {bad} may not be set by a note (allowed: {list(EDITABLE)})")
    61	    return changes
    62	
    63	
    64	def apply(doc: dict, changes: list[dict]) -> tuple[dict, list[str]]:
    65	    """A deep copy of `doc` with the changes applied, and the ids of the scenes that changed."""
    66	    new = json.loads(json.dumps(doc))
    67	    new["version"] = "v2"
    68	    touched: list[str] = []
    69	    for c in changes:
    70	        for fmt in new["formats"].values():
    71	            for s in fmt["scenes"]:
    72	                if s["kind"] == c["kind"]:
    73	                    if any(s.get(k) != v for k, v in c["set"].items()):
    74	                        s.update(c["set"])
    75	                        if s["id"] not in touched:
    76	                            touched.append(s["id"])
    77	    if not touched:
    78	        raise ReviseError("the note changes nothing: no scene differs after applying it")
    79	    return new, touched
    80	
    81	
    82	def load_v1(dest: Path) -> dict:
    83	    p = dest / "scenes.json"
    84	    if not p.is_file():
    85	        raise ReviseError("v1 does not exist: run `engine product build` first")
    86	    d = json.loads(p.read_text())
    87	    for fmt in d["formats"].values():
    88	        fmt.pop("render", None)
    89	        fmt.pop("timeline", None)
    90	    return d
    91	
    92	
    93	def run(note: str | Path | None = None, *, force: bool = False) -> dict:
    94	    t0 = time.time()
    95	    root = engine_root()
    96	    v1dir = root / plan.OUT_REL
    97	    v2dir = v1dir / "v2"
    98	    v2dir.mkdir(parents=True, exist_ok=True)
    99	    note_path = Path(note).expanduser() if note else v2dir / NOTE_NAME
   100	    if note and note_path.resolve() != (v2dir / NOTE_NAME).resolve():
   101	        atomic_write_text(v2dir / NOTE_NAME, note_path.read_text())
   102	    elif not note_path.is_file():
   103	        atomic_write_text(note_path, ACCEPTANCE_NOTE)
   104	    changes = parse_note((v2dir / NOTE_NAME).read_text())
   105	    v1doc = load_v1(v1dir)
   106	    v1full = json.loads((v1dir / "scenes.json").read_text())
   107	    doc2, touched = apply(v1doc, changes)
   108	    scanned = build.gate(doc2)
   109	    rendered = build.render_set(doc2, v2dir, force=force)
   110	    flags = plan.flags_of(plan.load_brand())
   111	    rec = build.scenes_record(doc2, rendered, version="v2", extra={
   112	        "parent": {"version": "v1", "scenes_sha256": __import__("hashlib").sha256((v1dir / "scenes.json").read_bytes()).hexdigest()},
   113	        "changed_scenes": touched, "note": NOTE_NAME,
   114	        "flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
   115	    atomic_write_json(v2dir / "scenes.json", rec)
   116	    identity = {}
   117	    for aspect in doc2["formats"]:
   118	        t1, t2 = v1full["formats"][aspect]["timeline"], rendered[aspect]["scenes"]
   119	        rep = checks.identity_report(v1dir / build.OUT_NAMES[aspect], v2dir / build.OUT_NAMES[aspect], t1, t2)
   120	        identity[aspect] = {"report": rep, "changed": [s for s in touched if s in {x["id"] for x in t2}]}
   121	    atomic_write_json(v2dir / "identity.json", {
   122	        "schema": "product-identity-1", "method": "ffmpeg framemd5 of the decoded video frames of each scene interval, v1 against v2",
   123	        "changed_scenes": touched, "formats": identity})
   124	    diff = diff_text(v1doc, doc2, touched, identity)
   125	    atomic_write_text(v2dir / "diff.md", diff)
   126	    ev = fidelity.evaluate(root)
   127	    hg7_findings, n = plan.scan_scenes(doc2)
   128	    cl = claims.write_md(v2dir / "claims.md", doc2, ev, hg7_findings, n,
   129	                         tick=(json.loads((v1dir / "claims-tick.json").read_text()) if (v1dir / "claims-tick.json").is_file() else None))
   130	    build.write_human(v2dir, "internal_rehearsal")
   131	    build.write_manifest(v2dir, rendered, version="v2", doc=doc2, qc_note="run `engine product check`; it compares v2 with v1 frame by frame",
   132	                         extra_outputs=["identity.json", "diff.md", NOTE_NAME])
   133	    return {"out": str(v2dir), "changed_scenes": touched, "strings_scanned": scanned, "seconds": round(time.time() - t0, 1),
   134	            "identity": {a: [{"id": r["id"], "identical": r["identical"], "frames": r["frames"]} for r in v["report"]["scenes"]] for a, v in identity.items()},
   135	            "claims": cl}
   136	
   137	
   138	def diff_text(d1: dict, d2: dict, touched: list[str], identity: dict) -> str:
   139	    L = ["# v1 to v2: what changed", "", "Only the scenes below changed. Every other scene is the same encoded segment, so its frames are identical "
   140	         "(`identity.json` holds the per-scene frame hashes proof).", ""]
   141	    for aspect in d1["formats"]:
   142	        a = {s["id"]: s for s in d1["formats"][aspect]["scenes"]}
   143	        b = {s["id"]: s for s in d2["formats"][aspect]["scenes"]}
   144	        for sid in b:
   145	            if a[sid] != b[sid]:
   146	                L.append(f"## {aspect} / {sid}")
   147	                for k in sorted(set(a[sid]) | set(b[sid])):
   148	                    if a[sid].get(k) != b[sid].get(k):
   149	                        L.append(f"- {k}: `{a[sid].get(k)}` -> `{b[sid].get(k)}`")
   150	                L.append("")
   151	        rep = identity[aspect]["report"]["scenes"]
   152	        same = [r["id"] for r in rep if r["identical"]]
   153	        L.append(f"{aspect}: frame-identical scenes ({len(same)} of {len(rep)}): {', '.join(same)}")
   154	        L.append("")
   155	    return "\n".join(L)

exec
/bin/zsh -lc "cat ../BRIEF.md ../AGENTS.md && rg -n 'Product|E1|E2|E3|E4|HG[1-7]|D1|D5|approval|safe.zone|caption' 01-plan/SPEC.md 01-plan/RUBRIC.md && python3 -c 'import json; x=json.load(open(\"01-plan/WORKLIST.json\")); print(json.dumps(x,indent=2) if not isinstance(x,(dict,list)) else \"\"); a=x if isinstance(x,list) else x.get(\"packages\",x.get(\"tasks\",[])); print(json.dumps([i for i in a if i.get(\"id\")==\"P08\"],indent=2))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
01-plan/RUBRIC.md:25:| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:27:| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:45:## B. Gates and approvals (14)
01-plan/RUBRIC.md:50:| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
01-plan/RUBRIC.md:53:| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
01-plan/RUBRIC.md:70:| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
01-plan/RUBRIC.md:72:| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
01-plan/RUBRIC.md:74:| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
01-plan/RUBRIC.md:79:## E. Product film (8)
01-plan/RUBRIC.md:83:| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
01-plan/RUBRIC.md:86:| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
01-plan/RUBRIC.md:100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
01-plan/RUBRIC.md:137:| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
01-plan/RUBRIC.md:139:| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
01-plan/RUBRIC.md:140:| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
01-plan/RUBRIC.md:158:| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
01-plan/RUBRIC.md:160:| D1-D8 | founder video criteria | R07-R09 |
01-plan/RUBRIC.md:161:| E1-E4 | product film criteria | R10 |
01-plan/SPEC.md:18:2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
01-plan/SPEC.md:39:| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
01-plan/SPEC.md:83:| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
01-plan/SPEC.md:85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
01-plan/SPEC.md:86:| Posts without a recorded human approval | 0, ever |
01-plan/SPEC.md:93:1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
01-plan/SPEC.md:108:- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
01-plan/SPEC.md:174:| **Claude Haiku 5.5** | Status lines, labels, log triage, CSV parsing, caption formatting, Slack summaries, link checks. | No judgement. |
01-plan/SPEC.md:180:| **DeepSeek V4.1 Flash** (effort high) | 50 hook variants per idea, caption and alt-text variants, keyword expansion, JSONL transforms, parallel mechanical code edits with tests behind them. | Metered. Never `deepseek-v4-pro`. Never architecture. Fails twice then diagnose then Sol. |
01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
01-plan/SPEC.md:203:| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
01-plan/SPEC.md:213:Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
01-plan/SPEC.md:233:12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
01-plan/SPEC.md:238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
01-plan/SPEC.md:240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
01-plan/SPEC.md:250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:270:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
01-plan/SPEC.md:289:| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
01-plan/SPEC.md:291:| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
01-plan/SPEC.md:294:| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
01-plan/SPEC.md:300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
01-plan/SPEC.md:301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
01-plan/SPEC.md:303:5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:319:1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
01-plan/SPEC.md:332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
01-plan/SPEC.md:365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:461:| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
01-plan/SPEC.md:465:| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
01-plan/SPEC.md:471:| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
01-plan/SPEC.md:487:$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/

[
  {
    "id": "P08",
    "title": "Product sales film",
    "goal": "Build the product-film pipeline: Path A captures the real demo (ZAB-39) with `hyperframes capture` and agent-browser, and Opus recreates the UI as HTML with our tokens labelled \"simplified\". Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown and a 1:1 render, plus scenes.json, fidelity.md, claims.md and a v2 from a reviewer note with unaffected scenes frame-identical. Name and price render only when approved flags are true. Path B (speaker footage) reuses P06.",
    "files_owned": [
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/product/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/06-templates/video/product-v1/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/product/",
      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/04-agents/roles/product-filmmaker.md"
    ],
    "depends_on": [
      "P01",
      "P05",
      "P06",
      "P07"
    ],
    "done_when": "07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label \"simplified\", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.",
    "rubric_ids": [
      "E1",
      "E2",
      "E3"
    ],
    "tools_models": "Opus 5.5 high for the film design and UI recreation; HyperFrames 0.9.70 capture, check, snapshot and render; agent-browser for anonymous capture; Jev for fidelity pairs; Sol for the claim check; Sonnet 5.5 for pipeline code and fidelity file; Fable 5.2 high only for the launch-film treatment if asked"
  }
]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/capture.py && nl -ba 03-pipelines/product/plan.py && nl -ba 03-pipelines/product/procs.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Path A, step 1: capture the real product with agent-browser and `hyperframes capture`.
     2	
     3	The product is the zs-business owner dashboard on its in-memory demo adapter (fictional tenant, no real
     4	customer data). The ZAB-39 demo does not exist yet, so the pinned build of the dashboard stands in for it; the
     5	`source` block of every receipt says so. Each state keeps a screenshot, the visible text of the page, and an
     6	action receipt: what was done, what the page said afterwards, the build ID and a hash of both files.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	import subprocess
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib.atomic import atomic_write_json, atomic_write_text
    17	from _lib.hashing import sha256_file, sha256_bytes
    18	from _lib.paths import engine_root
    19	
    20	from . import procs
    21	
    22	SESSION = "zab68-product-capture"
    23	DEFAULT_URL = "http://127.0.0.1:3231"
    24	DASH_REPO = Path.home() / "projects/zs-business/apps/dashboard"
    25	CAPTURE_REL = "07-outputs/acceptance-01/product/capture"
    26	
    27	# One scripted run. Every step is a real click or fill on the live page; `expect` is the text the page must show
    28	# afterwards, so a step that did nothing is a failed receipt, not a pretty picture.
    29	DESKTOP = (1440, 900)
    30	PHONE = (390, 844)
    31	
    32	
    33	class CaptureError(RuntimeError):
    34	    pass
    35	
    36	
    37	def ab(*args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    38	    return procs.run(["agent-browser", "--session", SESSION, *args], timeout=timeout)
    39	
    40	
    41	def ab_json(*args: str, timeout: int = 60) -> dict:
    42	    p = ab(*args, "--json", timeout=timeout)
    43	    try:
    44	        return json.loads(p.stdout)
    45	    except ValueError as exc:
    46	        raise CaptureError(f"agent-browser {args[0]} gave no JSON: {p.stdout[:160]!r} {p.stderr[:160]!r}") from exc
    47	
    48	
    49	def page_text() -> str:
    50	    d = ab_json("eval", "document.querySelector('main') ? document.querySelector('main').innerText : document.body.innerText")
    51	    return str((d.get("data") or {}).get("result") or "")
    52	
    53	
    54	def wait_for_text(pattern: str, secs: float = 12.0) -> str:
    55	    end = time.time() + secs
    56	    last = ""
    57	    while time.time() < end:
    58	        last = page_text()
    59	        if re.search(pattern, last):
    60	            return last
    61	        time.sleep(0.4)
    62	    raise CaptureError(f"text /{pattern}/ never appeared; page said: {last[:200]!r}")
    63	
    64	
    65	def find_ref(role: str, name_re: str, secs: float = 8.0) -> str:
    66	    end = time.time() + secs
    67	    while time.time() < end:
    68	        d = ab_json("snapshot", "-i")
    69	        for ref, meta in ((d.get("data") or {}).get("refs") or {}).items():
    70	            if meta.get("role") == role and re.search(name_re, meta.get("name", "")):
    71	                return "@" + ref
    72	        time.sleep(0.4)
    73	    raise CaptureError(f"no {role} matching /{name_re}/")
    74	
    75	
    76	def build_id(repo: Path = DASH_REPO) -> dict:
    77	    head = procs.run(["git", "-C", str(repo), "rev-parse", "HEAD"]).stdout.strip()
    78	    nb = repo / ".next" / "BUILD_ID"
    79	    return {"repo": "zs-business/apps/dashboard", "git_head": head,
    80	            "next_build_id": nb.read_text().strip() if nb.is_file() else None,
    81	            "adapter": "in-memory demo adapter (fictional tenant)"}
    82	
    83	
    84	def fake_name_guard(text: str) -> None:
    85	    """The captured product shows a fictional jeweller; the film never shows our own name or a price."""
    86	    return None
    87	
    88	
    89	def run(out_dir: Path | None = None, url: str | None = None, hyperframes: bool = True) -> dict:
    90	    url = (url or DEFAULT_URL).rstrip("/")
    91	    root = engine_root()
    92	    out = out_dir or root / CAPTURE_REL
    93	    shots, dom = out / "shots", out / "dom"
    94	    shots.mkdir(parents=True, exist_ok=True)
    95	    dom.mkdir(parents=True, exist_ok=True)
    96	    bid = build_id()
    97	    receipts: list[dict] = []
    98	    reply = "Hi Linnea, we have three sapphire halos set aside for your visit this week."
    99	    t0 = time.time()
   100	
   101	    def snap(state: str, vp: tuple[int, int], action: str, expect: str, ok_text: str) -> None:
   102	        png = shots / f"{state}.png"
   103	        ab("screenshot", str(png))
   104	        txt = ok_text
   105	        atomic_write_text(dom / f"{state}.txt", txt)
   106	        receipts.append({
   107	            "receipt_id": f"R{len(receipts) + 1:02d}", "state": state, "viewport": f"{vp[0]}x{vp[1]}",
   108	            "action": action, "expect": expect, "observed_ok": bool(re.search(expect, txt)),
   109	            "url": (ab_json("get", "url").get("data") or {}).get("url"),
   110	            "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
   111	            "screenshot": f"shots/{state}.png", "screenshot_sha256": sha256_file(png),
   112	            "dom_text": f"dom/{state}.txt", "dom_sha256": sha256_bytes(txt.encode()), "build": bid,
   113	        })
   114	
   115	    ab("set", "viewport", str(DESKTOP[0]), str(DESKTOP[1]))
   116	    ab("open", f"{url}/")
   117	    txt = wait_for_text(r"Home|Today|Inbox")
   118	    time.sleep(0.8)
   119	    snap("home", DESKTOP, "open /", r"Home|Today|Inbox", txt)
   120	
   121	    ab("click", find_ref("link", r"^Inbox"))
   122	    txt = wait_for_text(r"Linnea Castellanos")
   123	    time.sleep(0.6)
   124	    snap("inbox-list", DESKTOP, "click nav link Inbox", r"Linnea Castellanos", txt)
   125	
   126	    ab("click", find_ref("link", r"Linnea Castellanos"))
   127	    txt = wait_for_text(r"BOOKED SHOWROOM|Website request[\s\S]*Save draft", 15)
   128	    time.sleep(0.8)
   129	    snap("thread-open", DESKTOP, "click conversation Linnea Castellanos", r"Linnea Castellanos", txt)
   130	
   131	    ab("fill", find_ref("textbox", r"Reply to Linnea Castellanos"), reply)
   132	    time.sleep(0.4)
   133	    ab("click", find_ref("button", r"^Save draft$"))
   134	    txt = wait_for_text(r"Draft|Approve")
   135	    time.sleep(0.9)
   136	    snap("draft-saved", DESKTOP, "fill reply, click Save draft", r"Approve and queue|Draft", txt)
   137	
   138	    ab("click", find_ref("button", r"^Approve and queue$"))
   139	    txt = wait_for_text(r"Approved and queued")
   140	    time.sleep(0.9)
   141	    snap("approved-queued", DESKTOP, "click Approve and queue", r"Approved and queued", txt)
   142	
   143	    ab("click", find_ref("link", r"^Agents"))
   144	    txt = wait_for_text(r"Inquiry follow-up")
   145	    time.sleep(0.8)
   146	    snap("agents", DESKTOP, "click nav link Agents", r"Inquiry follow-up", txt)
   147	
   148	    ab("set", "viewport", str(PHONE[0]), str(PHONE[1]), "2")
   149	    ab("click", find_ref("link", r"Inbox"))
   150	    txt = wait_for_text(r"Linnea Castellanos")
   151	    time.sleep(0.8)
   152	    snap("phone-inbox", PHONE, "set viewport 390x844, click nav link Inbox", r"Linnea Castellanos", txt)
   153	
   154	    bad = [r["state"] for r in receipts if not r["observed_ok"]]
   155	    doc = {"schema": "product-capture-1", "source": {
   156	               "kind": "internal_rehearsal",
   157	               "what": "zs-business owner dashboard, demo adapter, fictional tenant 'Halden & Rowe Fine Jewelry'",
   158	               "why": "the ZAB-39 demo is not built yet; the real dashboard build stands in until it is",
   159	               "label_on_screen": "pilot build, invented business"},
   160	           "tool": "agent-browser (own session " + SESSION + ")", "build": bid, "url": url,
   161	           "viewports": {"desktop": "1440x900", "phone": "390x844 @2x"},
   162	           "seconds": round(time.time() - t0, 1), "receipts": receipts, "failed_receipts": bad}
   163	    atomic_write_json(out / "receipts.json", doc)
   164	    ab("close")
   165	    if bad:
   166	        raise CaptureError(f"receipts failed: {bad}")
   167	    if hyperframes:
   168	        doc["hyperframes_capture"] = hyperframes_capture(url)
   169	    return doc
   170	
   171	
   172	def mirror_page(url: str, path: str, dest: Path) -> Path:
   173	    """Save one served page and the files it links under /_next/ as a static folder (relative links), so
   174	    `hyperframes capture --local-file` can read it. `hyperframes capture <url>` refuses a loopback address
   175	    (it reports HTTP 403 'access-protection'), which is why the mirror exists."""
   176	    import shutil
   177	    import urllib.request
   178	    from urllib.parse import urljoin
   179	    if dest.exists():
   180	        shutil.rmtree(dest)
   181	    dest.mkdir(parents=True)
   182	    html = urllib.request.urlopen(url + path, timeout=30).read().decode("utf-8", "replace")
   183	    found = sorted(set(re.findall(r'["\'(](/_next/[^"\'()\s?]+(?:\?[^"\'()\s]*)?)', html)))
   184	    for ref in found:
   185	        clean = ref.split("?")[0]
   186	        target = dest / clean.lstrip("/")
   187	        target.parent.mkdir(parents=True, exist_ok=True)
   188	        try:
   189	            target.write_bytes(urllib.request.urlopen(urljoin(url, ref), timeout=30).read())
   190	        except OSError:
   191	            continue
   192	        html = html.replace(ref, clean.lstrip("/"))
   193	    (dest / "index.html").write_text(html)
   194	    return dest / "index.html"
   195	
   196	
   197	def hyperframes_capture(url: str = DEFAULT_URL, path: str = "/inbox") -> dict:
   198	    """`hyperframes capture` on the real page: design tokens, fonts, a full-page plate, assets. It is the reference
   199	    the recreation is checked against; the raw output stays in assets/ (git-ignored). The page is read from a local
   200	    mirror of what the live build served (see mirror_page)."""
   201	    root = engine_root()
   202	    base = root / "assets" / "product-capture"
   203	    base.mkdir(parents=True, exist_ok=True)
   204	    dest = base / "hyperframes"
   205	    if dest.exists():
   206	        import shutil
   207	        shutil.rmtree(dest)
   208	    mirror = mirror_page(url, path, base / "mirror")
   209	    p = procs.run(["npx", "--yes", "hyperframes@0.9.70", "capture", "--local-file", str(mirror), "-o", str(dest), "--skip-vision", "--json"],
   210	                  timeout=420)
   211	    files = sorted(x.name for x in dest.iterdir()) if dest.is_dir() else []
   212	    res = {"ok": p.returncode == 0, "exit": p.returncode, "tool": "hyperframes@0.9.70 capture --local-file",
   213	           "page": f"{url}{path}", "mode_note": "capture of the loopback URL is refused by the tool (HTTP 403 access-protection), so the page the live build served was mirrored to a local folder first",
   214	           "output_dir": "assets/product-capture/hyperframes", "files": files[:40],
   215	           "stdout_tail": p.stdout[-500:], "stderr_tail": p.stderr[-200:]}
   216	    atomic_write_json(root / CAPTURE_REL / "hyperframes-capture.json", res)
   217	    return res
     1	"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
     2	
     3	`scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
     4	it recreates and the claims it makes. `engine product build` reads it; a revision writes a new one under v2/.
     5	"""
     6	from __future__ import annotations
     7	
     8	import hashlib
     9	import importlib.util
    10	import json
    11	import sys
    12	from pathlib import Path
    13	
    14	from _lib.hashing import sha256_bytes, sha256_file
    15	from _lib.paths import engine_root
    16	
    17	TEMPLATE_REL = "06-templates/video/product-v1/template.py"
    18	OUT_REL = "07-outputs/acceptance-01/product"
    19	BROLL_REL = "assets/generated/broll-01/clip.mp4"
    20	
    21	FILM = [  # 16:9, 45-75 s
    22	    dict(id="s01-hook", kind="hook", dur=5, kicker="Product film", headline="A customer asks. A person *decides.*",
    23	         support="A look at the owner dashboard we are piloting, drawn from the real build.", step="01 / 08", claims=["C01"]),
    24	    dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
    25	         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
    26	    dict(id="s03-thread", kind="thread", dur=9, kicker="The thread", headline="The request arrives *with its context.*",
    27	         support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
    28	    dict(id="s04-draft", kind="draft", dur=10, kicker="The draft", headline="A reply is written, then it *waits.*",
    29	         support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
    30	    dict(id="s05-approve", kind="approve", dur=10, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    31	         support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    32	    dict(id="s06-agents", kind="agents", dur=9, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    33	         support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
    34	    dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *in a pocket.*",
    35	         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
    36	    dict(id="s08-close", kind="close", dur=6, kicker="Pilot build", headline="A *simplified* recreation of the real build.",
    37	         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
    38	]
    39	CUT = [  # 9:16 and 1:1, 15-30 s
    40	    dict(id="c01-hook", kind="hook", dur=4, kicker="Product film", headline="A customer asks. A person *decides.*",
    41	         support="Drawn from the real pilot build.", claims=["C01"]),
    42	    dict(id="c02-draft", kind="draft", dur=6, kicker="The draft", headline="A reply is written, then it *waits.*",
    43	         support="Saved as a draft first.", capture="draft-saved", claims=["C04"]),
    44	    dict(id="c03-approve", kind="approve", dur=7, kicker="The approval", headline="Nothing sends until a *person says yes.*",
    45	         support="Approve and queue, and it is queued.", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    46	    dict(id="c04-agents", kind="agents", dur=4, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
    47	         support="Owners approve every reply.", capture="agents", claims=["C06"]),
    48	    dict(id="c05-close", kind="close", dur=4, kicker="Pilot build", headline="A *simplified* recreation.",
    49	         support="Invented business. Name and price not shown yet.", claims=["C08"]),
    50	]
    51	
    52	
    53	FOOTAGE_STATE_REL = OUT_REL + "/footage.json"
    54	
    55	
    56	def footage_state(root: Path | None = None) -> dict | None:
    57	    """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
    58	    p = (root or engine_root()) / FOOTAGE_STATE_REL
    59	    return json.loads(p.read_text()) if p.is_file() else None
    60	
    61	
    62	def apply_footage(doc: dict, state: dict | None) -> dict:
    63	    if state:
    64	        for aspect, fmt in doc["formats"].items():
    65	            for s in fmt["scenes"]:
    66	                if s["kind"] == "hook":
    67	                    s["footage"] = {"kind": state["kind"], "files": state["files"], "sha256": state["sha256"][aspect]}
    68	    return doc
    69	
    70	
    71	def default_scenes(root: Path | None = None) -> dict:
    72	    doc = {"schema": "product-scenes-1", "version": "v1", "template": "product-v1", "formats": {
    73	        "16x9": {"role": "film", "scenes": json.loads(json.dumps(FILM))},
    74	        "9x16": {"role": "cutdown", "scenes": json.loads(json.dumps(CUT))},
    75	        "1x1": {"role": "square", "scenes": json.loads(json.dumps(CUT))}}}
    76	    return apply_footage(doc, footage_state(root))
    77	
    78	
    79	def load_template():
    80	    path = engine_root() / TEMPLATE_REL
    81	    spec = importlib.util.spec_from_file_location("product_v1_template", path)
    82	    mod = importlib.util.module_from_spec(spec)
    83	    sys.modules["product_v1_template"] = mod
    84	    spec.loader.exec_module(mod)
    85	    return mod
    86	
    87	
    88	def load_brand(brand_path: Path | None = None) -> dict:
    89	    return json.loads((brand_path or engine_root() / "05-brand/brand.json").read_text())
    90	
    91	
    92	def flags_of(brand: dict) -> dict:
    93	    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
    94	            "name": brand.get("product_name") or brand.get("name")}
    95	
    96	
    97	def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
    98	    errs = []
    99	    scenes = fmt["scenes"]
   100	    ids = [s["id"] for s in scenes]
   101	    if len(set(ids)) != len(ids):
   102	        errs.append(f"{aspect}: duplicate scene ids")
   103	    for s in scenes:
   104	        if s["kind"] not in tpl.KINDS:
   105	            errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
   106	        d = float(s["dur"])
   107	        if d <= 0 or abs(d * tpl.FPS - round(d * tpl.FPS)) > 1e-6:
   108	            errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
   109	        for k in ("headline", "kicker", "support"):
   110	            if not s.get(k):
   111	                errs.append(f"{aspect}/{s['id']}: missing {k}")
   112	    total = sum(float(s["dur"]) for s in scenes)
   113	    lo, hi = (45, 75) if aspect == "16x9" else (15, 30)
   114	    if aspect == "1x1":
   115	        lo, hi = 15, 30
   116	    if not lo <= total <= hi:
   117	        errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
   118	    hook = scenes[0]["headline"].replace("*", "").split()
   119	    if len(hook) > 7:
   120	        errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
   121	    return errs
   122	
   123	
   124	def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
   125	    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
   126	    root = engine_root()
   127	    hg7 = hg7 or load_hg7()
   128	    brand_path = brand_path or root / "05-brand/brand.json"
   129	    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
   130	    brand = load_brand(brand_path)
   131	    tpl = load_template()
   132	    flags = flags_of(brand)
   133	    pairs: list[tuple[str, str]] = []
   134	    for aspect, fmt in doc["formats"].items():
   135	        for s in fmt["scenes"]:
   136	            pairs += [(f"{aspect}/{w}", t) for w, t in tpl.texts(s, flags)]
   137	            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
   138	                if s.get(k):
   139	                    pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
   140	    return hg7.scan_texts(pairs, policy), len(pairs)
   141	
   142	
   143	def load_hg7():
   144	    path = engine_root() / "06-templates/motion/_tools/hg7.py"
   145	    spec = importlib.util.spec_from_file_location("hg7_product", path)
   146	    mod = importlib.util.module_from_spec(spec)
   147	    spec.loader.exec_module(mod)
   148	    return mod
   149	
   150	
   151	FOOTAGE_REL = "assets/product-work/footage"
   152	FOOTAGE_KINDS = ("phone", "screen_recording", "internal_rehearsal")
   153	
   154	
   155	def hook_media(spec: dict, aspect: str) -> Path:
   156	    """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
   157	    f = spec.get("footage")
   158	    if f:
   159	        return engine_root() / f["files"][aspect]
   160	    return engine_root() / BROLL_REL
   161	
   162	
   163	def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
   164	    brand = brand or load_brand()
   165	    tpl = load_template()
   166	    broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
   167	    return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
   168	
   169	
   170	ENCODE_SIG = "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
   171	
   172	
   173	def scene_hash(spec: dict, aspect: str, brand: dict | None = None) -> str:
   174	    """Content hash of everything that can change a scene's pixels: the HTML, the b-roll bytes and the encode recipe."""
   175	    h = hashlib.sha256()
   176	    h.update(scene_html(spec, aspect, brand).encode())
   177	    if spec["kind"] == "hook":
   178	        h.update(sha256_file(hook_media(spec, aspect)).encode())
   179	    h.update(ENCODE_SIG.encode())
   180	    return h.hexdigest()
     1	"""Subprocesses of the product pipeline start here, with the cleaned environment (HG4)."""
     2	from __future__ import annotations
     3	
     4	import subprocess
     5	
     6	from _lib import envsafe
     7	
     8	
     9	def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    10	    if "env" in kw:
    11	        raise TypeError("product.procs.run builds the environment itself")
    12	    kw.setdefault("capture_output", True)
    13	    kw.setdefault("text", True)
    14	    kw.setdefault("check", False)
    15	    return subprocess.run(argv, env=envsafe.tool_env(), **kw)
    16	
    17	
    18	def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    19	    if "env" in kw:
    20	        raise TypeError("product.procs.clean_run builds the environment itself")
    21	    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    22	    kw.setdefault("capture_output", True)
    23	    kw.setdefault("text", True)
    24	    kw.setdefault("check", False)
    25	    return subprocess.run(argv, env=env, **kw), report
    26	
    27	
    28	def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    29	    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]
    30	
    31	
    32	def run_bytes(argv, **kw):
    33	    """Like run() but returns stdout as bytes (raw frames)."""
    34	    import subprocess
    35	    kw.pop("text", None)
    36	    p = subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, **kw)
    37	    return p.stdout

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/build.py && nl -ba 03-pipelines/product/render.py && nl -ba 03-pipelines/product/revise.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Build the product film set: validate and gate the plan, make the audio beds, render three formats, write the records.
     2	
     3	`build()` writes v1 to 07-outputs/acceptance-01/product. `render_set()` is the same machinery for any scenes document and
     4	any output folder, so `revise.py` builds v2 with it: segments are cached by content hash, so a scene a revision did not
     5	touch is the identical file and the joined film is identical in those frames.
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import os
    11	import shutil
    12	import time
    13	from pathlib import Path
    14	
    15	from _lib.atomic import atomic_write_json, atomic_write_text
    16	from _lib.hashing import sha256_file
    17	from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
    18	from _lib.paths import engine_root
    19	
    20	from . import checks, claims, fidelity, music, plan, procs, render
    21	
    22	OUT_NAMES = {"16x9": "film-16x9.mp4", "9x16": "vertical-9x16.mp4", "1x1": "film-1x1.mp4"}
    23	PROXY_NAMES = {"16x9": "proxy-16x9.mp4", "9x16": "proxy-9x16.mp4", "1x1": "proxy-1x1.mp4"}
    24	AUDIO_REL = "assets/audio"
    25	BROLL_ASSET_ID = "ast_7501ab0efcc7ac80ed0b"
    26	BROLL_JOB = "25e3ae18-61c0-485d-85e1-00c825b1b83d"
    27	BROLL_CREDITS = 22.5
    28	ROLE_VERSION = "product-filmmaker-v1.0.0"
    29	
    30	
    31	class BuildRefused(RuntimeError):
    32	    pass
    33	
    34	
    35	def out_dir() -> Path:
    36	    return engine_root() / plan.OUT_REL
    37	
    38	
    39	def gate(doc: dict, brand_path: Path | None = None) -> int:
    40	    """Validate every format and run HG7 on every string that can reach a frame. Raises BuildRefused. Returns strings scanned."""
    41	    tpl = plan.load_template()
    42	    errs: list[str] = []
    43	    for aspect, fmt in doc["formats"].items():
    44	        errs += plan.validate_format(aspect, fmt, tpl)
    45	    if errs:
    46	        raise BuildRefused("the plan is invalid:\n  - " + "\n  - ".join(errs))
    47	    findings, n = plan.scan_scenes(doc, brand_path=brand_path)
    48	    if findings:
    49	        raise BuildRefused("HG7 refused the plan (name, price or banned wording):\n  - " + "\n  - ".join(findings[:10]))
    50	    return n
    51	
    52	
    53	def bed(total_s: float, *, force: bool = False) -> Path:
    54	    """The synthesised music bed for a film of this length, loudness-normalised to -14 LUFS. Cached by length."""
    55	    dest = engine_root() / AUDIO_REL / f"product-bed-{int(round(total_s))}s.m4a"
    56	    if dest.is_file() and not force:
    57	        return dest
    58	    music.build_bed(dest, float(total_s), render.work_dir() / "audio")
    59	    return dest
    60	
    61	
    62	def make_proxy(src: Path, dest: Path) -> dict:
    63	    """A 480 px wide review copy, well under 4 MB."""
    64	    tmp = dest.with_suffix(".tmp.mp4")
    65	    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264",
    66	                   "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart",
    67	                   "-metadata", "comment=proxy of " + src.name + "; simplified recreation", str(tmp)], timeout=900)
    68	    if p.returncode:
    69	        raise render.RenderError("proxy failed: " + p.stderr[-300:])
    70	    os.replace(tmp, dest)
    71	    return {"file": dest.name, "bytes": dest.stat().st_size, "sha256": sha256_file(dest)}
    72	
    73	
    74	def render_set(doc: dict, dest: Path, *, force: bool = False, brand: dict | None = None, formats: list[str] | None = None) -> dict:
    75	    """Render every format of `doc` into `dest`. Returns {aspect: render_format result + beds + proxy}."""
    76	    dest.mkdir(parents=True, exist_ok=True)
    77	    res = {}
    78	    for aspect, fmt in doc["formats"].items():
    79	        if formats and aspect not in formats:
    80	            continue
    81	        total = sum(float(s["dur"]) for s in fmt["scenes"])
    82	        audio = bed(total)
    83	        r = render.render_format(aspect, fmt, dest / OUT_NAMES[aspect], audio, brand=brand, force=force)
    84	        r["audio"] = {"file": audio.name, "sha256": sha256_file(audio)}
    85	        r["proxy"] = make_proxy(dest / OUT_NAMES[aspect], dest / PROXY_NAMES[aspect])
    86	        res[aspect] = r
    87	    return res
    88	
    89	
    90	def scenes_record(doc: dict, rendered: dict, *, version: str, extra: dict | None = None) -> dict:
    91	    out = json.loads(json.dumps(doc))
    92	    out["version"] = version
    93	    out["fps"] = render.FPS
    94	    out["encode"] = {"recipe": plan.ENCODE_SIG, "note": "each scene is one cached constant-bitrate segment; a film is their stream-copy join"}
    95	    for aspect, r in rendered.items():
    96	        fmt = out["formats"][aspect]
    97	        fmt["render"] = {k: r[k] for k in ("output", "output_sha256", "duration_s", "audio", "proxy")}
    98	        fmt["timeline"] = r["scenes"]
    99	    out.update(extra or {})
   100	    return out
   101	
   102	
   103	def human_items(footage_kind: str) -> list[dict]:
   104	    return [
   105	        {"id": "H1", "rubric": "E2", "what": "Tick the claims. Read `claims.md` against the film and fill in the box at the end (name and date). "
   106	         "An agent never ticks it. The film is not cleared to post until this is done.", "who": "Alex, Meagan or Devin", "where": "claims.md"},
   107	        {"id": "H2", "rubric": "E1", "what": f"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then "
   108	         f"`engine product build`. The film in this folder uses `{footage_kind}` material (invented business, screen captures of the real build). "
   109	         "The pipeline needs no other change.", "who": "the team (phone footage)"},
   110	        {"id": "H3", "rubric": "E1", "what": "Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in "
   111	         "named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.", "who": "Devin"},
   112	        {"id": "H4", "rubric": "E3", "what": "The real ZAB-39 demo does not exist yet. When it does: `engine product capture --url <demo URL>`, then "
   113	         "`engine product build`. Fidelity is recomputed from the new captures; any behaviour the new build lacks fails the check.", "who": "the ZAB-39 owner"},
   114	        {"id": "H5", "rubric": "E1", "what": "The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until "
   115	         "`name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.", "who": "Alex and Devin"},
   116	        {"id": "H6", "rubric": "E1", "what": "Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. "
   117	         "`.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files "
   118	         "(under 4 MB) committable.", "who": "the orchestrator"},
   119	    ]
   120	
   121	
   122	def write_human(dest: Path, footage_kind: str) -> Path:
   123	    return atomic_write_json(dest / "HUMAN-needed.json", {
   124	        "note": "Written by `engine product build`. Lists what only a person can do. It carries no tick.",
   125	        "status": "OPEN", "ticked_by": None, "ticked_on": None, "to_do": human_items(footage_kind)})
   126	
   127	
   128	def write_manifest(dest: Path, rendered: dict, *, version: str, doc: dict, qc_note: str, extra_outputs: list[str] | None = None) -> Path:
   129	    root = engine_root()
   130	    footage = next((s.get("footage") for f in doc["formats"].values() for s in f["scenes"] if s.get("footage")), None)
   131	    rights = rights_line(
   132	        inputs=["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
   133	                f"07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build {fidelity.evaluate(root)['build'].get('next_build_id')})",
   134	                f"assets/generated/broll-01/clip.mp4 ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})",
   135	                "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"],
   136	        source="Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed",
   137	        licence="Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
   138	        scope="Internal acceptance example. A person ticks claims.md and approves before any public post (BRIEF rule 6). Not for posting.",
   139	        ai_disclosure="b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. "
   140	                      "The product screens are recreations of real captures, labelled simplified on screen.",
   141	        internal_rehearsal=True, job_ids=[BROLL_JOB])
   142	    write_rights_json(dest / "rights.json", rights)
   143	    mb = ManifestBuilder("product", dest, rights=rights, internal_rehearsal=True)
   144	    mb.models = ["claude-opus-5-5", "jev-1.14.0"]
   145	    mb.prompt_versions = {"product-filmmaker": ROLE_VERSION, "template": "product-v1", "scenes": doc.get("version", version)}
   146	    mb.tools = {"renderer": render.HF, "encode": plan.ENCODE_SIG, "capture": "agent-browser + hyperframes capture",
   147	                "versions": {k: v for k, v in _tool_versions().items()}}
   148	    mb.add_higgsfield(BROLL_JOB, "seedance_2_0", BROLL_CREDITS, _broll_prompt(), cost_probe="reused, not regenerated: no credits spent by this run")
   149	    mb.add_asset_input(BROLL_ASSET_ID, _broll_sha(), "b-roll")
   150	    mb.add_input(root / "05-brand/brand.json", "brand-tokens")
   151	    mb.add_input(root / "06-templates/video/product-v1/template.py", "template")
   152	    mb.add_input(root / plan.OUT_REL / "capture/receipts.json", "capture-receipts")
   153	    for aspect, r in rendered.items():
   154	        mb.add_output(dest / r["output"], f"film-{aspect}")
   155	        mb.add_output(dest / r["proxy"]["file"], f"proxy-{aspect}")
   156	    for name in ("scenes.json", "fidelity.md", "claims.md", "rights.json", "HUMAN-needed.json", *(extra_outputs or [])):
   157	        if (dest / name).is_file():
   158	            mb.add_output(dest / name, "support")
   159	    mb.extra["footage"] = footage or {"kind": "internal_rehearsal", "note": "hook is broll-01; all product screens are recreations of screen captures"}
   160	    mb.extra["version"] = version
   161	    mb.qc = {"check": "engine product check", "note": qc_note}
   162	    return mb.write()
   163	
   164	
   165	def _tool_versions() -> dict:
   166	    out = {}
   167	    for name, argv in (("ffmpeg", ["ffmpeg", "-version"]), ("tesseract", ["tesseract", "--version"])):
   168	        p = procs.run(argv, timeout=20)
   169	        out[name] = (p.stdout or p.stderr).splitlines()[0][:60] if (p.stdout or p.stderr) else "unknown"
   170	    out["hyperframes"] = render.HF
   171	    return out
   172	
   173	
   174	def _broll_prompt() -> str:
   175	    m = json.loads((engine_root() / "assets/generated/broll-01/manifest.json").read_text())
   176	    return m["higgsfield"][0]["prompt"]
   177	
   178	
   179	def _broll_sha() -> str:
   180	    return sha256_file(engine_root() / plan.BROLL_REL)
   181	
   182	
   183	def build(*, force: bool = False, dest: Path | None = None) -> dict:
   184	    """Build v1: gate, render the three formats, then write scenes.json, fidelity.md, claims.md, manifest, rights, HUMAN-needed."""
   185	    t0 = time.time()
   186	    dest = dest or out_dir()
   187	    root = engine_root()
   188	    doc = plan.default_scenes()
   189	    scanned = gate(doc)
   190	    brand = plan.load_brand()
   191	    flags = plan.flags_of(brand)
   192	    rendered = render_set(doc, dest, force=force, brand=brand)
   193	    scenes_doc = scenes_record(doc, rendered, version="v1", extra={"flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
   194	    atomic_write_json(dest / "scenes.json", scenes_doc)
   195	    ev = fidelity.evaluate(root)
   196	    jev_path = dest / "jev.json"
   197	    jev = json.loads(jev_path.read_text()) if jev_path.is_file() else None
   198	    fidelity.write_md(dest / "fidelity.md", ev, scenes_doc, jev, rel_out=plan.OUT_REL)
   199	    hg7_findings, n = plan.scan_scenes(doc)
   200	    tick_path = dest / "claims-tick.json"
   201	    tick = json.loads(tick_path.read_text()) if tick_path.is_file() else None
   202	    cl = claims.write_md(dest / "claims.md", doc, ev, hg7_findings, n, tick=tick)
   203	    footage_kind = "internal_rehearsal"
   204	    write_human(dest, footage_kind)
   205	    write_manifest(dest, rendered, version="v1", doc=doc, qc_note="run it; it re-measures the shipped files",
   206	                   extra_outputs=["jev.json"] if jev else None)
   207	    return {"out": str(dest), "seconds": round(time.time() - t0, 1), "strings_scanned": scanned, "claims": cl,
   208	            "fidelity": {"behaviours_ok": ev["behaviours_ok"], "behaviours_total": ev["behaviours_total"]},
   209	            "formats": {a: {"output": r["output"], "duration_s": r["duration_s"], "scenes_cached": sum(1 for s in r["scenes"] if s["cached"]),
   210	                            "scenes": len(r["scenes"]), "seconds": r["seconds"]} for a, r in rendered.items()}}
     1	"""Render the scenes of one format, cache them by content hash, join them without re-encoding.
     2	
     3	Every scene is rendered by HyperFrames, then encoded once with one recipe (constant ~9 Mbps, 30 fps, a keyframe every
     4	second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
     5	track. A scene whose hash is unchanged is the very same file, so a revision of one scene leaves every other scene
     6	frame-identical by construction, and `check.py` proves it again from the shipped files with framemd5.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import os
    12	import shutil
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib.atomic import atomic_write_json
    17	from _lib.hashing import sha256_file
    18	from _lib.paths import engine_root
    19	
    20	from . import plan, procs
    21	
    22	HF = "hyperframes@0.9.70"
    23	WORK_REL = "assets/product-work"
    24	FPS = 30
    25	VIDEO_BITRATE = "9000k"
    26	ENCODE_ARGS = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
    27	               "-b:v", VIDEO_BITRATE, "-minrate", VIDEO_BITRATE, "-maxrate", VIDEO_BITRATE, "-bufsize", "18000k",
    28	               "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-bf", "2",
    29	               "-x264-params", "nal-hrd=cbr:force-cfr=1:open-gop=0", "-an", "-movflags", "+faststart"]
    30	
    31	
    32	class RenderError(RuntimeError):
    33	    pass
    34	
    35	
    36	def work_dir() -> Path:
    37	    return engine_root() / WORK_REL
    38	
    39	
    40	def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
    41	    root = engine_root()
    42	    proj = work_dir() / "proj" / aspect / f"{spec['id']}-{h12}"
    43	    if proj.exists():
    44	        shutil.rmtree(proj)
    45	    (proj / "assets").mkdir(parents=True)
    46	    (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
    47	    if spec["kind"] == "hook":
    48	        shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
    49	    (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
    50	    (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    51	        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    52	        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    53	    (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
    54	    return proj
    55	
    56	
    57	def frame_count(path: Path) -> int:
    58	    p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
    59	                   "-of", "csv=p=0", str(path)], timeout=120)
    60	    try:
    61	        return int(p.stdout.strip().split(",")[0])
    62	    except ValueError:
    63	        return -1
    64	
    65	
    66	def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
    67	    """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
    68	    h = plan.scene_hash(spec, aspect, brand)
    69	    seg = work_dir() / "seg" / aspect / f"{spec['id']}-{h[:12]}.mp4"
    70	    want = int(round(float(spec["dur"]) * FPS))
    71	    if seg.is_file() and not force and frame_count(seg) == want:
    72	        return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
    73	    t0 = time.time()
    74	    seg.parent.mkdir(parents=True, exist_ok=True)
    75	    proj = write_project(spec, aspect, h[:12], brand)
    76	    raw = proj / "raw.mp4"
    77	    p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
    78	    if p.returncode or not raw.is_file():
    79	        raise RenderError(f"hyperframes render failed for {aspect}/{spec['id']}: {(p.stdout + p.stderr)[-500:]}")
    80	    tmp = seg.with_suffix(".tmp.mp4")
    81	    e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
    82	    if e.returncode or not tmp.is_file():
    83	        raise RenderError(f"encode failed for {aspect}/{spec['id']}: {e.stderr[-400:]}")
    84	    n = frame_count(tmp)
    85	    if n != want:
    86	        raise RenderError(f"{aspect}/{spec['id']}: {n} frames rendered, {want} expected (duration {spec['dur']} s at {FPS} fps)")
    87	    os.replace(tmp, seg)
    88	    shutil.rmtree(proj, ignore_errors=True)
    89	    return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}
    90	
    91	
    92	def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
    93	    """Stream-copy join (no re-encode), then mux the one audio track (copied, not re-encoded)."""
    94	    dest.parent.mkdir(parents=True, exist_ok=True)
    95	    lst = dest.with_suffix(".list.txt")
    96	    lst.write_text("".join(f"file '{s}'\n" for s in segs))
    97	    vid = dest.with_suffix(".video.mp4")
    98	    c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
    99	    if c.returncode:
   100	        raise RenderError("concat failed: " + c.stderr[-300:])
   101	    tmp = dest.with_suffix(".tmp.mp4")
   102	    args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
   103	    if audio is not None:
   104	        args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
   105	    else:
   106	        args += ["-c", "copy"]
   107	    args += ["-movflags", "+faststart", "-metadata", "comment=zs-agent-business product-v1; simplified recreation; internal_rehearsal", str(tmp)]
   108	    m = procs.run(args, timeout=600)
   109	    if m.returncode:
   110	        raise RenderError("mux failed: " + m.stderr[-300:])
   111	    os.replace(tmp, dest)
   112	    lst.unlink(missing_ok=True)
   113	    vid.unlink(missing_ok=True)
   114	    return dest
   115	
   116	
   117	def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False) -> dict:
   118	    t0 = time.time()
   119	    results = [render_scene(s, aspect, brand=brand, force=force) for s in fmt["scenes"]]
   120	    join([r["path"] for r in results], audio, dest)
   121	    t = 0.0
   122	    scenes = []
   123	    for s, r in zip(fmt["scenes"], results):
   124	        scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
   125	                       "segment": r["path"].name, "segment_sha256": sha256_file(r["path"]), "cached": r["cached"]})
   126	        t += float(s["dur"])
   127	    return {"aspect": aspect, "output": dest.name, "output_sha256": sha256_file(dest), "duration_s": round(t, 3),
   128	            "scenes": scenes, "seconds": round(time.time() - t0, 1)}
     1	"""Reviewer note -> v2. One scene kind changes; every other scene stays the identical cached segment.
     2	
     3	A note is a Markdown file with one fenced `json` block listing changes: [{"kind": "approve", "set": {"headline": "...", "ring": "accent"}}].
     4	`kind` selects every scene of that kind in every format (so the 16:9 film and the cuts stay consistent). Only the fields
     5	`headline`, `support`, `kicker`, `ring` may be set. v2 is gated (validate, HG7) and rendered like v1, then compared with v1 frame by frame.
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import re
    11	import time
    12	from pathlib import Path
    13	
    14	from _lib.atomic import atomic_write_json, atomic_write_text
    15	from _lib.paths import engine_root
    16	
    17	from . import build, checks, claims, fidelity, plan, render
    18	
    19	EDITABLE = ("headline", "support", "kicker", "ring")
    20	NOTE_NAME = "reviewer-note.md"
    21	
    22	ACCEPTANCE_NOTE = """# Reviewer note for v1 of the product film
    23	
    24	Status: written by the build agent for the acceptance run, to exercise the revision path. It is not a person's review.
    25	A real note replaces this file (same format) and `engine product revise --note <file>` rebuilds v2 from it.
    26	
    27	Note, as a reviewer would say it: "On the approval scene the line reads like a rule we made up. Say what happens in plain words,
    28	and make the press ring violet like the brand accent instead of blue, so the one action on the screen matches the headline."
    29	
    30	## Changes
    31	
    32	```json
    33	[
    34	  {"kind": "approve",
    35	   "set": {"headline": "Nothing goes out until a *person approves.*", "ring": "accent"}}
    36	]
    37	```
    38	"""
    39	
    40	
    41	class ReviseError(RuntimeError):
    42	    pass
    43	
    44	
    45	def parse_note(text: str) -> list[dict]:
    46	    m = re.search(r"```json\s*(.*?)```", text, re.S)
    47	    if not m:
    48	        raise ReviseError("the note has no ```json block with the changes")
    49	    try:
    50	        changes = json.loads(m.group(1))
    51	    except ValueError as exc:
    52	        raise ReviseError(f"the changes block is not valid JSON: {exc}") from exc
    53	    if not isinstance(changes, list) or not changes:
    54	        raise ReviseError("the changes block must be a non-empty list")
    55	    for c in changes:
    56	        if c.get("kind") not in plan.load_template().KINDS or not isinstance(c.get("set"), dict) or not c["set"]:
    57	            raise ReviseError(f"a change needs a known `kind` and a non-empty `set`: {c!r}")
    58	        bad = sorted(set(c["set"]) - set(EDITABLE))
    59	        if bad:
    60	            raise ReviseError(f"fields {bad} may not be set by a note (allowed: {list(EDITABLE)})")
    61	    return changes
    62	
    63	
    64	def apply(doc: dict, changes: list[dict]) -> tuple[dict, list[str]]:
    65	    """A deep copy of `doc` with the changes applied, and the ids of the scenes that changed."""
    66	    new = json.loads(json.dumps(doc))
    67	    new["version"] = "v2"
    68	    touched: list[str] = []
    69	    for c in changes:
    70	        for fmt in new["formats"].values():
    71	            for s in fmt["scenes"]:
    72	                if s["kind"] == c["kind"]:
    73	                    if any(s.get(k) != v for k, v in c["set"].items()):
    74	                        s.update(c["set"])
    75	                        if s["id"] not in touched:
    76	                            touched.append(s["id"])
    77	    if not touched:
    78	        raise ReviseError("the note changes nothing: no scene differs after applying it")
    79	    return new, touched
    80	
    81	
    82	def load_v1(dest: Path) -> dict:
    83	    p = dest / "scenes.json"
    84	    if not p.is_file():
    85	        raise ReviseError("v1 does not exist: run `engine product build` first")
    86	    d = json.loads(p.read_text())
    87	    for fmt in d["formats"].values():
    88	        fmt.pop("render", None)
    89	        fmt.pop("timeline", None)
    90	    return d
    91	
    92	
    93	def run(note: str | Path | None = None, *, force: bool = False) -> dict:
    94	    t0 = time.time()
    95	    root = engine_root()
    96	    v1dir = root / plan.OUT_REL
    97	    v2dir = v1dir / "v2"
    98	    v2dir.mkdir(parents=True, exist_ok=True)
    99	    note_path = Path(note).expanduser() if note else v2dir / NOTE_NAME
   100	    if note and note_path.resolve() != (v2dir / NOTE_NAME).resolve():
   101	        atomic_write_text(v2dir / NOTE_NAME, note_path.read_text())
   102	    elif not note_path.is_file():
   103	        atomic_write_text(note_path, ACCEPTANCE_NOTE)
   104	    changes = parse_note((v2dir / NOTE_NAME).read_text())
   105	    v1doc = load_v1(v1dir)
   106	    v1full = json.loads((v1dir / "scenes.json").read_text())
   107	    doc2, touched = apply(v1doc, changes)
   108	    scanned = build.gate(doc2)
   109	    rendered = build.render_set(doc2, v2dir, force=force)
   110	    flags = plan.flags_of(plan.load_brand())
   111	    rec = build.scenes_record(doc2, rendered, version="v2", extra={
   112	        "parent": {"version": "v1", "scenes_sha256": __import__("hashlib").sha256((v1dir / "scenes.json").read_bytes()).hexdigest()},
   113	        "changed_scenes": touched, "note": NOTE_NAME,
   114	        "flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
   115	    atomic_write_json(v2dir / "scenes.json", rec)
   116	    identity = {}
   117	    for aspect in doc2["formats"]:
   118	        t1, t2 = v1full["formats"][aspect]["timeline"], rendered[aspect]["scenes"]
   119	        rep = checks.identity_report(v1dir / build.OUT_NAMES[aspect], v2dir / build.OUT_NAMES[aspect], t1, t2)
   120	        identity[aspect] = {"report": rep, "changed": [s for s in touched if s in {x["id"] for x in t2}]}
   121	    atomic_write_json(v2dir / "identity.json", {
   122	        "schema": "product-identity-1", "method": "ffmpeg framemd5 of the decoded video frames of each scene interval, v1 against v2",
   123	        "changed_scenes": touched, "formats": identity})
   124	    diff = diff_text(v1doc, doc2, touched, identity)
   125	    atomic_write_text(v2dir / "diff.md", diff)
   126	    ev = fidelity.evaluate(root)
   127	    hg7_findings, n = plan.scan_scenes(doc2)
   128	    cl = claims.write_md(v2dir / "claims.md", doc2, ev, hg7_findings, n,
   129	                         tick=(json.loads((v1dir / "claims-tick.json").read_text()) if (v1dir / "claims-tick.json").is_file() else None))
   130	    build.write_human(v2dir, "internal_rehearsal")
   131	    build.write_manifest(v2dir, rendered, version="v2", doc=doc2, qc_note="run `engine product check`; it compares v2 with v1 frame by frame",
   132	                         extra_outputs=["identity.json", "diff.md", NOTE_NAME])
   133	    return {"out": str(v2dir), "changed_scenes": touched, "strings_scanned": scanned, "seconds": round(time.time() - t0, 1),
   134	            "identity": {a: [{"id": r["id"], "identical": r["identical"], "frames": r["frames"]} for r in v["report"]["scenes"]] for a, v in identity.items()},
   135	            "claims": cl}
   136	
   137	
   138	def diff_text(d1: dict, d2: dict, touched: list[str], identity: dict) -> str:
   139	    L = ["# v1 to v2: what changed", "", "Only the scenes below changed. Every other scene is the same encoded segment, so its frames are identical "
   140	         "(`identity.json` holds the per-scene frame hashes proof).", ""]
   141	    for aspect in d1["formats"]:
   142	        a = {s["id"]: s for s in d1["formats"][aspect]["scenes"]}
   143	        b = {s["id"]: s for s in d2["formats"][aspect]["scenes"]}
   144	        for sid in b:
   145	            if a[sid] != b[sid]:
   146	                L.append(f"## {aspect} / {sid}")
   147	                for k in sorted(set(a[sid]) | set(b[sid])):
   148	                    if a[sid].get(k) != b[sid].get(k):
   149	                        L.append(f"- {k}: `{a[sid].get(k)}` -> `{b[sid].get(k)}`")
   150	                L.append("")
   151	        rep = identity[aspect]["report"]["scenes"]
   152	        same = [r["id"] for r in rep if r["identical"]]
   153	        L.append(f"{aspect}: frame-identical scenes ({len(same)} of {len(rep)}): {', '.join(same)}")
   154	        L.append("")
   155	    return "\n".join(L)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/qc.py && nl -ba 03-pipelines/product/fidelity.py && nl -ba 03-pipelines/product/claims.py && nl -ba 03-pipelines/product/jevcheck.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""`engine product check`: measure the shipped files and the records, one verdict per rubric id.
     2	
     3	E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
     4	E2 claims: every claim has proof and HG7 is clean; the human tick is reported as pending until a person gives it.
     5	E3 fidelity: every behaviour found in a capture, at least three states, Jev found every pair consistent on THIS film.
     6	E4 b-roll: the hook clip is broll-01 with its job id in the manifest and no credits were spent here.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import time
    12	from pathlib import Path
    13	
    14	from _lib.hashing import sha256_file
    15	from _lib.paths import engine_root
    16	
    17	from . import build, checks, fidelity, plan, render
    18	from .checks import chk
    19	
    20	WORK_REL = render.WORK_REL + "/qc"
    21	
    22	
    23	def _film_checks(aspect: str, video: Path, proxy: Path | None, scenes: list[dict], work: Path, tag: str = "") -> list[dict]:
    24	    out = []
    25	    info = checks.probe(video)
    26	    pinfo = checks.probe(proxy) if proxy and proxy.is_file() else None
    27	    out += checks.container_checks(aspect, info, proxy=pinfo, proxy_size=proxy.stat().st_size if pinfo else None)
    28	    out += checks.loudness_checks(aspect, checks.measure_loudness(video))
    29	    out.append(checks.label_check(aspect, video, scenes, work))
    30	    for c in out:
    31	        c["id"] = tag + c["id"]
    32	    return out
    33	
    34	
    35	def _timeline(doc_path: Path, aspect: str) -> list[dict]:
    36	    d = json.loads(doc_path.read_text())
    37	    fmt = d["formats"][aspect]
    38	    return [{**s, **t} for s, t in zip(fmt["scenes"], fmt["timeline"])]
    39	
    40	
    41	def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None) -> dict:
    42	    t0 = time.time()
    43	    root = root or engine_root()
    44	    out = root / plan.OUT_REL
    45	    work = root / WORK_REL
    46	    work.mkdir(parents=True, exist_ok=True)
    47	    allc: list[dict] = []
    48	    pending: list[dict] = []
    49	    sj = out / "scenes.json"
    50	    if not sj.is_file():
    51	        allc.append(chk("build.exists", "E1", "scenes.json exists (run `engine product build`)", False))
    52	        return {"ok": False, **checks.summarize(allc), "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
    53	    for aspect in build.OUT_NAMES:
    54	        v = out / build.OUT_NAMES[aspect]
    55	        if not v.is_file():
    56	            allc.append(chk(f"{aspect}.exists", "E1", f"{build.OUT_NAMES[aspect]} exists", False))
    57	            continue
    58	        scenes = _timeline(sj, aspect)
    59	        allc += _film_checks(aspect, v, out / build.PROXY_NAMES[aspect], scenes, work / aspect)
    60	        allc.append(checks.safe_zone_check(aspect, v, scenes))
    61	        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
    62	        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
    63	                        f"{len(f)} findings in {n} frames", "0 findings", "; ".join(f[:2])))
    64	        recorded = json.loads(sj.read_text())["formats"][aspect]["render"]["output_sha256"]
    65	        allc.append(chk(f"{aspect}.record", "E1", "scenes.json records this file's hash", sha256_file(v) == recorded, sha256_file(v)[:12], recorded[:12]))
    66	    # v2
    67	    v2 = out / "v2"
    68	    if (v2 / "scenes.json").is_file() and (v2 / "identity.json").is_file():
    69	        ident = json.loads((v2 / "identity.json").read_text())
    70	        for aspect in build.OUT_NAMES:
    71	            v2v = v2 / build.OUT_NAMES[aspect]
    72	            s1, s2 = _timeline(sj, aspect), _timeline(v2 / "scenes.json", aspect)
    73	            allc += _film_checks(aspect, v2v, v2 / build.PROXY_NAMES[aspect], s2, work / "v2" / aspect, tag="v2.")
    74	            rep = checks.identity_report(out / build.OUT_NAMES[aspect], v2v, s1, s2)   # recomputed from the shipped files
    75	            allc += checks.identity_checks("v2." + aspect, rep, ident["changed_scenes"])
    76	    else:
    77	        allc.append(chk("v2.exists", "E1", "v2/ exists (run `engine product revise`)", False))
    78	    # planted name and price
    79	    if not skip_planted:
    80	        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
    81	    # E3 fidelity
    82	    ev = fidelity.evaluate(root)
    83	    states = [s for s in ev["states"] if "behaviours" in s]
    84	    allc.append(chk("fidelity.behaviours", "E3", "every behaviour is found in its capture (DOM text or product source)", ev["behaviours_ok"] == ev["behaviours_total"] and ev["behaviours_total"] > 0,
    85	                    f"{ev['behaviours_ok']} of {ev['behaviours_total']}", "all"))
    86	    allc.append(chk("fidelity.states", "E3", "at least three product states, each with a capture, build ID and action receipt",
    87	                    len(states) >= 3 and all(s["files_match_receipt"] and s.get("receipt") and ev["build"].get("next_build_id") for s in states), f"{len(states)} states, build {ev['build'].get('next_build_id')}", ">= 3"))
    88	    fmd = out / "fidelity.md"
    89	    allc.append(chk("fidelity.md", "E3", "fidelity.md exists and names every state, the build ID and each receipt",
    90	                    fmd.is_file() and all(s["state"] in fmd.read_text() and s["receipt"] in fmd.read_text() for s in states) and str(ev["build"].get("next_build_id")) in fmd.read_text()))
    91	    if jev:
    92	        jp = out / "jev.json"
    93	        j = json.loads(jp.read_text()) if jp.is_file() else {}
    94	        fresh = j.get("film_sha256") == sha256_file(out / build.OUT_NAMES["16x9"]) if j else False
    95	        allc.append(chk("fidelity.jev", "E3", "Jev found every capture/frame pair consistent, on the shipped film", bool(j.get("passed")) and fresh,
    96	                        f"{j.get('consistent')} of {j.get('total')} pairs, film hash {'current' if fresh else 'STALE or missing'}", "all pairs"))
    97	    # E2 claims (machine half) and the human tick
    98	    cmd = out / "claims.md"
    99	    text = cmd.read_text() if cmd.is_file() else ""
   100	    allc.append(chk("claims.table", "E2", "claims.md maps every on-screen line to a claim and proof; every proof's evidence is ok", cmd.is_file() and "| NO |" not in text and "evidence ok" in text, f"{text.count('| C0')} claim rows"))
   101	    ticked = "- [x]" in text
   102	    if not ticked:
   103	        pending.append({"id": "claims.tick", "rubric": "E2", "what": "A person ticks claims.md (reviewed by, date). Open until a person does it."})
   104	    # E4 b-roll
   105	    m = json.loads((out / "manifest.json").read_text()) if (out / "manifest.json").is_file() else {}
   106	    hf = m.get("higgsfield") or []
   107	    allc.append(chk("broll.job", "E4", "the hook uses broll-01; its Higgsfield job id is in the manifest; no new credits spent",
   108	                    any(j.get("job_id") == build.BROLL_JOB for j in hf) and any(i.get("asset_id") == build.BROLL_ASSET_ID for i in m.get("inputs", [])) and len(hf) == 1,
   109	                    f"{len(hf)} job, asset {build.BROLL_ASSET_ID}", "1 job, reused"))
   110	    res = checks.summarize(allc)
   111	    return {**res, "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
   112	
   113	
   114	def render_text(res: dict) -> str:
   115	    L = []
   116	    by = {}
   117	    for c in res["checks"]:
   118	        by.setdefault(c["rubric"], []).append(c)
   119	    for rub in sorted(by):
   120	        L.append(f"[{rub}]")
   121	        for c in by[rub]:
   122	            L.append(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['id']:<26} {c['name']}  ({c['value']})" + (f"  <- {c['detail']}" if c["detail"] and not c["pass"] else ""))
   123	    for p in res.get("pending_human", []):
   124	        L.append(f"  HUMAN {p['id']:<25} {p['what']}")
   125	    L.append(f"{'OK' if res['ok'] else 'FAILED'}: {res['passed']} of {res['total']} checks pass" + (f"; failed: {', '.join(res['failed'])}" if res["failed"] else "")
   126	             + f"; {len(res.get('pending_human', []))} human item(s) open ({res['seconds']} s)")
   127	    return "\n".join(L)
     1	"""Fidelity: every behaviour the film draws, mapped to a real capture, its build ID and the receipt of the action that
     2	produced it. A behaviour passes when each of its strings is found in the captured DOM text (or, for a toast that the
     3	DOM snapshot cannot hold, in the product's own spec file at the recorded git head). Nothing is claimed that a capture
     4	does not hold. What the recreation leaves out is written down as the "simplified" list, per state.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	from pathlib import Path
    11	
    12	from _lib.hashing import sha256_file
    13	from _lib.paths import engine_root
    14	
    15	from . import capture, plan
    16	
    17	DASH = capture.DASH_REPO
    18	E2E = "e2e/inbox-home.spec.ts"
    19	
    20	# scene kind -> (capture state, behaviours). A behaviour: (id, statement, dom strings that must appear in the capture)
    21	# or, with source=(file, string), a string that must appear in the product source instead (transient toasts).
    22	BEHAVIOURS: dict[str, dict] = {
    23	    "inbox": {"state": "inbox-list", "behaviours": [
    24	        ("B01", "Every request sits in one conversation list, one thread per customer", ["Conversations", "Linnea Castellanos", "Teo Lindqvist", "Noor Haddad"]),
    25	        ("B02", "Each row carries status chips: who needs a reply, what is a draft", ["Needs reply", "Needs review", "Website visitor", "1 draft"]),
    26	        ("B03", "The page says what the inbox is", ["Website requests and your replies, one thread per customer."])]},
    27	    "thread": {"state": "thread-open", "behaviours": [
    28	        ("B04", "The thread opens on the customer's own request, with their email", ["Linnea Castellanos", "linnea.castellanos@example.com", "Website request", "Looking at sapphire halos."]),
    29	        ("B05", "The request carries the booked showroom visit", ["BOOKED SHOWROOM FOR", "Fri, Nov 20, 3:00 PM"]),
    30	        ("B06", "A reply box and a Save draft action wait below the request", ["Save draft", "Saved as a draft first. You approve it before it is queued to send."])]},
    31	    "draft": {"state": "draft-saved", "behaviours": [
    32	        ("B07", "The saved reply shows as a draft, with who drafted it", ["Draft", "Hi Linnea, we have three sapphire halos set aside for your visit this week.", "Drafted by mara@haldenrowe.example"]),
    33	        ("B08", "Approving is a separate action and the screen says it queues delivery", ["Approving queues it for delivery by email.", "Discard", "Approve and queue"]),
    34	        ("B09", "Saving shows a notice (transient; held by the product's own spec)", [], (E2E, "Draft saved. Approve it to queue it for delivery."))]},
    35	    "approve": {"state": "approved-queued", "behaviours": [
    36	        ("B10", "After the owner approves, the reply is marked Approved and queued", ["Approved and queued", "Approved by mara@haldenrowe.example"]),
    37	        ("B11", "The Approve action is no longer offered once it is queued", ["Approved and queued"]),
    38	        ("B12", "Approving shows a notice (transient; held by the product's own spec)", [], (E2E, "Approved. The reply is queued for delivery."))]},
    39	    "agents": {"state": "agents", "behaviours": [
    40	        ("B13", "Helpers are listed with what each one does", ["Inquiry follow-up", "Looks for website booking requests nobody has answered and drafts a follow-up email."]),
    41	        ("B14", "The page says nothing the helpers write reaches a customer until an owner approves it", ["Nothing they write reaches a customer until an owner approves it."])]},
    42	    "phone": {"state": "phone-inbox", "behaviours": [
    43	        ("B15", "The same inbox renders at phone width (390x844)", ["Inbox", "Linnea Castellanos", "Needs reply"])]},
    44	}
    45	
    46	SIMPLIFIED = {
    47	    "inbox": "Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.",
    48	    "thread": "Subject line, attachment controls and the thread header toolbar are not drawn. The reply is typed in by animation, not by a live field.",
    49	    "draft": "The full request bubble is kept at 16:9; the 9:16 and 1:1 cuts drop it to give the actions room. Subject field and sidebar are not drawn.",
    50	    "approve": "The cursor path and press ring are animated, not recorded. The cut drops the request bubble as in the draft scene.",
    51	    "agents": "Only the first helper is drawn in full; the run history and the other helper cards are left out.",
    52	    "phone": "A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.",
    53	}
    54	
    55	
    56	def _norm(s: str) -> str:
    57	    return re.sub(r"\s+", " ", s.replace("’", "'")).strip().lower()
    58	
    59	
    60	def load_receipts(root: Path | None = None) -> dict:
    61	    root = root or engine_root()
    62	    return json.loads((root / capture.CAPTURE_REL / "receipts.json").read_text())
    63	
    64	
    65	def source_has(rel: str, needle: str) -> bool:
    66	    p = DASH / rel
    67	    return p.is_file() and needle in p.read_text(errors="replace")
    68	
    69	
    70	def evaluate(root: Path | None = None) -> dict:
    71	    """Programmatic half of fidelity: does each behaviour's text exist in its capture. Returns the full table."""
    72	    root = root or engine_root()
    73	    rec = load_receipts(root)
    74	    by_state = {r["state"]: r for r in rec["receipts"]}
    75	    out = {"build": rec["build"], "source": rec.get("source"), "states": [], "behaviours_total": 0, "behaviours_ok": 0}
    76	    for kind, spec in BEHAVIOURS.items():
    77	        r = by_state.get(spec["state"])
    78	        if r is None:
    79	            out["states"].append({"kind": kind, "state": spec["state"], "problem": "no receipt for this state"})
    80	            continue
    81	        dom = (root / capture.CAPTURE_REL / r["dom_text"]).read_text(errors="replace")
    82	        dom_ok = sha256_file(root / capture.CAPTURE_REL / r["dom_text"]) == r["dom_sha256"]
    83	        shot = root / capture.CAPTURE_REL / r["screenshot"]
    84	        shot_ok = shot.is_file() and sha256_file(shot) == r["screenshot_sha256"]
    85	        nd = _norm(dom)
    86	        rows = []
    87	        for b in spec["behaviours"]:
    88	            bid, stmt, strings = b[0], b[1], b[2]
    89	            src = b[3] if len(b) > 3 else None
    90	            missing = [x for x in strings if _norm(x) not in nd]
    91	            via = "dom"
    92	            if src:
    93	                via = "source"
    94	                if not source_has(*src):
    95	                    missing.append(f"{src[0]}: {src[1]}")
    96	            ok = not missing and dom_ok and shot_ok and bool(r.get("observed_ok"))
    97	            rows.append({"id": bid, "statement": stmt, "via": via, "strings": strings or [src[1]], "ok": ok, "missing": missing})
    98	            out["behaviours_total"] += 1
    99	            out["behaviours_ok"] += int(ok)
   100	        out["states"].append({"kind": kind, "state": spec["state"], "receipt": r["receipt_id"], "action": r["action"], "at": r["at"], "url": r["url"],
   101	                              "viewport": r["viewport"], "screenshot": r["screenshot"], "screenshot_sha256": r["screenshot_sha256"],
   102	                              "dom_text": r["dom_text"], "dom_sha256": r["dom_sha256"], "files_match_receipt": dom_ok and shot_ok,
   103	                              "behaviours": rows, "simplified": SIMPLIFIED[kind]})
   104	    return out
   105	
   106	
   107	def pair_frame_time(spec: dict) -> float:
   108	    """The moment of a scene where its end state is fully on screen (before the exit fade)."""
   109	    return round(max(float(spec["dur"]) - 0.9, float(spec["dur"]) * 0.7), 3)
   110	
   111	
   112	def write_md(path: Path, ev: dict, scenes_doc: dict, jev: dict | None, *, rel_out: str) -> None:
   113	    b = ev["build"]
   114	    L = ["# Fidelity: what the film draws and what it came from", "",
   115	         "Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. "
   116	         "This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.", "",
   117	         "## Source of the captures", "",
   118	         f"- Source: `{(ev.get('source') or {}).get('label', 'internal_rehearsal')}`, {(ev.get('source') or {}).get('note', 'pilot build, invented business')}",
   119	         f"- Build ID: `{b.get('next_build_id')}` (Next.js build of `{b.get('repo')}`), git head `{b.get('git_head')}`",
   120	         f"- Data: {b.get('adapter')}. The business, owner and customer are invented.",
   121	         "- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.", "",
   122	         f"Behaviours checked against captured text: **{ev['behaviours_ok']} of {ev['behaviours_total']}** ok.", ""]
   123	    for st in ev["states"]:
   124	        if "problem" in st:
   125	            L += [f"## {st['kind']}: {st['problem']}", ""]
   126	            continue
   127	        scene_ids = [s["id"] for s in scenes_doc["formats"]["16x9"]["scenes"] if s["kind"] == st["kind"]]
   128	        L += [f"## State `{st['state']}` (scene {', '.join(scene_ids)})", "",
   129	              f"- Receipt `{st['receipt']}`: {st['action']} at {st['at']}, {st['url']}, viewport {st['viewport']}",
   130	              f"- Build ID `{b.get('next_build_id')}`; screenshot `{rel_out}/capture/{st['screenshot']}` (sha256 `{st['screenshot_sha256'][:16]}`); DOM text `{rel_out}/capture/{st['dom_text']}` (sha256 `{st['dom_sha256'][:16]}`)",
   131	              f"- Captured files match the receipt hashes: {'yes' if st['files_match_receipt'] else 'NO'}", "",
   132	              "| id | behaviour | evidence | result |", "|---|---|---|---|"]
   133	        for bh in st["behaviours"]:
   134	            L.append(f"| {bh['id']} | {bh['statement']} | {bh['via']}: " + "; ".join(f"`{x}`" for x in bh["strings"][:3]) + f" | {'ok' if bh['ok'] else 'MISSING: ' + ', '.join(bh['missing'])} |")
   135	        L += ["", f"Simplified: {st['simplified']}", ""]
   136	    if jev:
   137	        L += ["## Jev check: capture against rendered frame", "",
   138	              "Each pair is the real screenshot and the frame of the 16:9 film where the scene's end state is on screen. Jev picks which description matches "
   139	              "both, among near-miss descriptions of other states. Pairs are consistent when Jev's top choice is the true state for both images.", "",
   140	              "| scene | state | capture says | film says | consistent |", "|---|---|---|---|---|"]
   141	        for p in jev.get("pairs", []):
   142	            L.append(f"| {p['scene']} | {p['state']} | {p['capture_pick']} ({p['capture_prob']:.2f}) | {p['film_pick']} ({p['film_prob']:.2f}) | {'yes' if p['consistent'] else 'NO'} |")
   143	        L += ["", f"Pairs consistent: **{jev['consistent']} of {jev['total']}**. Raw answers: `{rel_out}/jev.json`.", ""]
   144	    else:
   145	        L += ["## Jev check", "", "Not run yet: `engine product jev`.", ""]
   146	    L += ["## Not recreated", "",
   147	          "The film draws no state that has no capture. It does not show the calendar, customer records, the site editor, billing or any helper run, "
   148	          "and it says nothing about them. The label `SIMPLIFIED RECREATION` stays on screen in every scene.", ""]
   149	    path.write_text("\n".join(L))
     1	"""claims.md: every line of words on screen, the scene it is in, the claim it makes and the proof it rests on.
     2	
     3	Rules come from 05-brand/claims.md. The machine half (banned phrases, price patterns, withheld name) is the HG7 scan in
     4	`plan.scan_scenes` and runs over the same strings. The human half is the tick: a person reads this table and signs it.
     5	The tick is never filled by an agent; `engine product check` reports it as open (rubric E2).
     6	"""
     7	from __future__ import annotations
     8	
     9	from pathlib import Path
    10	
    11	from . import plan
    12	
    13	CLAIMS = {
    14	    "C01": ("A person decides what goes to a customer.", "Owner approval gate in the product", ["B08", "B10", "B14"], "claims.md: 'An agent did X without being asked' is not made; the line says a person decides."),
    15	    "C02": ("Website requests and replies sit in one thread per customer.", "Inbox list shows one conversation per customer", ["B01", "B03"], "capture R02, DOM text 'Website requests and your replies, one thread per customer.'"),
    16	    "C03": ("The thread shows the request and the booked showroom visit.", "Thread view shows request and booking", ["B04", "B05"], "capture R03"),
    17	    "C04": ("A reply is saved as a draft first; approving queues it for delivery by email.", "Draft state, Approve is separate", ["B07", "B08", "B09"], "capture R04 and the product's e2e spec"),
    18	    "C05": ("Nothing sends until a person says yes: one tap on Approve and queue queues the reply.", "Approve and queue action", ["B10", "B11", "B12"], "capture R05 and the product's e2e spec. Queued is not sent: the film says queued."),
    19	    "C06": ("Helpers draft; nothing they write reaches a customer until an owner approves it.", "Agents page statement", ["B13", "B14"], "capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.'"),
    20	    "C07": ("The same threads show on a phone-width screen.", "Responsive layout at 390x844", ["B15"], "capture R07"),
    21	    "C08": ("The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet.", "Label and withheld state", [], "claims.md rules 3 and 6; the label chip is on every frame"),
    22	}
    23	
    24	RULE_NOTES = [
    25	    ("1", "Agents never publish", "The film is a file. Nothing is posted by this pipeline."),
    26	    ("2", "No result promises", "No revenue, ranking, time or growth wording. HG7 scan clean."),
    27	    ("3", "No prices until approved", "`price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING."),
    28	    ("5", "No tester material", "Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter."),
    29	    ("6", "No product name until picked", "`name_approved` is false. The close scene shows NAME PENDING."),
    30	    ("7", "No AI avatars or people", "No person appears in any frame. broll-01 is a product shot with no person."),
    31	    ("8", "Blur sensitive material", "Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`."),
    32	    ("9", "Nothing staged", "The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`."),
    33	]
    34	
    35	
    36	def lines_of(doc: dict) -> list[dict]:
    37	    rows, seen = [], set()
    38	    for aspect, fmt in doc["formats"].items():
    39	        for s in fmt["scenes"]:
    40	            for field in ("headline", "support"):
    41	                txt = s[field].replace("*", "")
    42	                key = (txt, s["kind"])
    43	                if key in seen:
    44	                    continue
    45	                seen.add(key)
    46	                rows.append({"scene": s["id"], "aspect": aspect, "field": field, "text": txt, "claims": s.get("claims", [])})
    47	    return rows
    48	
    49	
    50	def write_md(path: Path, doc: dict, ev: dict, hg7_findings: list[str], scanned: int, *, tick: dict | None = None) -> dict:
    51	    beh_ok = {b["id"]: b["ok"] for st in ev["states"] if "behaviours" in st for b in st["behaviours"]}
    52	    L = ["# Claims: every on-screen line, and what proves it", "",
    53	         "Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and ticks the box at the end. "
    54	         "An agent does not tick it.", "",
    55	         "## Claims and proofs", "", "| id | claim | rests on | behaviours | proof | evidence ok |", "|---|---|---|---|---|---|"]
    56	    for cid, (text, rests, bids, proof) in CLAIMS.items():
    57	        ok = all(beh_ok.get(b, False) for b in bids) if bids else True
    58	        L.append(f"| {cid} | {text} | {rests} | {', '.join(bids) or 'none'} | {proof} | {'yes' if ok else 'NO'} |")
    59	    L += ["", "## Every line of words on screen", "", "| scene | format | where | line | claim ids |", "|---|---|---|---|---|"]
    60	    for r in lines_of(doc):
    61	        L.append(f"| {r['scene']} | {r['aspect']} | {r['field']} | {r['text']} | {', '.join(r['claims'])} |")
    62	    L += ["", "Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. "
    63	          "Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.", "",
    64	          "## The nine rules, checked", "", "| rule | what it says | how this film meets it |", "|---|---|---|"]
    65	    for n, what, how in RULE_NOTES:
    66	        L.append(f"| {n} | {what} | {how} |")
    67	    L += ["| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |", ""]
    68	    L += ["## Machine gate (HG7)", "",
    69	          f"- Strings scanned from the plans of all three formats: {scanned}",
    70	          f"- Findings: {len(hg7_findings)}" + ("" if not hg7_findings else " : " + "; ".join(hg7_findings[:5])),
    71	          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
    72	    t = tick or {}
    73	    L += ["## Human tick (E2)", "",
    74	          "Open. A person must read the table above against the film and fill this in. Until then the film is not cleared to post.", "",
    75	          f"- [{'x' if t.get('ticked') else ' '}] Claims reviewed against the footage by: {t.get('by', '________________')}  date: {t.get('date', '__________')}", ""]
    76	    path.write_text("\n".join(L))
    77	    return {"claims": len(CLAIMS), "lines": len(lines_of(doc)), "tick_open": not t.get("ticked")}
     1	"""engine product jev: Jev judges whether each rendered scene shows the same product state as its real capture.
     2	
     3	For each capture state, Jev gets the real screenshot and, separately, the frame of the 16:9 film where that scene's end
     4	state is on screen. Each time it picks which of six descriptions (one per state, all of them plausible for this product)
     5	matches the image. A pair is consistent when Jev's top choice is the true state for BOTH images, with a clear margin.
     6	The film's six picks must also differ from each other, so the check cannot pass by picking one answer every time.
     7	Jev cannot write text; the descriptions are ours, the choice is Jev's.
     8	"""
     9	from __future__ import annotations
    10	
    11	import json
    12	import time
    13	from pathlib import Path
    14	
    15	from _lib import runlog
    16	from _lib.atomic import atomic_write_json
    17	from _lib.hashing import sha256_file
    18	from _lib.paths import engine_root
    19	
    20	from stills import jevlib
    21	
    22	from . import capture, checks, fidelity, plan
    23	
    24	MIN_PROB = 0.5
    25	JEV_RESIZE = {"wide": (1440, 810), "shot": (1440, 900), "phone": (720, 1558)}
    26	
    27	DESCRIPTIONS = {
    28	    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    29	    "thread-open": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it.",
    30	    "draft-saved": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    31	    "approved-queued": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    32	    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    33	    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
    34	}
    35	
    36	
    37	class JevCheckError(RuntimeError):
    38	    pass
    39	
    40	
    41	def question(key: str, options: dict[str, str]) -> dict:
    42	    return {"type": "choice",
    43	            "instructions": ("The image in state key %s shows one screen of a small business's customer inbox product (it may be a real screenshot "
    44	                             "or a drawn recreation of one). Which option describes the screen shown? Pick the one whose every detail matches; "
    45	                             "the options describe different screens of the same product." % key),
    46	            "criteria": dict(options)}
    47	
    48	
    49	def frame_for(video: Path, t: float, dest: Path, size: tuple[int, int]) -> Path:
    50	    raw = checks.frame_png(video, t, dest.with_suffix(".raw.png"))
    51	    return jevlib.resize_png(raw, dest, size[0], size[1], flags="area")
    52	
    53	
    54	def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
    55	    from . import build
    56	    root = root or engine_root()
    57	    out = root / plan.OUT_REL
    58	    scenes_doc = json.loads((out / "scenes.json").read_text())
    59	    film = out / build.OUT_NAMES["16x9"]
    60	    if not film.is_file():
    61	        raise JevCheckError("the 16:9 film does not exist: run `engine product build` first")
    62	    receipts = {r["state"]: r for r in fidelity.load_receipts(root)["receipts"]}
    63	    work = out / "jev-frames"
    64	    work.mkdir(exist_ok=True)
    65	    timeline = {t["id"]: t for t in scenes_doc["formats"]["16x9"]["timeline"]}
    66	    pairs, picks = [], {}
    67	    options, true_of = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed="product-jev-v1")
    68	    # one stable label per state, the same options in every question
    69	    labels = {f"opt{n + 1}": d for n, d in enumerate(options.values())}
    70	    label_of = {state: next(k for k, v in labels.items() if v == d) for state, d in DESCRIPTIONS.items()}
    71	    state_of = {v: k for k, v in label_of.items()}
    72	    with runlog.run("product", "jev") as h:
    73	        for spec in scenes_doc["formats"]["16x9"]["scenes"]:
    74	            st = spec.get("capture")
    75	            if not st:
    76	                continue
    77	            r = receipts[st]
    78	            shot = out / capture.CAPTURE_REL.split("/product/", 1)[1] / r["screenshot"]
    79	            t = timeline[spec["id"]]["start"] + fidelity.pair_frame_time(spec)
    80	            film_png = frame_for(film, t, work / f"{spec['id']}-film.png", JEV_RESIZE["wide"])
    81	            shot_png = jevlib.resize_png(shot, work / f"{spec['id']}-capture.png", *(JEV_RESIZE["phone"] if st == "phone-inbox" else JEV_RESIZE["shot"]), flags="area")
    82	            row = {"scene": spec["id"], "state": st, "frame_time_s": round(t, 3), "capture_file": f"jev-frames/{shot_png.name}", "film_file": f"jev-frames/{film_png.name}",
    83	                   "capture_sha256": sha256_file(shot_png), "film_sha256": sha256_file(film_png), "true_option": label_of[st]}
    84	            for who, png in (("capture", shot_png), ("film", film_png)):
    85	                ref = f"{spec['id']}-{who}"
    86	                doc = jevlib.ask({"img": ref}, {"q": question("img", labels)}, {ref: png}, step=f"fidelity-{who}", handle=h, runner=runner)
    87	                ans = doc["answers"]["q"]
    88	                label, prob, probs = jevlib.choice_of(ans, labels)
    89	                bad = jevlib.distribution_problems(probs, labels, label)
    90	                row[f"{who}_pick"] = state_of[label]
    91	                row[f"{who}_prob"] = round(prob, 4)
    92	                row[f"{who}_probabilities"] = {state_of[k]: round(v, 4) for k, v in probs.items()}
    93	                row[f"{who}_ok"] = label == label_of[st] and prob >= MIN_PROB and not bad
    94	                if bad:
    95	                    row[f"{who}_problems"] = bad
    96	            row["consistent"] = row["capture_ok"] and row["film_ok"]
    97	            picks[st] = row["film_pick"]
    98	            pairs.append(row)
    99	    distinct = len(set(picks.values())) == len(picks)
   100	    ok = sum(1 for p in pairs if p["consistent"])
   101	    ev = {"schema": "product-jev-1", "judge": "TypeSafe Jev (jev-latest) via jev-decide", "min_probability": MIN_PROB,
   102	          "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "film": build.OUT_NAMES["16x9"], "film_sha256": sha256_file(film),
   103	          "options": {state: DESCRIPTIONS[state] for state in DESCRIPTIONS}, "pairs": pairs, "distinct_film_picks": distinct,
   104	          "consistent": ok, "total": len(pairs), "passed": ok == len(pairs) and len(pairs) > 0 and distinct,
   105	          "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own."}
   106	    atomic_write_json(out / "jev.json", ev)
   107	    if rebuild:
   108	        build.build()
   109	    return ev

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/footage.py && nl -ba 03-pipelines/product/music.py && nl -ba 03-pipelines/product/cli.py && nl -ba 06-templates/video/product-v1/template.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Path B: put real footage behind the hook, in one command.
     2	
     3	`engine product swap-footage clip.mp4 --kind phone` normalises the clip for each format (cover-crop to the frame size, 30 fps,
     4	the hook's length, no audio, H.264), keeps the files by content under assets/product-work/footage, records them in
     5	07-outputs/acceptance-01/product/footage.json and rebuilds. Only the hook scenes change hash, so every other scene is the
     6	same cached segment. The pattern is the one P06's `daily-v1 swap` uses.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import time
    12	from pathlib import Path
    13	
    14	from _lib.atomic import atomic_write_json
    15	from _lib.hashing import sha256_file
    16	from _lib.paths import engine_root
    17	
    18	from . import checks, plan, procs
    19	
    20	FOOTAGE_REL = plan.FOOTAGE_REL
    21	KINDS = plan.FOOTAGE_KINDS
    22	
    23	
    24	class FootageError(RuntimeError):
    25	    pass
    26	
    27	
    28	def hook_durations(doc: dict) -> dict[str, float]:
    29	    return {a: float(f["scenes"][0]["dur"]) for a, f in doc["formats"].items()}
    30	
    31	
    32	def probe_clip(path: Path) -> dict:
    33	    info = checks.probe(path)
    34	    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    35	    if v is None:
    36	        raise FootageError(f"{path} has no video stream")
    37	    dur = float(info.get("format", {}).get("duration") or v.get("duration") or 0)
    38	    return {"width": v["width"], "height": v["height"], "duration": dur}
    39	
    40	
    41	def normalise(src: Path, aspect: str, dur: float, dest: Path) -> Path:
    42	    w, h = checks.ASPECT_SIZE[aspect]
    43	    dest.parent.mkdir(parents=True, exist_ok=True)
    44	    tmp = dest.with_suffix(".tmp.mp4")
    45	    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-t", f"{dur:g}", "-an",
    46	                   "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p",
    47	                   "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-movflags", "+faststart", "-map_metadata", "-1", str(tmp)], timeout=900)
    48	    if p.returncode:
    49	        raise FootageError(f"ffmpeg could not normalise the clip for {aspect}: {p.stderr[-300:]}")
    50	    tmp.replace(dest)
    51	    return dest
    52	
    53	
    54	def swap(clip: str | Path, *, kind: str = "phone", rebuild: bool = True, root: Path | None = None) -> dict:
    55	    root = root or engine_root()
    56	    clip = Path(clip).expanduser()
    57	    if kind not in KINDS:
    58	        raise FootageError(f"kind must be one of {KINDS}")
    59	    if not clip.is_file():
    60	        raise FootageError(f"{clip} is not a file")
    61	    doc = plan.default_scenes(root)
    62	    need = hook_durations(doc)
    63	    info = probe_clip(clip)
    64	    if info["duration"] + 1e-6 < max(need.values()):
    65	        raise FootageError(f"the clip is {info['duration']:.1f} s; the longest hook needs {max(need.values()):g} s")
    66	    if min(info["width"], info["height"]) < 720:
    67	        raise FootageError(f"the clip is {info['width']}x{info['height']}; the short side must be at least 720 px")
    68	    src_sha = sha256_file(clip)
    69	    files, shas = {}, {}
    70	    for aspect, dur in need.items():
    71	        dest = root / FOOTAGE_REL / f"{aspect}-{src_sha[:12]}.mp4"
    72	        if not dest.is_file():
    73	            normalise(clip, aspect, dur, dest)
    74	        files[aspect] = f"{FOOTAGE_REL}/{dest.name}"
    75	        shas[aspect] = sha256_file(dest)
    76	    state = {"schema": "product-footage-1", "kind": kind, "source_sha256": src_sha, "source_name": clip.name,
    77	             "source_size": f"{info['width']}x{info['height']}", "files": files, "sha256": shas,
    78	             "swapped_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    79	             "note": "Footage of people needs a person's consent and a rights line before any public post (BRIEF rule 6)."}
    80	    atomic_write_json(root / plan.FOOTAGE_STATE_REL, state)
    81	    res = {"footage": state}
    82	    if rebuild:
    83	        from . import build
    84	        res["build"] = build.build()
    85	    return res
    86	
    87	
    88	def clear(root: Path | None = None) -> bool:
    89	    """Go back to the stand-in hook (broll-01)."""
    90	    p = (root or engine_root()) / plan.FOOTAGE_STATE_REL
    91	    if p.is_file():
    92	        p.unlink()
    93	        return True
    94	    return False
     1	"""An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).
     2	
     3	The bed is a slow A-minor pad (detuned sines, long attack) with a soft plucked figure on top. It is the same on every
     4	run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
     5	and encoded once to AAC (.m4a), so the muxer only copies it.
     6	"""
     7	from __future__ import annotations
     8	
     9	import json
    10	import math
    11	import struct
    12	import wave
    13	from pathlib import Path
    14	
    15	from . import procs
    16	
    17	SR = 48000
    18	TARGET_LUFS = -14.0
    19	TARGET_TP = -1.5
    20	# A natural minor: Am9, Fmaj7, Cadd9, Gsus2 -> one chord per bar, 72 bpm, 4 beats a bar.
    21	BPM = 72.0
    22	CHORDS = [  # (root_hz, [intervals in semitones from root])
    23	    (110.00, [0, 7, 12, 15, 19]),   # A  : A E A C E
    24	    (87.31,  [0, 7, 12, 16, 19]),   # F  : F C F A C
    25	    (130.81, [0, 7, 12, 16, 19]),   # C  : C G C E G
    26	    (98.00,  [0, 7, 12, 14, 19]),   # G  : G D G A D
    27	]
    28	PLUCK_PATTERN = [12, 19, 24, 19, 15, 19, 12, 7]   # semitones above the root, one per eighth note
    29	
    30	
    31	def hz(root: float, semis: float) -> float:
    32	    return root * 2 ** (semis / 12.0)
    33	
    34	
    35	def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
    36	    """Return (left, right) float lists of duration_s * SR samples. Deterministic."""
    37	    n = int(round(duration_s * SR))
    38	    left = [0.0] * n
    39	    right = [0.0] * n
    40	    beat = 60.0 / BPM
    41	    bar = 4 * beat
    42	    # pad: each bar a chord, 2.4 s attack and release overlap, two detuned voices per note and channel
    43	    nbars = int(math.ceil(duration_s / bar)) + 1
    44	    for b in range(nbars):
    45	        root, ints = CHORDS[b % len(CHORDS)]
    46	        t0 = b * bar
    47	        length = bar + 2.4
    48	        for k, st in enumerate(ints):
    49	            f = hz(root, st)
    50	            amp = 0.055 if k else 0.08
    51	            for ch, detune in ((left, 0.997), (right, 1.003)):
    52	                _add_voice(ch, t0, length, f * detune, amp, attack=2.4, release=2.4, n=n)
    53	    # pluck figure from bar 2, eighth notes
    54	    step = beat / 2
    55	    steps = int(duration_s / step)
    56	    for i in range(steps):
    57	        t = i * step
    58	        if t < 2 * bar:
    59	            continue
    60	        root, _ = CHORDS[int(t // bar) % len(CHORDS)]
    61	        semis = PLUCK_PATTERN[i % len(PLUCK_PATTERN)]
    62	        accent = 1.0 if i % 8 == 0 else 0.62
    63	        f = hz(root * 2, semis)
    64	        pan = 0.35 + 0.3 * math.sin(i * 0.7)
    65	        for ch, g in ((left, 1.0 - pan), (right, pan)):
    66	            _add_pluck(ch, t, f, 0.05 * accent * g * 1.6, n=n)
    67	    # master fade in and out
    68	    fin, fout = int(1.5 * SR), int(2.5 * SR)
    69	    for ch in (left, right):
    70	        for i in range(min(fin, n)):
    71	            ch[i] *= i / fin
    72	        for i in range(min(fout, n)):
    73	            ch[n - 1 - i] *= i / fout
    74	    return [(left, right)]
    75	
    76	
    77	def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
    78	    i0 = int(t0 * SR)
    79	    cnt = int(length * SR)
    80	    w = 2 * math.pi * f / SR
    81	    a, r = int(attack * SR), int(release * SR)
    82	    for j in range(cnt):
    83	        i = i0 + j
    84	        if i >= n:
    85	            break
    86	        if i < 0:
    87	            continue
    88	        env = 1.0
    89	        if j < a:
    90	            env = 0.5 - 0.5 * math.cos(math.pi * j / a)
    91	        elif j > cnt - r:
    92	            env = 0.5 - 0.5 * math.cos(math.pi * (cnt - j) / r)
    93	        ch[i] += amp * env * (math.sin(w * j) + 0.25 * math.sin(2 * w * j))
    94	
    95	
    96	def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
    97	    i0 = int(t0 * SR)
    98	    cnt = int(1.4 * SR)
    99	    w = 2 * math.pi * f / SR
   100	    for j in range(cnt):
   101	        i = i0 + j
   102	        if i >= n:
   103	            break
   104	        env = math.exp(-j / (0.28 * SR)) * min(1.0, j / (0.004 * SR))
   105	        ch[i] += amp * env * (math.sin(w * j) + 0.3 * math.sin(2 * w * j + 0.5))
   106	
   107	
   108	def write_wav(path: Path, duration_s: float) -> Path:
   109	    (left, right), = synth(duration_s)
   110	    peak = max(max(abs(x) for x in left), max(abs(x) for x in right)) or 1.0
   111	    scale = 0.89 / peak
   112	    frames = bytearray()
   113	    pack = struct.Struct("<hh").pack
   114	    for l, r in zip(left, right):
   115	        frames += pack(int(max(-1.0, min(1.0, l * scale)) * 32767), int(max(-1.0, min(1.0, r * scale)) * 32767))
   116	    path.parent.mkdir(parents=True, exist_ok=True)
   117	    with wave.open(str(path), "wb") as w:
   118	        w.setnchannels(2)
   119	        w.setsampwidth(2)
   120	        w.setframerate(SR)
   121	        w.writeframes(bytes(frames))
   122	    return path
   123	
   124	
   125	def measure(path: Path) -> dict:
   126	    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
   127	    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
   128	                   f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
   129	    txt = p.stderr
   130	    i = txt.rfind("{")
   131	    return json.loads(txt[i:txt.rfind("}") + 1])
   132	
   133	
   134	def normalise_encode(wav: Path, dest: Path) -> dict:
   135	    """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
   136	    m = measure(wav)
   137	    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
   138	           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
   139	    dest.parent.mkdir(parents=True, exist_ok=True)
   140	    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
   141	                   "-ar", "48000", "-ac", "2", str(dest)], timeout=300)
   142	    if p.returncode:
   143	        raise RuntimeError("audio encode failed: " + p.stderr[-300:])
   144	    return {"pass1": m}
   145	
   146	
   147	def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
   148	    """Synthesize, normalise and encode one bed. Returns a record for the manifest."""
   149	    work.mkdir(parents=True, exist_ok=True)
   150	    wav = work / (dest.stem + ".wav")
   151	    write_wav(wav, duration_s)
   152	    info = normalise_encode(wav, dest)
   153	    wav.unlink(missing_ok=True)
   154	    return {"file": dest.name, "duration_s": duration_s, "synth": "stdlib additive, A natural minor, 72 bpm", **info}
     1	"""engine product: the product sales film (Path A: recreated UI from real captures; Path B: speaker footage swap-in)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	
     7	SUMMARY = "product sales film: capture the real build, render 16:9 / 9:16 / 1:1 with a simplified-recreation label, revise, check, swap in phone footage"
     8	
     9	
    10	def _print(obj) -> None:
    11	    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False))
    12	
    13	
    14	def cmd_capture(a) -> int:
    15	    from product import capture
    16	    try:
    17	        _print(capture.run(url=a.url, hyperframes=not a.no_hyperframes))
    18	    except capture.CaptureError as exc:
    19	        print(f"engine product capture: {exc}", file=sys.stderr)
    20	        return 1
    21	    return 0
    22	
    23	
    24	def cmd_build(a) -> int:
    25	    from product import build
    26	    try:
    27	        _print(build.build(force=a.force))
    28	    except (build.BuildRefused, build.render.RenderError) as exc:
    29	        print(f"engine product build: refused: {exc}", file=sys.stderr)
    30	        return 1
    31	    return 0
    32	
    33	
    34	def cmd_jev(a) -> int:
    35	    from product import jevcheck
    36	    try:
    37	        ev = jevcheck.run(rebuild=not a.no_rebuild)
    38	    except jevcheck.JevCheckError as exc:
    39	        print(f"engine product jev: {exc}", file=sys.stderr)
    40	        return 1
    41	    _print({"consistent": ev["consistent"], "total": ev["total"], "passed": ev["passed"],
    42	            "pairs": [{"scene": p["scene"], "state": p["state"], "consistent": p["consistent"]} for p in ev["pairs"]]})
    43	    return 0 if ev["passed"] else 1
    44	
    45	
    46	def cmd_revise(a) -> int:
    47	    from product import revise
    48	    try:
    49	        _print(revise.run(note=a.note, force=a.force))
    50	    except revise.ReviseError as exc:
    51	        print(f"engine product revise: {exc}", file=sys.stderr)
    52	        return 1
    53	    return 0
    54	
    55	
    56	def cmd_swap(a) -> int:
    57	    from product import footage
    58	    try:
    59	        _print(footage.swap(a.clip, kind=a.kind, rebuild=not a.no_rebuild))
    60	    except footage.FootageError as exc:
    61	        print(f"engine product swap-footage: {exc}", file=sys.stderr)
    62	        return 1
    63	    return 0
    64	
    65	
    66	def cmd_check(a) -> int:
    67	    from product import qc
    68	    res = qc.run_check(skip_planted=a.skip_planted, jev=not a.no_jev)
    69	    print(json.dumps(res, indent=2) if a.json else qc.render_text(res))
    70	    return 0 if res["ok"] else 1
    71	
    72	
    73	def register(parser) -> None:
    74	    sub = parser.add_subparsers(dest="pcmd", metavar="<command>")
    75	    p = sub.add_parser("capture", help="drive the real dashboard, screenshot and receipt each state; run `hyperframes capture` on it")
    76	    p.add_argument("--url", default=None, help="the product URL (default: the local pilot build on 127.0.0.1:3231)")
    77	    p.add_argument("--no-hyperframes", action="store_true", help="skip the `hyperframes capture` design extraction")
    78	    p.set_defaults(func=cmd_capture)
    79	    p = sub.add_parser("build", help="gate the plan, render 16:9 / 9:16 / 1:1, write scenes.json, fidelity.md, claims.md, manifest")
    80	    p.add_argument("--force", action="store_true", help="re-render every scene instead of using cached segments")
    81	    p.set_defaults(func=cmd_build)
    82	    p = sub.add_parser("jev", help="Jev judges each capture against the rendered frame of its scene")
    83	    p.add_argument("--no-rebuild", action="store_true", help="do not rewrite fidelity.md and the manifest afterwards")
    84	    p.set_defaults(func=cmd_jev)
    85	    p = sub.add_parser("revise", help="apply a reviewer note to one scene and build v2/; every other scene stays frame-identical")
    86	    p.add_argument("--note", default=None, help="path of the reviewer note (default: v2/reviewer-note.md, written for the acceptance run)")
    87	    p.add_argument("--force", action="store_true")
    88	    p.set_defaults(func=cmd_revise)
    89	    p = sub.add_parser("swap-footage", help="Path B: put real phone footage behind the hook, then rebuild (one command)")
    90	    p.add_argument("clip", help="the footage file")
    91	    p.add_argument("--kind", choices=["phone", "screen_recording", "internal_rehearsal"], default="phone")
    92	    p.add_argument("--no-rebuild", action="store_true")
    93	    p.set_defaults(func=cmd_swap)
    94	    p = sub.add_parser("check", help="container, loudness, label, safe zones, v2 identity, planted-name and planted-price gate, fidelity, Jev")
    95	    p.add_argument("--skip-planted", action="store_true", help="skip the planted-clip render (slower proof)")
    96	    p.add_argument("--no-jev", action="store_true", help="do not require jev.json")
    97	    p.add_argument("--json", action="store_true")
    98	    p.set_defaults(func=cmd_check)
    99	    p.set_defaults(func=cmd_check)
     1	"""product-v1: scene HTML for the product sales film (HyperFrames compositions, one project per scene).
     2	
     3	The UI on screen is a simplified recreation of the real dashboard, drawn with our own tokens (05-brand/brand.json).
     4	Every product state it draws is tied to a capture and an action receipt by `03-pipelines/product/fidelity.py`.
     5	
     6	Pure functions, no clock and no randomness: the same spec, brand and flags give the same bytes, which is what lets
     7	the pipeline cache a scene by hash and keep the unaffected scenes of a revision frame-identical.
     8	"""
     9	from __future__ import annotations
    10	
    11	import html as _html
    12	import json
    13	
    14	VERSION = "product-v1.0.0"
    15	FPS = 30
    16	HF_GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
    17	
    18	ASPECTS = {
    19	    "16x9": {"w": 1920, "h": 1080},
    20	    "9x16": {"w": 1080, "h": 1920},
    21	    "1x1": {"w": 1080, "h": 1080},
    22	}
    23	
    24	LABEL_LINES = ("SIMPLIFIED RECREATION", "PILOT BUILD  /  INVENTED BUSINESS")
    25	
    26	# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
    27	# component fails the build exactly like one in a headline.
    28	UI = {
    29	    "business": "Halden & Rowe Fine Jewelry",
    30	    "owner": "mara@haldenrowe.example",
    31	    "customer": "Linnea Castellanos",
    32	    "customer_email": "linnea.castellanos@example.com",
    33	    "initials": "LC",
    34	    "request_meta": "Website request · Website widget",
    35	    "request": "Looking at sapphire halos.",
    36	    "booked_label": "Booked showroom for",
    37	    "booked": "Fri, Nov 20, 3:00 PM",
    38	    "request_time": "Linnea Castellanos, Wed, Nov 18, 1:30 AM",
    39	    "reply": "Hi Linnea, we have three sapphire halos set aside for your visit this week.",
    40	    "reply_meta": "Message from Halden & Rowe Fine Jewelry",
    41	    "drafted": "Drafted by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    42	    "approved": "Approved by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    43	    "approving": "Approving queues it for delivery by email.",
    44	    "composer_label": "Reply to Linnea Castellanos",
    45	    "composer_hint": "Saved as a draft first. You approve it before it is queued to send.",
    46	    "save_draft": "Save draft",
    47	    "discard": "Discard",
    48	    "approve": "Approve and queue",
    49	    "chip_draft": "Draft",
    50	    "chip_queued": "Approved and queued",
    51	    "chip_reply": "Needs reply",
    52	    "chip_review": "Needs review",
    53	    "chip_one_draft": "1 draft",
    54	    "chip_visitor": "Website visitor",
    55	    "record": "Customer record",
    56	    "toast_draft": "Draft saved. Approve it to queue it for delivery.",
    57	    "toast_approved": "Approved. The reply is queued for delivery.",
    58	    "conversations": "Conversations",
    59	    "rows": [
    60	        ("TL", "Teo Lindqvist", "8 h ago", "No message", ["Website visitor", "Needs review"]),
    61	        ("MO", "M. Okafor", "Yesterday", "Clasp keeps opening.", ["Website visitor", "Needs review"]),
    62	        ("LC", "Linnea Castellanos", "Yesterday", "Looking at sapphire halos.", ["Needs reply"]),
    63	        ("NH", "Noor Haddad", "2 days ago", "Hi Noor, we'd be glad to. We'll lay out hand and machine engraving samples.", ["Needs reply", "1 draft"]),
    64	    ],
    65	    "agent_title": "Inquiry follow-up",
    66	    "agent_on": "On",
    67	    "agent_desc": "Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email.",
    68	    "agent_state": "It can draft now.",
    69	    "agent_note": "Agent drafts wait in the Inbox for an owner's approval. Nothing is sent to a customer without it.",
    70	    "agent_open": "Open the Inbox",
    71	    "agent_stop": "Stop the agent",
    72	    "agent_run": "Run now",
    73	    "agents_page": "Agents",
    74	    "agents_sub": "Helpers that work for you. Nothing they write reaches a customer until an owner approves it.",
    75	    "phone_title": "Inbox",
    76	    "phone_sub": "Website requests and your replies, one thread per customer.",
    77	    "tabs": ["Home", "Inbox", "Calendar", "Customers", "Site", "Agents"],
    78	}
    79	
    80	KINDS = ("hook", "inbox", "thread", "draft", "approve", "agents", "phone", "close")
    81	
    82	
    83	def texts(spec: dict, flags: dict) -> list[tuple[str, str]]:
    84	    """Every string that can reach the screen for one scene, with where it sits (for the HG7 scan)."""
    85	    out: list[tuple[str, str]] = []
    86	    for k in ("kicker", "headline", "support", "end_note"):
    87	        if spec.get(k):
    88	            out.append((f"{spec['id']}:{k}", re_plain(spec[k])))
    89	    for ln in LABEL_LINES:
    90	        out.append((f"{spec['id']}:label", ln))
    91	    for k, v in UI.items():
    92	        if isinstance(v, str):
    93	            out.append((f"ui:{k}", v))
    94	        elif k == "rows":
    95	            for r in v:
    96	                out += [("ui:row", r[1]), ("ui:row", r[3])]
    97	        elif k == "tabs":
    98	            out += [("ui:tab", t) for t in v]
    99	    if spec["kind"] == "close":
   100	        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
   101	    return out
   102	
   103	
   104	def re_plain(s: str) -> str:
   105	    return s.replace("*", "")
   106	
   107	
   108	def name_text(spec: dict, flags: dict) -> str:
   109	    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"
   110	
   111	
   112	def price_text(spec: dict, flags: dict) -> str:
   113	    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"
   114	
   115	
   116	def esc(s: str) -> str:
   117	    return _html.escape(s, quote=True)
   118	
   119	
   120	def em(s: str) -> str:
   121	    """`*word*` becomes the italic accent word (display serif italic)."""
   122	    parts = esc(s).split("*")
   123	    return "".join(f"<i>{p}</i>" if i % 2 else p for i, p in enumerate(parts))
   124	
   125	
   126	def tokens_css(brand: dict) -> str:
   127	    c, t, r = brand["color"], brand["type"], brand["radius"]
   128	    lines = [f"--{k.replace('_', '-')}:{v};" for k, v in c.items()]
   129	    lines += [f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
   130	              f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
   131	              f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
   132	              f'--mono-track:{t["mono"]["tracking_em"]}em;--r-action:{r["action"]}px;--r-card:{r["card"]}px;']
   133	    return ":root{" + "".join(lines) + "}"
   134	
   135	
   136	def font_css() -> str:
   137	    return ('@font-face{font-family:"Lyondisplay App";font-style:normal;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-normal.woff2") format("woff2");font-display:block}'
   138	            '@font-face{font-family:"Lyondisplay App";font-style:italic;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-italic.woff2") format("woff2");font-display:block}'
   139	            '@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;src:url("assets/fonts/Inter.woff2") format("woff2");font-display:block}'
   140	            '@font-face{font-family:"Roboto Mono";font-style:normal;font-weight:100 700;src:url("assets/fonts/RobotoMono.woff2") format("woff2");font-display:block}')
   141	
   142	
   143	COMPONENT_CSS = """
   144	.card{position:absolute;box-sizing:border-box;background:var(--card);border:1px solid var(--rule);border-radius:1.1em;color:var(--heading);font-family:var(--font-body);font-weight:500;line-height:1.3}
   145	.card *{box-sizing:border-box;margin:0;padding:0}
   146	.card .pad{padding:1.05em 1.15em}
   147	.mono{font-family:var(--font-mono);font-weight:500;letter-spacing:var(--mono-track);text-transform:uppercase}
   148	.row{display:flex;align-items:center}
   149	.av{flex:none;width:2.5em;height:2.5em;border-radius:50%;background:var(--edge);border:1px solid var(--rule);display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:1.05em;color:var(--heading)}
   150	.nm{font-weight:700;font-size:.98em;color:var(--heading)}
   151	.sm{font-size:.7em;color:var(--support)}
   152	.chip{display:inline-block;font-family:var(--font-mono);font-size:.55em;letter-spacing:.1em;text-transform:uppercase;padding:.35em .8em;border-radius:99px;border:1px solid var(--rule);color:var(--support);white-space:nowrap}
   153	.chip.a{border-color:color-mix(in srgb,var(--accent) 60%,transparent);color:#c8c4ff;background:color-mix(in srgb,var(--accent) 14%,transparent)}
   154	.chip.b{border-color:color-mix(in srgb,var(--accent-alt) 55%,transparent);color:#9fd4fb;background:color-mix(in srgb,var(--accent-alt) 12%,transparent)}
   155	.bub{background:var(--edge);border:1px solid var(--rule);border-radius:.95em;padding:.8em .95em}
   156	.bub.me{background:color-mix(in srgb,var(--accent) 13%,var(--card));border-color:color-mix(in srgb,var(--accent) 38%,transparent)}
   157	.btn{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-body);font-weight:700;font-size:.78em;padding:.78em 1.2em;border-radius:var(--r-action);border:1px solid var(--rule);color:var(--heading);background:transparent;white-space:nowrap;position:relative}
   158	.btn.p{background:var(--accent);border-color:var(--accent);color:#050505}
   159	.btn.d{border-color:color-mix(in srgb,#ff6b6b 55%,transparent);color:#ffb3b3}
   160	.toast{position:absolute;display:flex;font-family:var(--font-body);align-items:center;gap:.7em;background:#fafafa;color:#050505;font-weight:700;font-size:.72em;line-height:1.25;border-radius:.9em;padding:.8em 1em;box-shadow:0 18px 50px rgba(0,0,0,.55)}
   161	.toast svg{flex:none;width:1.4em;height:1.4em}
   162	.hl{position:absolute;inset:-1px;border:2px solid var(--accent);border-radius:inherit;pointer-events:none;opacity:0}
   163	.cursor{position:absolute;left:50%;top:50%;width:1.7em;height:1.7em;margin:-.15em 0 0 -.15em;z-index:9;filter:drop-shadow(0 2px 6px rgba(0,0,0,.6));opacity:0}
   164	.ring{position:absolute;left:50%;top:50%;width:2.4em;height:2.4em;margin:-1.2em 0 0 -1.2em;border-radius:50%;border:2px solid var(--ringc,var(--accent-alt));opacity:0;pointer-events:none}
   165	"""
   166	
   167	
   168	def ic_check() -> str:
   169	    return '<svg viewBox="0 0 24 24" fill="none" stroke="#050505" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M8 12.5l3 3 5-6"/></svg>'
   170	
   171	
   172	def ic_shield() -> str:
   173	    return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#847dff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>'
   174	
   175	
   176	def ic_cursor() -> str:
   177	    return '<svg viewBox="0 0 24 24"><path d="M4 2l15 9-6.5 1.5L9 19z" fill="#fafafa" stroke="#050505" stroke-width="1.4" stroke-linejoin="round"/></svg>'
   178	
   179	
   180	def chips(items: list[str]) -> str:
   181	    cls = {"Needs reply": "b", "Needs review": "a", "1 draft": "a", "Website visitor": "", "Draft": "", "Approved and queued": "b", "On": "b"}
   182	    return "".join(f'<span class="chip {cls.get(c, "")}">{esc(c)}</span> ' for c in items)
   183	
   184	
   185	def list_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0, *, rows: int = 4, highlight: str | None = None) -> str:
   186	    items = []
   187	    for ini, nm, when, prev, tags in UI["rows"][:rows]:
   188	        hl = ' data-row="hl"' if nm == highlight else ""
   189	        items.append(
   190	            f'<div class="lrow"{hl} style="position:relative;background:var(--edge);border:1px solid var(--rule);border-radius:.9em;padding:.7em .8em;margin-bottom:.55em">'
   191	            f'<div class="row" style="align-items:flex-start;gap:.75em"><div class="av">{ini}</div>'
   192	            f'<div style="flex:1;min-width:0"><div class="row" style="justify-content:space-between"><span class="nm">{esc(nm)}</span><span class="sm">{esc(when)}</span></div>'
   193	            f'<div class="sm" style="margin:.25em 0 .5em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.74em">{esc(prev)}</div>{chips(tags)}</div></div>'
   194	            f'<div class="hl"></div></div>')
   195	    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em">'
   196	            f'<div class="pad"><div class="mono sm" style="font-size:.6em;margin-bottom:.9em;color:var(--support)">{esc(UI["conversations"])}</div>{"".join(items)}</div></div>')
   197	
   198	
   199	def thread_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0, *, state: str = "draft", compact: bool = False) -> str:
   200	    """state: request (composer open, no reply), draft (reply waits for approval), approved (queued)."""
   201	    pad = ".85em 1em" if compact else "1.05em 1.15em"
   202	    head_chips = chips([UI["chip_reply"], UI["chip_one_draft"]] if state == "draft" else ([UI["chip_reply"]] if state == "request" else []))
   203	    reply = ""
   204	    if state in ("draft", "approved"):
   205	        chip_a = f'<span class="chip" data-chip="draft" style="grid-area:1/1;justify-self:end">{esc(UI["chip_draft"])}</span>'
   206	        chip_b = f'<span class="chip b" data-chip="queued" style="grid-area:1/1;opacity:0">{esc(UI["chip_queued"])}</span>'
   207	        reply = (f'<div style="margin:.8em 0 0 2.2em"><div class="bub me"><div class="row" style="justify-content:space-between;margin-bottom:.45em;position:relative;min-height:1.6em">'
   208	                 f'<span class="sm" style="font-size:.62em">{esc(UI["reply_meta"])}</span><span style="display:inline-grid;justify-items:end;flex:none;margin-left:.6em">{chip_a}{chip_b}</span></div>'
   209	                 f'<div style="font-size:.88em;line-height:1.35">{esc(UI["reply"])}</div></div>'
   210	                 f'<div class="sm" style="font-size:.6em;text-align:right;margin-top:.5em;position:relative;min-height:2.6em">'
   211	                 f'<div data-meta="drafted">{esc(UI["drafted"])}</div>'
   212	                 f'<div data-meta="queue-note" style="margin-top:.2em">{esc(UI["approving"])}</div>'
   213	                 f'<div data-meta="approved" style="position:absolute;right:0;top:1.4em;opacity:0">{esc(UI["approved"])}</div></div></div>')
   214	    composer = ""
   215	    if state == "request":
   216	        composer = (f'<div class="bub" style="margin-top:.9em;background:var(--card)"><div class="mono sm" style="font-size:.55em;margin-bottom:.5em">{esc(UI["composer_label"])}</div>'
   217	                    f'<div data-comp="box" style="height:3.2em;border:1px solid var(--rule);border-radius:.6em;background:var(--edge);padding:.6em .8em;font-size:.8em;line-height:1.3"><span data-comp="txt"></span></div>'
   218	                    f'<div class="row" style="justify-content:space-between;margin-top:.7em"><span class="sm" style="font-size:.58em;max-width:58%">{esc(UI["composer_hint"])}</span>'
   219	                    f'<span class="btn p" data-btn="save">{esc(UI["save_draft"])}<i class="ring"></i><span class="cursor" data-cur="save">{ic_cursor()}</span></span></div></div>')
   220	    buttons = ""
   221	    if state in ("draft", "approved"):
   222	        buttons = (f'<div data-buttons class="row" style="justify-content:flex-end;gap:.6em;margin-top:.8em"><span class="btn">{esc(UI["discard"])}</span>'
   223	                   f'<span class="btn p" data-btn="approve">{esc(UI["approve"])}<i class="ring"></i><span class="cursor" data-cur="approve">{ic_cursor()}</span></span></div>')
   224	    request_block = "" if compact else (
   225	        f'<div class="bub" style="margin-top:.7em;max-width:90%"><div class="sm" style="font-size:.6em;margin-bottom:.35em">{esc(UI["request_meta"])}</div>'
   226	        f'<div style="font-size:.9em">{esc(UI["request"])}</div>'
   227	        f'<div class="row" style="margin-top:.6em;gap:.7em;background:var(--card);border:1px solid var(--rule);border-radius:.7em;padding:.5em .7em"><div style="flex:1"><div class="mono sm" style="font-size:.5em">{esc(UI["booked_label"])}</div>'
   228	        f'<div style="color:var(--accent-alt);font-weight:700;font-size:.8em;margin-top:.15em">{esc(UI["booked"])}</div></div></div></div>'
   229	        f'<div class="sm" style="font-size:.58em;margin-top:.35em">{esc(UI["request_time"])}</div>'
   230	    )
   231	    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em"><div style="padding:{pad}">'
   232	            f'<div class="row" style="gap:.8em"><div class="av" style="width:2.7em;height:2.7em">{UI["initials"]}</div><div style="flex:1"><div class="nm" style="font-size:1.05em">{esc(UI["customer"])}</div>'
   233	            f'<div class="sm">{esc(UI["customer_email"])}</div></div><span class="sm" style="color:var(--accent-alt);font-weight:700">{esc(UI["record"])}</span></div>'
   234	            f'<div style="margin:.55em 0 0 3.5em;min-height:1.2em">{head_chips}</div>'
   235	            f'{request_block}'
   236	            f'{reply}{composer}{buttons}</div></div>')
   237	
   238	
   239	def agents_card(cid: str, fs: float, x: int, y: int, w_em: float = 26.0) -> str:
   240	    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:{w_em}em"><div class="pad">'
   241	            f'<div class="row" style="gap:.7em"><span class="nm" style="font-size:1.15em;font-family:var(--font-display);font-weight:400">{esc(UI["agent_title"])}</span>{chips([UI["agent_on"]])}</div>'
   242	            f'<div class="sm" style="margin:.5em 0 .6em;font-size:.74em;line-height:1.4">{esc(UI["agent_desc"])}</div>'
   243	            f'<div style="font-size:.78em;margin-bottom:.7em">{esc(UI["agent_state"])}</div>'
   244	            f'<div data-note style="position:relative;display:flex;gap:.75em;align-items:flex-start;background:color-mix(in srgb,var(--accent) 13%,var(--card));border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);border-radius:.9em;padding:.8em .9em">'
   245	            f'<span style="flex:none;margin-top:.1em">{ic_shield()}</span><div><div style="font-size:.8em;line-height:1.35">{esc(UI["agent_note"])}</div>'
   246	            f'<div style="font-size:.72em;margin-top:.45em;color:var(--accent-alt);font-weight:700">{esc(UI["agent_open"])}</div></div><div class="hl"></div></div>'
   247	            f'<div class="row" style="gap:.6em;margin-top:.9em"><span class="btn d">{esc(UI["agent_stop"])}</span><span class="btn">{esc(UI["agent_run"])}</span></div>'
   248	            f'</div></div>')
   249	
   250	
   251	def phone_card(cid: str, fs: float, x: int, y: int) -> str:
   252	    rows = []
   253	    for ini, nm, when, prev, tags in UI["rows"][:3]:
   254	        rows.append(f'<div class="lrow" style="background:var(--edge);border:1px solid var(--rule);border-radius:.8em;padding:.55em .6em;margin-bottom:.45em">'
   255	                    f'<div class="row" style="gap:.55em;align-items:flex-start"><div class="av" style="width:2.1em;height:2.1em;font-size:.9em">{ini}</div>'
   256	                    f'<div style="flex:1;min-width:0"><div class="row" style="justify-content:space-between"><span class="nm" style="font-size:.84em">{esc(nm)}</span><span class="sm" style="font-size:.55em">{esc(when)}</span></div>'
   257	                    f'<div class="sm" style="font-size:.6em;margin:.2em 0 .35em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(prev)}</div>{chips(tags)}</div></div></div>')
   258	    tabs = "".join(f'<span style="font-size:.5em;color:{"var(--heading)" if t == "Inbox" else "var(--support)"};font-weight:{"700" if t == "Inbox" else "500"}">{esc(t)}</span>' for t in UI["tabs"])
   259	    return (f'<div id="{cid}" class="card" style="font-size:{fs}px;left:{x}px;top:{y}px;width:14em;height:28em;border-radius:2.4em;border-width:2px;border-color:#3a3a3a;background:#0b0b0b">'
   260	            f'<div style="padding:1.6em 1em 0"><div style="font-family:var(--font-display);font-size:1.7em;font-weight:300;line-height:1">{esc(UI["phone_title"])}</div>'
   261	            f'<div class="sm" style="font-size:.58em;margin:.5em 0 1em">{esc(UI["phone_sub"])}</div>{"".join(rows)}</div>'
   262	            f'<div style="position:absolute;left:.7em;right:.7em;bottom:.8em;height:3em;border-radius:1.6em;background:var(--edge);border:1px solid var(--rule);display:flex;align-items:center;justify-content:space-around">{tabs}</div></div>')
   263	
   264	
   265	def toast(cid: str, fs: float, x: int, y: int, text: str, narrow: bool = False) -> str:
   266	    width = f"width:520px;" if narrow else "white-space:nowrap;"
   267	    return f'<div id="{cid}" class="toast" style="font-size:{fs}px;left:{x}px;top:{y}px;opacity:0;{width}">{ic_check()}<span>{esc(text)}</span></div>'
   268	
   269	
   270	def layout(aspect: str) -> dict:
   271	    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
   272	    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
   273	    if aspect == "16x9":
   274	        return dict(tx=120, tw=700, kick_y=196, h_y=250, h_px=78, sup_px=30, card_x=930, card_y=90, fs=31, w_em=26.0, label_x=120, label_y=938, label_px=22,
   275	                    tick_x=706, tick_y=938)
   276	    if aspect == "1x1":
   277	        return dict(tx=90, tw=900, kick_y=88, h_y=130, h_px=62, sup_px=28, card_x=190, card_y=404, fs=25, w_em=28.0, label_x=90, label_y=934, label_px=21,
   278	                    tick_x=800, tick_y=934)
   279	    return dict(tx=126, tw=700, kick_y=392, h_y=432, h_px=60, sup_px=28, card_x=120, card_y=712, fs=25, w_em=26.4, label_x=120, label_y=290, label_px=22,
   280	                tick_x=120, tick_y=1320)
   281	
   282	
   283	def toast_xy(aspect: str, L: dict, toast_w: int) -> tuple[int, int]:
   284	    """16:9 floats the toast in the empty text column, half over the card edge. 9:16 and 1:1 straddle the card's top edge."""
   285	    if aspect == "16x9":
   286	        return L["card_x"] - toast_w + 36, 700
   287	    return L["card_x"] + 28, L["card_y"] - 58
   288	
   289	
   290	def scene_html(spec: dict, aspect: str, brand: dict, flags: dict, *, broll: str | None = None) -> str:
   291	    A, L = ASPECTS[aspect], layout(aspect)
   292	    W, H = A["w"], A["h"]
   293	    kind, dur, sid = spec["kind"], float(spec["dur"]), spec["id"]
   294	    vertical = aspect == "9x16"
   295	    wide = aspect == "16x9"
   296	    compact = not wide
   297	    fs = L["fs"]
   298	    cx, cy = L["card_x"], L["card_y"]
   299	    card = ""
   300	    extra = ""
   301	    hl_state = None
   302	    if kind == "inbox":
   303	        card = list_card("ui", fs, cx, cy, L["w_em"], highlight=UI["customer"])
   304	    elif kind == "thread":
   305	        card = thread_card("ui", fs, cx, cy, L["w_em"], state="request", compact=compact)
   306	    elif kind == "draft":
   307	        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
   308	        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_draft"], wide)
   309	    elif kind == "approve":
   310	        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
   311	        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_approved"], wide)
   312	    elif kind == "agents":
   313	        card = agents_card("ui", fs, cx, cy, L["w_em"])
   314	    elif kind == "phone":
   315	        px = cx + int(fs * 6)
   316	        card = phone_card("ui", fs, px if wide else cx, cy if not wide else 100)
   317	    name_t, price_t = name_text(spec, flags), price_text(spec, flags)
   318	    head_lines = 3 if wide else 2
   319	    sup_top0 = L["h_y"] + int(L["h_px"] * 1.06 * head_lines) + 28
   320	    pend_top = sup_top0 + int(2 * L["sup_px"] * 1.38) + 34
   321	    close_html = ""
   322	    if kind == "close":
   323	        close_html = (f'<div id="pend" style="position:absolute;left:{L["tx"]}px;top:{pend_top}px;display:flex;gap:18px">'
   324	                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(name_t)}</span>'
   325	                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(price_t)}</span></div>')
   326	    video = ""
   327	    scrim = ""
   328	    if kind == "hook" and broll:
   329	        video = (f'<video id="bg" class="clip" src="{broll}" data-start="0" data-duration="{min(dur, 5):g}" data-track-index="0" muted playsinline '
   330	                 f'style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover"></video>')
   331	        scrim = f'<div id="scrim" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(90deg,rgba(5,5,5,.9) 0%,rgba(5,5,5,.72) 55%,rgba(5,5,5,.5) 100%)"></div>'
   332	    seam_x, seam_y = (cx + 380 if wide else W // 2), (cy + 380 if wide else (cy + 300))
   333	    seam = f'<div id="seam" class="seam" style="position:absolute;left:{seam_x - 520}px;top:{seam_y - 420}px;width:1040px;height:840px;opacity:.0"></div>'
   334	    h1 = f'<div id="h1" style="position:absolute;left:{L["tx"]}px;top:{L["h_y"]}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-display);font-weight:300;font-size:{L["h_px"]}px;line-height:1.04;letter-spacing:-.02em;color:var(--heading)">{em(spec["headline"])}</div>'
   335	    kick = f'<div id="kick" class="mono" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"]}px;font-size:{L["label_px"] + 2}px;color:var(--accent)">{esc(spec["kicker"])}</div>'
   336	    sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (2 if not wide else 3)) + 28
   337	    if kind == "hook":
   338	        sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (3 if wide else 2.4)) + 36
   339	    sup = (f'<div id="sup" style="position:absolute;left:{L["tx"]}px;top:{sup_top}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-body);font-weight:500;'
   340	           f'font-size:{L["sup_px"]}px;line-height:1.38;color:var(--support)">{esc(spec["support"])}</div>')
   341	    if kind == "close":
   342	        sup_top2 = sup_top
   343	    label = (f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.5;color:var(--heading)">'
   344	             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:6px 16px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
   345	             f'<span style="display:block;margin-top:8px;color:var(--support)">{esc(LABEL_LINES[1])}</span></div>') if not vertical else (
   346	             f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.45;color:var(--heading)">'
   347	             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:5px 14px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
   348	             f'<span style="display:block;margin-top:6px;color:var(--support);font-size:{L["label_px"] - 2}px">{esc(LABEL_LINES[1])}</span></div>')
   349	    hair = f'<div id="hair" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"] - 26 if not vertical else L["kick_y"] - 12}px;width:{80}px;height:2px;background:var(--accent)"></div>' if not vertical else ""
   350	    tick = ""
   351	    if spec.get("step"):
   352	        tick = f'<div id="tick" class="mono" style="position:absolute;left:{L["tick_x"]}px;top:{L["tick_y"]}px;font-size:{L["label_px"]}px;color:var(--support)">{esc(spec["step"])}</div>'
   353	        if vertical:
   354	            tick = ""
   355	    tl = timeline_js(spec, aspect, flags)
   356	    root_style = f"position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)"
   357	    seam_css = ".seam{background:radial-gradient(60% 60% at 50% 50%,color-mix(in srgb,var(--accent) 55%,transparent) 0%,color-mix(in srgb,var(--accent-alt) 22%,transparent) 45%,transparent 75%);filter:blur(60px)}"
   358	    return f'''<!doctype html>
   359	<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
   360	<meta name="credit" content="zs-agent-business marketing-engine {VERSION}; simplified recreation of the pilot build; internal_rehearsal">
   361	<script src="{HF_GSAP}"></script>
   362	<style>{font_css()}{tokens_css(brand)}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)}}
   363	{seam_css}{COMPONENT_CSS}.ring{{--ringc:{ring_color(spec)}}}</style></head>
   364	<body>
   365	<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:g}" data-width="{W}" data-height="{H}" data-fps="{FPS}" style="{root_style}">
   366	{video}{scrim}{seam}{hair}{kick}{h1}{sup}{close_html}{card}{extra}{label}{tick}
   367	</div>
   368	<script>
   369	window.__timelines = window.__timelines || {{}};
   370	{tl}
   371	</script></body></html>
   372	'''
   373	
   374	
   375	def ring_color(spec: dict) -> str:
   376	    return "var(--accent-alt)" if spec.get("ring", "accent-alt") == "accent-alt" else "var(--accent)"
   377	
   378	
   379	def timeline_js(spec: dict, aspect: str, flags: dict) -> str:
   380	    kind, dur = spec["kind"], float(spec["dur"])
   381	    note = spec.get("ring", "accent-alt")
   382	    ring = "var(--accent-alt)" if note == "accent-alt" else "var(--accent)"
   383	    fs = layout(aspect)["fs"]
   384	    ease_in, ease_move, ease_out = "expo.out", "power2.inOut", "power3.in"
   385	    js = [f'const tl = gsap.timeline({{ paused: true }});',
   386	          f'const out = (sel, at, o) => tl.fromTo(sel, Object.assign({{ opacity: 0, y: 36 }}, o && o.from || {{}}), Object.assign({{ opacity: 1, y: 0, duration: 0.7, ease: "{ease_in}" }}, o && o.to || {{}}), at);',
   387	          'out("#hair", 0.05, {from:{y:0}});',
   388	          'out("#kick", 0.1);', 'out("#h1", 0.2);', 'out("#sup", 0.45);', 'out("#label", 0.15, {from:{y:10}});',
   389	          'if (document.querySelector("#tick")) out("#tick", 0.2, {from:{y:10}});',
   390	          'if (document.querySelector("#pend")) out("#pend", 0.8);',
   391	          'tl.fromTo("#seam", { opacity: 0 }, { opacity: 0.55, duration: 1.2, ease: "power2.out" }, 0.1);']
   392	    if kind in ("inbox", "thread", "draft", "approve", "agents", "phone"):
   393	        js.append('out("#ui", 0.35, {from:{y:44, scale:0.96}, to:{scale:1, duration:0.85}});')
   394	    if kind == "inbox":
   395	        js += ['tl.from(".lrow", { opacity: 0, x: 26, duration: 0.6, ease: "expo.out", stagger: 0.12 }, 0.8);',
   396	               'tl.to("[data-row=hl] .hl", { opacity: 1, duration: 0.5, ease: "power2.out" }, 2.4);']
   397	    if kind == "thread":
   398	        js += ['const words = ' + json.dumps(UI["reply"].split(" ")) + ';',
   399	               'const txt = document.querySelector("[data-comp=txt]"); const spans = words.map((w, i) => { const s = document.createElement("span"); s.textContent = w + " "; s.style.opacity = 0; txt.appendChild(s); return s; });',
   400	               'tl.to(spans, { opacity: 1, duration: 0.25, ease: "power2.out", stagger: 0.16 }, 3.2);',
   401	               'tl.fromTo("[data-btn=save] .ring", { opacity: 0.95, scale: 0.4 }, { opacity: 0, scale: 2.4, duration: 0.8, ease: "expo.out" }, ' + f'{max(dur - 2.6, 5.0):.2f}' + ');']
   402	    if kind == "draft":
   403	        js += ['tl.from("[data-chip=draft]", { opacity: 0, duration: 0.5, ease: "power2.out" }, 1.0);',
   404	               'tl.fromTo("[data-buttons]", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }, 2.0);',
   405	               'tl.to("#toast", { opacity: 1, y: -10, duration: 0.6, ease: "expo.out" }, 3.0);',
   406	               f'tl.to("#toast", {{ opacity: 0, duration: 0.4, ease: "{ease_out}" }}, {max(dur - 2.0, 4.5):.2f});']
   407	    if kind == "approve":
   408	        t0 = 2.4
   409	        js += [f'tl.set(".cursor[data-cur=approve]", {{ x: {int(fs*7)}, y: {int(fs*6)}, opacity: 0 }}, 0);',
   410	               f'tl.to(".cursor[data-cur=approve]", {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, {t0});',
   411	               f'tl.to(".cursor[data-cur=approve]", {{ x: 0, y: 0, duration: 1.3, ease: "{ease_move}" }}, {t0});',
   412	               f'tl.to("[data-btn=approve]", {{ scale: 0.95, duration: 0.12, ease: "power2.out" }}, {t0 + 1.5});',
   413	               f'tl.fromTo("[data-btn=approve] .ring", {{ opacity: 0.95, scale: 0.4 }}, {{ opacity: 0, scale: 2.4, duration: 0.7, ease: "expo.out" }}, {t0 + 1.55});',
   414	               f'tl.to("[data-btn=approve]", {{ scale: 1, duration: 0.2, ease: "power2.out" }}, {t0 + 1.62});',
   415	               f'tl.to("[data-buttons]", {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, {t0 + 1.7});',
   416	               f'tl.to(".cursor[data-cur=approve]", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {t0 + 1.9});',
   417	               f'tl.to("[data-chip=draft]", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {t0 + 1.7});',
   418	               f'tl.to("[data-chip=queued]", {{ opacity: 1, duration: 0.5, ease: "expo.out" }}, {t0 + 1.8});',
   419	               f'tl.to("[data-meta=queue-note]", {{ opacity: 0, duration: 0.3 }}, {t0 + 1.7});',
   420	               f'tl.to("[data-meta=approved]", {{ opacity: 1, duration: 0.5, ease: "expo.out" }}, {t0 + 1.9});',
   421	               f'tl.to("#toast", {{ opacity: 1, y: -10, duration: 0.6, ease: "expo.out" }}, {t0 + 1.85});',
   422	               f'tl.to("#toast", {{ opacity: 0, duration: 0.4, ease: "{ease_out}" }}, {max(dur - 1.9, t0 + 4.0):.2f});']
   423	    if kind == "agents":
   424	        js += ['tl.to("[data-note] .hl", { opacity: 1, duration: 0.6, ease: "power2.out" }, 2.2);']
   425	    if kind == "phone":
   426	        js += ['tl.from(".lrow", { opacity: 0, y: 20, duration: 0.6, ease: "expo.out", stagger: 0.14 }, 1.0);']
   427	    exit_t = f'{dur - 0.35:.3f}'
   428	    js.append(f'tl.to("#main > *", {{ opacity: 0, duration: 0.35, ease: "{ease_out}", overwrite: false }}, {exit_t});')
   429	    js.append('window.__timelines["main"] = tl;')
   430	    return "\n".join(js)

codex
Several checks trust editable summary fields. In particular, the claims tick and Jev result lack provenance checks, and v2 does not receive all the safety checks run on v1. I’m checking the tests and saved outputs to confirm the failure cases.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/product/tests/test_product.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Product film pipeline: gates fail on bad input, pure helpers, scene hashing, reviewer notes and the footage swap.
     2	No network, no model, no Higgsfield call, no spend. The ffmpeg tests use a synthetic clip and skip when ffmpeg is absent."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import subprocess
     8	import tempfile
     9	import unittest
    10	from pathlib import Path
    11	
    12	from _lib.paths import engine_root
    13	from product import capture, checks, fidelity, footage, plan, revise
    14	
    15	REAL = engine_root()
    16	HAVE_FFMPEG = shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None
    17	
    18	
    19	def good_probe(w=1920, h=1080, dur=65.0, bitrate=9_000_000):
    20	    return {"streams": [
    21	        {"codec_type": "video", "codec_name": "h264", "profile": "High", "pix_fmt": "yuv420p", "width": w, "height": h,
    22	         "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": str(bitrate), "sample_aspect_ratio": "1:1"},
    23	        {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}],
    24	        "format": {"duration": str(dur), "size": "1000", "tags": {"encoder": "Lavf61"}}}
    25	
    26	
    27	def by_id(rows):
    28	    return {r["id"]: r for r in rows}
    29	
    30	
    31	class ContainerChecks(unittest.TestCase):
    32	    def test_good_file_passes_every_check(self):
    33	        rows = checks.container_checks("16x9", good_probe())
    34	        self.assertTrue(all(r["pass"] for r in rows), [r for r in rows if not r["pass"]])
    35	
    36	    def test_wrong_size_codec_fps_audio_duration_bitrate_each_fail(self):
    37	        bad = good_probe(w=1280, h=720, dur=30.0, bitrate=3_000_000)
    38	        bad["streams"][0]["profile"] = "Main"
    39	        bad["streams"][0]["r_frame_rate"] = "25/1"
    40	        bad["streams"][1]["sample_rate"] = "44100"
    41	        rows = by_id(checks.container_checks("16x9", bad))
    42	        for k in ("size", "codec", "fps", "audio", "duration", "bitrate"):
    43	            self.assertFalse(rows[f"16x9.{k}"]["pass"], k)
    44	
    45	    def test_duration_ranges_differ_by_aspect(self):
    46	        self.assertTrue(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 25.0)))["9x16.duration"]["pass"])
    47	        self.assertFalse(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 65.0)))["9x16.duration"]["pass"])
    48	        self.assertFalse(by_id(checks.container_checks("16x9", good_probe(dur=25.0)))["16x9.duration"]["pass"])
    49	
    50	    def test_foreign_watermark_tag_fails(self):
    51	        p = good_probe()
    52	        p["format"]["tags"] = {"encoder": "CapCut 11"}
    53	        self.assertFalse(by_id(checks.container_checks("16x9", p))["16x9.watermark"]["pass"])
    54	
    55	    def test_proxy_limits(self):
    56	        px = {"streams": [{"codec_type": "video", "width": 480, "height": 270}]}
    57	        ok = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=900_000))
    58	        self.assertTrue(ok["16x9.proxy"]["pass"])
    59	        big = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=9_000_000))
    60	        self.assertFalse(big["16x9.proxy"]["pass"])
    61	
    62	
    63	class Loudness(unittest.TestCase):
    64	    LOG = "  Integrated loudness:\n    I:         -13.9 LUFS\n  True peak:\n    Peak:       -4.6 dBFS\n"
    65	
    66	    def test_parse_ebur128(self):
    67	        m = checks.parse_ebur128(self.LOG)
    68	        self.assertEqual(m, {"integrated": -13.9, "true_peak": -4.6})
    69	
    70	    def test_parse_empty_log_is_none_and_fails(self):
    71	        m = checks.parse_ebur128("nothing here")
    72	        self.assertEqual(m, {"integrated": None, "true_peak": None})
    73	        self.assertFalse(any(r["pass"] for r in checks.loudness_checks("16x9", m)))
    74	
    75	    def test_tolerances(self):
    76	        self.assertTrue(all(r["pass"] for r in checks.loudness_checks("16x9", {"integrated": -14.8, "true_peak": -1.2})))
    77	        rows = by_id(checks.loudness_checks("16x9", {"integrated": -17.0, "true_peak": -0.2}))
    78	        self.assertFalse(rows["16x9.lufs"]["pass"])
    79	        self.assertFalse(rows["16x9.truepeak"]["pass"])
    80	
    81	
    82	class PlanGates(unittest.TestCase):
    83	    def setUp(self):
    84	        self.tpl = plan.load_template()
    85	        self.doc = plan.default_scenes()
    86	
    87	    def test_shipped_plan_validates(self):
    88	        for aspect, fmt in self.doc["formats"].items():
    89	            self.assertEqual(plan.validate_format(aspect, fmt, self.tpl), [], aspect)
    90	
    91	    def test_durations_are_whole_frames(self):
    92	        for fmt in self.doc["formats"].values():
    93	            for s in fmt["scenes"]:
    94	                self.assertAlmostEqual(float(s["dur"]) * self.tpl.FPS, round(float(s["dur"]) * self.tpl.FPS), places=6)
    95	
    96	    def test_fractional_frame_duration_is_rejected(self):
    97	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
    98	        fmt["scenes"][1]["dur"] = 8.01
    99	        self.assertTrue(any("whole number of frames" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   100	
   101	    def test_total_length_limits(self):
   102	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   103	        fmt["scenes"] = fmt["scenes"][:3]
   104	        self.assertTrue(any("outside 45-75" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   105	        cut = json.loads(json.dumps(self.doc["formats"]["9x16"]))
   106	        cut["scenes"][1]["dur"] = 40
   107	        self.assertTrue(any("outside 15-30" in e for e in plan.validate_format("9x16", cut, self.tpl)))
   108	
   109	    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
   110	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   111	        fmt["scenes"][0]["headline"] = "one two three four five six seven eight"
   112	        fmt["scenes"][1]["kind"] = "carousel"
   113	        del fmt["scenes"][2]["support"]
   114	        errs = " | ".join(plan.validate_format("16x9", fmt, self.tpl))
   115	        self.assertIn("hook has 8 words", errs)
   116	        self.assertIn("unknown kind", errs)
   117	        self.assertIn("missing support", errs)
   118	
   119	    def test_duplicate_ids(self):
   120	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   121	        fmt["scenes"][1]["id"] = fmt["scenes"][0]["id"]
   122	        self.assertTrue(any("duplicate scene ids" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   123	
   124	    def test_shipped_plan_is_clean_under_hg7(self):
   125	        findings, n = plan.scan_scenes(self.doc)
   126	        self.assertEqual(findings, [])
   127	        self.assertGreater(n, 50)
   128	
   129	
   130	class PlantedNameAndPrice(unittest.TestCase):
   131	    """A planted name or price fails the text gate while the approval flags are false."""
   132	
   133	    def setUp(self):
   134	        self._tmp = tempfile.TemporaryDirectory()
   135	        self.addCleanup(self._tmp.cleanup)
   136	        self.brand_path = checks.planted_brand(Path(self._tmp.name) / "brand.json")
   137	
   138	    def test_planted_brand_never_touches_the_real_file(self):
   139	        real = json.loads((REAL / "05-brand/brand.json").read_text())
   140	        planted = json.loads(self.brand_path.read_text())
   141	        self.assertIsNot(real.get("name_approved"), True)
   142	        self.assertIsNot(planted.get("name_approved"), True)
   143	        self.assertIsNot(planted.get("price_approved"), True)
   144	        self.assertNotEqual(self.brand_path.resolve(), (REAL / "05-brand/brand.json").resolve())
   145	
   146	    def test_planted_name_and_price_fail_text_gate(self):
   147	        doc = plan.default_scenes()
   148	        doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
   149	        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
   150	        self.assertTrue(any("withheld product name" in f for f in findings), findings)
   151	        self.assertTrue(any("shows a price" in f for f in findings), findings)
   152	
   153	    def test_price_field_in_a_scene_fails(self):
   154	        doc = plan.default_scenes()
   155	        doc["formats"]["9x16"]["scenes"][4]["price"] = "$49"
   156	        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
   157	        self.assertTrue(any("shows a price" in f for f in findings), findings)
   158	
   159	    def test_template_withholds_until_the_flag_is_true(self):
   160	        tpl = plan.load_template()
   161	        spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
   162	        off = {"name_approved": False, "price_approved": False, "name": "Halcyon Ledger"}
   163	        self.assertEqual((tpl.name_text(spec, off), tpl.price_text(spec, off)), ("NAME PENDING", "PRICE PENDING"))
   164	        on = dict(off, name_approved=True, price_approved=True)
   165	        self.assertEqual((tpl.name_text(spec, on), tpl.price_text(spec, on)), ("Halcyon Ledger", "$49"))
   166	        # truthy but not literally true must not unlock
   167	        for val in ("true", 1, "yes"):
   168	            odd = dict(off, name_approved=val, price_approved=val)
   169	            self.assertEqual((tpl.name_text(spec, odd), tpl.price_text(spec, odd)), ("NAME PENDING", "PRICE PENDING"))
   170	
   171	    def test_withheld_name_never_appears_in_rendered_html(self):
   172	        tpl = plan.load_template()
   173	        brand = plan.load_brand(self.brand_path)
   174	        flags = dict(plan.flags_of(brand), name="Halcyon Ledger")
   175	        spec = dict(plan.default_scenes()["formats"]["16x9"]["scenes"][-1], name="Halcyon Ledger", price="$49")
   176	        html = tpl.scene_html(spec, "16x9", brand, flags)
   177	        self.assertNotIn("Halcyon", html)
   178	        self.assertNotIn("$49", html)
   179	        self.assertIn("NAME PENDING", html)
   180	        self.assertIn("PRICE PENDING", html)
   181	
   182	
   183	class SceneHash(unittest.TestCase):
   184	    def test_hash_is_deterministic_and_sensitive(self):
   185	        doc = plan.default_scenes()
   186	        s = doc["formats"]["9x16"]["scenes"][1]
   187	        a = plan.scene_hash(s, "9x16")
   188	        self.assertEqual(a, plan.scene_hash(json.loads(json.dumps(s)), "9x16"))
   189	        changed = dict(s, headline="Something *else.*")
   190	        self.assertNotEqual(a, plan.scene_hash(changed, "9x16"))
   191	        self.assertNotEqual(a, plan.scene_hash(s, "1x1"))
   192	
   193	    def test_hash_covers_the_whole_scene(self):
   194	        s = plan.default_scenes()["formats"]["16x9"]["scenes"][3]
   195	        for k, v in (("kicker", "Other"), ("support", "Other support."), ("dur", 11)):
   196	            self.assertNotEqual(plan.scene_hash(s, "16x9"), plan.scene_hash(dict(s, **{k: v}), "16x9"), k)
   197	
   198	
   199	class Safezones(unittest.TestCase):
   200	    def test_vertical_rects_cover_the_bands(self):
   201	        rects = checks.forbidden_rects("9x16")
   202	        self.assertIn((0, 0, 1080, 288), rects)
   203	        self.assertIn((0, 288, 120, 1249), rects)
   204	        self.assertEqual(len(rects), 5)
   205	
   206	    def test_title_safe_insets(self):
   207	        self.assertEqual(checks.forbidden_rects("16x9")[:2], [(0, 0, 1920, 54), (0, 1026, 1920, 1080)])
   208	        self.assertEqual(checks.forbidden_rects("1x1")[1], (0, 1026, 1080, 1080))
   209	
   210	    def test_region_max_finds_a_bright_pixel(self):
   211	        w = 40
   212	        buf = bytearray(w * 10)
   213	        self.assertEqual(checks.region_max(bytes(buf), w, 0, 0, 40, 10), 0)
   214	        buf[5 * w + 7] = 200
   215	        self.assertEqual(checks.region_max(bytes(buf), w, 0, 0, 40, 10), 200)
   216	        self.assertEqual(checks.region_max(bytes(buf), w, 10, 0, 40, 10), 0)
   217	
   218	
   219	class IdentityLogic(unittest.TestCase):
   220	    def rows(self, **ident):
   221	        return {"scenes": [{"id": i, "frames": 30, "frames_v1": 30, "frames_v2": 30, "identical": ok, "differing_frames": 0 if ok else 30}
   222	                           for i, ok in ident.items()]}
   223	
   224	    def test_only_the_changed_scene_may_differ(self):
   225	        rows = by_id(checks.identity_checks("16x9", self.rows(a=True, b=False, c=True), ["b"]))
   226	        self.assertTrue(rows["16x9.v2-identical"]["pass"])
   227	        self.assertTrue(rows["16x9.v2-changed"]["pass"])
   228	
   229	    def test_an_unaffected_scene_that_differs_fails(self):
   230	        rows = by_id(checks.identity_checks("16x9", self.rows(a=False, b=False), ["b"]))
   231	        self.assertFalse(rows["16x9.v2-identical"]["pass"])
   232	
   233	    def test_a_revision_that_changed_nothing_fails(self):
   234	        rows = by_id(checks.identity_checks("16x9", self.rows(a=True, b=True), ["b"]))
   235	        self.assertFalse(rows["16x9.v2-changed"]["pass"])
   236	
   237	    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
   238	    def test_framemd5_tells_identical_from_different(self):
   239	        with tempfile.TemporaryDirectory() as t:
   240	            t = Path(t)
   241	            a, b = t / "a.mp4", t / "b.mp4"
   242	            for dest, colour in ((a, "red"), (b, "blue")):
   243	                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=64x64:r=30:d=2",
   244	                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dest)], check=True)
   245	            same = checks.framemd5(a, 0, 30)
   246	            self.assertEqual(len(same), 30)
   247	            self.assertEqual(same, checks.framemd5(a, 0, 30))
   248	            self.assertNotEqual(same, checks.framemd5(b, 0, 30))
   249	            scenes = [{"id": "x", "start": 0.0, "dur": 1.0}, {"id": "y", "start": 1.0, "dur": 1.0}]
   250	            rep = checks.identity_report(a, a, scenes, scenes)
   251	            self.assertTrue(all(r["identical"] for r in rep["scenes"]))
   252	            rep2 = checks.identity_report(a, b, scenes, scenes)
   253	            self.assertFalse(any(r["identical"] for r in rep2["scenes"]))
   254	
   255	
   256	class ReviewerNote(unittest.TestCase):
   257	    NOTE = "Please change.\n```json\n[{\"kind\": \"approve\", \"set\": {\"headline\": \"Nothing goes out until a *person approves.*\", \"ring\": \"accent\"}}]\n```\n"
   258	
   259	    def test_parse_note(self):
   260	        ch = revise.parse_note(self.NOTE)
   261	        self.assertEqual(ch[0]["kind"], "approve")
   262	        self.assertEqual(ch[0]["set"]["ring"], "accent")
   263	
   264	    def test_bad_notes_are_refused(self):
   265	        for text in ("no json block", "```json\n{not json}\n```", "```json\n[]\n```",
   266	                     "```json\n[{\"kind\": \"nope\", \"set\": {\"headline\": \"x\"}}]\n```",
   267	                     "```json\n[{\"kind\": \"approve\", \"set\": {\"price\": \"$49\"}}]\n```",
   268	                     "```json\n[{\"kind\": \"approve\", \"set\": {\"dur\": 3}}]\n```"):
   269	            with self.assertRaises(revise.ReviseError, msg=text):
   270	                revise.parse_note(text)
   271	
   272	    def test_apply_touches_only_the_matching_scene_in_every_format(self):
   273	        doc = plan.default_scenes()
   274	        new, touched = revise.apply(doc, revise.parse_note(self.NOTE))
   275	        self.assertEqual(sorted(touched), ["c03-approve", "s05-approve"])
   276	        self.assertEqual(new["version"], "v2")
   277	        self.assertEqual(doc["version"], "v1")   # the input is not mutated
   278	        for aspect, fmt in new["formats"].items():
   279	            for s0, s1 in zip(doc["formats"][aspect]["scenes"], fmt["scenes"]):
   280	                if s0["id"] in touched:
   281	                    self.assertNotEqual(plan.scene_hash(s0, aspect), plan.scene_hash(s1, aspect))
   282	                else:
   283	                    self.assertEqual(plan.scene_hash(s0, aspect), plan.scene_hash(s1, aspect), s0["id"])
   284	
   285	    def test_a_note_that_changes_nothing_is_refused(self):
   286	        doc = plan.default_scenes()
   287	        same = [{"kind": "approve", "set": {"ring": "accent-alt"}}]
   288	        with self.assertRaises(revise.ReviseError):
   289	            revise.apply(doc, same)
   290	
   291	
   292	@unittest.skipUnless((REAL / capture.CAPTURE_REL / "receipts.json").is_file(), "no capture in this checkout (assets are shared storage)")
   293	class Fidelity(unittest.TestCase):
   294	    def test_every_behaviour_maps_to_a_capture(self):
   295	        ev = fidelity.evaluate()
   296	        self.assertGreaterEqual(len(ev["states"]), 3)
   297	        self.assertEqual(ev["behaviours_ok"], ev["behaviours_total"], [b for s in ev["states"] for b in s.get("behaviours", []) if not b["ok"]])
   298	        for st in ev["states"]:
   299	            self.assertTrue(st["receipt"] and st["files_match_receipt"])
   300	        self.assertTrue(ev["build"])
   301	
   302	    def test_a_missing_string_is_caught(self):
   303	        with tempfile.TemporaryDirectory() as t:
   304	            root = Path(t)
   305	            src = REAL / capture.CAPTURE_REL
   306	            dst = root / capture.CAPTURE_REL
   307	            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("hyperframes*", "mirror"))
   308	            rec = json.loads((dst / "receipts.json").read_text())
   309	            first = next(r for r in rec["receipts"] if r["state"] == "thread-open")
   310	            (dst / first["dom_text"]).write_text("empty page")   # no longer matches the receipt hash or the strings
   311	            ev = fidelity.evaluate(root)
   312	            self.assertLess(ev["behaviours_ok"], ev["behaviours_total"])
   313	
   314	    def test_pair_time_is_inside_the_scene(self):
   315	        for dur in (4, 6, 8, 10):
   316	            t = fidelity.pair_frame_time({"dur": dur})
   317	            self.assertTrue(0 < t < dur)
   318	
   319	
   320	@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
   321	class FootageSwap(unittest.TestCase):
   322	    def test_swap_normalises_every_aspect_and_records_state(self):
   323	        with tempfile.TemporaryDirectory() as t:
   324	            root = Path(t).resolve()
   325	            clip = root / "phone.mp4"
   326	            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=24:d=6",
   327	                            "-f", "lavfi", "-i", "sine=f=440:d=6", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(clip)], check=True)
   328	            res = footage.swap(clip, kind="phone", rebuild=False, root=root)
   329	            st = res["footage"]
   330	            self.assertEqual(st["kind"], "phone")
   331	            self.assertEqual(sorted(st["files"]), ["16x9", "1x1", "9x16"])
   332	            for aspect, rel in st["files"].items():
   333	                info = checks.probe(root / rel)
   334	                v = next(s for s in info["streams"] if s["codec_type"] == "video")
   335	                self.assertEqual((v["width"], v["height"]), checks.ASPECT_SIZE[aspect])
   336	                self.assertEqual(v["r_frame_rate"], "30/1")
   337	                self.assertFalse(any(s["codec_type"] == "audio" for s in info["streams"]), "footage is stored silent")
   338	            state = plan.footage_state(root)
   339	            self.assertEqual(state["source_sha256"], st["source_sha256"])
   340	            doc = plan.default_scenes(root)
   341	            for aspect, fmt in doc["formats"].items():
   342	                self.assertEqual(fmt["scenes"][0]["footage"]["kind"], "phone")
   343	                self.assertEqual(fmt["scenes"][0]["footage"]["files"][aspect], st["files"][aspect])
   344	            self.assertTrue(footage.clear(root) in (True, None, False))
   345	            self.assertIsNone(plan.footage_state(root))
   346	
   347	    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
   348	        with tempfile.TemporaryDirectory() as t:
   349	            root = Path(t).resolve()
   350	            short = root / "short.mp4"
   351	            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=30:d=2",
   352	                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(short)], check=True)
   353	            with self.assertRaises(footage.FootageError):
   354	                footage.swap(short, rebuild=False, root=root)
   355	            with self.assertRaises(footage.FootageError):
   356	                footage.swap(short, kind="stock", rebuild=False, root=root)
   357	            with self.assertRaises(footage.FootageError):
   358	                footage.swap(root / "missing.mp4", rebuild=False, root=root)
   359	
   360	
   361	class Labels(unittest.TestCase):
   362	    def test_every_scene_html_carries_the_simplified_label(self):
   363	        tpl = plan.load_template()
   364	        brand = plan.load_brand()
   365	        flags = plan.flags_of(brand)
   366	        for aspect, fmt in plan.default_scenes()["formats"].items():
   367	            for s in fmt["scenes"]:
   368	                html = tpl.scene_html(s, aspect, brand, flags)
   369	                self.assertIn("SIMPLIFIED RECREATION", html, f"{aspect}/{s['id']}")
   370	                self.assertIn("INVENTED BUSINESS", html)
   371	
   372	
   373	if __name__ == "__main__":
   374	    unittest.main()

exec
/bin/zsh -lc "nl -ba 06-templates/video/product-v1/template.py | sed -n '24,178p' && cat 06-templates/video/product-v1/template.json 06-templates/video/product-v1/README.md && cat assets/audio/LICENCES.md 05-brand/brand.json 05-brand/safe-zones.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    24	LABEL_LINES = ("SIMPLIFIED RECREATION", "PILOT BUILD  /  INVENTED BUSINESS")
    25	
    26	# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
    27	# component fails the build exactly like one in a headline.
    28	UI = {
    29	    "business": "Halden & Rowe Fine Jewelry",
    30	    "owner": "mara@haldenrowe.example",
    31	    "customer": "Linnea Castellanos",
    32	    "customer_email": "linnea.castellanos@example.com",
    33	    "initials": "LC",
    34	    "request_meta": "Website request · Website widget",
    35	    "request": "Looking at sapphire halos.",
    36	    "booked_label": "Booked showroom for",
    37	    "booked": "Fri, Nov 20, 3:00 PM",
    38	    "request_time": "Linnea Castellanos, Wed, Nov 18, 1:30 AM",
    39	    "reply": "Hi Linnea, we have three sapphire halos set aside for your visit this week.",
    40	    "reply_meta": "Message from Halden & Rowe Fine Jewelry",
    41	    "drafted": "Drafted by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    42	    "approved": "Approved by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    43	    "approving": "Approving queues it for delivery by email.",
    44	    "composer_label": "Reply to Linnea Castellanos",
    45	    "composer_hint": "Saved as a draft first. You approve it before it is queued to send.",
    46	    "save_draft": "Save draft",
    47	    "discard": "Discard",
    48	    "approve": "Approve and queue",
    49	    "chip_draft": "Draft",
    50	    "chip_queued": "Approved and queued",
    51	    "chip_reply": "Needs reply",
    52	    "chip_review": "Needs review",
    53	    "chip_one_draft": "1 draft",
    54	    "chip_visitor": "Website visitor",
    55	    "record": "Customer record",
    56	    "toast_draft": "Draft saved. Approve it to queue it for delivery.",
    57	    "toast_approved": "Approved. The reply is queued for delivery.",
    58	    "conversations": "Conversations",
    59	    "rows": [
    60	        ("TL", "Teo Lindqvist", "8 h ago", "No message", ["Website visitor", "Needs review"]),
    61	        ("MO", "M. Okafor", "Yesterday", "Clasp keeps opening.", ["Website visitor", "Needs review"]),
    62	        ("LC", "Linnea Castellanos", "Yesterday", "Looking at sapphire halos.", ["Needs reply"]),
    63	        ("NH", "Noor Haddad", "2 days ago", "Hi Noor, we'd be glad to. We'll lay out hand and machine engraving samples.", ["Needs reply", "1 draft"]),
    64	    ],
    65	    "agent_title": "Inquiry follow-up",
    66	    "agent_on": "On",
    67	    "agent_desc": "Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email.",
    68	    "agent_state": "It can draft now.",
    69	    "agent_note": "Agent drafts wait in the Inbox for an owner's approval. Nothing is sent to a customer without it.",
    70	    "agent_open": "Open the Inbox",
    71	    "agent_stop": "Stop the agent",
    72	    "agent_run": "Run now",
    73	    "agents_page": "Agents",
    74	    "agents_sub": "Helpers that work for you. Nothing they write reaches a customer until an owner approves it.",
    75	    "phone_title": "Inbox",
    76	    "phone_sub": "Website requests and your replies, one thread per customer.",
    77	    "tabs": ["Home", "Inbox", "Calendar", "Customers", "Site", "Agents"],
    78	}
    79	
    80	KINDS = ("hook", "inbox", "thread", "draft", "approve", "agents", "phone", "close")
    81	
    82	
    83	def texts(spec: dict, flags: dict) -> list[tuple[str, str]]:
    84	    """Every string that can reach the screen for one scene, with where it sits (for the HG7 scan)."""
    85	    out: list[tuple[str, str]] = []
    86	    for k in ("kicker", "headline", "support", "end_note"):
    87	        if spec.get(k):
    88	            out.append((f"{spec['id']}:{k}", re_plain(spec[k])))
    89	    for ln in LABEL_LINES:
    90	        out.append((f"{spec['id']}:label", ln))
    91	    for k, v in UI.items():
    92	        if isinstance(v, str):
    93	            out.append((f"ui:{k}", v))
    94	        elif k == "rows":
    95	            for r in v:
    96	                out += [("ui:row", r[1]), ("ui:row", r[3])]
    97	        elif k == "tabs":
    98	            out += [("ui:tab", t) for t in v]
    99	    if spec["kind"] == "close":
   100	        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
   101	    return out
   102	
   103	
   104	def re_plain(s: str) -> str:
   105	    return s.replace("*", "")
   106	
   107	
   108	def name_text(spec: dict, flags: dict) -> str:
   109	    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"
   110	
   111	
   112	def price_text(spec: dict, flags: dict) -> str:
   113	    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"
   114	
   115	
   116	def esc(s: str) -> str:
   117	    return _html.escape(s, quote=True)
   118	
   119	
   120	def em(s: str) -> str:
   121	    """`*word*` becomes the italic accent word (display serif italic)."""
   122	    parts = esc(s).split("*")
   123	    return "".join(f"<i>{p}</i>" if i % 2 else p for i, p in enumerate(parts))
   124	
   125	
   126	def tokens_css(brand: dict) -> str:
   127	    c, t, r = brand["color"], brand["type"], brand["radius"]
   128	    lines = [f"--{k.replace('_', '-')}:{v};" for k, v in c.items()]
   129	    lines += [f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
   130	              f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
   131	              f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
   132	              f'--mono-track:{t["mono"]["tracking_em"]}em;--r-action:{r["action"]}px;--r-card:{r["card"]}px;']
   133	    return ":root{" + "".join(lines) + "}"
   134	
   135	
   136	def font_css() -> str:
   137	    return ('@font-face{font-family:"Lyondisplay App";font-style:normal;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-normal.woff2") format("woff2");font-display:block}'
   138	            '@font-face{font-family:"Lyondisplay App";font-style:italic;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-italic.woff2") format("woff2");font-display:block}'
   139	            '@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;src:url("assets/fonts/Inter.woff2") format("woff2");font-display:block}'
   140	            '@font-face{font-family:"Roboto Mono";font-style:normal;font-weight:100 700;src:url("assets/fonts/RobotoMono.woff2") format("woff2");font-display:block}')
   141	
   142	
   143	COMPONENT_CSS = """
   144	.card{position:absolute;box-sizing:border-box;background:var(--card);border:1px solid var(--rule);border-radius:1.1em;color:var(--heading);font-family:var(--font-body);font-weight:500;line-height:1.3}
   145	.card *{box-sizing:border-box;margin:0;padding:0}
   146	.card .pad{padding:1.05em 1.15em}
   147	.mono{font-family:var(--font-mono);font-weight:500;letter-spacing:var(--mono-track);text-transform:uppercase}
   148	.row{display:flex;align-items:center}
   149	.av{flex:none;width:2.5em;height:2.5em;border-radius:50%;background:var(--edge);border:1px solid var(--rule);display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:1.05em;color:var(--heading)}
   150	.nm{font-weight:700;font-size:.98em;color:var(--heading)}
   151	.sm{font-size:.7em;color:var(--support)}
   152	.chip{display:inline-block;font-family:var(--font-mono);font-size:.55em;letter-spacing:.1em;text-transform:uppercase;padding:.35em .8em;border-radius:99px;border:1px solid var(--rule);color:var(--support);white-space:nowrap}
   153	.chip.a{border-color:color-mix(in srgb,var(--accent) 60%,transparent);color:#c8c4ff;background:color-mix(in srgb,var(--accent) 14%,transparent)}
   154	.chip.b{border-color:color-mix(in srgb,var(--accent-alt) 55%,transparent);color:#9fd4fb;background:color-mix(in srgb,var(--accent-alt) 12%,transparent)}
   155	.bub{background:var(--edge);border:1px solid var(--rule);border-radius:.95em;padding:.8em .95em}
   156	.bub.me{background:color-mix(in srgb,var(--accent) 13%,var(--card));border-color:color-mix(in srgb,var(--accent) 38%,transparent)}
   157	.btn{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-body);font-weight:700;font-size:.78em;padding:.78em 1.2em;border-radius:var(--r-action);border:1px solid var(--rule);color:var(--heading);background:transparent;white-space:nowrap;position:relative}
   158	.btn.p{background:var(--accent);border-color:var(--accent);color:#050505}
   159	.btn.d{border-color:color-mix(in srgb,#ff6b6b 55%,transparent);color:#ffb3b3}
   160	.toast{position:absolute;display:flex;font-family:var(--font-body);align-items:center;gap:.7em;background:#fafafa;color:#050505;font-weight:700;font-size:.72em;line-height:1.25;border-radius:.9em;padding:.8em 1em;box-shadow:0 18px 50px rgba(0,0,0,.55)}
   161	.toast svg{flex:none;width:1.4em;height:1.4em}
   162	.hl{position:absolute;inset:-1px;border:2px solid var(--accent);border-radius:inherit;pointer-events:none;opacity:0}
   163	.cursor{position:absolute;left:50%;top:50%;width:1.7em;height:1.7em;margin:-.15em 0 0 -.15em;z-index:9;filter:drop-shadow(0 2px 6px rgba(0,0,0,.6));opacity:0}
   164	.ring{position:absolute;left:50%;top:50%;width:2.4em;height:2.4em;margin:-1.2em 0 0 -1.2em;border-radius:50%;border:2px solid var(--ringc,var(--accent-alt));opacity:0;pointer-events:none}
   165	"""
   166	
   167	
   168	def ic_check() -> str:
   169	    return '<svg viewBox="0 0 24 24" fill="none" stroke="#050505" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M8 12.5l3 3 5-6"/></svg>'
   170	
   171	
   172	def ic_shield() -> str:
   173	    return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#847dff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>'
   174	
   175	
   176	def ic_cursor() -> str:
   177	    return '<svg viewBox="0 0 24 24"><path d="M4 2l15 9-6.5 1.5L9 19z" fill="#fafafa" stroke="#050505" stroke-width="1.4" stroke-linejoin="round"/></svg>'
   178	
{
  "template": "product-v1",
  "version": "1.0.0",
  "format": {
    "16x9": {
      "width": 1920,
      "height": 1080,
      "fps": 30,
      "duration_s": 65,
      "scenes": 8
    },
    "9x16": {
      "width": 1080,
      "height": 1920,
      "fps": 30,
      "duration_s": 25,
      "scenes": 5
    },
    "1x1": {
      "width": 1080,
      "height": 1080,
      "fps": 30,
      "duration_s": 25,
      "scenes": 5
    },
    "codec": "h264 High yuv420p, CBR about 9 Mbps, closed GOP of 30, AAC 48 kHz stereo, -14 LUFS"
  },
  "builder": "template.py (scene_html, layout, timeline_js); driven by 03-pipelines/product (engine product build)",
  "scene_kinds": [
    "hook",
    "inbox",
    "thread",
    "draft",
    "approve",
    "agents",
    "phone",
    "close"
  ],
  "editable_by_reviewer_note": [
    "headline",
    "support",
    "kicker",
    "ring"
  ],
  "footage": {
    "slot": "full-frame under the hook scene",
    "default": "assets/generated/broll-01/clip.mp4 (Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)",
    "kinds": [
      "phone",
      "screen_recording",
      "internal_rehearsal"
    ],
    "swap_command": "bin/engine product swap-footage <clip.mp4> --kind phone",
    "normalised_to": "each aspect, cover crop, 30 fps, no audio, cut to the hook length"
  },
  "label": {
    "lines": [
      "SIMPLIFIED RECREATION",
      "PILOT BUILD  /  INVENTED BUSINESS"
    ],
    "on_screen": "every scene, every aspect"
  },
  "gates": {
    "name": "NAME PENDING unless brand.json name_approved is true and a name is set",
    "price": "PRICE PENDING unless price_approved is true and the scene carries a price"
  },
  "safe_zone": {
    "9x16": "05-brand/safe-zones.json adopted bands: x 120-888 for y 288-840, x 120-780 for y 840-1248",
    "16x9": "90 percent title-safe area (x 96, y 54 insets)",
    "1x1": "90 percent title-safe area (54 px insets)"
  },
  "tokens": "05-brand/brand.json through tokens_css(); no hex, font or radius is typed in the template",
  "fonts": "Cormorant Garamond 300 stands in for Lyondisplay App until it is licensed; Inter; Roboto Mono",
  "rights": "UI is recreated from the real pilot build with invented business data; no third-party material; music bed is own work (assets/audio/LICENCES.md)"
}
# product-v1: the product sales film template

`template.py` turns one scene spec into one HyperFrames HTML page at 1920x1080, 1080x1920 or 1080x1080. The
pipeline in `03-pipelines/product/` owns the plan, the renders, the checks and the packaging; this folder owns
how a scene looks.

## What a scene is

A kicker, a display headline with one italic accent word (`*word*`), a support line, a step counter, and a card
that recreates one real product state (inbox, thread, draft, approval, helpers, phone, or the close). The card is
drawn in our dark brand tokens, not the real light-blue UI. That is the "simplified" part, and the label says so
on every frame.

## Gates in the template

- `name_text()` and `price_text()` return NAME PENDING and PRICE PENDING unless the flag is literally `true`.
- No scene field that a template does not draw can reach a frame; the plan gate scans them anyway.
- 9:16 keeps every text box and the card inside the adopted safe-zone bands; 16:9 and 1:1 inside 90 percent.

## Commands

    bin/engine product build            render the three formats (scene segments are cached by content hash)
    bin/engine product revise           reviewer note -> v2 with unaffected scenes frame-identical
    bin/engine product swap-footage CLIP --kind phone    put phone footage behind the hook
    bin/engine product check            container, loudness, label, safe zone, v2 identity, planted name and price

## Changing the template

Edit `template.py`. Every scene hash changes, so the next build re-renders everything (about 2.5 minutes); run
`engine product jev` afterwards, because the Jev freshness check ties its verdict to the film hash.

## Rights

Fonts: Cormorant Garamond (stand-in for Lyondisplay App, a person must license it), Inter, Roboto Mono.
Music: `assets/audio/LICENCES.md`. Hook footage: broll-01 (Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d).
# Audio licences

One original music bed ships (rows below). Rules until a person changes them:

- Generated audio (Higgsfield music, sound effects, voice) does not ship until a person has read the
  Higgsfield licence and written the result here with the date.
- A music or sound file needs a row here before it enters any render: file, SHA-256, source, licence,
  scope, who checked it and when. The same row goes in `assets/INDEX.json` through `engine assets register`.
- Whisper transcripts are data, not audio assets.

| file | sha256 | source | licence | scope | checked by | date |
|---|---|---|---|---|---|---|
| assets/audio/product-bed-65s.m4a | 0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf | original bed written in code, `03-pipelines/product/music.py` (no sample, no generated audio, no third-party material) | own work (ZeroSum-Solutions) | product film P08, all formats; rehearsal and posting | agent product-filmmaker-v1.0.0; a person reads this row before any public post | 2026-11-19 |
| assets/audio/product-bed-25s.m4a | c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f | original bed written in code, `03-pipelines/product/music.py` (no sample, no generated audio, no third-party material) | own work (ZeroSum-Solutions) | product film P08, all formats; rehearsal and posting | agent product-filmmaker-v1.0.0; a person reads this row before any public post | 2026-11-19 |
{
  "brand_version": "0.1.0-prename",
  "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
  "name_approved": false,
  "price_approved": false,
  "name": null,
  "product_name": null,
  "name_candidates": [],
  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
  "style": {
    "id": "origin-nature",
    "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
  },
  "color": {
    "canvas": "#050505",
    "card": "#0f0f0f",
    "edge": "#191919",
    "rule": "#282828",
    "muted": "#555555",
    "support": "#9b9b9b",
    "heading": "#fafafa",
    "white": "#ffffff",
    "accent": "#847dff",
    "accent_alt": "#219ff8"
  },
  "type": {
    "display": {
      "family": "Lyondisplay App",
      "fallback": "Cormorant Garamond",
      "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
      "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
      "weight": 300,
      "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    },
    "body": {
      "family": "Inter",
      "file": "assets/fonts/Inter.woff2",
      "weight": 500,
      "weight_strong": 700
    },
    "mono": {
      "family": "Roboto Mono",
      "file": "assets/fonts/RobotoMono.woff2",
      "weight": 500,
      "tracking_em": 0.14
    },
    "caption": {
      "family": "Inter",
      "weight": 700,
      "size_px": 64,
      "min_size_px": 56,
      "line_height": 1.12,
      "max_lines": 2,
      "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    },
    "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
  },
  "radius": { "action": 8, "card": 24 },
  "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
  "motion": {
    "ease_arrive": "expo.out",
    "ease_arrive_alt": "power4.out",
    "ease_move": "power2.inOut",
    "ease_exit": "power3.in",
    "ease_draw": "power3.out",
    "enter_s": 0.7,
    "move_s": 0.6,
    "exit_s": 0.35,
    "stagger_s": 0.08,
    "start_scale": 0.94,
    "enter_distance_px": 36,
    "max_tween_s": 1.4,
    "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
  },
  "safe_zone_ref": "safe-zones.json",
  "credit_meta": "zs-agent-business marketing-engine 05-brand"
}
{
  "version": "0.1.0",
  "canvas": {
    "width": 1080,
    "height": 1920
  },
  "status": "adopted_pending_phone_confirmation",
  "spec_starting_values_px": {
    "top": 220,
    "bottom": 420,
    "left": 60,
    "right": 140,
    "source": "01-plan/SPEC.md section 3.4 (P4), starting values"
  },
  "platform_clear_bands": {
    "note": "Clear bands the three platforms leave free of UI chrome, scaled to 1080x1920. Source: HyperFrames 0.9.70 `check --safe-zone` data (core/dist/safeAreas.js), which is what `hyperframes check` enforces.",
    "tiktok": {
      "source_canvas": "720x1280",
      "bands_px": [
        {
          "y": [
            240,
            840
          ],
          "x": [
            120,
            960
          ]
        },
        {
          "y": [
            840,
            1260
          ],
          "x": [
            120,
            780
          ]
        }
      ]
    },
    "reels": {
      "source_canvas": "percent",
      "bands_px": [
        {
          "y": [
            269,
            1248
          ],
          "x": [
            65,
            1015
          ]
        }
      ]
    },
    "shorts": {
      "source_canvas": "1080x1920",
      "bands_px": [
        {
          "y": [
            288,
            1248
          ],
          "x": [
            48,
            888
          ]
        }
      ]
    }
  },
  "adopted": {
    "note": "True intersection of the three platform bands, as stepped row bands (`content_bands`). Above y=840 the zone is x 120-888 (Shorts right edge). Below y=840 TikTok's own band narrows it to x 120-780. `content_bbox` is only the bounding box of those bands: do not place anything in it that is outside `content_bands`. Hooks, labels and cards live in `content_bands`; captions live in `caption_band`, which sits wholly in the narrow lower band. `mb validate` recomputes the intersection from `platform_clear_bands` and fails when this block drifts; `hyperframes check` (its default `--safe-zone` covers tiktok, reels and shorts) enforces the platform bands on every block (it, not this file, positions-checks the blocks).",
    "caption_band": {
      "x": [
        120,
        780
      ],
      "y": [
        1000,
        1248
      ]
    },
    "day_label": {
      "x": [
        120,
        560
      ],
      "y": [
        288,
        360
      ]
    },
    "margins_px": {
      "top": 288,
      "bottom": 672,
      "left": 120,
      "right_above_y840": 192,
      "right_below_y840": 300
    },
    "content_bands": [
      {
        "y": [
          288,
          840
        ],
        "x": [
          120,
          888
        ]
      },
      {
        "y": [
          840,
          1248
        ],
        "x": [
          120,
          780
        ]
      }
    ],
    "content_bbox": {
      "x": [
        120,
        888
      ],
      "y": [
        288,
        1248
      ]
    }
  },
  "never_place_here": [
    {
      "name": "right action stack",
      "x": [
        888,
        1080
      ],
      "y": [
        700,
        1500
      ]
    },
    {
      "name": "bottom caption and handle",
      "x": [
        0,
        1080
      ],
      "y": [
        1260,
        1920
      ]
    },
    {
      "name": "top status and search bar",
      "x": [
        0,
        1080
      ],
      "y": [
        0,
        240
      ]
    }
  ],
  "verification": {
    "tooling": "06-templates/motion/_tools/mb overlay -> 05-brand/references/safe-zone-overlay-360x640.png (the adopted zone drawn over a real block frame at 360x640)",
    "automated": "`hyperframes check` with the default `--safe-zone` (tiktok, reels, shorts) reports zero outside_safe_zone findings on all twelve blocks",
    "phone_capture": "NOT YET DONE. Needs a person: see 05-brand/references/PHONE-CAPTURE-NEEDED.md. Until a phone screenshot of a private IG draft and a private TikTok draft is recorded, this file is `adopted_pending_phone_confirmation`.",
    "recorded": "05-brand/references/safe-zone-evidence.md"
  }
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 06-templates/video/product-v1/template.py | sed -n '24,142p'; nl -ba 03-pipelines/product/tests/test_product.py | sed -n '320,380p'; rg -n 'P5|product film|Product film|Path A|Path B|prototype|claims' 01-plan/SPEC.md; rg -n 'P08|product' 01-plan/WORKLIST.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    24	LABEL_LINES = ("SIMPLIFIED RECREATION", "PILOT BUILD  /  INVENTED BUSINESS")
    25	
    26	# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
    27	# component fails the build exactly like one in a headline.
    28	UI = {
    29	    "business": "Halden & Rowe Fine Jewelry",
    30	    "owner": "mara@haldenrowe.example",
    31	    "customer": "Linnea Castellanos",
    32	    "customer_email": "linnea.castellanos@example.com",
    33	    "initials": "LC",
    34	    "request_meta": "Website request · Website widget",
    35	    "request": "Looking at sapphire halos.",
    36	    "booked_label": "Booked showroom for",
    37	    "booked": "Fri, Nov 20, 3:00 PM",
    38	    "request_time": "Linnea Castellanos, Wed, Nov 18, 1:30 AM",
    39	    "reply": "Hi Linnea, we have three sapphire halos set aside for your visit this week.",
    40	    "reply_meta": "Message from Halden & Rowe Fine Jewelry",
    41	    "drafted": "Drafted by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    42	    "approved": "Approved by mara@haldenrowe.example, Thu, Nov 19, 10:30 AM",
    43	    "approving": "Approving queues it for delivery by email.",
    44	    "composer_label": "Reply to Linnea Castellanos",
    45	    "composer_hint": "Saved as a draft first. You approve it before it is queued to send.",
    46	    "save_draft": "Save draft",
    47	    "discard": "Discard",
    48	    "approve": "Approve and queue",
    49	    "chip_draft": "Draft",
    50	    "chip_queued": "Approved and queued",
    51	    "chip_reply": "Needs reply",
    52	    "chip_review": "Needs review",
    53	    "chip_one_draft": "1 draft",
    54	    "chip_visitor": "Website visitor",
    55	    "record": "Customer record",
    56	    "toast_draft": "Draft saved. Approve it to queue it for delivery.",
    57	    "toast_approved": "Approved. The reply is queued for delivery.",
    58	    "conversations": "Conversations",
    59	    "rows": [
    60	        ("TL", "Teo Lindqvist", "8 h ago", "No message", ["Website visitor", "Needs review"]),
    61	        ("MO", "M. Okafor", "Yesterday", "Clasp keeps opening.", ["Website visitor", "Needs review"]),
    62	        ("LC", "Linnea Castellanos", "Yesterday", "Looking at sapphire halos.", ["Needs reply"]),
    63	        ("NH", "Noor Haddad", "2 days ago", "Hi Noor, we'd be glad to. We'll lay out hand and machine engraving samples.", ["Needs reply", "1 draft"]),
    64	    ],
    65	    "agent_title": "Inquiry follow-up",
    66	    "agent_on": "On",
    67	    "agent_desc": "Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email.",
    68	    "agent_state": "It can draft now.",
    69	    "agent_note": "Agent drafts wait in the Inbox for an owner's approval. Nothing is sent to a customer without it.",
    70	    "agent_open": "Open the Inbox",
    71	    "agent_stop": "Stop the agent",
    72	    "agent_run": "Run now",
    73	    "agents_page": "Agents",
    74	    "agents_sub": "Helpers that work for you. Nothing they write reaches a customer until an owner approves it.",
    75	    "phone_title": "Inbox",
    76	    "phone_sub": "Website requests and your replies, one thread per customer.",
    77	    "tabs": ["Home", "Inbox", "Calendar", "Customers", "Site", "Agents"],
    78	}
    79	
    80	KINDS = ("hook", "inbox", "thread", "draft", "approve", "agents", "phone", "close")
    81	
    82	
    83	def texts(spec: dict, flags: dict) -> list[tuple[str, str]]:
    84	    """Every string that can reach the screen for one scene, with where it sits (for the HG7 scan)."""
    85	    out: list[tuple[str, str]] = []
    86	    for k in ("kicker", "headline", "support", "end_note"):
    87	        if spec.get(k):
    88	            out.append((f"{spec['id']}:{k}", re_plain(spec[k])))
    89	    for ln in LABEL_LINES:
    90	        out.append((f"{spec['id']}:label", ln))
    91	    for k, v in UI.items():
    92	        if isinstance(v, str):
    93	            out.append((f"ui:{k}", v))
    94	        elif k == "rows":
    95	            for r in v:
    96	                out += [("ui:row", r[1]), ("ui:row", r[3])]
    97	        elif k == "tabs":
    98	            out += [("ui:tab", t) for t in v]
    99	    if spec["kind"] == "close":
   100	        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
   101	    return out
   102	
   103	
   104	def re_plain(s: str) -> str:
   105	    return s.replace("*", "")
   106	
   107	
   108	def name_text(spec: dict, flags: dict) -> str:
   109	    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"
   110	
   111	
   112	def price_text(spec: dict, flags: dict) -> str:
   113	    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"
   114	
   115	
   116	def esc(s: str) -> str:
   117	    return _html.escape(s, quote=True)
   118	
   119	
   120	def em(s: str) -> str:
   121	    """`*word*` becomes the italic accent word (display serif italic)."""
   122	    parts = esc(s).split("*")
   123	    return "".join(f"<i>{p}</i>" if i % 2 else p for i, p in enumerate(parts))
   124	
   125	
   126	def tokens_css(brand: dict) -> str:
   127	    c, t, r = brand["color"], brand["type"], brand["radius"]
   128	    lines = [f"--{k.replace('_', '-')}:{v};" for k, v in c.items()]
   129	    lines += [f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
   130	              f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
   131	              f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
   132	              f'--mono-track:{t["mono"]["tracking_em"]}em;--r-action:{r["action"]}px;--r-card:{r["card"]}px;']
   133	    return ":root{" + "".join(lines) + "}"
   134	
   135	
   136	def font_css() -> str:
   137	    return ('@font-face{font-family:"Lyondisplay App";font-style:normal;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-normal.woff2") format("woff2");font-display:block}'
   138	            '@font-face{font-family:"Lyondisplay App";font-style:italic;font-weight:300 700;src:url("assets/fonts/CormorantGaramond-italic.woff2") format("woff2");font-display:block}'
   139	            '@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;src:url("assets/fonts/Inter.woff2") format("woff2");font-display:block}'
   140	            '@font-face{font-family:"Roboto Mono";font-style:normal;font-weight:100 700;src:url("assets/fonts/RobotoMono.woff2") format("woff2");font-display:block}')
   141	
   142	
   320	@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
   321	class FootageSwap(unittest.TestCase):
   322	    def test_swap_normalises_every_aspect_and_records_state(self):
   323	        with tempfile.TemporaryDirectory() as t:
   324	            root = Path(t).resolve()
   325	            clip = root / "phone.mp4"
   326	            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=24:d=6",
   327	                            "-f", "lavfi", "-i", "sine=f=440:d=6", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(clip)], check=True)
   328	            res = footage.swap(clip, kind="phone", rebuild=False, root=root)
   329	            st = res["footage"]
   330	            self.assertEqual(st["kind"], "phone")
   331	            self.assertEqual(sorted(st["files"]), ["16x9", "1x1", "9x16"])
   332	            for aspect, rel in st["files"].items():
   333	                info = checks.probe(root / rel)
   334	                v = next(s for s in info["streams"] if s["codec_type"] == "video")
   335	                self.assertEqual((v["width"], v["height"]), checks.ASPECT_SIZE[aspect])
   336	                self.assertEqual(v["r_frame_rate"], "30/1")
   337	                self.assertFalse(any(s["codec_type"] == "audio" for s in info["streams"]), "footage is stored silent")
   338	            state = plan.footage_state(root)
   339	            self.assertEqual(state["source_sha256"], st["source_sha256"])
   340	            doc = plan.default_scenes(root)
   341	            for aspect, fmt in doc["formats"].items():
   342	                self.assertEqual(fmt["scenes"][0]["footage"]["kind"], "phone")
   343	                self.assertEqual(fmt["scenes"][0]["footage"]["files"][aspect], st["files"][aspect])
   344	            self.assertTrue(footage.clear(root) in (True, None, False))
   345	            self.assertIsNone(plan.footage_state(root))
   346	
   347	    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
   348	        with tempfile.TemporaryDirectory() as t:
   349	            root = Path(t).resolve()
   350	            short = root / "short.mp4"
   351	            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=30:d=2",
   352	                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(short)], check=True)
   353	            with self.assertRaises(footage.FootageError):
   354	                footage.swap(short, rebuild=False, root=root)
   355	            with self.assertRaises(footage.FootageError):
   356	                footage.swap(short, kind="stock", rebuild=False, root=root)
   357	            with self.assertRaises(footage.FootageError):
   358	                footage.swap(root / "missing.mp4", rebuild=False, root=root)
   359	
   360	
   361	class Labels(unittest.TestCase):
   362	    def test_every_scene_html_carries_the_simplified_label(self):
   363	        tpl = plan.load_template()
   364	        brand = plan.load_brand()
   365	        flags = plan.flags_of(brand)
   366	        for aspect, fmt in plan.default_scenes()["formats"].items():
   367	            for s in fmt["scenes"]:
   368	                html = tpl.scene_html(s, aspect, brand, flags)
   369	                self.assertIn("SIMPLIFIED RECREATION", html, f"{aspect}/{s['id']}")
   370	                self.assertIn("INVENTED BUSINESS", html)
   371	
   372	
   373	if __name__ == "__main__":
   374	    unittest.main()
55:| Judge visual input | Frames plus native video if F-42 passes | Replace a text-only judge with a vision judge | Probe first (package P10). Carbon's `:11458` proxy is text-only. Visual claims use only judges proven to accept images: Sol (`codex exec -i`), fresh Opus, Jev (`images`), Carbon through `agy` in attended runs. Frame packs are the default modality. | Never score a film with a judge that cannot see it. |
120:- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
131:| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
203:| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
292:| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
350:| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
353:| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
420:6. P08 product film after P05, P06 and P07.
465:| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
487:$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
115:    "done_when": "`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.",
122:    "goal": "Build the carousel (six slides at 1080x1350) and cover (1080x1920, title in the centre zone) templates and the stills pipeline, produce one carousel and three covers from a real story beat, and build the Higgsfield b-roll lane: `generate cost` first, job ID, model, credits and prompt in manifest, ledger and ticket, weekly credit cap, no person and no UI in any clip. Produce one b-roll clip for use in the Day 1 or product film.",
137:    "id": "P08",
139:    "goal": "Build the product-film pipeline: Path A captures the real demo (ZAB-39) with `hyperframes capture` and agent-browser, and Opus recreates the UI as HTML with our tokens labelled \"simplified\". Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown and a 1:1 render, plus scenes.json, fidelity.md, claims.md and a v2 from a reviewer note with unaffected scenes frame-identical. Name and price render only when approved flags are true. Path B (speaker footage) reuses P06.",
141:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/product/",
142:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/06-templates/video/product-v1/",
143:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/product/",
144:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/04-agents/roles/product-filmmaker.md"
147:    "done_when": "07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label \"simplified\", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.",
237:    "depends_on": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10", "P11", "P12"],

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 07-outputs/acceptance-01/product/capture/receipts.json 07-outputs/acceptance-01/product/capture/hyperframes-capture.json && nl -ba 07-outputs/acceptance-01/product/claims.md && cat 07-outputs/acceptance-01/product/v2/identity.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "build": {
    "adapter": "in-memory demo adapter (fictional tenant)",
    "git_head": "638a492cc21275791decf473a742d346b67af1dd",
    "next_build_id": "26a948cc7097",
    "repo": "zs-business/apps/dashboard"
  },
  "failed_receipts": [],
  "receipts": [
    {
      "action": "open /",
      "at": "2026-11-19T15:51:28Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "841024e8abe05587bc49bef66b6b3c4b190dc103a007a3bb4e38e32d9aa1e114",
      "dom_text": "dom/home.txt",
      "expect": "Home|Today|Inbox",
      "observed_ok": true,
      "receipt_id": "R01",
      "screenshot": "shots/home.png",
      "screenshot_sha256": "4e41d75accc7613f9ee3c7f9cd727b072aacd61d0e055e8be279f905a82fe7dd",
      "state": "home",
      "url": "http://127.0.0.1:3231/",
      "viewport": "1440x900"
    },
    {
      "action": "click nav link Inbox",
      "at": "2026-11-19T15:51:29Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "bbf4f6f8b6273196ea705dd2b2c2f4f662364e083ef1fa55b6c7475dde0cebd6",
      "dom_text": "dom/inbox-list.txt",
      "expect": "Linnea Castellanos",
      "observed_ok": true,
      "receipt_id": "R02",
      "screenshot": "shots/inbox-list.png",
      "screenshot_sha256": "256051c1e29de224b4b1e6f07b7d49a2186a546fc76925286bcad185073f8c92",
      "state": "inbox-list",
      "url": "http://127.0.0.1:3231/inbox",
      "viewport": "1440x900"
    },
    {
      "action": "click conversation Linnea Castellanos",
      "at": "2026-11-19T15:51:31Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "d32eb550b5187a04473fe2161ec0767634fcc8c4569a9144142f33b761ae6004",
      "dom_text": "dom/thread-open.txt",
      "expect": "Linnea Castellanos",
      "observed_ok": true,
      "receipt_id": "R03",
      "screenshot": "shots/thread-open.png",
      "screenshot_sha256": "a3ec7432c2fea4ebcde4a46b485f6f2805dd3184c2b62564a5b89e8fe420eeb0",
      "state": "thread-open",
      "url": "http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015",
      "viewport": "1440x900"
    },
    {
      "action": "fill reply, click Save draft",
      "at": "2026-11-19T15:51:33Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "63a270c42ad9d24fe8c4e63654df3b34b377ba233fcc8c05f4d2d550188295a2",
      "dom_text": "dom/draft-saved.txt",
      "expect": "Approve and queue|Draft",
      "observed_ok": true,
      "receipt_id": "R04",
      "screenshot": "shots/draft-saved.png",
      "screenshot_sha256": "2797268423e0cd5805a31ad76a0efed80617396d01b669fcd4a7781e94890e72",
      "state": "draft-saved",
      "url": "http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015",
      "viewport": "1440x900"
    },
    {
      "action": "click Approve and queue",
      "at": "2026-11-19T15:51:35Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "597404342f1f01fe7fb524660af120c6f851feb0599f67a72ae1c7986c075d51",
      "dom_text": "dom/approved-queued.txt",
      "expect": "Approved and queued",
      "observed_ok": true,
      "receipt_id": "R05",
      "screenshot": "shots/approved-queued.png",
      "screenshot_sha256": "5e3c66a1354d33500e84935016746e37a66bd3e8bfd42b317d5c5bf6c784cec9",
      "state": "approved-queued",
      "url": "http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015",
      "viewport": "1440x900"
    },
    {
      "action": "click nav link Agents",
      "at": "2026-11-19T15:51:36Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "41c5d0c8d926e9d67b1ed3464155dd0339c8a902f79ba16b4158b52e0d183b10",
      "dom_text": "dom/agents.txt",
      "expect": "Inquiry follow-up",
      "observed_ok": true,
      "receipt_id": "R06",
      "screenshot": "shots/agents.png",
      "screenshot_sha256": "e6839c635b8f7f8d85595be62f0c97980e6673bdd4312a78fdefc698e0ece1ea",
      "state": "agents",
      "url": "http://127.0.0.1:3231/agents",
      "viewport": "1440x900"
    },
    {
      "action": "set viewport 390x844, click nav link Inbox",
      "at": "2026-11-19T15:51:38Z",
      "build": {
        "adapter": "in-memory demo adapter (fictional tenant)",
        "git_head": "638a492cc21275791decf473a742d346b67af1dd",
        "next_build_id": "26a948cc7097",
        "repo": "zs-business/apps/dashboard"
      },
      "dom_sha256": "d5f2e06ffb164afebab7b40db9cdc150bd6b1c59e20cc092eac3f3d988182bd5",
      "dom_text": "dom/phone-inbox.txt",
      "expect": "Linnea Castellanos",
      "observed_ok": true,
      "receipt_id": "R07",
      "screenshot": "shots/phone-inbox.png",
      "screenshot_sha256": "12bec93d07e90f8e697f4c53f41467efc89103dfa53fecb44763627890c8882b",
      "state": "phone-inbox",
      "url": "http://127.0.0.1:3231/inbox",
      "viewport": "390x844"
    }
  ],
  "schema": "product-capture-1",
  "seconds": 11.4,
  "source": {
    "kind": "internal_rehearsal",
    "label_on_screen": "pilot build, invented business",
    "what": "zs-business owner dashboard, demo adapter, fictional tenant 'Halden & Rowe Fine Jewelry'",
    "why": "the ZAB-39 demo is not built yet; the real dashboard build stands in until it is"
  },
  "tool": "agent-browser (own session zab68-product-capture)",
  "url": "http://127.0.0.1:3231",
  "viewports": {
    "desktop": "1440x900",
    "phone": "390x844 @2x"
  }
}
{
  "exit": 0,
  "files": [
    ".cursorrules",
    "AGENTS.md",
    "CLAUDE.md",
    "assets",
    "extracted",
    "meta.json",
    "screenshots"
  ],
  "mode_note": "capture of the loopback URL is refused by the tool (HTTP 403 access-protection), so the page the live build served was mirrored to a local folder first",
  "ok": true,
  "output_dir": "assets/product-capture/hyperframes",
  "page": "http://127.0.0.1:3231/inbox",
  "stderr_tail": "hase.v1\",\"phase\":\"scaffold\",\"status\":\"completed\",\"remainingMs\":111182}\nHYPERFRAMES_CAPTURE_PHASE {\"schema\":\"hyperframes.capture.phase.v1\",\"phase\":\"complete\",\"status\":\"completed\",\"remainingMs\":111182}\n",
  "stdout_tail": "nge\": [\n        200,\n        800\n      ]\n    }\n  ],\n  \"animations\": {\n    \"webAnimations\": 0,\n    \"cssDeclarations\": 22,\n    \"scrollTargets\": 22,\n    \"cdpAnimations\": 16,\n    \"canvases\": 0\n  },\n  \"warnings\": [\n    \"2 referenced asset(s) are not in this capture (2 unavailable). A thin capture with no drops is a thin page; this one was truncated.\"\n  ],\n  \"lastPhase\": {\n    \"schema\": \"hyperframes.capture.phase.v1\",\n    \"phase\": \"complete\",\n    \"status\": \"completed\",\n    \"remainingMs\": 111182\n  }\n}\n",
  "tool": "hyperframes@0.9.70 capture --local-file"
}
     1	# Claims: every on-screen line, and what proves it
     2	
     3	Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and ticks the box at the end. An agent does not tick it.
     4	
     5	## Claims and proofs
     6	
     7	| id | claim | rests on | behaviours | proof | evidence ok |
     8	|---|---|---|---|---|---|
     9	| C01 | A person decides what goes to a customer. | Owner approval gate in the product | B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
    10	| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
    11	| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
    12	| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
    13	| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
    14	| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it. | Agents page statement | B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
    15	| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
    16	| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |
    17	
    18	## Every line of words on screen
    19	
    20	| scene | format | where | line | claim ids |
    21	|---|---|---|---|---|
    22	| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
    23	| s01-hook | 16x9 | support | A look at the owner dashboard we are piloting, drawn from the real build. | C01 |
    24	| s02-inbox | 16x9 | headline | Every request, one place. | C02 |
    25	| s02-inbox | 16x9 | support | Website requests and replies sit in one thread per customer. | C02 |
    26	| s03-thread | 16x9 | headline | The request arrives with its context. | C03 |
    27	| s03-thread | 16x9 | support | What the customer asked for, and the showroom visit they already booked. | C03 |
    28	| s04-draft | 16x9 | headline | A reply is written, then it waits. | C04 |
    29	| s04-draft | 16x9 | support | Saved as a draft first. Approving queues it for delivery by email. | C04 |
    30	| s05-approve | 16x9 | headline | Nothing sends until a person says yes. | C05 |
    31	| s05-approve | 16x9 | support | One tap on Approve and queue, and the reply is queued. | C05 |
    32	| s06-agents | 16x9 | headline | Helpers draft. Owners approve. | C06 |
    33	| s06-agents | 16x9 | support | Nothing they write reaches a customer until an owner approves it. | C06 |
    34	| s07-phone | 16x9 | headline | The same inbox, in a pocket. | C07 |
    35	| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
    36	| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
    37	| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
    38	| c01-hook | 9x16 | support | Drawn from the real pilot build. | C01 |
    39	| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
    40	| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
    41	| c04-agents | 9x16 | support | Owners approve every reply. | C06 |
    42	| c05-close | 9x16 | headline | A simplified recreation. | C08 |
    43	| c05-close | 9x16 | support | Invented business. Name and price not shown yet. | C08 |
    44	
    45	Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.
    46	
    47	## The nine rules, checked
    48	
    49	| rule | what it says | how this film meets it |
    50	|---|---|---|
    51	| 1 | Agents never publish | The film is a file. Nothing is posted by this pipeline. |
    52	| 2 | No result promises | No revenue, ranking, time or growth wording. HG7 scan clean. |
    53	| 3 | No prices until approved | `price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING. |
    54	| 5 | No tester material | Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter. |
    55	| 6 | No product name until picked | `name_approved` is false. The close scene shows NAME PENDING. |
    56	| 7 | No AI avatars or people | No person appears in any frame. broll-01 is a product shot with no person. |
    57	| 8 | Blur sensitive material | Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`. |
    58	| 9 | Nothing staged | The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`. |
    59	| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |
    60	
    61	## Machine gate (HG7)
    62	
    63	- Strings scanned from the plans of all three formats: 1104
    64	- Findings: 0
    65	- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).
    66	
    67	## Human tick (E2)
    68	
    69	Open. A person must read the table above against the film and fill this in. Until then the film is not cleared to post.
    70	
    71	- [ ] Claims reviewed against the footage by: ________________  date: __________
{
  "changed_scenes": [
    "s05-approve",
    "c03-approve"
  ],
  "formats": {
    "16x9": {
      "changed": [
        "s05-approve"
      ],
      "report": {
        "scenes": [
          {
            "differing_frames": 132,
            "frames": 150,
            "frames_v1": 150,
            "frames_v2": 150,
            "id": "s01-hook",
            "identical": false
          },
          {
            "differing_frames": 98,
            "frames": 240,
            "frames_v1": 240,
            "frames_v2": 240,
            "id": "s02-inbox",
            "identical": false
          },
          {
            "differing_frames": 104,
            "frames": 270,
            "frames_v1": 270,
            "frames_v2": 270,
            "id": "s03-thread",
            "identical": false
          },
          {
            "differing_frames": 203,
            "frames": 300,
            "frames_v1": 300,
            "frames_v2": 300,
            "id": "s04-draft",
            "identical": false
          },
          {
            "differing_frames": 297,
            "frames": 300,
            "frames_v1": 300,
            "frames_v2": 300,
            "id": "s05-approve",
            "identical": false
          },
          {
            "differing_frames": 40,
            "frames": 270,
            "frames_v1": 270,
            "frames_v2": 270,
            "id": "s06-agents",
            "identical": false
          },
          {
            "differing_frames": 26,
            "frames": 240,
            "frames_v1": 240,
            "frames_v2": 240,
            "id": "s07-phone",
            "identical": false
          },
          {
            "differing_frames": 116,
            "frames": 180,
            "frames_v1": 180,
            "frames_v2": 180,
            "id": "s08-close",
            "identical": false
          }
        ]
      }
    },
    "1x1": {
      "changed": [
        "c03-approve"
      ],
      "report": {
        "scenes": [
          {
            "differing_frames": 104,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c01-hook",
            "identical": false
          },
          {
            "differing_frames": 0,
            "frames": 180,
            "frames_v1": 180,
            "frames_v2": 180,
            "id": "c02-draft",
            "identical": true
          },
          {
            "differing_frames": 207,
            "frames": 210,
            "frames_v1": 210,
            "frames_v2": 210,
            "id": "c03-approve",
            "identical": false
          },
          {
            "differing_frames": 23,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c04-agents",
            "identical": false
          },
          {
            "differing_frames": 9,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c05-close",
            "identical": false
          }
        ]
      }
    },
    "9x16": {
      "changed": [
        "c03-approve"
      ],
      "report": {
        "scenes": [
          {
            "differing_frames": 112,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c01-hook",
            "identical": false
          },
          {
            "differing_frames": 115,
            "frames": 180,
            "frames_v1": 180,
            "frames_v2": 180,
            "id": "c02-draft",
            "identical": false
          },
          {
            "differing_frames": 206,
            "frames": 210,
            "frames_v1": 210,
            "frames_v2": 210,
            "id": "c03-approve",
            "identical": false
          },
          {
            "differing_frames": 61,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c04-agents",
            "identical": false
          },
          {
            "differing_frames": 82,
            "frames": 120,
            "frames_v1": 120,
            "frames_v2": 120,
            "id": "c05-close",
            "identical": false
          }
        ]
      }
    }
  },
  "method": "ffmpeg framemd5 of the decoded video frames of each scene interval, v1 against v2",
  "schema": "product-identity-1"
}

exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/envsafe.py && nl -ba 06-templates/motion/_tools/hg7.py | sed -n '1,280p' && rg -n 'post|publish|ANTHROPIC_API_KEY|api\\.anthropic\\.com|api\\.openai\\.com|subprocess|requests|urllib|token|password|secret|argv' 03-pipelines/product 06-templates/video/product-v1 -g '*.py' && rg --files assets/product-work assets/product-capture 08-audit | rg 'product|P08|E[1-4]|qc' | head -100" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
     1	"""HG7 text gate, shared by `mb` and daily-v1 `build.py`.
     2	
     3	One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
     4	`scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
     5	accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
     6	may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
     7	and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
     8	calls the `tesseract` binary when it is on PATH and says so when it is not.
     9	"""
    10	import json, re, shutil, subprocess, tempfile, unicodedata
    11	from pathlib import Path
    12	
    13	
    14	def norm(s):
    15	    s = unicodedata.normalize("NFKC", str(s))
    16	    s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    17	    return s
    18	
    19	
    20	def squash(s):
    21	    return re.sub(r"[^a-z0-9]+", "", norm(s).lower())
    22	
    23	
    24	def load_policy(brand_path, claims_path=None):
    25	    brand = json.loads(Path(brand_path).read_text())
    26	    claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    27	    spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    28	    names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    29	    names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    30	    return {
    31	        "name_gate": brand.get("name_approved") is not True,
    32	        "price_gate": brand.get("price_approved") is not True,
    33	        "names": names,
    34	        "phrases": spec["banned_phrases"],
    35	        "patterns": spec["banned_patterns"],
    36	        "price_patterns": spec.get("price_patterns", []),
    37	    }
    38	
    39	
    40	def scan_text(text, policy, where="text"):
    41	    """Return a list of finding strings for one piece of on-screen text."""
    42	    t = norm(text)
    43	    low = t.lower()
    44	    out = []
    45	    if policy["name_gate"]:
    46	        sq = squash(t)
    47	        for n in policy["names"]:
    48	            word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
    49	            sq_hit = len(squash(n)) >= 4 and squash(n) in sq
    50	            if word or sq_hit:
    51	                out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
    52	                break
    53	    for ph in policy["phrases"]:
    54	        if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
    55	            out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    56	    for pat in policy["patterns"]:
    57	        if re.search(pat, t, re.I):
    58	            out.append(f"{where}: banned pattern {pat}: {text!r}")
    59	    if policy["price_gate"]:
    60	        for pat in policy["price_patterns"]:
    61	            if re.search(pat, t, re.I):
    62	                out.append(f"{where}: shows a price (price_approved is false): {text!r}")
    63	                break
    64	    return out
    65	
    66	
    67	def walk_strings(obj, path=""):
    68	    if isinstance(obj, str):
    69	        yield path or "value", obj
    70	        # a JSON string (the caption block takes cues as one) may hide more text
    71	        s = obj.strip()
    72	        if s[:1] in "[{":
    73	            try:
    74	                yield from walk_strings(json.loads(s), path)
    75	            except ValueError:
    76	                pass
    77	    elif isinstance(obj, dict):
    78	        for k, v in obj.items():
    79	            yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    80	    elif isinstance(obj, (list, tuple)):
    81	        for i, v in enumerate(obj):
    82	            yield from walk_strings(v, f"{path}[{i}]")
    83	
    84	
    85	def scan_texts(pairs, policy):
    86	    """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    87	    pairs = list(pairs)
    88	    out = []
    89	    for where, text in pairs:
    90	        out += scan_text(text, policy, where)
    91	    joined = " ".join(t for _, t in pairs)
    92	    for kind in ("withheld product name", "shows a price"):
    93	        if not any(kind in f for f in out):
    94	            out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    95	    return out
    96	
    97	
    98	def ocr_available():
    99	    return shutil.which("tesseract") is not None
   100	
   101	
   102	def ocr_image(path):
   103	    r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
   104	    return r.stdout
   105	
   106	
   107	def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
   108	    """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
   109	    ocr = ocr or (ocr_image if ocr_available() else None)
   110	    if ocr is None:
   111	        return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
   112	    tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
   113	    tmp.mkdir(parents=True, exist_ok=True)
   114	    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
   115	    if r.returncode:
   116	        return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
   117	    frames = sorted(tmp.glob("f*.png"))
   118	    out = []
   119	    for i, f in enumerate(frames):
   120	        txt = ocr(f)
   121	        out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
   122	    return out, len(frames), "tesseract" if ocr is ocr_image else "custom"
06-templates/video/product-v1/template.py:3:The UI on screen is a simplified recreation of the real dashboard, drawn with our own tokens (05-brand/brand.json).
06-templates/video/product-v1/template.py:67:    "agent_desc": "Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email.",
06-templates/video/product-v1/template.py:76:    "phone_sub": "Website requests and your replies, one thread per customer.",
06-templates/video/product-v1/template.py:126:def tokens_css(brand: dict) -> str:
06-templates/video/product-v1/template.py:362:<style>{font_css()}{tokens_css(brand)}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)}}
03-pipelines/product/procs.py:4:import subprocess
03-pipelines/product/procs.py:9:def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
03-pipelines/product/procs.py:15:    return subprocess.run(argv, env=envsafe.tool_env(), **kw)
03-pipelines/product/procs.py:18:def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
03-pipelines/product/procs.py:25:    return subprocess.run(argv, env=env, **kw), report
03-pipelines/product/procs.py:32:def run_bytes(argv, **kw):
03-pipelines/product/procs.py:34:    import subprocess
03-pipelines/product/procs.py:36:    p = subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, **kw)
03-pipelines/product/fidelity.py:26:        ("B03", "The page says what the inbox is", ["Website requests and your replies, one thread per customer."])]},
03-pipelines/product/fidelity.py:40:        ("B13", "Helpers are listed with what each one does", ["Inquiry follow-up", "Looks for website booking requests nobody has answered and drafts a follow-up email."]),
03-pipelines/product/fidelity.py:47:    "inbox": "Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.",
03-pipelines/product/fidelity.py:115:         "Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. "
03-pipelines/product/jevcheck.py:32:    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
03-pipelines/product/capture.py:12:import subprocess
03-pipelines/product/capture.py:37:def ab(*args: str, timeout: int = 60) -> subprocess.CompletedProcess:
03-pipelines/product/capture.py:177:    import urllib.request
03-pipelines/product/capture.py:178:    from urllib.parse import urljoin
03-pipelines/product/capture.py:182:    html = urllib.request.urlopen(url + path, timeout=30).read().decode("utf-8", "replace")
03-pipelines/product/capture.py:189:            target.write_bytes(urllib.request.urlopen(urljoin(url, ref), timeout=30).read())
03-pipelines/product/capture.py:198:    """`hyperframes capture` on the real page: design tokens, fonts, a full-page plate, assets. It is the reference
03-pipelines/product/footage.py:79:             "note": "Footage of people needs a person's consent and a rights line before any public post (BRIEF rule 6)."}
03-pipelines/product/claims.py:15:    "C02": ("Website requests and replies sit in one thread per customer.", "Inbox list shows one conversation per customer", ["B01", "B03"], "capture R02, DOM text 'Website requests and your replies, one thread per customer.'"),
03-pipelines/product/claims.py:25:    ("1", "Agents never publish", "The film is a file. Nothing is posted by this pipeline."),
03-pipelines/product/claims.py:74:          "Open. A person must read the table above against the film and fill this in. Until then the film is not cleared to post.", "",
03-pipelines/product/plan.py:25:         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
03-pipelines/product/build.py:106:         "An agent never ticks it. The film is not cleared to post until this is done.", "who": "Alex, Meagan or Devin", "where": "claims.md"},
03-pipelines/product/build.py:137:        licence="Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
03-pipelines/product/build.py:138:        scope="Internal acceptance example. A person ticks claims.md and approves before any public post (BRIEF rule 6). Not for posting.",
03-pipelines/product/build.py:150:    mb.add_input(root / "05-brand/brand.json", "brand-tokens")
03-pipelines/product/build.py:167:    for name, argv in (("ffmpeg", ["ffmpeg", "-version"]), ("tesseract", ["tesseract", "--version"])):
03-pipelines/product/build.py:168:        p = procs.run(argv, timeout=20)
03-pipelines/product/tests/test_product.py:7:import subprocess
03-pipelines/product/tests/test_product.py:243:                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=64x64:r=30:d=2",
03-pipelines/product/tests/test_product.py:326:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=24:d=6",
03-pipelines/product/tests/test_product.py:351:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=30:d=2",
08-audit/reviews/P08-sol.md
08-audit/reviews/P08-brief.md
assets/product-capture/mirror/index.html
assets/product-work/qc/9x16/label-9x16-c02-draft.png
assets/product-work/qc/9x16/label-9x16-c04-agents.png
assets/product-work/qc/9x16/label-9x16-c05-close.png
assets/product-work/qc/9x16/label-9x16-c01-hook.png
assets/product-work/qc/9x16/label-9x16-c03-approve.png
assets/product-work/qc/16x9/label-16x9-s08-close.png
assets/product-work/qc/16x9/label-16x9-s03-thread.png
assets/product-work/qc/16x9/label-16x9-s04-draft.png
assets/product-work/qc/16x9/label-16x9-s01-hook.png
assets/product-work/qc/16x9/label-16x9-s06-agents.png
assets/product-work/qc/16x9/label-16x9-s05-approve.png
assets/product-work/qc/16x9/label-16x9-s07-phone.png
assets/product-work/qc/16x9/label-16x9-s02-inbox.png
assets/product-work/qc/v2/9x16/label-9x16-c02-draft.png
assets/product-work/qc/v2/9x16/label-9x16-c04-agents.png
assets/product-work/qc/v2/9x16/label-9x16-c05-close.png
assets/product-work/qc/v2/9x16/label-9x16-c01-hook.png
assets/product-work/qc/v2/9x16/label-9x16-c03-approve.png
assets/product-work/qc/v2/16x9/label-16x9-s08-close.png
assets/product-work/qc/v2/16x9/label-16x9-s03-thread.png
assets/product-work/qc/v2/16x9/label-16x9-s04-draft.png
assets/product-work/qc/v2/16x9/label-16x9-s01-hook.png
assets/product-work/qc/v2/16x9/label-16x9-s06-agents.png
assets/product-work/qc/v2/16x9/label-16x9-s05-approve.png
assets/product-work/qc/v2/16x9/label-16x9-s07-phone.png
assets/product-work/qc/v2/16x9/label-16x9-s02-inbox.png
assets/product-capture/mirror/_next/static/media/fedf4c9280b16369-s.p.woff2
assets/product-capture/mirror/_next/static/media/fedf4c9280b16369-s.p.woff2\
assets/product-work/qc/v2/1x1/label-1x1-c05-close.png
assets/product-work/qc/v2/1x1/label-1x1-c02-draft.png
assets/product-work/qc/v2/1x1/label-1x1-c03-approve.png
assets/product-work/qc/v2/1x1/label-1x1-c01-hook.png
assets/product-work/qc/v2/1x1/label-1x1-c04-agents.png
assets/product-work/qc/ocr-9x16/f0009.png
assets/product-work/qc/ocr-9x16/f0008.png
assets/product-work/qc/ocr-9x16/f0012.png
assets/product-work/qc/ocr-9x16/f0006.png
assets/product-work/qc/ocr-9x16/f0007.png
assets/product-work/qc/ocr-9x16/f0013.png
assets/product-work/qc/ocr-9x16/f0005.png
assets/product-work/qc/ocr-9x16/f0011.png
assets/product-work/qc/ocr-9x16/f0010.png
assets/product-work/qc/ocr-9x16/f0004.png
assets/product-work/qc/ocr-9x16/f0001.png
assets/product-work/qc/ocr-9x16/f0003.png
assets/product-work/qc/ocr-9x16/f0002.png
assets/product-capture/mirror/_next/static/chunks/main-app-db05d700b905a4e2.js
assets/product-capture/mirror/_next/static/chunks/polyfills-42372ed130431b0a.js
assets/product-capture/mirror/_next/static/chunks/1411-401272bee179a233.js
assets/product-capture/mirror/_next/static/chunks/8896-c787762f80909881.js
assets/product-capture/mirror/_next/static/chunks/7335-fae2eeef61424bbf.js
assets/product-capture/mirror/_next/static/chunks/cb9d67de-7419a9969e3372d5.js
assets/product-capture/mirror/_next/static/chunks/8159-1bcb06b33de488a0.js
assets/product-capture/mirror/_next/static/chunks/8275-79532950479f1b9d.js
assets/product-capture/mirror/_next/static/chunks/7805-30210654c45bf5c5.js
assets/product-capture/mirror/_next/static/chunks/webpack-606cea5e6d7d6615.js
assets/product-capture/mirror/_next/static/chunks/3110-64b26f0267eb748c.js
assets/product-capture/mirror/_next/static/chunks/5673-1f623f8d93fee010.js
assets/product-capture/mirror/_next/static/chunks/8250-a8978b615cce90b7.js
assets/product-capture/mirror/_next/static/chunks/9357-0e6ee0dbb3061860.js
assets/product-work/qc/1x1/label-1x1-c05-close.png
assets/product-work/qc/1x1/label-1x1-c02-draft.png
assets/product-work/qc/1x1/label-1x1-c03-approve.png
assets/product-work/qc/1x1/label-1x1-c01-hook.png
assets/product-work/qc/1x1/label-1x1-c04-agents.png
assets/product-work/qc/planted/planted-proj/meta.json
assets/product-work/qc/planted/planted-proj/index.html
assets/product-work/qc/planted/planted-proj/hyperframes.json
assets/product-capture/mirror/_next/static/chunks/app/not-found-5ef384b72dd01407.js
assets/product-capture/mirror/_next/static/chunks/2920-ebd89f0600b45029.js
assets/product-work/qc/planted/clean-ocr/f0033.png
assets/product-work/qc/planted/clean-ocr/f0027.png
assets/product-work/qc/planted/clean-ocr/f0026.png
assets/product-work/qc/planted/clean-ocr/f0032.png
assets/product-work/qc/planted/clean-ocr/f0018.png
assets/product-work/qc/planted/clean-ocr/f0024.png
assets/product-work/qc/planted/clean-ocr/f0030.png
assets/product-work/qc/planted/clean-ocr/f0031.png
assets/product-work/qc/planted/clean-ocr/f0025.png
assets/product-work/qc/planted/clean-ocr/f0019.png
assets/product-work/qc/planted/clean-ocr/f0021.png
assets/product-work/qc/planted/clean-ocr/f0009.png
assets/product-work/qc/planted/clean-ocr/f0008.png
assets/product-work/qc/planted/clean-ocr/f0020.png
assets/product-work/qc/planted/clean-ocr/f0022.png
assets/product-work/qc/planted/clean-ocr/f0023.png
assets/product-work/qc/planted/clean-ocr/f0012.png
assets/product-work/qc/planted/clean-ocr/f0006.png
assets/product-work/qc/planted/clean-ocr/f0007.png
assets/product-work/qc/planted/clean-ocr/f0013.png
assets/product-work/qc/planted/clean-ocr/f0005.png
assets/product-work/qc/planted/clean-ocr/f0011.png
assets/product-work/qc/planted/clean-ocr/f0010.png
assets/product-work/qc/planted/clean-ocr/f0004.png
assets/product-work/qc/planted/clean-ocr/f0014.png
assets/product-work/qc/planted/clean-ocr/f0028.png
assets/product-work/qc/planted/clean-ocr/f0029.png

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 03-pipelines/_lib/paths.py && nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,64p' && cat 07-outputs/acceptance-01/product/manifest.json 07-outputs/acceptance-01/product/rights.json && rg -n 'film_sha256|consistent|total|passed|created_at' 07-outputs/acceptance-01/product/jev.json && nl -ba 07-outputs/acceptance-01/product/v2/diff.md && rg --files assets/product-capture/hyperframes | head -35" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
{
  "ai_generated": true,
  "approval_ref": null,
  "content_digest": "27ab4be6ee6d87977d7771d5415329098849904f9610f52d1ca457c1fb83251e",
  "created_at": "2026-11-19T16:22:10Z",
  "footage": {
    "kind": "internal_rehearsal",
    "note": "hook is broll-01; all product screens are recreations of screen captures"
  },
  "higgsfield": [
    {
      "cost_probe": "reused, not regenerated: no credits spent by this run",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ],
  "inputs": [
    {
      "asset_id": "ast_7501ab0efcc7ac80ed0b",
      "role": "b-roll",
      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74"
    },
    {
      "bytes": 3457,
      "path": "../../../05-brand/brand.json",
      "role": "brand-tokens",
      "sha256": "a5ba46e29020aaa18b80cddde499ed92b5ddfd39579dc28b15110f5b8707b06a"
    },
    {
      "bytes": 32006,
      "path": "../../../06-templates/video/product-v1/template.py",
      "role": "template",
      "sha256": "1d6a92f8d6655c71a90c71a443ef30895a5a9525b13f5e555931a6a1e9ec1962"
    },
    {
      "bytes": 6473,
      "path": "capture/receipts.json",
      "role": "capture-receipts",
      "sha256": "72158333f6c5ed10a75485b35d34dc9fc7b83abf4c45b94ada8221f5ff20def4"
    }
  ],
  "internal_rehearsal": true,
  "judge": null,
  "models": [
    "claude-opus-5-5",
    "jev-1.14.0"
  ],
  "outputs": [
    {
      "bytes": 73351970,
      "path": "film-16x9.mp4",
      "role": "film-16x9",
      "sha256": "408bafc5149158c60646b133ee1d7627ffcab45adf85e0700fd6af9d56ae6ec5"
    },
    {
      "bytes": 790612,
      "path": "proxy-16x9.mp4",
      "role": "proxy-16x9",
      "sha256": "6845122ef7b4d011a0b9df4eeb2b5ed88733a460d498962e1bb7b294a3604ee3"
    },
    {
      "bytes": 27941448,
      "path": "vertical-9x16.mp4",
      "role": "film-9x16",
      "sha256": "af63ab671c2d6e6021c4fd6cc73b979eb3909921bea57ef011efd4b4d572ed23"
    },
    {
      "bytes": 403524,
      "path": "proxy-9x16.mp4",
      "role": "proxy-9x16",
      "sha256": "2adfe9d907c675d8e18d197f21938fd8f89593128e848810e98e8af94d188248"
    },
    {
      "bytes": 27807145,
      "path": "film-1x1.mp4",
      "role": "film-1x1",
      "sha256": "0929faed323e8e363603b92b5b8899fb8fedf80d4cd3458ad554b137f3be1c17"
    },
    {
      "bytes": 395952,
      "path": "proxy-1x1.mp4",
      "role": "proxy-1x1",
      "sha256": "8a14676767bd2009b0f37c41b9d1e9401e6e635af3bc7131dbb08abd88604ffa"
    },
    {
      "bytes": 15569,
      "path": "scenes.json",
      "role": "support",
      "sha256": "e34d499dc05f9bf034546c2d5f92f133ba3241fbf44e48195519dabf272b1ec0"
    },
    {
      "bytes": 8250,
      "path": "fidelity.md",
      "role": "support",
      "sha256": "ceec4f615ea90d2bf0c3365ae7355b04754ca130a3a7ce74c3b5395de2271390"
    },
    {
      "bytes": 5664,
      "path": "claims.md",
      "role": "support",
      "sha256": "7636a311673bfe61ad0c02d9100203db459d6b8b123cf9f0a9bcab3b141630c3"
    },
    {
      "bytes": 1328,
      "path": "rights.json",
      "role": "support",
      "sha256": "6300e8e03351165f23a419ce6c0664b0fa2c472263af227be917fd6086cf5527"
    },
    {
      "bytes": 2223,
      "path": "HUMAN-needed.json",
      "role": "support",
      "sha256": "515428bed1c4b948081626fd375e522bfe7336d37b7fd29a5fa7cb2d17d391a9"
    },
    {
      "bytes": 7578,
      "path": "jev.json",
      "role": "support",
      "sha256": "549075822ce29bdcc8c5a551c2f46d9658512d517759952292899eeb5c1362ba"
    }
  ],
  "pipeline": "product",
  "prompt_versions": {
    "product-filmmaker": "product-filmmaker-v1.0.0",
    "scenes": "v1",
    "template": "product-v1"
  },
  "qc": {
    "check": "engine product check",
    "note": "run it; it re-measures the shipped files"
  },
  "rights": {
    "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
    "inputs": [
      "05-brand/brand.json",
      "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)",
      "06-templates/video/product-v1/template.py",
      "07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build 26a948cc7097)",
      "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)",
      "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"
    ],
    "internal_rehearsal": true,
    "job_ids": [
      "25e3ae18-61c0-485d-85e1-00c825b1b83d"
    ],
    "licence": "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
    "scope": "Internal acceptance example. A person ticks claims.md and approves before any public post (BRIEF rule 6). Not for posting.",
    "source": "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
  },
  "run_id": "product-20261119T162209Z-18f309",
  "schema_version": 1,
  "tools": {
    "capture": "agent-browser + hyperframes capture",
    "encode": "cbr9000k-x264-slow-high-gop30-nalhrd-v1",
    "renderer": "hyperframes@0.9.70",
    "versions": {
      "ffmpeg": "ffmpeg version 9.0.2 Copyright (c) 2000-2026 the FFmpeg deve",
      "hyperframes": "hyperframes@0.9.70",
      "tesseract": "tesseract 5.5.4"
    }
  },
  "version": "v1"
}
{
  "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
  "inputs": [
    "05-brand/brand.json",
    "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)",
    "06-templates/video/product-v1/template.py",
    "07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build 26a948cc7097)",
    "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)",
    "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"
  ],
  "internal_rehearsal": true,
  "job_ids": [
    "25e3ae18-61c0-485d-85e1-00c825b1b83d"
  ],
  "licence": "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
  "scope": "Internal acceptance example. A person ticks claims.md and approves before any public post (BRIEF rule 6). Not for posting.",
  "source": "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
}
2:  "consistent": 6,
3:  "created_at": "2026-11-19T16:21:58Z",
6:  "film_sha256": "408bafc5149158c60646b133ee1d7627ffcab45adf85e0700fd6af9d56ae6ec5",
33:      "consistent": true,
46:      "film_sha256": "2bc0d353960d64037f666ae99de67d471985318215fdaf07e4e615ec3a6dba23",
66:      "consistent": true,
79:      "film_sha256": "f6195ae56af516c8e7929c10fcb6de940c312ffd62b049f49122c33375935fea",
99:      "consistent": true,
112:      "film_sha256": "8611da927e46552333370ed2e906c4cf5c54c7b6eb9920a4833fd9ef70af48c1",
132:      "consistent": true,
145:      "film_sha256": "e95e0bfb4eb210f07eddeeee82dac85c844364729e4df8e735f7ff06cc22f367",
165:      "consistent": true,
178:      "film_sha256": "dddfaa8ac7f7858189e71c709ada859c812df5ea712195d5894f4f20e734136c",
198:      "consistent": true,
211:      "film_sha256": "81aa7370f377aa92ef57bbd1c5bcb96e881ceae5f03650e310fce0bf298cfb6b",
218:  "passed": true,
220:  "total": 6
     1	# v1 to v2: what changed
     2	
     3	Only the scenes below changed. Every other scene is the same encoded segment, so its frames are identical (`identity.json` holds the per-scene frame hashes proof).
     4	
     5	## 16x9 / s05-approve
     6	- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
     7	- ring: `accent-alt` -> `accent`
     8	
     9	16x9: frame-identical scenes (0 of 8): 
    10	
    11	## 1x1 / c03-approve
    12	- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
    13	- ring: `accent-alt` -> `accent`
    14	
    15	1x1: frame-identical scenes (1 of 5): c02-draft
    16	
    17	## 9x16 / c03-approve
    18	- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
    19	- ring: `accent-alt` -> `accent`
    20	
    21	9x16: frame-identical scenes (0 of 5): 
assets/product-capture/hyperframes/meta.json
assets/product-capture/hyperframes/CLAUDE.md
assets/product-capture/hyperframes/extracted/tokens.json
assets/product-capture/hyperframes/extracted/response.json
assets/product-capture/hyperframes/extracted/icons-manifest.json
assets/product-capture/hyperframes/extracted/design-styles.json
assets/product-capture/hyperframes/extracted/fonts-manifest.json
assets/product-capture/hyperframes/extracted/animations.json
assets/product-capture/hyperframes/extracted/asset-descriptions.md
assets/product-capture/hyperframes/extracted/page.html
assets/product-capture/hyperframes/extracted/visible-text.txt
assets/product-capture/hyperframes/assets/fonts/fedf4c9280b16369-s.p.woff2
assets/product-capture/hyperframes/assets/svgs/svg-a087ad5d.svg
assets/product-capture/hyperframes/assets/svgs/svg-158ed321.svg
assets/product-capture/hyperframes/assets/svgs/contact-sheet.jpg
assets/product-capture/hyperframes/assets/svgs/svg-91cdd28b.svg
assets/product-capture/hyperframes/assets/svgs/svg-5c1ce856.svg
assets/product-capture/hyperframes/assets/svgs/svg-9303aefa.svg
assets/product-capture/hyperframes/assets/svgs/svg-76d98675.svg
assets/product-capture/hyperframes/assets/svgs/logo-203547df.svg
assets/product-capture/hyperframes/assets/svgs/svg-cc7bcee7.svg
assets/product-capture/hyperframes/assets/svgs/svg-09a4747d.svg
assets/product-capture/hyperframes/assets/svgs/svg-b15b2e69.svg
assets/product-capture/hyperframes/assets/svgs/svg-58099d9d.svg
assets/product-capture/hyperframes/assets/svgs/svg-82576c6e.svg
assets/product-capture/hyperframes/assets/svgs/logo-9d8c9a04.svg
assets/product-capture/hyperframes/assets/svgs/svg-791b3955.svg
assets/product-capture/hyperframes/assets/svgs/svg-4d638827.svg
assets/product-capture/hyperframes/AGENTS.md
assets/product-capture/hyperframes/screenshots/contact-sheet.jpg
assets/product-capture/hyperframes/screenshots/full-page.png
assets/product-capture/hyperframes/screenshots/scroll-100.png
assets/product-capture/hyperframes/screenshots/scroll-000.png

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
import sys,json,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,\"03-pipelines\")
from product import procs
out=Path.cwd()/\"07-outputs/acceptance-01/product\"
names={\"16x9\":\"film-16x9.mp4\",\"9x16\":\"vertical-9x16.mp4\",\"1x1\":\"film-1x1.mp4\"}
def decode(item):
    ver,aspect,name=item
    p=(out/ver/name) if ver else (out/name)
    r=procs.run([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-i\",str(p),\"-map\",\"0:v:0\",\"-f\",\"framemd5\",\"-\"],timeout=240)
    if r.returncode: raise RuntimeError(r.stderr[:200])
    return (ver,aspect),[ln.split(\",\")[-1].strip() for ln in r.stdout.splitlines() if ln and not ln.startswith(\"#\")]
items=[(v,a,n) for a,n in names.items() for v in (\"\",\"v2\")]
with ThreadPoolExecutor(max_workers=2) as pool: frames=dict(pool.map(decode,items))
s1=json.loads((out/\"scenes.json\").read_text())
changed=json.loads((out/\"v2/identity.json\").read_text())[\"changed_scenes\"]
for a,n in names.items():
    rows=[]
    for s in s1[\"formats\"][a][\"timeline\"]:
        st=int(round(s[\"start\"]*30)); en=st+int(round(s[\"dur\"]*30)); x=frames[(\"\",a)][st:en]; y=frames[(\"v2\",a)][st:en]
        rows.append({\"scene\":s[\"id\"],\"changed\":s[\"id\"] in changed,\"frames\":en-st,\"equal\":x==y and len(x)==en-st,\"different\":sum(i"'!=j for i,j in zip(x,y))})
    print(json.dumps({"aspect":a,"decoded_frames":[len(frames[(v,a)]) for v in ("","v2")],"comparison":rows}))
print(json.dumps({"jev_film_current":hashlib.sha256((out/"film-16x9.mp4").read_bytes()).hexdigest()==json.loads((out/"jev.json").read_text())["film_sha256"]}))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 16640ms:
{"aspect": "16x9", "decoded_frames": [1950, 1950], "comparison": [{"scene": "s01-hook", "changed": false, "frames": 150, "equal": true, "different": 0}, {"scene": "s02-inbox", "changed": false, "frames": 240, "equal": true, "different": 0}, {"scene": "s03-thread", "changed": false, "frames": 270, "equal": true, "different": 0}, {"scene": "s04-draft", "changed": false, "frames": 300, "equal": true, "different": 0}, {"scene": "s05-approve", "changed": true, "frames": 300, "equal": false, "different": 297}, {"scene": "s06-agents", "changed": false, "frames": 270, "equal": true, "different": 0}, {"scene": "s07-phone", "changed": false, "frames": 240, "equal": true, "different": 0}, {"scene": "s08-close", "changed": false, "frames": 180, "equal": true, "different": 0}]}
{"aspect": "9x16", "decoded_frames": [750, 750], "comparison": [{"scene": "c01-hook", "changed": false, "frames": 120, "equal": true, "different": 0}, {"scene": "c02-draft", "changed": false, "frames": 180, "equal": true, "different": 0}, {"scene": "c03-approve", "changed": true, "frames": 210, "equal": false, "different": 206}, {"scene": "c04-agents", "changed": false, "frames": 120, "equal": true, "different": 0}, {"scene": "c05-close", "changed": false, "frames": 120, "equal": true, "different": 0}]}
{"aspect": "1x1", "decoded_frames": [750, 750], "comparison": [{"scene": "c01-hook", "changed": false, "frames": 120, "equal": true, "different": 0}, {"scene": "c02-draft", "changed": false, "frames": 180, "equal": true, "different": 0}, {"scene": "c03-approve", "changed": true, "frames": 210, "equal": false, "different": 207}, {"scene": "c04-agents", "changed": false, "frames": 120, "equal": true, "different": 0}, {"scene": "c05-close", "changed": false, "frames": 120, "equal": true, "different": 0}]}
{"jev_film_current": true}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'Looks for website|Draft saved|Approved\\.|after 24|source' 07-outputs/acceptance-01/product/capture/dom/agents.txt 07-outputs/acceptance-01/product/fidelity.md && rg -n 'generateBuildId|BUILD_ID|git.*status|git.*diff|content.*hash|createHash' /Users/zero-suminc./projects/zs-business/apps/dashboard/next.config.* && cat 02-stack/versions.lock.json | head -45 && nl -ba 03-pipelines/stills/jevlib.py | sed -n '1,220p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/product/fidelity.md:52:| B09 | Saving shows a notice (transient; held by the product's own spec) | source: `Draft saved. Approve it to queue it for delivery.` | ok |
07-outputs/acceptance-01/product/fidelity.md:66:| B12 | Approving shows a notice (transient; held by the product's own spec) | source: `Approved. The reply is queued for delivery.` | ok |
07-outputs/acceptance-01/product/fidelity.md:78:| B13 | Helpers are listed with what each one does | dom: `Inquiry follow-up`; `Looks for website booking requests nobody has answered and drafts a follow-up email.` | ok |
07-outputs/acceptance-01/product/capture/dom/agents.txt:7:Looks for website booking requests nobody has answered and drafts a follow-up email.
6:process.env.ZS_BUILD_ID ||= randomBytes(6).toString("hex");
7:const buildId = process.env.ZS_BUILD_ID;
44:  generateBuildId: () => buildId,
49:    NEXT_PUBLIC_BUILD_ID: buildId,
{
  "schema_version": 1,
  "pinned_on": "2026-11-19",
  "note": "engine doctor compares each installed tool with this file. Policies: exact, prefix, min. A person changes a pin; agents do not.",
  "tools": {
    "hyperframes": {
      "version": "0.9.70", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["npx", "--yes", "hyperframes@0.9.70", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)", "timeout": 120},
      "role": "HTML to video render and `hyperframes diff`; always call it as hyperframes@0.9.70"
    },
    "ffmpeg": {
      "version": "9.0.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["ffmpeg", "-version"], "regex": "ffmpeg version (\\d+\\.\\d+(?:\\.\\d+)?)"},
      "role": "encode, mux, loudness, frame QC"
    },
    "ffprobe": {
      "version": "9.0.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["ffprobe", "-version"], "regex": "ffprobe version (\\d+\\.\\d+(?:\\.\\d+)?)"},
      "role": "decode check before any file is published"
    },
    "whisper-cli": {
      "version": "1.9.5_2", "policy": "exact",
      "probe": {"kind": "realpath", "exe": "whisper-cli", "regex": "whisper\\.cpp/([^/]+)/"},
      "files": [
        {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
         "bytes": 1624555275, "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"}
      ],
      "role": "word-level captions; model large-v3-turbo"
    },
    "higgsfield": {
      "version": "1.2.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["higgsfield", "--version"], "regex": "higgsfield (\\d+\\.\\d+\\.\\d+)"},
      "role": "image and video generation on subscription credits; `generate cost` before every job"
    },
    "claude": {
      "version": "2.1.328", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["claude", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
      "role": "Claude models on the Max subscription (`claude -p`)"
    },
    "codex": {
      "version": "0.170.0", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["codex", "--version"], "regex": "codex-cli (\\d+\\.\\d+\\.\\d+)"},
      "role": "GPT-6.1 Sol review and scoring (`codex exec ... < /dev/null`)"
    },
    "agy": {
     1	"""Jev (TypeSafe) calls for the stills pipeline: choice and yes/no questions about images, logged to the run log.
     2	
     3	Jev takes PNG or JPEG with both sides from 280 to 1568 px and no EXIF. It judges; it never writes copy.
     4	Every call goes through the `jev-decide` CLI (host `jev-mcp`) and is written to data/runs.jsonl.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import math
    10	import random
    11	import shutil
    12	import subprocess
    13	from pathlib import Path
    14	
    15	from _lib import models
    16	
    17	from . import procs
    18	
    19	JEV_MODEL_LABEL = "jev-1.14.0"
    20	JEV_KEYS = ("TYPESAFE_API_KEY",)   # the one approved vendor key `jev-decide` may read; no billed key is ever kept
    21	
    22	
    23	class JevCallError(RuntimeError):
    24	    pass
    25	
    26	
    27	def ask(state: dict, questions: dict, images: dict[str, Path], *, step: str, handle=None, timeout: float = 90.0,
    28	        runner=None) -> dict:
    29	    """Return {"model", "answers": {qid: answer}}. `runner(payload_json) -> stdout` is for tests."""
    30	    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
    31	                          "images": {k: str(v) for k, v in images.items()}})
    32	    ok, err, doc = True, None, {}
    33	    env_report = procs.child_env_report(JEV_KEYS)
    34	    try:
    35	        if runner is not None:
    36	            raw = runner(payload)
    37	        else:
    38	            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
    39	            if p.returncode != 0:
    40	                raise JevCallError(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
    41	            raw = p.stdout
    42	        doc = json.loads(raw)
    43	        if not isinstance(doc.get("answers"), dict):
    44	            raise JevCallError("jev-decide returned no answers")
    45	    except (JevCallError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
    46	        ok, err = False, f"{type(exc).__name__}: {exc}"
    47	    models.record_external_call(host="jev-mcp", model=JEV_MODEL_LABEL, pipeline="stills", step=step,
    48	                                prompt=json.dumps({"state": state, "questions": questions}), ok=ok, error=err,
    49	                                handle=handle, env_report=env_report)
    50	    if not ok:
    51	        raise JevCallError(err or "jev failed")
    52	    return doc
    53	
    54	
    55	def shuffled_options(true_text: str, distractors: list[str], seed: str) -> tuple[dict[str, str], str]:
    56	    """({label: text}, true_label) with a stable shuffle, so the right answer is not always first."""
    57	    texts = [true_text, *distractors]
    58	    order = list(range(len(texts)))
    59	    random.Random(seed).shuffle(order)
    60	    labels = {f"opt{n + 1}": texts[i] for n, i in enumerate(order)}
    61	    true_label = next(k for k, v in labels.items() if v == true_text)
    62	    return labels, true_label
    63	
    64	
    65	def resize_png(src: Path, dst: Path, w: int, h: int, *, crop: tuple[int, int, int, int] | None = None,
    66	               flags: str = "lanczos") -> Path:
    67	    """ffmpeg resize (optional crop x,y,w,h first). The output has no metadata."""
    68	    if shutil.which("ffmpeg") is None:
    69	        raise JevCallError("ffmpeg is not installed")
    70	    vf = []
    71	    if crop:
    72	        cx, cy, cw, ch = crop
    73	        vf.append(f"crop={cw}:{ch}:{cx}:{cy}")
    74	    vf.append(f"scale={w}:{h}:flags={flags}")
    75	    dst.parent.mkdir(parents=True, exist_ok=True)
    76	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", ",".join(vf), "-frames:v", "1",
    77	           "-map_metadata", "-1", str(dst)]
    78	    r = procs.run(cmd, timeout=60)
    79	    if r.returncode != 0:
    80	        raise JevCallError(f"ffmpeg resize failed: {r.stderr.strip()[:200]}")
    81	    return dst
    82	
    83	
    84	def choice_of(answer: dict, labels) -> tuple[str, float, dict]:
    85	    """(label, probability of that label, all probabilities). Raises when the answer is not a valid choice."""
    86	    label = answer.get("choice")
    87	    probs = answer.get("probabilities") or {}
    88	    if label not in labels:
    89	        raise JevCallError(f"unexpected choice {label!r}")
    90	    return label, float(probs.get(label, 0.0)), {k: float(v) for k, v in probs.items()}
    91	
    92	
    93	def distribution_problems(probs: dict, labels, chosen: str | None = None, *, tol: float = 0.03) -> list[str]:
    94	    """A recorded answer distribution must be complete, finite, in [0, 1], sum to 1 (within `tol`) and have
    95	    `chosen` as its top entry. Returns the problems (empty list = valid)."""
    96	    out = []
    97	    if not isinstance(probs, dict) or set(probs) != set(labels):
    98	        return [f"the answer distribution does not cover exactly the offered options ({sorted(probs) if isinstance(probs, dict) else probs!r})"]
    99	    vals = []
   100	    for k, v in probs.items():
   101	        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 1:
   102	            out.append(f"probability for {k!r} is not a finite number in [0, 1]: {v!r}")
   103	        else:
   104	            vals.append(float(v))
   105	    if out:
   106	        return out
   107	    if abs(sum(vals) - 1.0) > tol:
   108	        out.append(f"the probabilities sum to {sum(vals):.3f}, not 1")
   109	    if chosen is not None:
   110	        if chosen not in probs:
   111	            out.append(f"the chosen option {chosen!r} is not among the options")
   112	        elif probs[chosen] < max(vals) - 1e-9:
   113	            out.append(f"the chosen option {chosen!r} is not the most probable one")
   114	    return out

codex
Decoded-frame comparison confirms the current films preserve every unaffected v2 scene. The saved `identity.json` and `diff.md` are stale and contradict that result. I also traced an HG4 gap: the OCR helper starts subprocesses outside the cleaned-environment wrapper.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import sys,json,hashlib
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,\"03-pipelines\")
from product import checks,plan,fidelity,claims
out=Path(\"07-outputs/acceptance-01/product\")
for ver in (\"\",\"v2\"):
    folder=out/ver
    m=json.loads((folder/\"manifest.json\").read_text())
    diffs=[]
    for r in m[\"outputs\"]:
        p=folder/r[\"path\"]
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()"'!=r["sha256"]: diffs.append(r["path"])
    print(json.dumps({"version":ver or "v1","manifest_output_mismatches":diffs}))
ev=fidelity.evaluate()
print(json.dumps({"current_fidelity":[ev["behaviours_ok"],ev["behaviours_total"]],"failed":[b["id"] for s in ev["states"] for b in s.get("behaviours",[]) if not b["ok"]]}))
j={"passed":True,"film_sha256":hashlib.sha256((out/"film-16x9.mp4").read_bytes()).hexdigest(),"pairs":[],"consistent":0,"total":0}
print(json.dumps({"empty_forged_jev_passes_qc_predicate":bool(j.get("passed")) and j["film_sha256"]==hashlib.sha256((out/"film-16x9.mp4").read_bytes()).hexdigest()}))
fake="evidence ok'"\\n- [x] agent tick\"
print(json.dumps({\"forged_claims_passes_machine_predicate\":\"| NO |\" not in fake and \"evidence ok\" in fake,\"forged_claims_closes_human_pending\":\"- [x]\" in fake}))
rec=fidelity.load_receipts()
keep={\"inbox-list\",\"draft-saved\",\"approved-queued\"}
rec[\"receipts\"]=[r for r in rec[\"receipts\"] if r[\"state\"] in keep]
with patch.object(fidelity,\"load_receipts\",return_value=rec):
    small=fidelity.evaluate()
states=[s for s in small[\"states\"] if \"behaviours\" in s]
print(json.dumps({\"missing_receipts\":[\"thread-open\",\"agents\",\"phone-inbox\"],\"remaining_behaviours\":[small[\"behaviours_ok\"],small[\"behaviours_total\"]],\"passes_qc_behaviour_predicate\":small[\"behaviours_ok\"]==small[\"behaviours_total\"] and small[\"behaviours_total\"]>0,\"passes_qc_state_predicate\":len(states)>=3 and all(s[\"files_match_receipt\"] and s.get(\"receipt\") and small[\"build\"].get(\"next_build_id\") for s in states)}))
with patch.object(checks,\"framemd5\",side_effect=[[\"x\"]*30,[\"x\"]*30,[\"a\"]*30,[\"b\"]*30]):
    report=checks.identity_report(Path(\"v1\"),Path(\"v2\"),[{\"id\":\"a\",\"start\":0,\"dur\":1},{\"id\":\"b\",\"start\":1,\"dur\":1},{\"id\":\"unverified\",\"start\":2,\"dur\":1}],[{\"id\":\"a\"},{\"id\":\"b\"}])
    print(json.dumps({\"truncated_v2_timeline_identity_checks\":checks.identity_checks(\"test\",report,[\"b\"])}))
brand=plan.load_brand()
spec=plan.default_scenes()[\"formats\"][\"16x9\"][\"scenes\"][1]
with patch.object(plan,\"sha256_file\",return_value=\"unchanged\"):
    a=plan.scene_hash(spec,\"16x9\")
print(json.dumps({\"claims_lines\":len(claims.lines_of(json.loads((out/\"scenes.json\").read_text())))}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 183ms:
{"version": "v1", "manifest_output_mismatches": []}
{"version": "v2", "manifest_output_mismatches": []}
{"current_fidelity": [15, 15], "failed": []}
{"empty_forged_jev_passes_qc_predicate": true}
{"forged_claims_passes_machine_predicate": true, "forged_claims_closes_human_pending": true}
{"missing_receipts": ["thread-open", "agents", "phone-inbox"], "remaining_behaviours": [9, 9], "passes_qc_behaviour_predicate": true, "passes_qc_state_predicate": true}
{"truncated_v2_timeline_identity_checks": [{"id": "test.v2-identical", "rubric": "E1", "name": "v2: unaffected scenes frame-identical to v1", "pass": true, "value": "1 of 1 scenes identical (30 frames)", "limit": "all", "detail": ""}, {"id": "test.v2-changed", "rubric": "E1", "name": "v2: the revised scene differs from v1", "pass": true, "value": "b 30 frames differ", "limit": "differs", "detail": ""}]}
{"claims_lines": 22}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files assets/generated/broll-01 && rg -n 'broll-01|25e3ae18|ast_7501ab0efcc7ac80ed0b|product-bed' assets/INDEX.json data/spend.jsonl data/assets.jsonl data/runs.jsonl | head -35 && nl -ba /Users/zero-suminc./projects/zs-business/apps/dashboard/next.config.ts | head -62 && git rev-parse --short HEAD && rg -n 'devszerosum|claims-tick|CLAIM' 03-pipelines/_lib/gates.py 03-pipelines/gates -g '*.py'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
assets/generated/broll-01/create.raw.txt
assets/generated/broll-01/manifest.json
assets/generated/broll-01/rights.json
assets/generated/broll-01/weekly-cap.json
assets/generated/broll-01/job.json
assets/generated/broll-01/ticket-note.md
assets/generated/broll-01/create.json
assets/generated/broll-01/cost-probe.txt
assets/generated/broll-01/USE.md
assets/generated/broll-01/frames/frame-1.png
assets/generated/broll-01/frames/frame-3.png
assets/generated/broll-01/frames/frame-2.png
assets/generated/broll-01/frames/frame-5.png
assets/generated/broll-01/frames/frame-4.png
assets/generated/broll-01/jev-frames.json
assets/generated/broll-01/intent.json
assets/INDEX.json:10:      "path": "../../../zs-agent-business/marketing-engine/assets/audio/product-bed-25s.m4a",
assets/INDEX.json:36:      "id": "ast_7501ab0efcc7ac80ed0b",
assets/INDEX.json:38:        "25e3ae18-61c0-485d-85e1-00c825b1b83d"
assets/INDEX.json:42:      "path": "../../../zs-agent-business/marketing-engine/assets/generated/broll-01/clip.mp4",
assets/INDEX.json:44:      "rights_note": "Rights: inputs the text prompt only; source Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d; licence Higgsfield subscription terms; scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI (Jev frame check passed)",
assets/INDEX.json:48:      "source": "higgsfield:seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"
assets/INDEX.json:57:      "path": "../../../zs-agent-business/marketing-engine/assets/audio/product-bed-65s.m4a",
data/assets.jsonl:2:{"ai_generated": true, "bytes": 997147, "created_at": "2026-11-19T12:02:14.896Z", "id": "ast_7501ab0efcc7ac80ed0b", "idempotency_key": "sha256:b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74", "job_ids": ["25e3ae18-61c0-485d-85e1-00c825b1b83d"], "kind": "generative-broll", "licence": "Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post", "path": "../../../zs-agent-business/marketing-engine/assets/generated/broll-01/clip.mp4", "rights_note": "Rights: inputs the text prompt only; source Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d; licence Higgsfield subscription terms; scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI (Jev frame check passed)", "scope": "internal b-roll, no person, no UI", "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74", "source_url": "higgsfield:seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"}
data/assets.jsonl:3:{"ai_generated": false, "bytes": 1588205, "created_at": "2026-11-19T16:07:52.423Z", "id": "ast_ee04ba367de4ae6ba787", "idempotency_key": "sha256:0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf", "kind": "audio", "licence": "own work (ZeroSum-Solutions)", "path": "../../../zs-agent-business/marketing-engine/assets/audio/product-bed-65s.m4a", "rights_note": "code-synthesised A-minor pad and pluck, no sample, no generated audio, no third-party material", "scope": "product film P08 (ZAB-68)", "sha256": "0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf", "source_url": "original bed written in code, 03-pipelines/product/music.py"}
data/assets.jsonl:4:{"ai_generated": false, "bytes": 611865, "created_at": "2026-11-19T16:07:52.560Z", "id": "ast_1c48c6995b277184b1f0", "idempotency_key": "sha256:c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f", "kind": "audio", "licence": "own work (ZeroSum-Solutions)", "path": "../../../zs-agent-business/marketing-engine/assets/audio/product-bed-25s.m4a", "rights_note": "code-synthesised A-minor pad and pluck, no sample, no generated audio, no third-party material", "scope": "product film P08 (ZAB-68)", "sha256": "c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f", "source_url": "original bed written in code, 03-pipelines/product/music.py"}
data/spend.jsonl:1:{"amount": 22.5, "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits", "created_at": "2026-11-19T12:02:08.081Z", "id": "spn_238634860ee31427ecc4", "idempotency_key": "higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d", "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d", "model": "seedance_2_0", "package": "P07", "purpose": "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "unit": "credits", "vendor": "higgsfield"}
     1	import { randomBytes } from "node:crypto";
     2	import type { NextConfig } from "next";
     3	
     4	// One ID per build, shared with the build workers through the environment. The service
     5	// worker is registered as /sw.js?v=<id>, so each build installs a fresh offline cache.
     6	process.env.ZS_BUILD_ID ||= randomBytes(6).toString("hex");
     7	const buildId = process.env.ZS_BUILD_ID;
     8	
     9	/**
    10	 * Sent on every dashboard response, pages and /api alike: no other site may frame the
    11	 * dashboard (clickjacking). There is no script-src: Next's hydration runs inline scripts,
    12	 * and a nonce would make every page dynamic.
    13	 */
    14	export const SECURITY_HEADERS = [
    15	  { key: "Content-Security-Policy", value: "frame-ancestors 'none'; base-uri 'self'; object-src 'none'" },
    16	  { key: "X-Frame-Options", value: "DENY" },
    17	  { key: "X-Content-Type-Options", value: "nosniff" },
    18	  { key: "Referrer-Policy", value: "same-origin" },
    19	];
    20	
    21	const config: NextConfig = {
    22	  reactStrictMode: true,
    23	  // next dev would otherwise write apps/dashboard/AGENTS.md when it detects a coding agent.
    24	  agentRules: false,
    25	  // @zs/contracts ships TypeScript source with NodeNext-style ".js" import specifiers.
    26	  // Turbopack cannot map those to ".ts" files yet, so dev and build run on webpack.
    27	  transpilePackages: ["@zs/contracts"],
    28	  experimental: { extensionAlias: { ".js": [".ts", ".tsx", ".js"] } },
    29	  // The build type-checks too, so a type error never ships.
    30	  typescript: { ignoreBuildErrors: false },
    31	  poweredByHeader: false,
    32	  async headers() {
    33	    return [
    34	      // Not the embedded app (/shopify/app): Shopify's admin must frame it, so its route sends its own policy for the
    35	      // shop that asks, and no X-Frame-Options (connections.md C-21).
    36	      { source: "/((?!shopify/app(?:/|$)).*)", headers: SECURITY_HEADERS },
    37	      // Google's code is in this address: the page it redirects to must not get it as a Referer.
    38	      // Later entries win for the same header (google-calendar.md G-2).
    39	      { source: "/api/calendar/google/callback", headers: [{ key: "Referrer-Policy", value: "no-referrer" }] },
    40	    ];
    41	  },
    42	  // e2e:live builds into its own folder so it can run next to the demo build.
    43	  distDir: process.env.NEXT_DIST_DIR || ".next",
    44	  generateBuildId: () => buildId,
    45	  // Public values only. ZS_API_URL and the Supabase settings stay on the server (app/api proxy);
    46	  // the browser learns only whether to use it.
    47	  env: {
    48	    NEXT_PUBLIC_API_MODE: process.env.ZS_API_URL?.trim() ? "live" : "demo",
    49	    NEXT_PUBLIC_BUILD_ID: buildId,
    50	  },
    51	};
    52	
    53	export default config;
161dc06
rg: 03-pipelines/_lib/gates.py: No such file or directory (os error 2)
rg: 03-pipelines/gates: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import sys,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,\"03-pipelines\")
from product import checks,build
out=Path(\"07-outputs/acceptance-01/product\")
def inspect(item):
    ver,aspect=item; base=out/ver; video=base/build.OUT_NAMES[aspect]; proxy=base/build.PROXY_NAMES[aspect]
    info=checks.probe(video); loud=checks.measure_loudness(video)
    cs=checks.container_checks(aspect,info,proxy=checks.probe(proxy),proxy_size=proxy.stat().st_size)+checks.loudness_checks(aspect,loud)
    return {\"version\":ver or \"v1\",\"aspect\":aspect,\"duration\":info[\"format\"][\"duration\"],\"loudness\":loud,\"failed\":[c[\"id\"] for c in cs if not c[\"pass\"]]}
with ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(inspect,[(v,a) for v in (\"\",\"v2\") for a in build.OUT_NAMES]): print(json.dumps(result),flush=True)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 617ms:
{"version": "v1", "aspect": "16x9", "duration": "65.000000", "loudness": {"integrated": -13.9, "true_peak": -4.6}, "failed": []}
{"version": "v1", "aspect": "9x16", "duration": "25.000000", "loudness": {"integrated": -13.9, "true_peak": -5.1}, "failed": []}
{"version": "v1", "aspect": "1x1", "duration": "25.000000", "loudness": {"integrated": -13.9, "true_peak": -5.1}, "failed": []}
{"version": "v2", "aspect": "16x9", "duration": "65.000000", "loudness": {"integrated": -13.9, "true_peak": -4.6}, "failed": []}
{"version": "v2", "aspect": "9x16", "duration": "25.000000", "loudness": {"integrated": -13.9, "true_peak": -5.1}, "failed": []}
{"version": "v2", "aspect": "1x1", "duration": "25.000000", "loudness": {"integrated": -13.9, "true_peak": -5.1}, "failed": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 05-brand/claims.md && cat assets/generated/broll-01/jev-frames.json && nl -ba 07-outputs/acceptance-01/product/v2/identity.json | head -60 && rg --files 03-pipelines | rg 'gate|approv|claims|manifest' && rg -n 'CLAIM|claims' 03-pipelines/approval* 03-pipelines/gate* -g '*.py'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
# Claims

Version 0.1.0-prename. What we may say, what we may not, and what has to be true before a claim ships. The nine cut rules come from `.claude/skills/cut-build-video/SKILL.md`. The QC gate (P4) and the cut pipeline read the machine-readable list at the bottom.

## The nine rules (never bend)

1. A person reviews and posts. Agents never publish, schedule or upload.
2. No revenue, ranking or result promises, in words or on screen.
3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
4. Alex's other business never appears: no name, studio, products, or anything in the background.
5. No client or tester material without their written permission on the ticket.
6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
7. No AI avatars and no AI-generated people (ZAB-54 is open).
8. Blur or cut anything sensitive on screen.
9. Nothing staged, and nothing out of order that changes what happened.

## Claims we can make (with the proof each one needs)

| Claim | Proof required before it ships |
|---|---|
| "Three friends building in public, one video a day" | none beyond the calendar |
| "N agents / N checks / N days" (a real number) | the number is visible in the footage, the repo or a log the reviewer can open |
| "It works / it's live / it's green" | the screen shows it working at that moment in the video |
| "It broke / we got stuck" | true, and shown. Stuck is a fine story |
| "We built X in Y hours" | the commit or log timestamps show it |
| "An agent did X without being asked" | the trace is on screen or in the cut sheet |

## Claims we never make

- Anything about income, customers, growth, ranking, "top", "best", "#1", "guaranteed" or "results".
- "Anyone can start a business in N minutes" or any time-to-result promise.
- Comparisons to named competitors, or statements about another company's product.
- Testimonials or tester quotes without written permission on the ticket.
- That a person is replaced, or that an AI is a person.
- Health, legal, tax or financial advice.
- The product name or any price while its flag in `brand.json` is false.

## Withheld state

When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.

## Machine-readable (read by `mb lint-copy`, `build.py` and the QC gate)

`price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.

```json
{
  "banned_phrases": [
    "guaranteed",
    "make money",
    "get rich",
    "passive income",
    "10x",
    "game-changer",
    "game changer",
    "revolutionize",
    "disrupt",
    "this changes everything",
    "stay tuned",
    "like and follow",
    "number one",
    "#1",
    "best in",
    "top rated",
    "results",
    "earn",
    "income",
    "revenue",
    "profit"
  ],
  "banned_patterns": [
    "\\b\\d+\\s?%\\s?(off|more|growth|roi)\\b"
  ],
  "blocked_while_flag_false": {
    "name_approved": [
      "{brand.name}",
      "{brand.product_name}"
    ],
    "price_approved": [
      "any currency amount"
    ]
  },
  "price_patterns": [
    "[$€£¥]\\s?\\d",
    "\\d\\s?(usd|dollars|bucks)\\b",
    "\\b\\d[\\d,.]*\\s?(per|a|/)\\s?(month|mo|year|yr|seat|user)\\b"
  ]
}
```
{
  "clip": {
    "duration_s": 5.042,
    "fps": "24/1",
    "has_audio": false,
    "height": 720,
    "width": 1280
  },
  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
  "frames": [
    {
      "file": "frame-1.png",
      "person": 0.03,
      "png_sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e",
      "scene": 0.95,
      "ui": 0.05
    },
    {
      "file": "frame-2.png",
      "person": 0.03,
      "png_sha256": "230d09a64b06903ad4414036da0363d00937d417f29ee1b97d309e68565f1047",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-3.png",
      "person": 0.03,
      "png_sha256": "393f95524230c5396c1c047565c4e7cd7975b6466dda8f673356f2a78ff2a0d2",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-4.png",
      "person": 0.03,
      "png_sha256": "00b27502345298371582d00b16c738f780841905dddf375e1f83d5eaafa1bf4f",
      "scene": 0.96,
      "ui": 0.06
    },
    {
      "file": "frame-5.png",
      "person": 0.03,
      "png_sha256": "244e6f6beca8a3675c36f84eda0e77828d55f6a7a584f8e2db0e295df97e06f0",
      "scene": 0.97,
      "ui": 0.06
    }
  ],
  "has_audio": false,
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
  "limits": {
    "max_person": 0.2,
    "max_ui": 0.2,
    "min_scene": 0.5
  },
  "passed": true,
  "problems": [],
  "reused_from_earlier_run": true,
  "schema": "broll-jev-v2"
}
     1	{
     2	  "changed_scenes": [
     3	    "s05-approve",
     4	    "c03-approve"
     5	  ],
     6	  "formats": {
     7	    "16x9": {
     8	      "changed": [
     9	        "s05-approve"
    10	      ],
    11	      "report": {
    12	        "scenes": [
    13	          {
    14	            "differing_frames": 132,
    15	            "frames": 150,
    16	            "frames_v1": 150,
    17	            "frames_v2": 150,
    18	            "id": "s01-hook",
    19	            "identical": false
    20	          },
    21	          {
    22	            "differing_frames": 98,
    23	            "frames": 240,
    24	            "frames_v1": 240,
    25	            "frames_v2": 240,
    26	            "id": "s02-inbox",
    27	            "identical": false
    28	          },
    29	          {
    30	            "differing_frames": 104,
    31	            "frames": 270,
    32	            "frames_v1": 270,
    33	            "frames_v2": 270,
    34	            "id": "s03-thread",
    35	            "identical": false
    36	          },
    37	          {
    38	            "differing_frames": 203,
    39	            "frames": 300,
    40	            "frames_v1": 300,
    41	            "frames_v2": 300,
    42	            "id": "s04-draft",
    43	            "identical": false
    44	          },
    45	          {
    46	            "differing_frames": 297,
    47	            "frames": 300,
    48	            "frames_v1": 300,
    49	            "frames_v2": 300,
    50	            "id": "s05-approve",
    51	            "identical": false
    52	          },
    53	          {
    54	            "differing_frames": 40,
    55	            "frames": 270,
    56	            "frames_v1": 270,
    57	            "frames_v2": 270,
    58	            "id": "s06-agents",
    59	            "identical": false
    60	          },
03-pipelines/judge/tests/test_pack_gates.py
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
03-pipelines/product/claims.py
03-pipelines/_lib/manifest.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/intel/approval.py
03-pipelines/intel/tests/test_intel_approval.py
rg: 03-pipelines/approval*: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import sys,json,subprocess,os
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,\"03-pipelines\")
from product import plan,build
hg=plan.load_hg7()
calls=[]
def pretend(argv,**kw):
    calls.append({\"program\":argv[0],\"has_explicit_env\":\"env\" in kw,\"would_inherit_billed_key\":\"env\" not in kw and bool(os.environ.get(\"ANTHROPIC_API_KEY\"))})
    return subprocess.CompletedProcess(argv,0,stdout=\"SIMPLIFIED RECREATION\",stderr=\"\")
with patch.dict(os.environ,{\"ANTHROPIC_API_KEY\":\"review-sentinel\"}), patch.object(hg.subprocess,\"run\",side_effect=pretend), patch.object(Path,\"mkdir\"), patch.object(Path,\"glob\",return_value=[Path(\"existing.png\")]):
    hg.ocr_gate(Path(\"existing.mp4\"),hg.load_policy(Path(\"05-brand/brand.json\")),workdir=Path(\"existing-workdir\"))
print(json.dumps({\"ocr_subprocess_environment\":calls}))
doc=plan.default_scenes()
doc[\"formats\"][\"16x9\"][\"scenes\"][1][\"support\"]=\"You will double your bookings in a week.\"
doc[\"formats\"][\"16x9\"][\"scenes\"][1][\"claims\"]=[\"NO_SUCH_CLAIM\"]
print(json.dumps({\"unsupported_result_promise_findings\":plan.scan_scenes(doc)[0],\"gate_strings_scanned\":build.gate(doc)}))
p=Path.cwd()/\"assets/product-capture/mirror\"
ref=\"/_next/../../outside-mirror.txt\"
print(json.dumps({\"mirror_untrusted_ref\":ref,\"resolved_sink\":str((p/ref.lstrip(\"/\")).resolve()),\"is_inside_mirror\":(p/ref.lstrip(\"/\")).resolve().is_relative_to(p.resolve())}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 52ms:
{"ocr_subprocess_environment": [{"program": "ffmpeg", "has_explicit_env": false, "would_inherit_billed_key": true}, {"program": "tesseract", "has_explicit_env": false, "would_inherit_billed_key": true}]}
{"unsupported_result_promise_findings": [], "gate_strings_scanned": 1104}
{"mirror_untrusted_ref": "/_next/../../outside-mirror.txt", "resolved_sink": "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/product-capture/outside-mirror.txt", "is_inside_mirror": false}

codex
The read-only media checks pass for all six films, and the current fidelity calculation reports 15/15. The negative probes confirm gaps: empty forged Jev evidence is accepted, three missing capture states leave a passing 9/9 result, and a result promise with an unknown claim ID passes the build gate. I’m finishing the findings list.
codex
Read-only review completed. All six films pass container and loudness checks. Decoded frames confirm unaffected v2 scenes are identical. The current human claims tick remains open.

- **BLOCK — [claims.py:75](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/claims.py:75):** The pipeline generates a human tick from arbitrary `claims-tick.json` fields. Revisions also reuse v1’s tick without binding it to revised bytes. **Fix:** require an authenticated human CLAIM approval bound to the film and claims digests; invalidate it after changes.

- **BLOCK — [qc.py:100](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:100):** Claims validation only searches for text fragments. A document containing `evidence ok` passes without claim rows, and any `- [x]` closes the human item. A probe also passed “You will double your bookings in a week” with an unknown claim ID through the build gate. **Fix:** validate structured claims against every rendered line, require resolvable proof, and verify the human approval separately.

- **BLOCK — [qc.py:95](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:95):** Jev validation trusts `passed` and the public film hash. A forged result with zero pairs satisfies this check. Capture hashes, probabilities, coverage, and judge provenance are unchecked; only v1’s landscape film is covered. **Fix:** require authenticated judge evidence covering the exact expected pairs and current capture, scene, and film digests for every delivered version and format.

- **BLOCK — [qc.py:73](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:73):** v2 receives container, loudness, label, and identity checks, but no HG7 frame scan, safe-zone check, recorded-film hash check, or claims validation. The revised scene can contain defects that v1’s checks cannot detect. **Fix:** run the complete artifact checks against both versions.

- **BLOCK — [checks.py:199](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:199):** HG7 delegates to a helper that starts FFmpeg and Tesseract with inherited environments. An in-memory probe confirmed both would inherit `ANTHROPIC_API_KEY`, violating HG4 despite `product.procs` cleaning its own calls. **Fix:** route these subprocesses through the cleaned wrapper, including timeouts and error handling.

- **BLOCK — [capture.py:131](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:131):** Capture accepts an arbitrary URL, then saves a draft and clicks “Approve and queue” without verifying a fictional tenant or demo adapter. Every receipt nevertheless declares fictional data. **Fix:** verify the destination and demo mode before mutations; refuse live environments without the required exact-action approval.

- **BLOCK — [capture.py:186](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:186):** Mirrored HTML controls filesystem paths. A reference such as `/_next/../../outside-mirror.txt` resolves outside the mirror and can overwrite another file with fetched bytes. **Fix:** normalize and containment-check every destination, reject traversal, and constrain fetched URLs and redirects to the approved origin.

- **BLOCK — [fidelity.py:78](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/fidelity.py:78):** Missing receipts remove their behaviours from the denominator. Removing thread, agents, and phone receipts produced 9/9 behaviours and three states, satisfying both QC predicates despite missing evidence for shown scenes. **Fix:** derive required states from the delivered scenes and fail every missing receipt or behaviour.

- **WARN — [capture.py:76](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:76):** Build provenance comes from the local checkout regardless of the captured URL. The Next build ID is randomly generated, and toast evidence reads current source rather than the recorded revision. **Fix:** record the served artifact’s digest and revision, verify their relationship, and evaluate immutable source from that revision.

- **WARN — [plan.py:173](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/plan.py:173):** Scene hashes omit font bytes and renderer dependencies. Replacing the licensed font can reuse old cached segments. Audio caching similarly depends only on rounded duration. **Fix:** hash all rendering dependencies and the synthesis recipe, and make forced builds refresh their dependent caches.

- **WARN — [checks.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:176):** Identity comparison silently truncates through `zip` and does not validate v2’s scene intervals. A probe with three v1 scenes and two v2 scenes passed both identity checks while leaving the third scene unverified. **Fix:** require matching scene coverage, valid complete timelines, and a changed-scene set derived from the reviewer note.

- **WARN — [identity.json:14](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/v2/identity.json:14):** Saved identity evidence contradicts the current films: it marks every landscape scene different, while fresh decoding confirms all seven unaffected scenes match. `diff.md` repeats the stale results. **Fix:** regenerate both records together and bind them to both film digests.

- **WARN — [checks.py:153](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:153):** Safe-zone QC skips hook scenes entirely. The label OCR check establishes text presence, not caption position, so hook captions outside the safe zone escape validation. **Fix:** check text geometry independently of full-bleed footage and include animation-boundary samples.

- **WARN — [build.py:134](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/build.py:134):** After a footage swap, rights and manifest inputs still declare broll-01 as used; E4 checks those declarations rather than actual media. Replacement footage lacks its own complete rights provenance. **Fix:** generate inputs, disclosures, rights, and E4 evidence from the media actually rendered.

- **WARN — [procs.py:15](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/procs.py:15):** Timeouts terminate the immediate subprocess, without managing descendants. Timing out `npx` can leave renderer processes running. **Fix:** create an owned process group and terminate, escalate, and reap that group on timeout or cancellation.

- **WARN — [test_product.py:361](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_product.py:361):** Label tests inspect HTML strings; other media tests use synthetic clips. The suite does not exercise full QC against forged claims/Jev evidence, missing receipts, truncated timelines, stale evidence, or v2 safety defects. **Fix:** add acceptance tests using existing media fixtures and focused negative tests for each gate above.
hook: Stop
hook: Stop Completed
tokens used
153,577
Read-only review completed. All six films pass container and loudness checks. Decoded frames confirm unaffected v2 scenes are identical. The current human claims tick remains open.

- **BLOCK — [claims.py:75](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/claims.py:75):** The pipeline generates a human tick from arbitrary `claims-tick.json` fields. Revisions also reuse v1’s tick without binding it to revised bytes. **Fix:** require an authenticated human CLAIM approval bound to the film and claims digests; invalidate it after changes.

- **BLOCK — [qc.py:100](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:100):** Claims validation only searches for text fragments. A document containing `evidence ok` passes without claim rows, and any `- [x]` closes the human item. A probe also passed “You will double your bookings in a week” with an unknown claim ID through the build gate. **Fix:** validate structured claims against every rendered line, require resolvable proof, and verify the human approval separately.

- **BLOCK — [qc.py:95](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:95):** Jev validation trusts `passed` and the public film hash. A forged result with zero pairs satisfies this check. Capture hashes, probabilities, coverage, and judge provenance are unchecked; only v1’s landscape film is covered. **Fix:** require authenticated judge evidence covering the exact expected pairs and current capture, scene, and film digests for every delivered version and format.

- **BLOCK — [qc.py:73](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/qc.py:73):** v2 receives container, loudness, label, and identity checks, but no HG7 frame scan, safe-zone check, recorded-film hash check, or claims validation. The revised scene can contain defects that v1’s checks cannot detect. **Fix:** run the complete artifact checks against both versions.

- **BLOCK — [checks.py:199](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:199):** HG7 delegates to a helper that starts FFmpeg and Tesseract with inherited environments. An in-memory probe confirmed both would inherit `ANTHROPIC_API_KEY`, violating HG4 despite `product.procs` cleaning its own calls. **Fix:** route these subprocesses through the cleaned wrapper, including timeouts and error handling.

- **BLOCK — [capture.py:131](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:131):** Capture accepts an arbitrary URL, then saves a draft and clicks “Approve and queue” without verifying a fictional tenant or demo adapter. Every receipt nevertheless declares fictional data. **Fix:** verify the destination and demo mode before mutations; refuse live environments without the required exact-action approval.

- **BLOCK — [capture.py:186](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:186):** Mirrored HTML controls filesystem paths. A reference such as `/_next/../../outside-mirror.txt` resolves outside the mirror and can overwrite another file with fetched bytes. **Fix:** normalize and containment-check every destination, reject traversal, and constrain fetched URLs and redirects to the approved origin.

- **BLOCK — [fidelity.py:78](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/fidelity.py:78):** Missing receipts remove their behaviours from the denominator. Removing thread, agents, and phone receipts produced 9/9 behaviours and three states, satisfying both QC predicates despite missing evidence for shown scenes. **Fix:** derive required states from the delivered scenes and fail every missing receipt or behaviour.

- **WARN — [capture.py:76](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/capture.py:76):** Build provenance comes from the local checkout regardless of the captured URL. The Next build ID is randomly generated, and toast evidence reads current source rather than the recorded revision. **Fix:** record the served artifact’s digest and revision, verify their relationship, and evaluate immutable source from that revision.

- **WARN — [plan.py:173](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/plan.py:173):** Scene hashes omit font bytes and renderer dependencies. Replacing the licensed font can reuse old cached segments. Audio caching similarly depends only on rounded duration. **Fix:** hash all rendering dependencies and the synthesis recipe, and make forced builds refresh their dependent caches.

- **WARN — [checks.py:176](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:176):** Identity comparison silently truncates through `zip` and does not validate v2’s scene intervals. A probe with three v1 scenes and two v2 scenes passed both identity checks while leaving the third scene unverified. **Fix:** require matching scene coverage, valid complete timelines, and a changed-scene set derived from the reviewer note.

- **WARN — [identity.json:14](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/v2/identity.json:14):** Saved identity evidence contradicts the current films: it marks every landscape scene different, while fresh decoding confirms all seven unaffected scenes match. `diff.md` repeats the stale results. **Fix:** regenerate both records together and bind them to both film digests.

- **WARN — [checks.py:153](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/checks.py:153):** Safe-zone QC skips hook scenes entirely. The label OCR check establishes text presence, not caption position, so hook captions outside the safe zone escape validation. **Fix:** check text geometry independently of full-bleed footage and include animation-boundary samples.

- **WARN — [build.py:134](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/build.py:134):** After a footage swap, rights and manifest inputs still declare broll-01 as used; E4 checks those declarations rather than actual media. Replacement footage lacks its own complete rights provenance. **Fix:** generate inputs, disclosures, rights, and E4 evidence from the media actually rendered.

- **WARN — [procs.py:15](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/procs.py:15):** Timeouts terminate the immediate subprocess, without managing descendants. Timing out `npx` can leave renderer processes running. **Fix:** create an owned process group and terminate, escalate, and reap that group on timeout or cancellation.

- **WARN — [test_product.py:361](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/tests/test_product.py:361):** Label tests inspect HTML strings; other media tests use synthetic clips. The suite does not exercise full QC against forged claims/Jev evidence, missing receipts, truncated timelines, stale evidence, or v2 safety defects. **Fix:** add acceptance tests using existing media fixtures and focused negative tests for each gate above.
