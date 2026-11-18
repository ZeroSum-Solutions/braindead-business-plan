Domain MCP research synthesis — November 17, 2026

This is a summary research pack, not a deployment or visual-quality certification. The local dossier holds all caption notes, source hashes, code audits and tests. Original two-source pilot results are historical; restricted Refero/60fps benchmarks are excluded. No reliable general crossover is established.

# Authoritative decision brief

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


---

# Provider comparison

# Domain MCPs, Zapier, Composio and Executor

Checked November 17, 2026 against current first-party documentation. This is an architecture comparison, not a live vendor benchmark or an account-entitlement check. No connectors, subscriptions, accounts or automations were changed.

**They solve different layers, with growing overlap.** A design MCP, business-agent MCP and marketing MCP would provide your domain objects, rules, evidence and useful outputs. Zapier and Composio can supply connections, authentication and app actions underneath them. Executor can supply a shared app/runtime layer and programmatic tool composition. None automatically gives you the right domain contracts. It is also no longer accurate to say that only Executor has discovery, code execution or approvals.

## What the products actually provide

| Layer / product | What is documented | What remains your responsibility |
|---|---|---|
| Your domain MCPs | Proposed interfaces for design research/handoffs, business operations and marketing work. | Domain schemas, source-of-truth rules, client identity, evidence, quality checks and when a write is authorized. |
| Zapier MCP | Agentic mode uses discovery/management meta-tools; managed mode exposes your fixed enabled actions directly. Existing Zapier app connections execute the actions. Some accounts also receive sandboxed custom code actions. | Configure the scope and intended connection; do not equate a broad action catalog with a specialist agent. |
| Zap workflows + AI by Zapier | Event/schedule-driven workflows, deterministic steps, agentic tool-calling steps, history, configured approvals and replay. | Define the process, outputs and business rules; validate retries and publishing behavior for each action. |
| Composio | User-scoped sessions, tool discovery/execution, connected-account authentication, filters, triggers and persistent sandbox tools. | Agent loop or workflow handler, domain semantics and deployment; explicitly narrow default access and account selection. |
| Executor | Authenticated apps and MCP tools, JavaScript composition, scoped connections, app-defined approval policies, plus optional authored app storage/UI/background workflows. | Write the domain app/contract, configure accounts and approvals, and verify the chosen deployment/runtime. |

