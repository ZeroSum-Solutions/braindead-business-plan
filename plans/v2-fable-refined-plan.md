# ZS Agent Business — plan v2 (refined)

Written 2026-11-17 by Claude Fable 5.2. Base: `plans/v1-original-plan.md` (unchanged).
Audits: `plans/audit/sol.txt` (GPT-6.1 Sol) and `plans/audit/carbon.txt` (Gemini 4 Carbon).

How I checked. I read each finding against v1, the local code and the research folder. I ran
`zs-plane list` and `zs-plane next` on the live ZAB board. I fetched the live terms pages of Paper,
Savee, Rebrand Gallery, Higgsfield, 60fps and tldraw on 2026-11-17. Terms notes are my reading of
published text. They are not legal advice.

Finding references: `S<n>` = line n of `plans/audit/sol.txt`. `C<n>` = line n of `plans/audit/carbon.txt`.

**The one-line change:** v1 built three products in 30 days. v2 sells one offer in 30 days, delivers it
with tools that work today, and builds platform parts only after a customer pays.

## Changes from v1

| # | Change | Finding | Evidence I checked |
|---|---|---|---|
| 1 | Cut scope to one paid offer in 30 days. Bets A, B, C become a sequence behind gates. | S1, C1 | `zs-business/README.md:15,46-48`: production holds one invented tenant; delivery runner, Stripe, SMS, Google Calendar, R2 publishing and the follow-up agent are off. |
| 2 | Payment and customer acceptance are the gates. Briefs and dogfood assets are not. | S3, S21, C3 | START-HERE line 87: the research is engineering proposals, not demand proof. `answers.md` line 3: revenue figures are directional. |
| 3 | Name one buyer type, one process, one software setup before any platform promise. | S19 | v1 §1 says "a small business" with no niche. |
| 4 | Default first offer: AEO/SEO + site + booking package for one local niche. The team confirms it on ZAB-1. | C3, S3 | `answers.md` line 18; `mish/README.md:70-85` (`od agency build` works end to end); public booking is on. |
| 5 | Correct the §2 claim "every write is proposal + approval". It is false today. | S13, C5 | Reuse audit lines 17-18, 102-106: member MCP writes directly; remote `propose_*` covers contacts, deals, bookings only; a proposal is itself a write. |
| 6 | Role agents get the read-only scoped surface. Write MCPs leave role profiles. | C5, S31 | `~/.codex/config.toml`: `zapier` enabled. agy config has `zapier`. Zapier runs tools without approval by default (research/04 line 29). |
| 7 | Three write tiers. Approvals bind one exact payload and expire. | S25, S67 | zs-business already binds activation to content and prospect digests (reuse audit line 28). |
| 8 | Name the execution owner of every effect. Plane coordinates. zs-business workers own external effects. | S17, S23, C17 | MCP is stateless. Executor `execute` sessions cannot resume after a restart (research/04 line 25). |
| 9 | Domain MCPs stay projections, with a full evidence envelope. They move behind the first payment. | S27, S29, C17 | START-HERE lines 29-35. |
| 10 | Tenant boundary: client records, brand kits and PII live only in zs-business. | S11, C7, S33 | Gateway client label is self-asserted (system audit line 49). Mish and zs-design are single-owner local stores. |
| 11 | Mish stays an internal workbench. No client-facing canvas in Mish. Canvas build is frozen. | C9, S41, S43 | `mish/README.md:112-116`; `LICENSE-COMPLIANCE.md:77-90,112`; `zs-business/README.md:5`. |
| 12 | Source-by-source rights policy. No Savee or Rebrand imports or packs. | S5, S7, S63, C11 | Live terms pages, quoted in §3. |
| 13 | Paper: delivery use only. No benchmark. No side-by-side. Not a model for our canvas. | S9 | Paper ToS, restrictions clause (iv): no use "for benchmarking or the creation of a competing service". |
| 14 | Rewrite the comparison table: "today" versus "planned". Add real costs and four business models. | S35, S37, S39 | Paper pricing page: Free = 100 MCP calls a week; Pro = $16-20 per editor a month with video export. |
| 15 | Higgsfield: sell outputs, not generation access. Cap credits. No automatic fallback. | S15, S57, S59, C21 | Higgsfield API terms 4.1, 4.2, 7.2, 7.4, 12.1. Higgsfield MCP help page: MCP always uses credits. |
| 16 | Rights rule now covers generator inputs: references, fonts, music, likeness, voice, ad claims. | S61 | v1 covered shipped assets only. |
| 17 | Remove the Higgsfield clone dependency. | C11, C29, S87 | `mish/apps/daemon/package.json:39,66` already ships `@higgsfield/cli` and `hyperframes`. `clones/README.md`: clones are study only. |
| 18 | Library choice is deferred, with constraints recorded for later. | S45, S47, C19 | `mish/apps/web/package.json:32` has MIT `@excalidraw/excalidraw`. tldraw needs a licence key in production. |
| 19 | Canvas design constraints and acceptance test recorded for Gate C. | S49, S51, S53, S55, C19 | `mish/AGENTS.md:100-108`: every capability ships as HTTP + UI + `od` CLI. |
| 20 | Agent team starts with one human operator and one human reviewer. Agent roles follow the offer. | S65 | v1 roles made content. Nobody owned sales, onboarding, acceptance or collections. |
| 21 | Maker-checker gets sources, rubrics, deterministic checks, visual QA and a one-round cap. | S69, C25 | Gemini through the :11458 proxy is text-only (AGENTS.md model lanes). It cannot see a video frame. |
| 22 | Graduation needs a denominator and failure drills, not "two weeks". | S71 | v1 §4 last bullet. |
| 23 | Patch `zs-plane`: role filter, dependency check, stale-run report. One poller. | C13, C25 | `~/bin/zs-plane:383-400` has no role filter. `:357` claim expiry stops once "Agent working" is set. `:135` 60 calls a minute. |
| 24 | Tickets carry inputs, deliverable path, owner, dependencies, budget and spec revision. | S73 | v1 required a done-check only. |
| 25 | §5 names the real files and modules. Loader keys on stored Plane IDs and pages past 100. | S75, S85, C27 | `plane/setup_zab.py` matches by title and reads `per_page=100` once. `plane/load-tickets.sh` does not exist. |
| 26 | §6 rewritten: sell, deliver by hand, automate one bottleneck, renew. Asset quotas removed. | S77, S79, S81, S83, C3 | v1 week 2 published before the readiness tool existed. |
| 27 | Tracking lives in a ZeroSum tenant in zs-business, not a sheet. | C23 | `packages/core/src/sources/records.ts` supports `media_asset`, `deal`, `contact` source records. Outreach is email only (reuse audit line 42). |
| 28 | Connector preflight before any agent ticket uses Paper, Savee or Rebrand. | C15 | None of the three is in `zs-mcp-gateway/mcp-catalog.yaml`. Paper refused the connection today. Rebrand needs sign-in. |
| 29 | Budget caps per ticket. zs-design captioner goes to Ollama for bulk work. New vendors need Devin. | C21 | `zs-design/src/config.ts:90` defaults to OpenRouter. `billing-lanes.md:48`: main key returns 401, new account has $0. Clay, Instantly, Otterly, Peec and Opus Clip are not on the OK list. |
| 30 | §7 holds only owner gates: credentials, new money, contact with real people, data loss. | S87, C29 | AGENTS.md "open for Devin" rule. |

