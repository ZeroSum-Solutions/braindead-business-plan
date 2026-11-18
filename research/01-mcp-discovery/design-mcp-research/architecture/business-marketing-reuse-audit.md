# Business, agent operations and marketing MCP: owned-code reuse audit

Inspected November 17, 2026. This is a bounded static audit of `/Users/zero-suminc./projects/zs-business`, HEAD `638a492cc21275791decf473a742d346b67af1dd`. No hosted API, production database, mailbox, Plane action or credential was accessed. No tests were run because this assignment is source investigation, not a code change or a deployed-service test.

The working tree already contained unrelated untracked `docs/zs-one-stop-architecture-copy/`; it was left untouched. Repo instructions and `docs/licenses.md` were read. No `.codegraph/` directory was present. No existing files were edited.

**Recommendation: build three curated domain interfaces over existing owners, not three new systems of record.** Use `zs-design` for design evidence, `zs-business` for business state and approved actions, and a marketing domain layer over the existing campaign/consent/source models. An agent-operations interface should expose the actual application workers and their evidence. A generic multi-agent orchestrator is a separate component.

## What already exists

| Owned capability | Concrete source evidence | Reuse implication |
|---|---|---|
| Shared typed domain core | `packages/core/src/edge/session.ts:1` binds HTTP and member MCP to one verified principal, contracts and dispatcher. | An MCP is already an adapter to owned business logic, not the owner of duplicate CRM records. |
| CRM, deals and booking | Remote MCP registers contact reads at `apps/api/src/mcp/tools.ts:160`, pipeline/deal reads at `:165`, resource/booking reads at `:170`. | Business briefing can be assembled from stable domain reads. |
| Inbox and weekly results | `apps/api/src/mcp/tools.ts:175` exposes threads; `:181` exposes `home_results`; `:184` exposes profile details. | Useful owner-facing questions can be answered without adding raw SQL or a general-purpose browser tool. |
| Existing remote automation MCP | `apps/api/src/mcp/tools.ts:33` describes scoped reads and pending proposals. `apps/api/src/mcp/routes.ts:124` filters listing and dispatch by the token's granted tools. | This is the safest existing starting point for a read-only business-agent connection. |
| Separate member-session stdio MCP | `packages/mcp/src/server.ts:1` authenticates a member/session per call; `:87` builds its tool surface. It includes direct business writes as well as reads (`:115`, `:133`). | Do not expose the whole member surface to a read-only agent merely because it uses MCP. Filter it or add explicit scoped tools. |
| Pending proposals | `apps/api/src/mcp/tools.ts:128` implements proposal creation; `:209` lists contact/deal/booking proposals. There are no approve/send methods on this remote surface. | Later agent writes can remain proposals that owners decide elsewhere. A pending proposal is itself a database write, so it stays out of a strictly read-only pilot. |
| Shared transactional action path | `packages/core/src/actions/dispatch.ts:103` validates the action binding; `:149` runs inside the tenant transaction; `:167` reads an idempotent replay; `:244` records action and event together. | Reuse existing ownership, approval and idempotency checks. Executor code must not bypass the dispatcher or issue direct SQL writes. |
| Tenant isolation boundary | `packages/db/src/scoped.ts:235` checks for an unprivileged runtime login; `:333` sets transaction-local role and tenant context. `packages/core/src/edge/session.ts:1` adds membership and permission checks. | The broker supplies verified tenant/actor identity. These must never come from generated tool arguments. This audit inspected the implementation; it did not rerun isolation tests. |
| Source freshness and provenance | `packages/core/src/sources/records.ts:13` maps supported subject types; `:25` stores source reference, observation time, expiry and revision; `:42` computes freshness. Member MCP exposes `list_sources` at `packages/mcp/src/server.ts:271`. | Briefs and recommendations can cite source records and distinguish stale evidence from fresh evidence. |
| Connected-app read broker | Remote `list_connections`, `list_connection_tools`, and `run_connection_tool` live at `apps/api/src/mcp/tools.ts:187`. The run result is projected, capped and marks truncation (`:200`). `packages/core/src/connections/catalog.ts:1` pins allowed tool versions, strict inputs and named output fields. | A useful existing boundary for read-only store data. Do not equate this catalog with arbitrary access to every SaaS provider. |
| Follow-up agent state and evidence | `packages/core/src/agents/records.ts:67` loads runs; `:82` reads decisions with reply and approval links; `:94` paginates runs. Member MCP exposes status and run reads at `packages/mcp/src/server.ts:278`. | An agent-operations MCP can report why a worker drafted, skipped, stopped or failed using existing evidence. |
| Worker controls and budget | `packages/core/src/agents/controls.ts:50` defines tenant settings and cost caps; `:108` handles a global kill switch; `:143` gates disabled/killed/quiet-hour conditions. `packages/core/src/agents/runner.ts:47` defines a model timeout, and `:86` runs bounded follow-ups. | Reuse controls for application agents. Do not advertise an autonomous general agent team based solely on these workers. |
| Named application-agent kinds | `packages/contracts/src/agents.ts:30` lists inquiry follow-up, appointment reminder, review request, document intake and voice receptionist. | These are defined application roles. Registration does not prove every kind is configured or enabled in the current deployment. |
| Outreach campaign state | `packages/core/src/outreach/reads.ts:46` lists campaigns; `:59` reads settings, steps, prospect status counts and daily sends; `:81` paginates prospects; `:105` reads mailbox status and daily limits without tokens. | Marketing auditing and readiness reports have reusable state and counters. |
| Outreach read/write interfaces | `apps/api/src/routes/outreach.ts:14` provides campaign reads plus separate mutation routes. Member MCP exposes campaign list/detail at `packages/mcp/src/server.ts:333`, with other operations at `:303`. | A marketing MCP can expose read-only campaign summaries without granting creation, import or sending. Some read methods already exist in core/HTTP but are not on the remote automation MCP. |
| Activation and sending boundaries | `packages/core/src/edge/outreach-session.ts:135` requests an activation approval bound to content/prospect digests; `packages/core/src/outreach/handlers.ts:257` rejects changed content/prospects. `packages/core/src/outreach/worker-send.ts:1` commits a lease-checked sending decision before contacting Gmail. | Sending must remain in the owned worker path after exact approval. A generated script or campaign-read result cannot authorize it. |

