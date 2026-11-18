# Design, business and marketing MCPs: the build decision

Updated November 17, 2026. This is the current synthesis. The earlier video/company report and first pilot remain historical evidence.

**Build curated domain interfaces over the systems you already own. Use Executor, Zapier or Composio selectively behind or above those interfaces.** Your design MCP should understand design evidence and constraints. Your business MCP should understand authoritative records, exceptions and approvals. Your marketing MCP should understand briefs, audiences, campaign readiness and results. A single endpoint containing a large pile of provider tools does not supply those contracts.

The local audits found that much of this foundation already exists: `zs-design` is a multi-source design evidence MCP, and `zs-business` has both member-session and scoped remote MCP surfaces. The next step is to extend and constrain those systems. This research has not built or deployed the proposed new domain tools. [Design audit](architecture/existing-system-audit.md), [business/marketing audit](architecture/business-marketing-reuse-audit.md).

## Different layers, with real overlap

MCP defines how a client discovers and calls capabilities. It does not itself supply an agent's reasoning loop, a company database, or a durable workflow engine. An MCP tool can call any of those services, but their state, identity and failure behavior still need owners.

| Layer | What it owns | Best use here |
|---|---|---|
| Domain MCP | Task-specific inputs, evidence, constrained outputs, permissions and meaningful failure states | Extend `zs-design`; expose curated business and marketing contracts over `zs-business` |
| Agent/harness | Planning, model calls, tool choice, delegation, review and stopping | Reuse existing agent clients/workers; expose bounded jobs only when a task needs them |
| Programmatic execution | Filtering, joins, loops and compact results outside model context | Optional Executor or another maintained execution backend for unusual compositions |
| Connection platform | Provider integrations, account authorization, tool discovery and credential handling | Direct existing MCPs first; Zapier or Composio where they solve a real connection gap |
| Durable workflow | Triggers, schedules, state transitions, retries, approvals and execution history | Existing owned workers or a selected managed workflow system |

These are responsibilities, not mutually exclusive product categories. Executor documents apps, accounts and authored workflow capabilities; its ad hoc execute sessions still have a restart/resume limit. Composio documents code/workbench execution, which is the closer overlap with that execution layer. Zapier has managed/agentic MCP modes and account-dependent, per-app code actions, a narrower contract than a general cross-app execution surface. It would be wrong to say only Executor can batch calls, or that Zapier and Composio are interchangeable. The provider comparison gives the current primary-source detail. [Provider comparison](research/04-zapier-composio-executor.md).

**My recommendation:** keep the domain contracts portable. Use one suitable connection/execution backend per need, and avoid chaining every platform merely because each can connect to the others. Existing working direct integrations are the default starting point. A new managed platform is justified by a measured reduction in connection/operations work. No comparison here establishes that custom domain MCPs are faster, cheaper or higher quality than Zapier or Composio; the reason to own them is the domain contract, evidence and action rules.

## The three domain interfaces

The following tool names are proposed contracts, not claims about existing registrations.

| Domain | First useful contract | Return | Reuse |
|---|---|---|---|
| Design | `design.research_brief` and bounded `design.inspect_reference` | A short reference manifest, actual visual handles, token/component evidence, constraints, source/rights and missing coverage | Existing find/rerank/similar search, cached images, runs, provenance and fonts/components in `zs-design`; board export is a later write-surface step |
| Business | `business.operating_brief` and `business.agent_exception_queue` | Exact reporting bounds, authoritative record IDs, currency-separated metrics, stale/missing sources, stopped/failed/awaiting-owner work | Existing CRM, booking, inbox, scoped MCP reads and source records; a new scoped exception projection should start with inquiry follow-up worker evidence |
| Marketing | `marketing.campaign_readiness` | Audience and consent/suppression status, content/assets, mailbox readiness (email outreach today), limits, missing evidence and approval state | Existing outreach campaign/prospect/mailbox models and the approved sending path; add scoped read projections where absent |

A pending proposal is still a write. Keep these first contracts read-only. Later action tools should create exact, reviewable proposals and use the existing action dispatcher/approval workers. Generated code must not obtain direct SQL or sending access as a shortcut. The existing business member MCP includes mutations, so it is not a safe read-only surface without filtering. The existing workers are bounded application agents, not a generic agent-team orchestrator. Source registration does not prove each kind is enabled in production. The richer agent-run/approval reads need an additional scoped remote projection. Existing outreach is not a complete omnichannel marketing suite: ads, lifecycle integrations, attribution and social scheduling would be new work. Readiness is an as-of evidence report, not a guarantee of consent or permission to send. Won-deal value is not collected cash or ad-platform ROAS. [Owned-code boundaries](architecture/business-marketing-reuse-audit.md).

Use shared infrastructure for identity, tenant/project scope, evidence handles, provenance, source freshness and receipts. Expose separate scoped connections or endpoints for each domain. The domain layer must pin the intended provider account before dispatch rather than trust a default or the most recent connection. Separate processes are an operational choice; distinct domain permissions do not require them. The current local gateway client label is self-asserted routing metadata, not hosted tenant isolation.

## The design MCP should package evidence, not adjectives

The saved videos repeatedly point to a useful workflow: choose real references, make the visual direction explicit, capture a durable contract, build, render and review against that contract. The strongest new lesson is to constrain both component props and information architecture: an eligible component can still be placed in the wrong layout or show the wrong business fact. Preserve content/date/currency invariants separately from visual options. [Full-caption reviews](videos/README.md).

A design evidence packet should include:

- The brief's audience, task, platform, brand and primary action.
- A small diverse shortlist with real screenshots or motion frames, source dates, reason for match and rights/use scope.
- Observed tokens and component handles, with inferred values labeled separately. A screenshot cannot establish exact CSS values by itself.
- Layout/slot/component eligibility, responsive states, interaction constraints and reduced-motion variants where relevant.
- A versioned selected direction, plus element-scoped changes and accept/discard history.
- A render/inspection receipt: which images, viewports and states were actually checked, what failed, and what remains unseen.

Keep skills, MCP evidence, an editable workbench, and renderers separate. Skills teach a method. MCP tools retrieve or act. Figma/Paper provide editable design context/canvas capabilities. Browser and media renderers produce evidence. A motion skill does not imply that every web page should constantly animate. Several videos celebrate pauses and contrast; others optimize dense motion explainers. Those are different media presets, not one universal rule.

[Inspo](https://github.com/Nutlope/inspo) is a relevant repository reference for a bounded design-MCP contract. The inspected source provides compact recommendations, visual evidence, design-system details and component drill-down. Its publisher's old benchmark defaults disagree with its current HTTP source, so do not copy historical savings ratios as a current result. The software is MIT; third-party screenshots retain separate rights. Client-facing Refero/60fps integrations require the applicable agreement; do not infer redistribution rights from an MCP connection. No repository watch was requested after the user clarified the scope. [Pinned Inspo review](repository/inspo-review.md).

Current Figma capabilities include writes, so older blanket statements that its MCP is read-only are stale. Prefer official current docs over an older cross-tool tutorial. The ecosystem note also distinguishes component retrieval from entitlement-gated generation. [Ecosystem source review](research/03-design-mcp-ecosystem.md).

## What the papers change

The original Code Mode video explicitly links Recursive Language Models, Context Language Models and the Mismanaged Geniuses Hypothesis essay. RLM-style inference can keep a corpus outside the root context and inspect selected slices without training a new model. The no-recursion baseline still matters. The RLM author repository’s default local environment is not a security boundary; a maintained isolated runtime and brokered capabilities remain separate implementation work. This supports evidence handles, bounded reads and programmatic reduction before assuming recursive agents will help.

CLM context-as-file can also be used zero-shot, but it needs an agent loop that synchronizes edits into the next prompt. A normal MCP server cannot promise to rewrite a stock client's conversation. Suffix Cache Reuse is a separate, approximate serving/KV-cache technique. Editable context also needs protection against persistent prompt injection. The CLM authors' code is noncommercial; do not adopt it as a permissive commercial dependency. [Paper notes and verified anchors](papers/README.md).

Design2Code is additional research, not a paper named in the video. Its rendered evaluation helps explain why correct IDs, tool calls or a tidy JSON brief do not prove visual fidelity. Static screenshot similarity also does not establish dynamic interaction quality. Use owned or explicitly permitted fixtures for visual tests and keep interaction/accessibility checks separate.

## What the local Executor pilot establishes

The first owned-data pilot showed correct routing and substantial output reduction, but direct MCP was faster only in that pilot's simple searches. The broader expansion then exposed connection failures, large-result handling and measurement-harness issues. Provider terms also required excluding the Refero/60fps benchmark cohort. Those runs remain private audit evidence and do not support a performance claim. [First pilot](research/02-first-local-pilot.md), [current experiment status](benchmarks/README.md).

The permitted cohort uses owned metadata/memory and official public documentation. It separates native model-driven MCP, host-side programmatic execution and Executor composition. A supplied recipe is labeled as supplied; input/cache counters are observable usage, not a subscription invoice, and JSON bytes are not tokens. Where a model cannot inspect the full returned evidence or a required source call fails, faster completion is not a win.

The installed Executor interpreter also rejects class declarations: the shared recipe had to use its supported orchestration subset. A transport-compatible MCP call does not make arbitrary JavaScript compatible with every execution runtime. A corrected five-source execute completed, but upstream documentation timeouts still prevented the final paired comparison.

**No reliable general crossover has been established.** This is a reason to retain the direct/domain path and keep Executor optional. It does not establish that Code Mode never helps. A useful next decision compares correct completed tasks, operational failures and model work under the same evidence/access contract; design quality needs its own rendered test.

## Build map

| Step | Deliverable | Observable check |
|---|---|---|
| Reuse inventory | A canonical tool/scope map for `zs-design` and `zs-business`, including mutation boundaries | Existing registration and dispatch match the map; no owner session is passed as a broad automation token |
| Domain read contracts | Design evidence brief, business operating/exception brief and marketing readiness brief | Each cites authoritative evidence, reports missing coverage and fits a bounded output schema |
| Shared evidence layer | Owner/project-scoped handles, dates, rights, versions and bounded detail reads | Restart, stale source, missing asset and denied cross-scope read are tested |
| Design loop | Selected reference/direction, canonical tokens/components and matched-viewport render receipts | Actual visual inspection, layout/content invariants, mobile states and reduced motion pass on owned fixtures |
| Backend comparison | Direct domain tools versus one chosen composition/connector backend, on owned/permitted fixtures only; disable Refero/60fps and any unchecked Mobbin/Awwwards sources | Same tasks and permissions; correct answers, full evidence, calls, time, failures and observable usage compared |
| Controlled actions | Exact proposals and domain-owned execution after the required approval | Changed content invalidates approval; retries do not duplicate sends, spending or business mutations |

These are engineering proposals, not a delivery estimate or approved implementation. The local folder contains source ledgers, timestamped video notes, code audits and reproducible offline integrity and pilot tests ([test guide](tests/README.md)) so the next build can start from evidence rather than another generic tool catalog.