## Rejected findings

| Finding | Why I reject it |
|---|---|
| C13 (part): `zs-plane` rejects `ZAB`. | False. `~/bin/zs-plane:44-46` lists `ZAB`. `zs-plane list --project ZAB` returned 19 tickets on 2026-11-17. |
| C13 (part): Q7 and the role-profile ticket are labelled "Agent ready" while blocked. | False now. `plane/tickets.json` labels both "Blocked". `zs-plane next --project ZAB` lists neither ZAB-7 nor ZAB-18. |
| C3 (part): target 3-5 paid closes in weeks 2-3. | No evidence supports it. New sending domains need 2-4 weeks of ramp-up (`answers.md` §3). Week 2 holds Thanksgiving (Nov 26). The gate is 1 paid pilot by day 30. Three is the stretch. |
| S3 (part): make the first offer a managed inquiry-to-booking pilot. | Not the default. It leans on the follow-up agent, SMS and Google Calendar, and all three are off in production. It becomes the month-2 upsell and stays as option B on ZAB-1. The principle in S3 (payment proves demand) is adopted. |
| C5 (part): strip `buzz` and `supabase` from agent configs. | No `buzz` server exists in the Claude, Codex or agy config. Codex `supabase` is already `enabled = false`. The Zapier part is real and adopted. |
| S17, C13 (part): build leases, crash recovery, a reaper and a dedicated ZAB supervisor loop now. | Not in the first 30 days. It is new platform work, and both audits demand a scope cut. Attended runs plus zs-business workers cover the risk (§4). The loop returns at Gate B. The small `zs-plane` patches are adopted. |
| C17 (part): ship all four read contracts in one milestone. | Build by measured need. `business.agent_exception_queue` reads follow-up worker runs, and that worker is off in production. All contract names stay listed in §2. |
| S47 (part): get a tldraw commercial quote now. | Deferred to Gate C. The canvas build is frozen, and a sales form is contact with real people. The cost-versus-build comparison is adopted for Gate C. |
| C19 (part): tldraw has a "commercial watermark license". | Wrong detail. The watermark belongs to the hobby licence. The commercial licence is a paid key. The conclusion holds: tldraw cannot go in public Apache-2.0 Mish, because downstream users need their own licence. |
| C11 (part): v1 imports Refero and 60fps into packs. | v1 did not say that. It named both only in the rights rule. The restrictions are real and adopted. |
| C1 (part): fixed calendar of days 31-60 and 60+. | Replaced by evidence gates A, B, C (§6). A date does not prove demand. |
| C29 (part): ask Devin for monthly Kie.ai, FAL and OpenRouter budgets. | Not needed. v2 avoids that spend in the first 30 days: no metered fallback, Ollama captioner. §7 lists the spend that may come up. |