Sources: [Zapier MCP tools](https://docs.zapier.com/mcp/overview/how-tools-work), [Zapier connections](https://docs.zapier.com/mcp/overview/how-connections-work), [Agents migration](https://help.zapier.com/hc/en-us/articles/47402591569805-Migrating-from-Agents-to-AI-by-Zapier), [Composio sessions](https://docs.composio.dev/docs/configuring-sessions), [Executor MCP](https://executor.sh/docs/mcp), [Executor product/app examples](https://executor.sh/).

## The differences that affect a real build

**Authentication and account identity.** Zapier MCP runs through existing Zapier app connections; supported clients use OAuth, while other clients/custom code can use a server connection token. Composio separates an authentication configuration from each user's connected account, handles token refresh, and supports pinning the intended account in session configuration. Executor stores provider accounts and uses the accounts linked to an app's requirements. Current Executor docs say a call cannot select an account through its input; changing the app link changes which account future calls use. For client work, do not silently use a provider's default or most recently connected account. Bind the intended tenant/account in your own domain capability before dispatch. [Zapier auth](https://docs.zapier.com/mcp/overview/how-connections-work), [Composio auth](https://docs.composio.dev/docs/authentication), [Composio account selection](https://docs.composio.dev/docs/configuring-sessions#account-selection), [Executor account behavior](https://executor.sh/docs/mcp#codemode).

**Discovery and execution overlap.** Zapier agentic mode dynamically discovers/enables actions rather than loading every app action at once. Its rolling `write_code_action` feature creates an authenticated custom action for an app; the docs do not establish that this is the same general cross-app program surface as Executor `execute`. Composio sessions include a persistent sandbox/workbench and Bash helper by default, which is a direct overlap with the programmatic-execution/context-management idea. It can also expose exact tools directly for narrow agents. Executor's interpreter composes tools through its trusted broker and has no ambient network, filesystem or process access. These are different execution contracts, not a single feature called “MCP.” [Zapier tools](https://docs.zapier.com/mcp/overview/how-tools-work), [Composio configuration](https://docs.composio.dev/docs/configuring-sessions), [Executor code mode](https://executor.sh/docs/mcp#codemode).

**Triggers and scheduling.** Calling a tool through MCP is not by itself a standing automation. Zapier's workflow layer runs from native triggers and can include AI by Zapier inside the same process. Composio triggers deliver signed app events and manage delivery/retries; your application supplies the handler. Executor advertises authored schedules, webhooks and durable app workflows. Keep that authored workflow feature separate from an ad hoc `execute` program: Executor's MCP docs explicitly say a lost execution session cannot resume after a server restart. A scheduler, job store and idempotent effects need their own verified contract. [Zapier triggers](https://help.zapier.com/hc/en-us/articles/45394909914381-Set-up-your-agent-s-trigger), [Composio triggers](https://docs.composio.dev/docs/triggers), [Executor app/background features](https://executor.sh/), [Executor restart limit](https://executor.sh/docs/mcp#what-is-coming-later).

**Retry and state are operation-specific.** Zapier distinguishes replaying errored steps from replaying an entire run; the latter reruns successful actions as well. Composio's documented session-meta execution helper sends a call once without retry; its trigger delivery retries are a different mechanism. Executor can pause a program for approval, but previously completed tool effects remain completed if a later call fails or a person declines. None of this gives a cross-service transaction automatically. A marketing send/publish or business-record update needs an idempotency key or reconciliation before retry. [Zapier replay](https://help.zapier.com/hc/en-us/articles/19220226086797-What-is-replay), [Composio meta execution](https://docs.composio.dev/docs/configuring-sessions), [Executor approvals](https://executor.sh/docs/concepts/tools-and-approvals).

**Write approvals.** AI by Zapier can require approval before a selected tool runs, but the migration guide says tools otherwise run without pausing by default. Composio now documents experimental toolkit/tool/tag approval filters and an input-request continuation flow; an approval list alone does not restrict availability. Executor policies decide per operation, but the grant's elicitation mode matters: current docs include an automatic mode relying on the outer client's permission check, alongside model/native/browser modes. For your domain MCPs, a “draft” operation must never become a send because an outer `execute` call was allowed. Scope and action approval are separate checks. [Zapier per-tool approval](https://help.zapier.com/hc/en-us/articles/47402591569805-Migrating-from-Agents-to-AI-by-Zapier), [Composio approval configuration](https://docs.composio.dev/docs/configuring-sessions#requiring-tool-approval), [Executor modes](https://executor.sh/docs/mcp#elicitation-modes).

## How the domain MCPs can fit

This is a proposed structure:

| Domain | Useful domain operations | Output / domain state worth owning |
|---|---|---|
| Design | Research a brief; inspect selected references; retrieve approved tokens/component mappings; compile a handoff; evaluate an owned render. | Provenance-linked reference handles, approved brand contract, asset versions, editable artifact and critic evidence. |
| Business AI agents | Assemble a case/work item; read authoritative records; reconcile evidence; propose a change; apply an approved change. | Tenant/account binding, source timestamps, unresolved conflicts, action ledger and reconciliation status. |
| Marketing | Assemble campaign context; retrieve performance data; produce channel-specific drafts; check brand/rules; schedule or publish approved versions. | Versioned campaign brief, content/assets, evidence, destination, budget boundary and approval tied to the exact draft. |

The shared layer can own identity, credentials, capability scoping, source adapters, trace IDs, artifact handles and repeat-safe execution. Each domain keeps its own vocabulary, rules and evaluations. The same Google Drive or CRM connection can be reused without exposing every raw action to every domain.

Implementation options are alternatives, not a requirement to stack everything:

- **Own domain servers + connector backend:** the agent calls a narrow domain MCP; its implementation calls direct APIs, selected Zapier actions or Composio sessions. Use native SDK calls internally where that removes unnecessary nested discovery.
- **Domain apps in Executor:** implement the domain contracts as authored apps with selected tools, then publish separate scoped connection URLs or use one scoped client. This keeps the semantic layer while reusing Executor's account/runtime machinery. Do not merely import every raw provider tool and call that a finished design/business/marketing MCP.
- **A Zap for a stable recurring process:** keep its deterministic workflow and approved AI steps in Zapier if it already meets the need. A custom MCP is useful when the same domain capability must be callable from several agents/clients or requires richer evidence/visual/artifact contracts.

## Practical recommendation

Own the domain contracts and tests first; choose one connection/execution path for each capability. Reuse existing working connections before adding a second auth platform. Keep Executor optional: use it when its local control, authored apps or composition simplify the real workflow. Do not add it in front of Composio's sandbox just to obtain another sandbox, or in front of a simple fixed Zap merely to add another hop.

For an initial build, a design domain can extend the existing reference system; business and marketing domains can start as narrow read/draft capabilities with explicit evidence. Keep the recurring scheduler in one place. Benchmark direct domain calls against an optional composed path on owned/permitted fixtures, including failures, account correctness and full task time. There is no result here proving universal speed, price or quality superiority over Zapier or Composio.

## Hosting, licensing and commercial limits

Executor documents a Docker self-host containing the API, MCP endpoint, runtime, authentication and dashboard. Its repository license is MIT. Composio's inspected repository license is also MIT, but that repository/license is not evidence that its hosted authentication, tool-execution backend and managed sandbox can all be self-hosted. This review establishes no self-hosted replacement for the Zapier service. Hosted-service contracts, provider API terms and reference-content licenses remain separate from open-source SDK licenses. [Executor self-host](https://executor.sh/docs/run/self-host), [Executor license](https://github.com/UsefulSoftwareCo/executor/blob/main/LICENSE), [Composio license](https://github.com/ComposioHQ/composio/blob/next/LICENSE).

No pricing total is inferred. Compare the actual selected app actions, model access, task accounting, sandbox/runtime usage and hosting after a bounded workload is specified. Current public docs and the locally pinned Executor version may differ; a documented newer capability is not a claim that the installed pilot has it. This review did not migrate Agents, enable tools, change approval mode, deploy a workflow, or purchase access.


---

# Papers and limits

# Papers behind the Code Mode video

Checked November 16, 2026. This is the literature lane of the design-MCP dossier. It separates paper results, the video's interpretation, and proposed engineering. No new models were trained, papers reproduced, or code dependencies installed for this lane.

The useful direction is **external evidence plus bounded programmatic retrieval**, followed by visual verification. Recursive delegation and editable conversation history are optional later layers. The papers do not establish that more agents, larger scripts, or lower returned byte counts produce better design work.

## Exact video attribution

The original video is Ray Amjad's [Code Mode Is Claude Code's BIGGEST Harness Change Yet](https://www.youtube.com/watch?v=DRNbxPk9Ab8), uploaded November 16, 2026. Its saved description explicitly links the following:

| Reference | Attribution | Type and identity |
|---|---|---|
| [Recursive Language Models](https://arxiv.org/abs/2512.24601) | Discussed at [11:23](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=683s) | Paper by Alex L. Zhang, Tim Kraska, Omar Khattab; MIT CSAIL. The December original is [v1](https://arxiv.org/html/2512.24601v1); the inspected expanded revision is [v3](https://arxiv.org/html/2512.24601v3). Do not mix their results or describe the expanded training experiments as part of the December version. |
| [Context Language Models](https://arxiv.org/html/2609.37725) | Named at [13:36](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=816s) | Paper led by Rulin Shao, with authors across University of Washington, Meta Superintelligence Labs, MIT and Trillium Labs. Calling it simply “the Meta paper” omits the collaborators. |
| [The Mismanaged Geniuses Hypothesis](https://alexzhang13.github.io/blog/2026/mgh/) | Discussed at [09:44](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=584s); also linked in the description | April 9, 2026 essay by Alex Zhang, Zhening Li and Omar Khattab. It is a hypothesis and engineering argument, not a third peer-reviewed paper. |
| [Anthropic context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) | Discussed at [13:50](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=830s) | Product documentation, not a paper. Relevant to API behavior and prompt-cache invalidation. |

The local description and automatic captions are listed in `source-inventory.json`. Paper names are corroborated by the description, so caption transcription errors do not determine identification. The video labels prospective Claude context tools as unreleased; the papers do not turn those into a public API contract.

## What the papers actually support

**RLM:** keep the long input and intermediate values in a persistent execution environment. Give the root model handles and bounded observations; generated programs can invoke a sub-model on chosen slices and assemble the result outside the root conversation. Both the original and revised work evaluate existing models; the revision adds small-model post-training. Inference-only adaptation is possible. The original experiments include a no-subcall ablation that sometimes beats recursion. The revision reports sensitivity to prompting, coding ability, decomposition errors, sequential-call latency and excessive subcall costs. These are long-context text/reasoning experiments, not a design-quality benchmark. [Methods and algorithms](https://arxiv.org/html/2512.24601v3#S2), [limitations](https://arxiv.org/html/2512.24601v3#S7), [negative results](https://arxiv.org/html/2512.24601v3#A2).

**CLM:** mirror the live conversation as an editable file and synchronize edits into the model's next prompt. The paper tests this zero-shot and with learned strategies. This differs from RLM: selecting what to read into a conversation does not itself manage the conversation after those observations accumulate. Suffix Cache Reuse is a separate serving optimization: it reuses some pre-edit cache states and is approximate, rather than mathematically identical recomputation. Results depend on the evaluated task, model and serving setup. The paper also flags persistent prompt injection through editable context. [Context-as-file method](https://arxiv.org/html/2609.37725#S4.SS1), [SCR](https://arxiv.org/html/2609.37725#S4.SS3), [discussion](https://arxiv.org/html/2609.37725#S6).

**MGH:** the authors argue that the space and quality of task decomposition may be a major bottleneck. Use this as a testable design hypothesis. It does not demonstrate that unrestricted delegation, recursion at every step, or a particular commercial model is optimal for Devin's work. [Essay](https://alexzhang13.github.io/blog/2026/mgh/).

## What fits in an MCP server

The following is an engineering interpretation of the mechanisms, not a feature list promised by the papers.

| Mechanism | Feasible in a design MCP | Additional control needed |
|---|---|---|
| Keep full reference metadata, transcripts, DOM/CSS and media outside model context | Yes: artifact IDs, metadata, pagination, search, slices and batch reads | Durable local storage and source adapters |
| Programmatically filter, deduplicate and join source results | Yes: bounded query/execute service with brokered read capabilities | An execution runtime and per-call policy |
| Preserve research objects between executions | Yes: explicit typed, owner-scoped handles and expiry | Session/job storage; plain local JavaScript variables need not persist |
| Invoke a model on selected source slices from a program | Possible through an explicitly provided model-call capability | Approved model route, per-run budget, concurrency/depth limits and traceable outputs |
| Rewrite a stock Claude Code/Codex client's earlier conversation | An ordinary MCP server cannot make that promise | A client/harness integration that controls construction of the next model request |
| Reproduce zero-shot CLM context-as-file behavior | Possible in an agent loop you own, without changing weights | Synchronization between editable context and subsequent prompts; protect immutable user instructions and provenance |
| Reproduce CLM Suffix Cache Reuse | No generic MCP wrapper can provide it | Serving-engine and KV-cache access; this is not a normal hosted-API capability |
| Learn new model weights for decomposition/context policies | Not necessary for the initial MCP | A separate training project if experiments later justify it |

Do not conflate an external evidence store with editable live context, or either with server-side KV-cache reuse. They solve different parts of the problem.

## A directly relevant additional paper

[Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering](https://arxiv.org/html/2403.03163v2), by Chenglei Si, Yanzhe Zhang, Ryan Li, Zhengyuan Yang, Ruibo Liu and Diyi Yang, is **additional research, not a paper mentioned in this video**. The project page uses the earlier subtitle [How Far Are We From Automating Front-End Engineering?](https://salt-nlp.github.io/Design2Code/); it is the same project, and the revised paper is the authority for the inspected experiments.

Its screenshot-to-code task compares rendered output to a reference using overall visual similarity and element-level content, placement and color, complemented by human judgment. Its limitations explicitly leave dynamic interactions for future work. Historical model rankings from that paper are not current model recommendations. The practical lesson is that correct tool routing or a compact text brief does not establish visual fidelity, interaction quality or design taste. [Evaluation](https://arxiv.org/html/2403.03163v2#S4), [limitations](https://arxiv.org/html/2403.03163v2#Sx1).

## Proposed design-MCP application and tests

These are proposals to evaluate against Devin's real references, not published effect sizes or approved product decisions.

1. Store complete source evidence once. Index references by source ID, capture date, viewport, usage rights, brand, pattern, content and available media. Return a small reference manifest before fetching full assets.
2. Add a bounded research program that searches several sources, fetches details, deduplicates, extracts candidate tokens/patterns and returns cited evidence. Prefer this when the task needs aggregation over many records; preserve a direct path for a small lookup.
3. Keep the brief and approved design constraints separate from replaceable research notes. A mutable summary must retain links to the underlying evidence and must not silently rewrite the user's requirements.
4. Make selected screenshots, crops and motion keyframes available to the vision model. Text-only indexing is insufficient evidence that a page looks right. Reuse supplied/local licensed assets, and distinguish inspiration from rights to copy.
5. Render the generated page and compare it with the actual reference at matched viewports. Check content completeness, layout and brand tokens; add separate interaction and accessibility tests because screenshot similarity cannot prove those.
6. Add recursive visual or document analysis only after a benchmark shows a benefit. Bound the number and size of child calls; retain source citations and disagreement rather than treating a critic's confidence as proof.

Suggested evaluation cases: one reference lookup; a multi-source comparison; a dense audit that must inspect every returned reference; a long transcript-plus-reference corpus; conflicting brand constraints; and a screenshot reproduction with a real render. Measure final correctness and visual quality alongside total model input/output/cache tokens, source calls, retries, latency and failure rate. Compare native MCP, host-side batching and gateway execution under the same task and permissions. The RLM papers specifically motivate testing the no-recursion baseline; they do not justify assuming a win.

## Code reuse and evidence limits

The [RLM author repository](https://github.com/alexzhang13/rlm) identifies an MIT license. Its default local execution environment is explicitly not a production security boundary. Use its architecture as a reference; inspect and pin an appropriate isolated runtime before adopting code.

The [CLM author repository](https://github.com/facebookresearch/context-language-models) identifies **CC BY-NC 4.0**. Do not assume its code is a permissive commercial dependency. Keep the published mechanism separate from the license of a particular implementation.

This lane read the original and revised RLM methods, results and negative-results sections; CLM methods, results, safety discussion and SCR appendix; the MGH essay; and Design2Code methods, evaluation and limits. It did not reproduce their training or benchmark results, certify a sandbox, or establish a portable token/cost improvement. All harvested sources used the local free crawl path; no paid research calls were made. `claims-evidence.jsonl` records short byte-checked anchors; `source-inventory.json` records URLs, local harvest paths and SHA-256 hashes.


---

# Design ecosystem and rights

# Design MCP ecosystem: what to reuse and what to build

Primary-source review, November 16, 2026. This is one supporting lane in the design MCP research folder. Public documentation establishes capabilities; it does not establish that Devin's current account or installed client can call every listed tool. No services were installed, purchased, or changed in this research lane.

**Recommendation:** build the design MCP as a small domain layer over existing sources and canvas tools. Keep the canonical reference record, visual evidence, design tokens, component mapping, and rendered verification together. A gateway can shorten the research pipeline, but its successful JSON reductions do not prove that the resulting design looks good.

**A concrete restriction changes the benchmark plan:** current Refero and 60fps standard terms expressly restrict AI/model benchmarking or evaluation with their content. Their ordinary internal design-reference workflows are allowed uses. Do not use either content collection as an evaluation dataset or expose either behind a customer-facing service without the applicable agreement. Use owned designs and permissively licensed fixtures for repeated model/design evaluations instead. This is a reading of the published restrictions, not a conclusion about a particular account's contractual rights. [Refero terms, sections 10 and 13](https://doc.refero.design/legal/terms-of-use), [60fps terms](https://60fps.design/terms).

## Reusable implementations

| Source | Established capability | Role in a unified design MCP | Boundary |
|---|---|---|---|
| Figma MCP | Structured layer context, lightweight metadata, selected variables/styles, screenshots, assets, component mappings, and motion context. | Inspect a real design system and recover implementation context. | Current remote server also exposes canvas writes; do not label the entire Figma server read-only. |
| Code Connect | Connects component instances with real imports, code snippets, framework labels and custom instructions. | Reuse the client's actual code components rather than inventing lookalikes. | Mappings must exist and match the intended framework; access is plan/seat dependent. |
| Paper MCP | HTML/CSS-oriented editable canvas; read design context and write designs. | Design review and editable handoff; a candidate canvas target for web-first work. | Current tool definitions and active file identity must be checked; tool discovery alone does not prove a reachable open canvas. |
| shadcn MCP and registry | Browse/search/install from configured public, third-party and private registries. Registry items describe files, dependencies and token CSS. | Resolve deployable components against a project-owned registry. | Installation changes code; search/retrieval and installation should be separate capabilities. Registry compatibility is not proof of style fit or permission to redistribute every item. |
| 21st MCP | Catalog search and component-code retrieval are separate from hosted generation. The old Magic package now proxies the unified service. | Optional component discovery adapter. | Discover actual account tools and generation entitlement; do not infer that component access includes hosted AI. |
| Refero | Real product screens/flows with structured UI/UX metadata. | Reference discovery and client/internal research boards, with source links. | Standard MCP permission does not include benchmarking, model evaluation, competing datasets or customer-facing embedding. |
| 60fps | Search interaction shots; inspect keyframes, motion breakdowns and SwiftUI examples. | Motion-specific reference adapter for iOS, with a clear translation boundary for web. | Publisher says the library is iOS/motion-focused. Public plugin license does not license its content/service; standard terms also restrict benchmarking and re-hosting. |

Sources: [Figma tool reference](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/), [Code Connect](https://help.figma.com/hc/en-us/articles/42495296821911-Code-Connect-and-MCP), [Paper MCP](https://paper.design/docs/mcp), [shadcn MCP](https://ui.shadcn.com/docs/mcp), [registry schema](https://ui.shadcn.com/docs/registry/registry-item-json), [21st repository](https://github.com/21st-dev/magic-mcp), [Refero MCP](https://refero.design/mcp), [60fps MCP](https://60fps.design/mcp), [60fps plugin](https://github.com/60fps-Design/plugin).

## Contracts worth copying

**Figma: inspect in stages.** `get_metadata` offers a small outline before the heavier `get_design_context`. Combine the chosen node's structured context with `get_variable_defs` and `get_screenshot`; use `download_assets` for an actual deliverable rather than substituting a screenshot. For connected component instances, `get_code_connect_map` supplies implementation identifiers and snippet data. This is a useful model for keeping discovery inexpensive while preserving exact implementation context. Figma itself distinguishes context provision from the agent's job of writing final code. [Tool reference](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/), [MCP versus agent](https://developers.figma.com/docs/figma-mcp-server/mcp-vs-agent/).

**Paper: preserve nodes, styles and visual feedback.** The connected tool definitions available in this session expose `get_basic_info`, `get_computed_styles`, `get_tokens`, `get_jsx` and `get_screenshot`, alongside writes such as `create_artboard`, `write_html`, and `update_styles`. Those definitions prescribe incremental writes, token reuse, and explicit node/file/page identities. They are saved in `design-sources-paper-tools.json`; no Paper call was executed for this lane. The public guide recommends small, structured design sections and separate responsive frames. These are useful handoff patterns, not evidence that arbitrary HTML imports preserve every browser layout feature. [Paper guide](https://paper.design/docs/mcp).

**shadcn: return a package manifest, not a pasted code fragment.** Its registry schema carries source files, package dependencies, other registry dependencies, target paths and CSS variables. A design MCP should retain these fields and the exact registry item address/version in its component handoff. The schema supports targets outside a component folder, so a future installer must inspect targets and obtain the project's normal code-change authorization; a search adapter need not install anything. [Registry item schema](https://ui.shadcn.com/docs/registry/registry-item-json).

**21st: separate retrieval from paid generation.** The maintained repository says `search` and `get_component` work without hosted AI being enabled, while generation depends on the account's `aiGenerationEnabled` access. New integration work should discover the unified server's actual tools; a legacy Magic name or old tutorial is not the current contract. [Maintained repository](https://github.com/21st-dev/magic-mcp).

## Proposed domain layer

The following is a proposal, not an existing implementation or a decision Devin approved:

| Proposed operation | Compact result | Large result kept outside model context |
|---|---|---|
| Research a design brief | Ranked reference handles, fit reasons, source coverage and explicit no-match | Full search pages and unrelated metadata |
| Inspect selected references | Selected screenshots/keyframes plus observed layout, state and motion facts | Complete provider payloads, unnecessary image variants |
| Read a design contract | Tokens, component bindings, typography and responsive requirements with provenance | Full source document and source asset copies |
| Resolve implementation components | Exact registry/code-component identity, dependencies and usage constraints | Full component bundle until requested |
| Compile a handoff | Evidence links, observed-versus-inferred labels, selected assets, implementation plan | Research workspace and trace details |
| Evaluate a render | Token/component violations, layout differences, accessibility findings and visual review | Browser capture artifacts and detailed traces |

Existing tools should remain callable for a small lookup. Use a prepared or generated composition for a multi-source research job; do not force every screenshot request through code execution. Keep canvas writes and component installation outside the read-only research profile.

A canonical reference handle should include provider, provider item ID, original URL, retrieved time, target platform, source kind (screen/flow/motion/component), image or frame locator, usage/retention restrictions, and observations linked to their exact evidence. Store original observation separately from an interpretation or suggested adaptation. The same product name is not a safe cross-provider join key; use explicit mappings or leave it unmatched.

## What to test before calling this a good design MCP

These are proposed evaluations, not measured success criteria:

- **Retrieval:** real brief queries, a manually judged relevance set, duplicates and a true no-match case. A nearest-neighbor search returning something is not proof that it fits.
- **Visual transfer:** give separate agents the same owned/permissively licensed reference and client tokens; compare rendered results at declared viewports. Blind visual judgments should be accompanied by deterministic token/component/overflow checks.
- **Evidence accuracy:** every claimed spacing, type, layout or motion fact points to an inspected source. A screenshot cannot establish hidden interactions or responsive behavior; those remain inferred until another view or runtime observation supports them.
- **Handoff usefulness:** render the resolved component code in the real project and verify imports, dependencies, responsive states and accessibility. A screenshot of a component does not establish that its code is usable.
- **Execution:** exact result equivalence, full intended pagination, bounded output, per-source errors, timeouts, rate limits, expired authentication, and no write dispatch under a read-only profile.
- **Rights and retention:** fixtures permitted for evaluation, reference links and attribution retained, no systematic provider mirror, and no customer-facing resale of a personal subscription.

Transport latency and token usage belong in the execution evaluation. They do not replace relevance, visual quality, editable handoff, or accessibility outcomes.

## Source conflicts and limits

Paper's public tutorial calls Figma MCP read-only while discussing a token-sync example. Current Figma's own tool reference includes `use_figma`, `upload_assets`, `generate_figma_design` and other writes. Use the current first-party contract for Figma's capabilities; keep per-tool read/write scope explicit. [Paper tutorial](https://paper.design/docs/mcp), [Figma reference](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/).

Refero's public page invites business integrations; that invitation is not permission under an existing personal plan. Its current terms distinguish ordinary product design from embedding the data in another service. Likewise, the MIT license on the 60fps plugin covers the repository, not the library and returned content. A bring-your-own-key design does not itself settle the provider's product-integration rules. [Refero MCP](https://refero.design/mcp), [Refero terms](https://doc.refero.design/legal/terms-of-use), [60fps repository](https://github.com/60fps-Design/plugin).

No result in this lane ranks vendors by actual output quality. No current account entitlement, remote canvas reachability, custom business permission, or production reliability was inferred. The source ledger records exact excerpts and harvest hashes. The invalid `21st-dev/magic` URL was a documented failed lookup and is not evidence; the maintained repository is `21st-dev/magic-mcp`.

## Evidence files

- `design-sources-ledger.json`: primary-source inventory, retrieval metadata, exact-matched excerpts and file hashes.
- `design-sources-paper-tools.json`: selected tool definitions exposed in this Codex session, with the live-call limitation stated.
- Full local harvests: `/Users/zero-suminc./Documents/Codex/2026-11-16/can-x20-2/work/design-sources/harvest/`.

Research used local crawl4ai and public web discovery. Paid calls: none. No provider content library was copied into this dossier; the harvests are public documentation and published terms.


---

# Inspo source review

# Inspo: bounded primary-source review

**Use Inspo as a reference for the design-MCP contract.** It is a domain-specific evidence service, rather than a generic execution gateway. Its compact `recommend` response and targeted detail tools are particularly relevant to extending `zs-design`. This review does not install Inspo, call its hosted MCP, run its tests, or establish the visual quality of its results.

The reviewed public `main` revision is [`022f80977c1e84d86284b17c928ab4b29f37f3ed`](https://github.com/Nutlope/inspo/tree/022f80977c1e84d86284b17c928ab4b29f37f3ed), retrieved November 17 UTC / November 16 Los Angeles, 2026. Source and file hashes are recorded in [the ledger](inspo-source-ledger.json). A local crawl of the GitHub page succeeded before the pinned GitHub API/raw-source reads. No repository watch, subscription or future tracking was created; the user’s intended repository remains unconfirmed.

## What the source establishes

The current source statically registers **15 tools**: `search_screens`, `get_screen`, `get_design_system`, `find_similar`, `compare`, `find_by_color`, `find_examples_for_macrostructure`, `list_collections`, `get_filters`, `get_site_pages`, `find_components`, `get_collection`, `find_reference_components`, `recommend`, and `get_reference_jsx`. They share one registration wrapper that adds read-only/idempotent annotations. These are metadata hints, not a substitute for a host’s authorization policy. A smaller profile excludes selected tools. [Tool registration source](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L320), [registration wrapper](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L394).

`recommend` is an ordinary server-side composition of archive search and selection, with no LLM call inside the recommendation orchestration itself. When the caller does not specify a layout, it uses a shortlist representing the most common macrostructure among top search hits. It then returns up to five exemplars of that structure, up to three canonical component references, a palette suggestion, measured genre evidence and composition guidance. The component response is an index; full JSX is fetched separately. Up to three exemplar thumbnails are inlined; all exemplars retain image URLs. [Recommendation implementation](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L1400).

This broadly confirms the mechanism described in the saved [AI Labs video at 04:39](https://www.youtube.com/watch?v=Ow_z94c3wKk&t=279s). It does **not** independently confirm the video’s design-quality outcomes. The archive counts in the README—832 sites and 2,320 pages—and 68 component references are publisher-reported counts, not a fresh recount performed in this review. [Pinned README](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/README.md).

The server has separate response detail levels and a response-budget option. Standard search responses carry richer breakdowns only for their leading hits; detailed inspection remains available by slug. `maxTokens` is an approximate formatting budget: lower-ranked rows and then images can be removed while top results and scalar guidance survive. It should not be treated as a precise tokenizer or a mathematical guarantee that every minimum-size response fits an arbitrarily small allowance. [Detail and budget controls](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L324), [budget implementation](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/budget.ts).

`get_design_system` normally uses the captured record. Live supplementation defaults to enabled, but runs only if captured font/type/CSS-variable data is thin; failures fall back to captured information with a note. That distinction matters for freshness, reproducibility and network access. The README documents source-URL/redirect restrictions and body caps, but this lane did not audit the full underlying URL-fetch implementation. [Tool implementation](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L607).

The repository provides local stdio and hosted Streamable HTTP transports, sharing tool definitions. The root README says queries read a static catalogue rather than a database. Optional Together AI query embeddings enable semantic search, so a free/keyless endpoint does not imply every self-hosted search mode is keyless or free. No optional API key was obtained or used here. [MCP README](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/README.md), [stdio entry](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/server.ts).

## Documentation drift to avoid copying

The benchmark README says the hosted endpoint defaults to the smaller text-only profile. The current HTTP handler sets `full` plus `thumbs` unless query parameters or environment variables override them. The main MCP README agrees with the source. Treat the benchmark README’s old hosted-default interpretation as stale. The historical ratios in that file are neither a measurement of today’s hosted defaults nor evidence of results on Devin’s tasks. [Historical benchmark note](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/bench/README.md), [current default implementation](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/http-handler.ts#L45).

Another comment near `recommend` describes choosing the top result’s macrostructure, while the current body uses the majority shortlist. Read the implementation before carrying algorithm descriptions into a specification. The video’s majority description matches the inspected implementation. [Older comment and current body](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/apps/mcp/src/tools.ts#L1407).

## Rights and reuse

The software’s pinned [LICENSE](https://github.com/Nutlope/inspo/blob/022f80977c1e84d86284b17c928ab4b29f37f3ed/LICENSE) is MIT, copyright Together AI and contributors. Preserve the required notice when reusing substantial software. The root README separately states that screenshots remain the work of their designers, with source credits and takedowns. **The software license is not blanket permission to redistribute the screenshot archive, use every source asset, or sell access to captured third-party material.** Review catalogue/source-specific rights before importing content into another product. This distinction is especially relevant after the Refero/60fps benchmark restrictions discovered elsewhere in this dossier.

## Proposed delta for a ZeroSum design MCP

These are engineering proposals, not measured conclusions about Inspo or existing `zs-design`:

- Start with the existing `zs-design` domain interface and compare its output against Inspo’s evidence packet; do not create a second provider aggregation layer by default.
- Add a brief-level response containing a small, diverse reference shortlist, reason-for-match, provenance, rights/use scope, paired viewports, token evidence and component handles. Provide explicit follow-up detail requests.
- Distinguish observed tokens from inferred design guidance and capture-time metadata from live observations. Do not turn a genre’s majority style into a rule that every client should follow.
- Include capture-health/occlusion indicators, since the video reports privacy-dialog-obscured captures and off-topic retrieval. An agent should know when evidence is incomplete instead of filling an unseen area from memory.
- Keep motion evidence separate: ordered keyframes, trigger, duration, continuity and responsive/reduced-motion behavior are not supplied by a static page archive alone.
- Test on owned or explicitly permitted fixtures. Measure reference relevance, source/token correctness, capture quality, resulting render quality, viewport behavior and response/context costs separately. The repository’s smoke and A/B harnesses are useful structural references, but were not executed here.

The central lesson is a bounded domain workflow with inspectable evidence. It does not require arbitrary code execution for every user request. Executor remains useful when a caller needs novel composition across services; a stable common workflow can be a normal MCP tool.
