# Synthesis review and disposition

An independent Opus 5.5 source-based check requested revisions. The current START-HERE.md applies the supported corrections: no superiority claim; email-only current outreach; new scoped agent projections; fixed fixture/rights boundaries; provider-account binding; cache usage wording; Executor restart limit; account-dependent Zapier code actions; write-surface board export; and relevant rather than ranked Inspo wording. The reviewer’s “intended repository unconfirmed” point was superseded by the user clarifying that no repository watch was requested. Pilot/test ledgers were outside that reviewer’s scope, so those factual checks use their actual receipts rather than an absence-of-evidence inference. This is not a claim of a second clean review round.

Original bounded review follows for traceability.

---

# Verdict: REVISE

START-HERE.md is mostly faithful to its sources. It does the main things you asked for:
- **Layers overlap:** lines 9–21 describe responsibilities, not separate product categories.
- **Existing MCPs reused:** `zs-design` and `zs-business` are named as the base (lines 7, 31–33).
- **Proposed features labeled:** lines 27 and 85 mark the tool names and build map as proposals.
- **CLM rights correct:** line 62 says the authors' code is noncommercial, matching papers/README.md:68.
- **Restricted benchmark excluded:** line 68 excludes the Refero/60fps benchmark set.
- **No visual-watching claim:** line 41 links "full-caption reviews", consistent with videos/README.md:5.

There are 12 items to revise. The first five matter most.

## REVISE items

**1. The "better than Zapier/Composio?" question gets no direct answer (important omission)**
- Source: research/04:53 says no result here proves "universal speed, price or quality superiority over Zapier or Composio". research/04:59 says "No pricing total is inferred."
- Target: lines 5 and 23 answer "different" but never say "better" is unproven.
- Fix: add one sentence near line 23. The case for the domain MCPs rests on the domain contracts, evidence and approval rules. There is no evidence that they are faster, cheaper or better quality than Zapier or Composio.

**2. The marketing scope reads wider than the code supports (important omission, slight overstatement)**
- Source: business-marketing-reuse-audit.md:42 says outreach "is not proof of a complete omnichannel marketing product". It found no basis for ad buying, Klaviyo, multi-touch attribution or social scheduling. Line 44 says weekly results are deal values by currency, not ROAS. Line 78 says a readiness result is not a guarantee of consent.
- Target: line 33 says "mailbox/channel readiness". The audited code only covers mailboxes, so "channel" goes beyond the evidence. Nothing states the omnichannel gap.
- Fix: change it to "mailbox readiness (email outreach only today)". Add that ads, lifecycle, attribution and social would be new integrations. Add that readiness is an as-of report, not consent.

**3. The business AI-agent row hides two gaps (important omission)**
- Source: business-marketing-reuse-audit.md:40 says the follow-up runner "does not establish a generic agent-team runtime". Line 66 says the remote automation MCP has no agent-run/approval read scopes, so `agent_exception_queue` needs a new scoped read path. That work should start with inquiry follow-up only.
- Target: line 32's reuse column and line 16 ("Reuse existing agent clients/workers"). Line 33 says "add scoped read projections" for marketing but not for business.
- Fix: say the existing pieces are bounded application workers, not an agent team or orchestrator. Say the exception queue needs a new scoped read that starts with inquiry follow-up.

**4. The backend comparison could pull restricted providers back in (scope gap)**
- Source: existing-system-audit.md:26 says `find_references` fans out to Refero, Mobbin, 60fps and Awwwards. research/03:7 says Refero/60fps terms restrict benchmarking and customer-facing embedding without an agreement.
- Target: build map line 82 ("Direct domain tools versus one chosen ... backend") names no fixture limit. Line 81 does say "owned fixtures".
- Fix: add "on owned or permitted fixtures only, with Refero/60fps (and unchecked Mobbin/Awwwards) sources disabled" to line 82.
- Related omission: line 80 implies the design layer will be scoped by owner/project. Nothing says client-facing use of Refero/60fps content needs the applicable agreement (research/03:7, 03:67). Also, the gateway's client label is self-asserted and not hosted tenant isolation (existing-system-audit.md:49, :76).