---

## 1. What this project is

One umbrella for three connected bets. v2 runs them as a sequence. A later bet starts only when the
gate before it passes (§6).

| Order | Bet | First 30 days | Builds on |
|---|---|---|---|
| 1 | B. Marketing engine, sold as a service | Sell and deliver one productized offer to one niche | Mish `od agency build`, zs-design, zs-business booking and CRM, Higgsfield CLI, HyperFrames |
| 2 | A. Agent business OS | Use zs-business as our own CRM and booking. Build one read-only tool after Gate A | `zs-business` scoped remote MCP |
| 3 | C. Creative canvas | No build. Deliver with Paper and the Mish CLI | Paper, Mish (internal) |

**Default first offer** (the team confirms or changes it on ZAB-1):
- Buyer: one local service niche that the team can reach through warm contacts.
- Offer: an AI-ready site with online booking, plus AEO/SEO fixes, for a fixed fee. Monthly AEO content
  and tracking is the continuity offer.
- Lead magnet: a free AEO and site audit.
- Month-2 upsell: AI inquiry follow-up or receptionist, after its zs-business settings are on.
- One supported setup: site built by Mish, booking and CRM in zs-business. No other stacks.

**What is tested and what is not.** The research supports the architecture. It does not prove demand,
price or our delivery capacity. Those are hypotheses until a customer pays and accepts the work.

We still dogfood. ZeroSum runs its own pipeline in zs-business and audits its own site first. But
dogfood output is practice and proof material. It is not a success measure.

Evidence base: `research/01-mcp-discovery/` and `research/02-meeting-questions/answers.md`.
Read `research/01-mcp-discovery/design-mcp-research/START-HERE.md` first.

## 2. Architecture decision (from the MCP discovery)

Kept from v1:
- Own the **domain MCPs** (design, business, marketing). They hold our rules, evidence and approvals.
- Use **connectors** behind them: direct MCPs first, Composio or Zapier only for a real gap.
- Keep **Executor / Code Mode** optional. No reliable crossover is established.

Changed in v2:

**2.1 Systems of record.** Domain MCPs expose logic and bounded evidence. They do not store a second
copy of business facts. CRM facts, approvals and client brand kits stay in zs-business.

