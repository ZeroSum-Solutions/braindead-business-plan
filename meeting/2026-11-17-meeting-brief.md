# Team meeting — 2026-11-17

Board: ZS LazyGurl → project **ZAB (ZS Agent Business)**. CLI: `zs-plane list --project ZAB`.
Full answers with sources: `research/02-meeting-questions/answers.md`.

**Current plan: `plans/v3-launch-plan-jan14.md`** (Devin, 2026-11-17): launch **2027-01-14**; sell, market
and build the canvas in parallel; no gates. Board: 8 weekly cycles (W1 Nov 17–23 … W8 Jan 5–14).
v1 (`plans/v1-original-plan.md`) and v2 (`plans/v2-fable-refined-plan.md`, Fable 5.2 refine of the Sol +
Carbon audits) stay for reference. The audit headline below is v2 context; v3 overrides points 1 and 2.

## Audit headline (GPT-6.1 Sol + Gemini 4 Carbon, read before the questions)
Both auditors, independently, say the same four things. Full text: `plans/audit/sol.txt`, `plans/audit/carbon.txt`.
1. **Sell before we build.** v1 spends 30 days on three platforms and earns $0. Week 1: sell one
   fixed-fee pilot to one niche (Sol: managed inquiry-to-booking; Carbon: AEO/SEO + site + booking
   package). Deliver it by hand with existing tools (Mish, zs-design, zs-business). Automate only the
   bottleneck you measure. Success = paid pilots and collected cash, not asset counts.
2. **Freeze the custom canvas for 30 days.** Revisit after repeatable demand.
3. **Rights.** Savee and Rebrand Gallery terms forbid mirroring their catalogues into our libraries or
   client packs: keep links/IDs, not copies. **Paper's terms (Sec. 4 iv) forbid using it "for
   benchmarking or the creation of a competing service"** (verified). So it is either/or: use Paper as
   our canvas, or build our own without benchmarking Paper. The local Higgsfield clone is study-only
   by our own clones rule; Mish already bundles `@higgsfield/cli` and `hyperframes`.
4. **Safety before agents touch clients:** read-only scopes first; approval binds the exact send /
   publish / spend; tenant isolation across every store; per-ticket credit and dollar caps.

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

## Creative canvas — decided (ZAB-8, v3 section 3)
- Build **our canvas prototype now**, for our own use and study. Never sold.
- Private app `canvas/app/` in this repo. Board view = Excalidraw; flow view = `@xyflow/react`.
  Generation reuses Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
- Savee and Rebrand Gallery = live panels, links only. Paper is not used in the canvas track
  (ToS 4(iv): no use for a competing service). ZAB-9 cancelled.
- Build tickets: ZAB-22 … ZAB-31 (C1–C10). Prototype acceptance by Dec 28; C10 makes the launch assets.

## MCP architecture (from the Codex discovery, already done)
Own the domain MCPs (design, business, marketing); connectors behind them; Executor/Code Mode optional
(pilot: correct but slower than direct MCP on simple tasks; bigger test inconclusive); every write is a
proposal + approval. Evidence: `research/01-mcp-discovery/design-mcp-research/START-HERE.md`.

## Needs Devin / the team
- Teammate names + emails for ZS LazyGurl invites (ZAB-19), and one owner each for Sell, Market, Canvas.
- Spend approvals: cold-email domains + sending tool (ZAB-40), AEO tracker, clip tool.
- Path to the local Higgsfield clone (ZAB-13): not found under `~/projects`, home folder or zs-memory.
