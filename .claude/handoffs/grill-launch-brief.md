# Handoff: grill session to settle the launch brief
status: rounds 1-3 answered and logged (2026-11-17); awaiting Devin's confirmation
date: 2026-11-17
branch: main   last-commit: see `git log -1`

## Active Task
Run a grill session (skill `grilling`) with Devin and the team (Alex Roth, Meagan Fulps) that settles
every ⚠ item in `/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`, then logs each answer to
ZS LazyGurl and updates the brief.

## Goal
Done when: BRIEF.md has no ⚠ left; each settled answer is a `DECISION` comment on its ZAB ticket and a
line in `meeting/decisions.md`; new open questions are ZAB tickets; ZAB track tickets name an owner;
Devin confirms the shared understanding; the changes are committed.

## Decisions (already settled, do not re-ask)
- Jan 14 2027: build complete plus friends-and-family soft launch; Jan 27: public go-live (ZAB-45). Sell, market and build in parallel. No gates, no waiting (Devin, 2026-11-17).
- The canvas is part of the product (ZAB-8; reversed in grill round 2. It was a private prototype, never sold).
- Paper is not used in the canvas track (Paper ToS 4(iv), competing service).
- People approve every send to real people, every public post and every new spend.
- Team access is done: Alex and Meagan are ZAB members (ZAB-19).
- Do not treat old niches or the ZS Hub direction as premises. They are context only
  (zs-memory correction, 2026-11-11). Pick the niche from evidence.

## Design tree (starting point; recompute the frontier after each round)
Round 1 — no prerequisites:
1. Launch definition: accept BRIEF §2 items 1–4 as what "launched" means? (ZAB-44)
2. Track owners: who owns A Sell, B Market, C Canvas, Platform; hours a week each.
3. Offer shape: AEO/SEO + AI-ready site + booking, receptionist as upsell (ZAB-1 part 1)?
4. First agent roles: content writer, UGC/video maker, SEO/AEO writer, sales-ops (ZAB-5)?
5. Canvas cut line: which of C1–C8 must pass by Dec 28, which can slip to after launch?
6. Meeting rhythm: weekly review of the W-cycle plus a short daily check-in?
Start fact-finding now with a subagent (do not ask the team for facts): score 4–6 candidate
local niches on ability to pay, AEO/site pain, reachability from the existing 182-prospect kit
and warm network, and fit with the offer. Sources: `research/02-meeting-questions/answers.md`,
`~/Inbox/misc/zs-business/2026-11/gtm-week/` (prospects/, sales-kit/, audits/), web research.

Round 2 — after round 1 and the niche research:
7. Niche (ZAB-1 part 2).
8. Price, pilot terms and guarantee (ZAB-7). Start from the existing ladder in BRIEF §3.
9. Launch targets: pilots signed, delivered, cash (BRIEF §2 proposal: 3 / 1 / $10,000).
10. Top 2 channels and the human-only steps (ZAB-3).
11. Brand at launch: ZeroSum Solutions services, or a named product?

Round 3 — after round 2:
12. Spend approvals with dollar caps: cold-email domains + sending tool (ZAB-40), AEO tracker
    (Otterly or Peec, ZAB-6), clip tool. Spend needs Devin's explicit yes.
13. Warm-outreach list and first message: who approves, who sends (ZAB-32).
14. Anything the earlier answers opened.

## How to log (after each round, not at the end)
- Settled answer: `plane/decide.sh ZAB-n "Decision. Why. Rejected: X."`
- New open question: `plane/open-q.sh "Question" "detail"`
- Edit BRIEF.md: replace the ⚠ item with the decision; update "Last changed".
- Ticket owners: comment `OWNER: <name>` on the track tickets (Plane assignee needs the member ID;
  members are listed by `GET /api/v1/workspaces/zerosum/projects/<ZAB id>/members/`).
- Commit after each round: `docs(brief): settle <topic>` with the Claude-Session trailer if given.

## Files
- /Users/zero-suminc./projects/zs-agent-business/BRIEF.md — the anchor; the ⚠ items are the agenda.
- /Users/zero-suminc./projects/zs-agent-business/plans/v3-launch-plan-jan14.md — weekly plan.
- /Users/zero-suminc./projects/zs-agent-business/meeting/2026-11-17-meeting-brief.md — the 7 questions.
- /Users/zero-suminc./projects/zs-agent-business/research/02-meeting-questions/answers.md — sourced answers.
- /Users/zero-suminc./projects/zs-agent-business/plane/ — decide.sh, open-q.sh, tickets.json, setup_zab.py.

## Evidence
- ZAB project id 0de778e4-b5fb-4ec6-9cff-93f9d923fda2; 43 tickets; cycles W1–W8.
- Plane key for scripts: `zsvault run --env PLANE_API_KEY=plane_mini_api -- …`; `zs-plane` handles its own key.
- Existing price ladder: $1,000 read-only check; site audit from $1,500; assessment from $2,500;
  first workflow from $5,000; Care $750/month; Hub Studio $99/month, Pro $199/month; floor $200 per
  founder hour (sales-kit/proposal-template.html, one-pager-jewelry.html).

## Open Questions
- QUESTION: every ⚠ in BRIEF.md (the design tree above).

## Next Action
Load the `grilling` skill, start the niche research subagent, then ask Round 1 (questions 1–6) in one
message with a recommended answer for each.

## Suggested Skills
grilling, 100m-offers, 100m-leads

## Update 2026-11-17 22:30
- Round 1 (6:20 PM), round 2 (6:59 PM) and round 3 (7:47 PM) were answered in Fluid Voice meetings
  (sessions B7C6FD27, 31D8C069, 8B9C9B20 in ~/Library/Application Support/FluidVoice/Meetings/).
- All answers are DECISION comments on their ZAB tickets and lines in meeting/decisions.md; BRIEF.md and
  docs/grill/state.json carry them. Round 2 was logged by another session (c3bebc4); duplicates removed.
- New open tickets for the Monday 2026-11-23 review: ZAB-53 launch numbers, ZAB-54 AI avatars,
  ZAB-55 warm-message approver and sender, ZAB-56 media-provider terms for the canvas. ZAB-51 names.
- Recording audit (GPT-6.2 Sol, checked by Claude): 11 corrections logged at 20:28 (decisions.md lines 30-40).
- To confirm at the Nov 23 review: the Jan 14 canvas scope and the C-items due Dec 28 (ZAB-22).
- Next: Devin confirms shared understanding; plan v3 needs a rewrite for soft launch Jan 14 / public Jan 27
  and the canvas in the product.
- Board set up on ZAB (2026-11-17, plan by GPT-6.1 Sol and Claude): 286 writes, 0 errors; ZAB-57..96 new;
  cycles W9, W10; module "Self-serve portal"; modules renamed. "Agent ready" restored on 20 agent-built
  tickets (21 with ZAB-50). Receipt: plane/setup-2026-11-17.receipt.json. Plan v3 rewritten to match BRIEF.md.