**2.2 What is true about writes today.** The remote token-scoped MCP (`apps/api/src/mcp/routes.ts`)
filters tools by grant. Its `propose_*` tools cover contacts, deals and bookings only, and each proposal
is a database write. The member stdio MCP (`packages/mcp`) writes directly. No approval path exists yet
for publishing, ad spend, generation, zs-design writes or canvas actions.

**2.3 Write tiers.**

| Tier | Examples | Rule |
|---|---|---|
| 1. Reversible draft | Copy, audit report, Mish project, storyboard file | Pre-authorized inside the ticket budget. No approval. |
| 2. Business-record change | Contact, deal, booking | Remote `propose_*` only. An owner decides in the dashboard. |
| 3. External or costly effect | Send, publish, spend above cap, delete | One human approval per exact payload. |

A tier-3 approval binds: tenant, provider account, asset revision digest, recipients, limits and an
expiry time. Any change voids it. The executor rechecks suppression and authorization at run time.
New tier-3 tools need this binding before they ship. zs-business outreach activation is the model.

**2.4 Role-agent tool access.** A role profile lists its tools. Everything else is denied at dispatch.
- Allowed: remote zs-business read scopes; zs-design read tools (`find_references`, `rerank_references`,
  `find_similar`, `search_library`, `find_fonts`, `find_components`, `check_access`).
- Not in any role profile: `zapier`, `supabase`, the member `packages/mcp` surface, zs-design write
  tools, raw provider MCPs with write tools.
- The domain layer pins the provider account before dispatch. Credentials stay out of generated code
  and browser clients.

**2.5 Execution owners.** MCP calls are stateless. Each effect has one durable owner.

| Effect | Owner in the first 30 days | Later |
|---|---|---|
| Email outreach sends | zs-business outreach worker (lease-checked, digest-bound) | Same |
| CRM and booking changes by agents | Remote `propose_*`, owner decides | Same |
| Site build and publish | Operator runs `od agency build` (strict verify). A human approves the publish | A zs-business publish action |
| Image and video generation | Operator session through Higgsfield CLI. Job ID and credits logged on the ticket | A named worker with job store, cancel and receipts |
| Schedules and recurring jobs | None | zs-business cron workers or launchd. Never an ad hoc MCP session |
| Social posts, ads, SMS | A human, by hand | New work. Not promised |

**2.6 Evidence envelope.** Every domain read returns: `as_of`, scope, reporting window with timezone,
authoritative record IDs, pagination cursors, source references, freshness, omissions, and values
separated by currency. Won-deal value is never shown as collected cash.

**2.7 Tenant and provider boundaries.**
- Tenant identity comes from the verified connection. Never from a tool argument.
- Mish and zs-design are single-owner local stores. They receive redacted briefs only. No client PII.
- No external tenant's data enters Mish or zs-design until storage carries a tenant ID and a test
  shows a denied cross-tenant read.
- Providers receive the minimum. Client PII goes to no generator and no reference provider.
- The Higgsfield API trains on inputs and outputs unless the workspace opts out (API terms 7.2).
  Opt out before any API use.

**2.8 Domain contracts (all read-only, built in order of measured need after Gate A).**
`design.research_brief`, `design.inspect_reference`, `business.operating_brief`,
`business.agent_exception_queue` (waits for the follow-up worker), `marketing.campaign_readiness`.

```
 Humans: operator, reviewer, owner approvals
        │  tickets: ZS LazyGurl (Plane) = coordination only
        ▼
 Role agents (attended) ── read-only tools ──► Domain MCPs: design.*  business.*  marketing.*
        │ tier-1 drafts (files, Mish projects)          │ evidence envelope
        ▼                                               ▼
 Human approval of exact payload            zs-business (system of record, RLS tenants)
        │                                               │
        ▼                                               ▼
 Effect owners: zs-business workers · operator-run Mish build · operator-run generation
```

Done when (architecture, first 30 days):
- `agents/<role>.md` lists allowed tools, and a call to a tool outside the list is refused in a test run.
- The first domain read tool returns the envelope fields above on a fixture tenant, with zero outbox rows.

## 3. Creative canvas: build vs Paper