## Important distinctions

**Business app:** the current CRM, booking, inbox, source and campaign records plus the owner UI. Its data is authoritative within its tenant.

**Workflow engine:** action dispatch, state transitions, transactional outbox, automation inputs and workers. It determines what commits, what can replay, and what requires approval.

**MCP server:** a typed edge exposing a subset of those capabilities to an agent. There are already two different edges: remote automation-token MCP and member-session stdio MCP. Their permissions and tool sets differ.

**Application agent:** a bounded worker such as inquiry follow-up, with settings, budgets, model calls, run records, decisions and draft approvals. This exists in source.

**Agent team/orchestrator:** assignment, delegation, shared task state, independent review and cross-agent coordination. The inspected follow-up runner does not establish a generic agent-team runtime. Add an orchestrator only for work that needs one; do not duplicate application state in its chat history.

**Marketing layer:** campaign planning, audience evidence, consent/suppression checks, asset briefs, channel constraints and performance interpretation. Existing outreach is a useful base, but it is not proof of a complete omnichannel marketing product. This audit found no basis to claim ready-made Google/Meta ad buying, Klaviyo lifecycle orchestration, universal multi-touch attribution, or complete social scheduling from these files.

The weekly-results implementation is deliberately narrower than a marketing attribution suite. `packages/core/src/reads/home.ts:28` compares this week so far with the corresponding previous span, and `:55` groups won-deal values by currency and lead source. Those are deal values, not cash collections, lifetime value or ad-platform ROAS. Keep currencies separate.

## Three concrete read-only pilot contracts — proposed

These are domain contracts to build over current code, not names already implemented.

### 1. `business.operating_brief`

Input: a permitted business connection, reporting zone/window and bounded detail limits. Tenant/actor come from the verified connection, never the request body.

Read: business profile, `home_results`, pipelines/deals, upcoming bookings and unresolved inbox threads. Join records by their authoritative IDs, not fuzzy email/name matching.

Return: lead/booking/won-deal totals with exact date bounds, revenue arrays by currency, a short exception list, record IDs/links, source freshness, pagination/coverage and missing-data notices. Reduce customer text before returning it when aggregate evidence suffices.

Ready-to-test core exists. The composite tool and bounded cross-read evidence packet are new. The remote MCP already exposes most inputs under separate read scopes (`apps/api/src/mcp/tools.ts:160`). Verify live configuration and isolation on a fixture or branch before using client data.

### 2. `business.agent_exception_queue`