**5. Line 70's cache billing claim is unsupported and likely wrong**
- Target: line 70, "repeated cache processing is not billed input".
- None of the listed sources supports this; it presumably comes from benchmarks/README.md, which was not in the review set. Cache reads are normally billed, at a reduced rate.
- Fix: "cache reads are reported separately from uncached input and are not equivalent to fresh input". Or verify the wording against the benchmark ledger.

**6. Executor's workflow features are stated as fact rather than as documented claims (slight overstatement)**
- Source: research/04:25 says Executor "advertises authored schedules, webhooks and durable app workflows". It also says an ad hoc `execute` session cannot resume after a restart. research/04:59 says a documented capability is not a claim that the installed pilot has it.
- Target: line 21, "Executor also has apps, accounts and workflow capabilities".
- Fix: "Executor documents ...". Add the restart limit to line 17 or 19.

**7. Zapier's code-action access is understated as a limit (slight overstatement)**
- Source: research/04:12 says "some accounts" get custom code actions. research/04:23 says the docs don't show that `write_code_action` is the same cross-app program surface as Executor's `execute`.
- Target: line 21, "selected code-action capabilities" and "wrong to say only Executor can batch calls".
- Fix: "account-dependent, per-app code actions; Composio's workbench is the closer overlap".

**8. Choosing the provider account is not mentioned (omission)**
- Source: research/04:21 says to bind the intended tenant/account before dispatch. Executor calls cannot choose an account in their input, and provider defaults must not be trusted.
- Target: line 37 covers identity and scope generically.
- Fix: add "the domain layer pins the intended provider account; never rely on the platform's default or most recent connection".

**9. The read-only first contract lists a write tool**
- Source: existing-system-audit.md:71 puts `export_board` (with `save_reference`, `keep_reference` and `add_resource`) on the explicit write surface. Line 51 notes that the gateway exposes every upstream tool on unlisted servers.
- Target: line 31 lists "board export" as reuse for a contract that line 35 says stays read-only.
- Fix: mark board export as a later write-surface step.

**10. Inspo is ranked as "closest" without support, and the repo was never confirmed**
- Source: repository/inspo-review.md:3 says "Use Inspo as a reference"; it makes no comparative ranking. Line 5 says "the user's intended repository remains unconfirmed".
- Target: line 54, "the closest repository reference".
- Fix: "a close/relevant reference". Add that the repository you meant was not confirmed.

**11. Two claims rely on files outside this review set (traceability limit)**
- Line 68: "substantial output reduction" and "direct MCP was faster" come from research/02 and benchmarks/README.md, which were not in this set. Within this set, only existing-system-audit.md:97 describes the pilot, as an output-reduction test that does not inspect images. The sentence "direct MCP was faster" needs "in that pilot's simple searches only" to sit consistently with the next sentence, which says the runs support no performance claim.
- Line 85: "reproducible offline tests" in "the local folder". The only tests in these sources were 91 run inside the `zs-design` repo (existing-system-audit.md:17). The business audit ran none (business-marketing-reuse-audit.md:3).
- Fix: either cite the benchmark ledger or soften both phrases.

**12. Minor paper-detail omissions (optional)**
- Source: papers/README.md:66 says the RLM repo's default local environment is not a security boundary. papers/README.md:24 says SCR is approximate and editable context carries a prompt-injection risk.
- Target: lines 60–62 are accurate but leave these out. They are worth one clause if line 60 implies the RLM code could be reused.

## Limits of this check
- I checked how faithfully START-HERE.md summarises these seven files. I did not check the live services, the vendors' docs or terms, the code repos, or the video caption cohort files.
- The video-specific lessons in line 41 (constraining component props and information architecture, pauses vs. dense motion) can't be checked from videos/README.md alone. They depend on the cohort reviews.
- research/02, benchmarks/README.md and the evidence ledgers were not reviewed.
- Everything in START-HERE.md remains a proposed build map, not approved implementation, and line 85 says so correctly.