### What Paper is
Paper (paper.design) is a hosted design canvas with real HTML/CSS layers. Paper Desktop runs a local
MCP server. Our config has it. It refused the connection on 2026-11-17, so open Paper Desktop and retry
before any ticket depends on it.

Checked on 2026-11-17:
- Free plan: 100 MCP tool calls a week. Too few for agent work.
- Pro: $16-20 per editor a month, 1M MCP calls a week, video export.
- Terms forbid hosting or reselling the service, and forbid use "for benchmarking or the creation of a
  competing service". Paper does not claim ownership of our content.

### Comparison

"Today" means I verified it in docs or code. "Planned" means nobody has built or tested it.

| Need | Paper (today) | Mish (today) | Own canvas (planned, untested) |
|---|---|---|---|
| Agent read/write of designs | Yes, through its MCP | Yes, through `od` CLI and HTTP | Planned |
| HTML-native websites | Yes | Yes: `od agency build` routes, fills, verifies, publishes | Planned |
| Static marketing assets | Yes | Partial | Planned |
| Video | Export on Pro. Storyboards not verified | Higgsfield CLI and HyperFrames are bundled | Planned |
| Reference library | No native link | zs-design, internal use only | Limited by source terms (see policy below) |
| Brand kit per client | Limited | No. Single-user local daemon | Must live in zs-business |
| Cost | $0 or $16-20 per editor a month, plus MCP limits | Built. Our upkeep | Weeks of build, then upkeep, support and dependency changes |
| Lock-in | Their roadmap and pricing. Check project export before heavy use | Ours. Hard-pinned fork of upstream v0.22.2 | Ours |

What we may sell, by business model:

| Model | Paper | Mish today | Own canvas |
|---|---|---|---|
| Deliver finished assets to clients | Yes | Yes | Yes |
| Client reviews or edits in the tool | Yes: free viewers and editors | No: no hosted backend | Planned |
| Embed the editor in our product | No: terms forbid hosting or commercial use of the service | No | Planned |
| White-label resale of an editor | No | No: licence items are open | Planned, after licence items close |

### Recommendation v2
1. **Deliver with what works.** Sites: Mish `od agency build`. Media: Higgsfield CLI and HyperFrames.
   Static design: Paper where it helps. Start on the free plan. If Paper is offline, use `od agency build`
   plus zs-design `export_board`.
2. **No canvas build in the first 30 days.** v1 items 2-5 are frozen behind Gate C (§6).
3. **Paper is for delivery work only.** No benchmark. No side-by-side. Nobody studies Paper to design
   our canvas. If Gate C starts a canvas for sale, get written clearance from Paper first, or stop using
   Paper for that work.
4. **Mish is our internal workbench.** It is a public Apache-2.0 fork with a single-user local daemon.
   It holds no client records. Proprietary workflows ship as private packs (`mish/docs/packs.md`), not
   as public commits. Any client-facing portal belongs in zs-business.
5. **Generation rules.**
   - We sell outputs. Higgsfield does not restrict commercial use of outputs (API terms 12.1).
   - We do not offer generation access to clients. That needs the API product, material added function
     and flow-down terms (API terms 4.1, 4.2, 4.4). Clear it before any such offer.
   - MCP and CLI generation always costs credits. Plan credits are finite (3,000 per 30-day cycle at the
     last check, 2026-10-08).
   - ZAB cap: 100 credits a day and 750 per cycle. Each ticket logs job IDs and credits used.
   - No automatic fallback to Kie.ai or FAL. Before a retry or a fallback, check the job ID. A fallback
     needs a dollar cap on the ticket.
   - Download outputs within 7 days. Higgsfield may delete media after that (API terms 7.4).
   - Measure cost per accepted asset: rejected attempts, review time, render and storage included.