Input: agent kind, run window, status filters and cursor.

Read: worker settings/status, recent runs, stop reasons, decisions, pending approvals and source freshness. Return stopped/failed/stale/awaiting-owner items with their evidence IDs and the exact next decision required. A recommendation to resume is not a resume action.

Follow-up status/run reads already exist in member MCP (`packages/mcp/src/server.ts:278`). The remote automation MCP does not currently list equivalent general agent-run/approval read scopes in its inspected tool table; extend the scoped domain read path instead of passing an owner session to an external agent. Start with inquiry follow-up, whose run detail model is explicit; do not pretend all agent kinds have identical decision schemas.

Done check: seeded disabled/quiet-hour/model-timeout/stale-input and pending-approval cases are identified correctly, cross-tenant runs are absent, every exception cites a real run/decision, and the tool cannot trigger drafts, stop/resume workers or approve anything.

### 3. `marketing.campaign_readiness`

Input: campaign ID and an as-of/reporting window.

Read: campaign configuration/steps, prospect status counts, linked mailboxes and capacity, source records, and existing consent/suppression facts through approved domain reads. Return blockers such as unconfigured mailbox, missing legal/profile fields, paused campaign, exceeded capacity, stale evidence or audience changes, plus evidence IDs and an asset/copy brief for the design MCP. Expose counts/statuses by default; do not export the full prospect list to unrelated research providers.

Campaign list/detail exists in member MCP (`packages/mcp/src/server.ts:333`); richer prospect/mailbox reads exist in core/HTTP (`packages/core/src/outreach/reads.ts:81`, `apps/api/src/routes/outreach.ts:19`). A new read-only marketing-token scope/projection is needed for this full contract. Internal worker pre-send checks cannot simply be relabeled a public read API.

Done check: a fixture campaign with changed content/audience, paused mailbox and suppressed prospects produces the correct blocker report with no imports, proposal writes, activation requests or sends. A readiness result is an as-of report, not a guarantee of consent or permission to send later.

## How the three domain MCPs fit

```mermaid
flowchart LR
  O[Agent or optional Executor] --> D[Design MCP: zs-design]
  O --> B[Business MCP: scoped zs-business reads]
  O --> M[Marketing MCP: curated campaign evidence]
  B --> C[Owned business core and tenant state]
  M --> C
  D --> R[References, visual evidence, fonts, components]
  M -. aggregate brief and constraints .-> D
  B --> E[Runs, decisions, approvals, source records]
  M --> E
  O -. future exact proposals .-> P[Owner decision]
  P --> A[Existing dispatcher and workers]
  A --> C
```

Share IDs and evidence contracts, not an unrestricted credential pool. The marketing MCP can ask design for an asset brief using non-sensitive campaign constraints; design should not need customer contact records. Executor can combine the three while keeping all inner-call scope checks at the domain edge.

## Later writes: reuse current approval paths

- Remote automation proposals (`propose_*`) are writes that create pending approvals, not immediate business mutations. Existing supported proposals cover contact upsert, deal creation/stage movement and booking creation (`apps/api/src/mcp/tools.ts:209`). Future campaign proposals need explicit contracts and bindings; they are not present on this remote table today.
- Member stdio can create draft campaigns and import prospects directly through an authorized member session (`packages/mcp/src/server.ts:303`). It does not require a separate interactive approval for every draft-state change. **Activation is the explicit owner-approved boundary** (`:315`), and there is no MCP approve tool. Do not claim both MCP edges enforce identical approval semantics.
- Campaign activation approvals bind the exact content and prospect set; changes require a fresh decision. Preserve this when adding agents.
- Replies/sends, site publishing, spend, grants and worker control must use their owning typed action/worker paths. Do not place generic send/publish/SQL functions in a Code Mode sandbox.
- A read-only pilot should omit even seemingly benign writes such as source observations, draft campaign creation, pending proposals and pause/stop actions. Its proof should include zero outbox effects and denial of those tool names before dispatch.

## Practical next step

Use a fixture tenant to run the three read-only contracts with a compact common evidence envelope: `as_of`, scope, covered window, records/cursors, source references, freshness, omissions and recommended owner decisions. Compare native domain calls with optional Executor composition. Measure correctness, exact pagination, tenant refusal, PII minimization, upstream calls, context use and wall time. Add approved writes only after this read-only layer passes.

This reuses substantial owned code. It does not certify current deployments, enable a worker, connect a mailbox or establish production readiness.
