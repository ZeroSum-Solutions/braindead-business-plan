# P09 review brief: AEO pipeline and email drafts

Reviewer: independent cross-family review (code and output). Repo root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine (git worktree; nothing is committed yet, so read files directly, and use `git status` / `git diff` to see the change).

## Package goal
Build the AEO pipeline (reuse tools/aeo zs_aeo.citation; tracker that reproduces the 2026-11-19 baseline denominators; gap picking; page draft with JSON-LD; lint) and the email pipeline (warm and cold drafts, lint rules E01-E17, dry-run send through the gate, SPF/DKIM/DMARC and unsubscribe preflight). Produce the AEO page for prompt 17 plus 2 more, and warm and cold .eml drafts to fictional .invalid recipients. Cold drafts stay blocked_until ZAB-51, ZAB-40, ZAB-41. The email folder is loaded as package `zsemail` (to avoid shadowing stdlib `email`).

## Owned files (WORKLIST.json P09; paths relative to repo root)
- 03-pipelines/aeo/  (tracker, gaps, pagebuild, lint, claimcheck, previewcheck, package, cli, tests)
- 03-pipelines/email/  (rules, eml, evidence, commit, suppress, preflight, sendflow, proof, review, package, badcases, cli, tests)
- 06-templates/aeo/
- 06-templates/email/
- 07-outputs/acceptance-01/aeo/
- 07-outputs/acceptance-01/email/
- 04-agents/roles/aeo-writer.md
- 04-agents/roles/email-writer.md

## done_when
`engine aeo track --replay-baseline` reproduces Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20 exactly, and a missing engine stays missing; `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview of the page; `engine email lint` passes on warm.eml and cold.eml (plain text, one ask, named sender, opt-out, 150 or 120 words or fewer, no promise or price) and fails planted bad drafts; `engine send` is dry-run by default and, against an inert sink, refuses with no approval, refuses a changed address, refuses a suppressed recipient and sends once on one valid approval; the SPF/DKIM/DMARC preflight output is attached.

## Rubric criteria (01-plan/RUBRIC.md)
- G1 (4 pts, CMD+PANEL+HUMAN): Tracker reproduces baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity 0/16 and 2/20). Missing engine stays missing, never zero. AEO page for prompt 17 plus 2 more has question headings, 40-60 word direct answer under each, FAQPage and Organization JSON-LD (@id, logo, sameAs), evidence file, claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes.
- G2 (4 pts, CMD+PANEL): Warm and cold .eml plus segment drafts pass `engine email lint` (plain text, one ask, one link max, named sender, opt-out, postal address on cold, first line built from a public source URL, <=150 / <=120 words, no promise, no price). Recipients fictional .invalid. Cold drafts carry blocked_until [ZAB-51, ZAB-40, ZAB-41]. Send is dry-run by default. Real-send test against inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF/DKIM/DMARC and unsubscribe-header preflight runs.
- Related hard gates: HG1 (no path to publish; no `engine post`, no publish API call, no posting token), HG2 (approvals bound to bytes: changing one byte of recipient/body voids approval; bot-authored approval refused).

## Builder's claims
- Every done_when item passes on a real run; HUMAN items outstanding: Meagan's tick on 85 page claims (ZAB-69), live approval for a real send. Nothing committed, pushed or sent; no real address used.
- aeo track --replay-baseline prints 5/16, 9/20, 0/16, 2/20 PASS; --drop perplexity gives `missing`, FAIL, exit 1. aeo lint 21/21 on 3 pages. preview-check runs `npx aeo.js@latest check` v0.0.14, score 100 (loopback mapped via node --require preload).
- email lint: warm 90/150 words, cold 72/120 words PASS; 19 planted bad drafts each fail their own rule (19 OK, 0 MISS).
- Send proof scenarios S1-S9 (no approval, changed address, edited To header, swapped recipient, suppressed, dry run, one valid approval sends once, replay refused, cold blockers refuse, step order, preflight fail, blockers cleared in throwaway root) with sink counts. HMAC commitment from commit.py.
- Preflight zerosumsolutions.com WARN (SPF ~all, DMARC p=none); cold-sender.invalid FAIL.
- engine test 403 OK; scan secrets clean; manifests verify.
- Known gap: plain `engine send` does not check suppression, cold blockers, sequence or preflight; guarded entry is `engine email send` (dry run default; --execute sends). gate/runner.run lacks a hook.
- No draft or page names a price. Live tracker run: Claude, Gemini, ChatGPT 0/16; Google AI Mode missing; 80 aeo_checks rows in live store (data/ untracked).

## What to review
Report findings as BLOCK / WARN / NIT, each with severity, file:line, problem, and fix. Cover:
1. Correctness: tracker denominators and missing-vs-zero handling, gap ranking, page builder (40-60 word answers, JSON-LD validity), lint rules E01-E17 (false pass/false fail), email word counts, header parsing, evidence check, suppression matching (case, plus-addressing, domain), preflight DNS parsing, sendflow state machine (sequence order, blockers, duplicate approval, replay), proof scenarios actually exercising the guard rather than mocks.
2. Gate safety: no publish path; approvals bound to bytes (recipient, To header, body, headers all in the commitment; TOCTOU between check and send; approver identity, bot-authored refused); the engine email send --execute path cannot reach a real SMTP/API without approval; the plain `engine send` gap is a real hazard to flag; no billed API (api.anthropic.com, api.openai.com) or metered vendor use; no secrets (commit key from ZS Vault only, nothing in outputs); .invalid recipients only; claim check uses subscription lanes only.
3. Test quality: do tests fail when behaviour breaks (mutation thinking), avoid tautologies, cover done_when; do the proof scenarios use the same code path as production.
4. Output quality vs rubric: do pages, drafts, evidence snapshots, claim files, preflight JSON, HUMAN-needed.json, manifest satisfy G1/G2? Is anything in the report overstated or contradicted by files (for example "85 claims, 0 unsourced", 90/150 words, 19 OK)? Does any draft contain a price, promise, unsupported claim, or a real address?

Be concrete: cite file and line, run read-only commands where useful (tests may be run; do not modify files). Skip style trivia.