6. **If Gate C passes, start from these constraints.**
   - Decide the home then: Mish internal, a zs-business portal, or a separate app. Keep the editor model
     separate from its shell.
   - Board view: start from MIT Excalidraw and `media-workbench`, both already in Mish. Show inactive
     artboards as static snapshots. Mount a live iframe only on focus.
   - Flow view: MIT `@xyflow/react` core, for pipelines only. It is not an artboard editor. Pro templates
     are paid.
   - tldraw: only with a commercial licence, and never in public Mish. Compare the quote with our build
     cost at that time.
   - Keep board positions separate from workflow dependencies. Version assets, manual edits and jobs.
     An upstream change marks downstream outputs stale.
   - MCP surface: a few semantic operations over versioned assets, as thin wrappers over `od` CLI and
     HTTP. Separate read, edit, generate and export permissions. Not one tool per gesture.
   - Previews are untrusted. Sandbox them with no app credentials and restricted network. Text inside a
     reference or a page never authorizes a tool call.
   - Acceptance test: reopen a project, edit without loss, undo, export the required formats, and keep an
     approved revision intact. A rendered clip alone does not pass.

### Reference source policy (replaces the v1 rights rule)

| Source | Allowed | Not allowed |
|---|---|---|
| Savee | Read our own saves and boards live through the MCP. Build boards inside Savee. Keep save IDs and savee.com links. Cache at most 24 hours. | Download, archive, mirror or republish. Build a dataset or embedding index. Evaluate a model. Harvest other members' work. |
| Rebrand Gallery | Live search during a design job. Keep links. Collections inside Rebrand. | Mirror content. Build industry packs. Sell or exploit access. Use AI on it to build a competing service. |
| Refero | Internal design reference by the operator. | Customer-facing embedding. Evaluation dataset. Brand cloning. |
| 60fps | Internal reference. Study and recreate an interaction in our own product. | Mirror, cache or re-host the library. Put it behind our product or API. Standalone library. Train, test, benchmark or evaluate a model. |
| MotionSites | Reference only. Rewrite prompts. | Redistribution. |
| Owned or expressly licensed | Everything, including the permanent zs-design library and model test fixtures. | — |

Rules for every job:
- The permanent library holds owned or expressly licensed material only.
- Only owned or licensed inputs go into a generator. A third-party reference image is not an input.
- Clear fonts, music, likenesses and voices for each asset. A human approves every factual or
  performance claim in an ad.
- Each shipped asset has a rights line in its ticket: inputs, source, licence.
- Run bulk zs-design work with `ZS_DESIGN_CAPTIONER=ollama`. The OpenRouter lane has no balance.

Done when (section 3):
- ZAB-10 and ZAB-11 are rewritten to links-only work, and `zs-plane next --project ZAB` lists no ticket
  that stores Savee or Rebrand content.
- ZAB-9 produces three real delivery assets in Paper with a note on MCP calls used, and makes no
  comparison with another tool.
- ZAB-12 produces one 15-second clip with shot list, frames, MP4, job IDs, credits used and a rights line
  per input, inside the credit cap.

## 4. Agent team of employees (method)

**People own the business. Agents assist.** One accountable **pilot operator** (a person) owns sales,
onboarding, customer facts, acceptance, support and collections for the pilot. One **reviewer** (a
person) approves tier-3 payloads. Agents make drafts and checks.

**First three agent roles**, tied to the offer. The team confirms them on ZAB-5.

| Role | Makes | Tools | Human gate |
|---|---|---|---|
| Auditor | The AEO and site audit (lead magnet and delivery baseline) | Web reads, zs-business reads | Operator checks facts before it goes to a prospect |
| Builder | Site through `od agency build`, AEO pages, booking page copy | Mish `od`, zs-design reads, Higgsfield CLI inside the cap | Reviewer approves the exact revision before publish |
| Checker | A pass or fail report on each draft | Read-only. Jev for visual checks | None. It gates the Builder |

Add a role only when the operator's time log shows a repeated bottleneck. The UGC video maker and the
outbound SDR wait for that proof.

**Rules.**
- Tickets are the contract (§5 template). Each role profile is `agents/<role>.md`: model lane, allowed
  tools, done-check, budget, approval gate.
- Runs are **attended** in the first 30 days. A person or a supervising session starts each run.
  No unattended loop polls ZAB.
- An agent never retries an external effect. If a send, publish or paid job may have run, the agent
  stops and hands off with the job ID.
- Write tiers from §2.3 apply.
- Budget per ticket: 40 agent turns, the Higgsfield cap, $0 of metered spend unless the ticket states a
  dollar cap. An agent that hits a cap stops and reports.

