# Team meeting — 2026-11-17

Board: ZS LazyGurl → project **ZAB (ZS Agent Business)**. CLI: `zs-plane list --project ZAB`.
Full answers with sources: `research/02-meeting-questions/answers.md`. Plan: `plans/v1-original-plan.md`
(the audited, refined v2 lands at `plans/v2-fable-refined-plan.md`).

## How we run it (grill-me loop)
For each question: read the recommendation (1 min), grill it (5 min), decide, log.
- Log a decision: `plane/decide.sh ZAB-1 "We pick X because Y. Rejected: Z."`
  (posts a `DECISION:` comment on the ticket and appends to `meeting/decisions.md`)
- Log a new open question: `plane/open-q.sh "Question text"` (new ZAB ticket, labelled Needs human)

## The 7 questions — recommendation and the call we need

| # | Question | Recommendation (draft) | Decide | Ticket |
|---|---|---|---|---|
| 1 | Most money, least work? Dogfood? | **Productized AEO/SEO service for local SMBs**, with an **AI receptionist** as the upsell; sell zs-business as the "agent-run business" kit to one vertical. Every one of these we use on ZeroSum first. Skip: MCP marketplace, generic wrapper SaaS, faceless channels. | Model, niche, price | ZAB-1 |
| 2 | Proven vs trending? | Proven: voice receptionists (Beside $4M ARR), AI UGC ad tools (Arcads ~$15M/yr, 8 staff), AI-search visibility (Profound $1.8B, Peec ~$20M ARR), supervisor + specialist agents. Trending, thin proof: MCP monetization, llms.txt, "AI employee" personas, AI-written cold email (4.1% vs 5.2% human replies). | Agree the list | ZAB-2 |
| 3 | How to market + automate? | Order: (1) founder-led short video from our build logs (Opus Clip + Metricool/Buffer + Higgsfield b-roll), (2) cold email (Clay + Instantly, warmed domains), (3) AEO content + Reddit/YouTube presence, (4) partnerships. Humans keep: voice, offer, replies, relationships, final approval. | Top 2 channels | ZAB-3 |
| 4 | Leading marketers / best videos? | Draft list: Liam Ottley, Nick Saraev, Greg Isenberg, Jono Catliff (AI business); Alex Hormozi (offers/leads); SEO/AEO: Kevin Indig, Lily Ray, Ahrefs (verify). Agent builds the per-channel watchlist with view counts and loads the top 10 into NotebookLM. | Who owns it | ZAB-4 |
| 5 | Agent team of employees? | Supervisor + 3 role agents first (content writer, UGC video maker, SEO/AEO writer). Tickets in ZAB are the contract; every ticket has a done-check; maker-checker by another model family; humans approve money, sends, publishing. Budget tokens (multi-agent ≈ 15x chat). | First 3 roles | ZAB-5 |
| 6 | SEO + AEO? | Checklist: allow AI crawlers → 40–60-word direct answers under question headings → schema + consistent entity data → Reddit/YouTube/review mentions → original data → Core Web Vitals → weekly citation tracking (Otterly from $29/mo, or Peec) → llms.txt last. First job: audit our own site. | Tracker choice | ZAB-6 |
| 7 | Hormozi skills? | Run `100m-offers` then `100m-leads` on the Q1 pick. Money model: free AEO audit (attraction) → done-for-you setup (upsell) → self-serve tracker tier (downsell) → monthly retainer (continuity). Rule of 100 on one channel. | Accept offer draft | ZAB-7 |

## Creative canvas (and Paper)
- **My take:** use **Paper** now through its MCP (zero build). Build **our** canvas inside **Mish**, not
  as a new app: a board view (Savee-style saves, Rebrand Gallery packs, live HTML artboards for sites,
  ads, social) and a flow view (brief → references → copy → Higgsfield frames → video → HyperFrames →
  export). Our edge over Paper: video/storyboard, reference library, client brand kits tied to
  zs-business, and we can sell it.
- Decide after three spikes: Paper on 3 real assets (ZAB-9), Savee → zs-design (ZAB-10), storyboard
  clip (ZAB-12). Decision ticket: ZAB-8.
- Rights: Savee / Rebrand Gallery / Refero / 60fps references are inspiration only, never shipped assets.

## MCP architecture (from the Codex discovery, already done)
Own the domain MCPs (design, business, marketing); connectors behind them; Executor/Code Mode optional
(pilot: correct but slower than direct MCP on simple tasks; bigger test inconclusive); every write is a
proposal + approval. Evidence: `research/01-mcp-discovery/design-mcp-research/START-HERE.md`.

## Needs Devin / the team
- Teammate names + emails for ZS LazyGurl invites (ZAB-19).
- Path to the local Higgsfield clone (ZAB-13): not found under `~/projects`, home folder or zs-memory.