**Maker-checker.**
- The checker gets the authoritative sources and a written rubric, not only the draft.
- Deterministic checks run first: links resolve, schema validates, facts match the brief, transcript
  matches the script.
- Media checks use extracted keyframes and Jev visual QA. A text-only model does not review video or
  layout.
- One review round. If it fails, escalate to a person. No fix-and-review loops.
- Two ticket ends: "draft verified" (state In Review) is agent-completable. "Published live" (label
  Needs human) needs the reviewer.

**Graduation.** A role may run unattended only after all of these, and only after Gate B:
- 10 consecutive tickets closed, with at most 2 that needed human rework.
- Cost under the cap on every ticket. Intervention and rework minutes logged.
- Three drills passed: stale input, provider down, rejected approval.

Done when (section 4):
- `agents/auditor.md`, `agents/builder.md` and `agents/checker.md` exist, and each role closes one ZAB
  ticket end to end with its turn count, credits and human minutes in the finish comment.

## 5. ZS LazyGurl setup (so the whole team and agents work from one board)

**State today (checked).** Project **ZAB** exists with 19 tickets. `~/bin/zs-plane` knows `ZAB`.
The loader is `plane/setup_zab.py` with `plane/tickets.json`. It writes `plane/zab-keys.json`.
`plane/decide.sh` logs decisions. `plane/open-q.sh` files open questions.

**Modules (the real names):** Meeting Q&A · Business model + offer · Marketing engine · Agent team ·
Creative canvas · Domain MCPs · Project ops.

**Ticket template.** Every ticket carries:
- Done when: one observable check.
- Inputs: links to the brief and sources.
- Deliverable: the file path or URL.
- Owner: one named person.
- Depends on: `ZAB-n` keys.
- Budget: turns, credits, dollars.
- Spec rev: a number. A human edit raises it, and any run on an older rev stops.

**Canonical decision.** The newest `DECISION` comment on a ticket wins. `meeting/decisions.md` is the
log. Agents read the log, not the whole comment thread.

**Board fixes (week 1, an agent does them).**

| Ticket | Change |
|---|---|
| ZAB-10 | Rewrite: build one reference board inside Savee through the MCP. Record save IDs and links in the brief. No import into zs-design. |
| ZAB-11 | Rewrite: live Rebrand search for one design job, links only. No pack. Label "Blocked" until the MCP is signed in. |
| ZAB-9 | Rewrite: three delivery assets in Paper. Drop the comparison goal. |
| ZAB-12 | Add the credit cap, job IDs and rights lines. |
| ZAB-13 | Cancel. The clone is not needed. |
| ZAB-17 | Replace the weekly asset quota with "demo assets for the chosen offer". Add "Blocked" until ZAB-1 and ZAB-3 close. |
| ZAB-14, 15, 16 | Add "Blocked: Gate A". |
| ZAB-8 | Reword: "Canvas build frozen until Gate C". |

**Tool fixes (week 1).**
- `plane/setup_zab.py`: match tickets by the Plane ID stored in `zab-keys.json`, then by title. Page
  through all issues. Add a `--dry-run` that prints the planned changes.
- `~/bin/zs-plane`: add `next --role <label>`. Skip a ticket whose "Depends on" ticket is open. Add
  `stale`, which lists "Agent working" tickets with no queue comment for 24 hours. A person releases them.
- One supervising session polls ZAB. Plane allows 60 calls a minute per key.

**Grill-me loop.** Unchanged: `plane/decide.sh ZAB-n "…"` for a decision, `plane/open-q.sh "…"` for a new
question.

Done when (section 5):
- `python3 -I plane/setup_zab.py plane/tickets.json --dry-run` prints "0 changes" on a second run.
- `zs-plane next --project ZAB --role builder` lists only builder tickets with closed dependencies.
- `zs-plane stale --project ZAB` lists a test ticket left in "Agent working".

## 6. First 30 days

Day 1 is 2026-11-17. Day 30 is 2026-12-17. Week 2 holds Thanksgiving, so expect slow replies.

| Week | Outcome | Done when |
|---|---|---|
| 1 (Nov 17-23) | Decide niche, buyer, offer, price (ZAB-1, ZAB-3, ZAB-5) | A `DECISION` comment on each ticket, logged in `meeting/decisions.md` |
| 1 | Offer Brief and Leads Brief (`100m-offers`, `100m-leads`) | `meeting/offer-brief.md` states price, payment timing, customer inputs, volume and revision limits, the acceptance test, exclusions and an operator-hours estimate. The team accepts it in a comment |
| 1 | Preflight the exact pilot setup | A ZeroSum tenant exists in zs-business. A test booking on the public page shows in the dashboard and is then cancelled. `od agency build` publishes a demo site for the niche |
| 1 | Our own AEO baseline (ZAB-6). It is also the audit template | `research/02-meeting-questions/aeo-baseline.md` has a result per checklist item and 20 prompts checked by hand |
| 1 | Warm list | 30 named prospects in the ZeroSum tenant, each with a lead source. A person sends the first 10 messages |
| 1 | Board and tool fixes from §5 | The three §5 checks pass |
| 2 (Nov 24-30) | Sell: deliver free audits, hold calls, send proposals | CRM shows outreach count, conversations and audits delivered. At least one priced proposal is out |
| 2-3 | Deliver pilot 1 by hand with agent help | The customer accepts in writing against the acceptance test. A log holds operator hours, approval delays and cost per accepted asset |
| 3 (Dec 1-7) | Automate the one largest measured bottleneck | The next run takes less operator time than the logged baseline. Tests pass. Zero outbox effects for a read tool |
| 4 (Dec 8-14) | Ask for renewal, or close buyer 2 | A signed renewal or a second payment, or a written reason for the no |
| Dec 15-17 | Gate review | A `DECISION` comment on ZAB-20 for Gates A, B and C |

**What we measure:** qualified conversations, proposals, paid pilots, cash collected, operator hours per
delivery. Asset counts are not a measure.

**Before anything is published or sent** (until `marketing.campaign_readiness` exists), the operator
runs this checklist: facts match the source; claims approved; rights line for every asset; recipient list
checked against suppression; the reviewer approves the exact revision.

**Gates.**

| Gate | Passes when | Unlocks |
|---|---|---|
| A. First cash | One customer has paid and accepted, by Dec 17 | The next read-only domain tool. More sales of the same offer |
| B. Repeatable | Three paying customers, or one renewal, and delivery time is falling | The other read contracts. Tier-3 tools with payload binding. The unattended ZAB loop. More agent roles |
| C. Canvas | Three logged delivery cases that Paper plus the Mish CLI could not do, for paying customers | The canvas decision under the §3 constraints |

If Gate A fails on Dec 17: change the niche or the offer and run one more two-week sales cycle. Do not
start platform work instead.

Cold email: only if ZAB-3 picks it. Domain warm-up takes 2-4 weeks, so it cannot produce a sale inside
this window. It needs Devin's spend approval first (§7).

## 7. Open items for Devin

Only owner gates are here. Nothing in week 1 needs new money.

**Contact with real people**
- Team invites to ZS LazyGurl (ZAB-19). An agent reads the Slack and Plane member lists first and
  proposes the list. Devin confirms the emails. Then the invites go out.
- The warm outreach list and the first message. People send them. Devin approves the list and the offer
  before the first send.
- Written clearance from Paper. Needed only if Gate C starts a canvas for sale.

**New money (only if the team picks it)**
- Paper Pro seat, $16-20 per editor a month, if the free 100 MCP calls a week blocks delivery.
- An AEO tracker (Otterly from $29 a month, or Peec). Until then the team checks 20 prompts by hand.
- A cold email stack (sending domains, Instantly or Smartlead, Clay) if ZAB-3 picks cold email.
- A dollar cap for Kie.ai or FAL fallback, if the Higgsfield credit cap blocks a paid delivery.

**Credentials**
- Rebrand Gallery MCP needs a sign-in. An agent tries the `agent-login` ladder first.
- Paper Desktop must be open for its MCP. An agent starts it and retries first.

**Data loss:** none.

Closed since v1: the Higgsfield clone lookup (not needed) and the Fable model question (5.2 is in use).
