# MCP Code Mode: companies, architecture, and build map

Prepared November 16, 2026. Research and proposed implementation; no services installed or settings changed.

## What the video is showing

Ray Amjad’s [video](https://www.youtube.com/watch?v=DRNbxPk9Ab8) covers a design pattern called **Code Mode**. The model writes a short program that discovers and calls tools, combines their results, and returns a compact answer. Large intermediate results stay in the execution environment instead of passing through the model after every operation. I reviewed the full captions and sampled the on-screen demonstrations, including your linked [10:22 section](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=622s).

**My recommendation:** use an existing gateway to prove the workflow first. Executor is the closest match to his cross-service demonstration. If that proves useful and you need your own product, build a narrow gateway from existing MCP clients and an execution runtime. Cloudflare provides a documented TypeScript route; Pydantic provides a Python route. Add persistent sessions and agent orchestration after the gateway passes an end-to-end evaluation.

These are separate layers: **tool discovery**, **programmatic tool execution**, **persistent state**, and **recursive delegation**. A product can implement one without implementing the others. Code Mode is an architecture around MCP, not a new MCP wire protocol. Anthropic describes on-demand tool loading and filtering in its [engineering article](https://www.anthropic.com/research/code-execution-with-mcp).

## Companies and projects in the video

The timestamps refer to the video. Capabilities below come from current primary documentation, checked separately.

| Company / project | Video reference | What it implements | Practical relevance |
|---|---|---|---|
| **Cloudflare** | [02:13](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=133s) | Its API MCP uses `search` and `execute`; generated JavaScript composes API operations in an isolated Worker. | Best documented TypeScript building blocks. [Explanation](https://blog.cloudflare.com/code-mode-mcp/), [build guide](https://developers.cloudflare.com/agents/model-context-protocol/guides/build-codemode-mcp-server/). |
| **Datadog** | [03:38](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=218s) | `search_datadog_sdk` and `execute_code` support JavaScript correlation across Datadog products in a managed sandbox. | A single-provider implementation. Current code execution is **read-only**; conventional tools can coexist. [Docs](https://docs.datadoghq.com/mcp_server/code_execution/). |
| **Useful Software Company / Executor** | [04:26](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=266s) | One MCP endpoint reaches configured apps and executes JavaScript across them. Supports scoped connections and self-hosting. | Closest ready-made cross-service gateway. [MCP docs](https://executor.sh/docs/mcp), [self-host](https://executor.sh/docs/run/self-host), [source](https://github.com/UsefulSoftwareCo/executor). |
| **Anthropic / Claude Code** | [05:25](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=325s) | Experimental persistent JavaScript REPL with tool calls as functions and polling for long runs. | Wraps built-in tools and MCP at the harness level. Public docs restrict it to supported native interactive terminal sessions. [Docs](https://code.claude.com/docs/en/code-mode). |
| **OpenAI / Codex** | [00:26](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=26s) | Official source contains Code Mode execution-host components and feature flags. | Source confirms implementation work; flags have different maturity levels. Do not assume identical availability across Codex surfaces. [Current source](https://github.com/openai/codex/blob/main/codex-rs/features/src/lib.rs). |
| **Anomaly / OpenCode** | Opening harness list* | JavaScript `execute` combines built-in and MCP tools, preserving nested permission checks. | A harness implementation to study or adopt. Its execution environment exposes `fetch`. [Docs](https://opencode.ai/docs/tools/). |
| **Earendil / Pi** | Opening harness list* | QuickJS Code Mode with tool discovery, tool invocation, and small JSON state through `store/load`. | A compact reference for implementing a tool broker. Scripts lack ambient Node, network, filesystem, and timers. [Docs](https://docs.pi.dev/latest/codemode). |
| **Prime Intellect / Prime Agent** | [00:26](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=26s), [09:15](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=555s) | Persistent Python REPL coordinates tools, shell work, subagents, and context operations. | Closest named reference for the broader REPL-plus-agents direction. [Repository](https://github.com/PrimeIntellect-ai/prime-agent). |
| **Browser Use** | [08:58](https://www.youtube.com/watch?v=DRNbxPk9Ab8&t=538s) | Persistent Python REPL with browser helpers and raw Chrome DevTools Protocol access. | Demonstrates the browser variant. Its REPL is explicitly **not a sandbox**. [Repository](https://github.com/browser-use/browser-use), [trust model](https://github.com/browser-use/browser-use/blob/main/MIGRATING.md). |

*The automatic caption merges the names into “OpenCodePy.” “OpenCode, Pi” is the likely reading; both have independently documented implementations. Treat the exact spoken attribution as uncertain.

Stripe, PostHog, and Supabase appear as **example connected services**. Their appearance does not establish that each ships its own Code Mode runtime. Meta appears later as a research reference about context management.

## What the video simplifies

- **Executor’s tool count has changed.** Current docs list `skills`, `search`, `describe`, `call`, `execute`, and `resume`, with `resume` absent in native elicitation mode. Reproduce the behavior rather than hard-coding the video’s two-tool surface. [Executor MCP](https://executor.sh/docs/mcp).
- **Server-side execution can retain state.** Location and persistence are independent choices. An ephemeral server execution loses local variables; a session service can retain state. That does not imply arbitrary JavaScript variables survive across Executor or Datadog calls.
- **Datadog’s Code Mode does not currently permit writes.** Its specific execution documentation takes precedence over broader tool-index descriptions. [Datadog execution docs](https://docs.datadoghq.com/mcp_server/code_execution/).
- **The context functions near 10:22 are not a public integration contract.** The video labels `spawnContext`, `listContexts`, and `releaseContext` unreleased. This research found no public confirmation that those exact Claude Code APIs are available. Build your own documented agent interface if needed.
- **Reported savings need a local benchmark.** The creator’s cost comparison and Cloudflare’s catalog-token measurements use different baselines. Neither establishes your total task cost or success rate. Cloudflare’s reduction concerns initial tool-definition context, not all tokens or execution charges. [Cloudflare measurement](https://blog.cloudflare.com/code-mode-mcp/).

## Additional implementations worth studying

| Company / project | What research added | Use it for |
|---|---|---|
| **Pydantic AI Harness + Monty** | `CodeMode()` exposes eligible tools through Python `run_code`; Monty runs restricted Python, with host tools dispatched outside it. | A Python implementation with an existing agent framework. [Code Mode](https://pydantic.dev/docs/ai/harness/code-mode/), [Monty](https://pydantic.dev/docs/monty/quickstart/python/). |
| **UTCP Code Mode** | TypeScript library with discovery, generated types, tool-chain execution, and an MCP bridge. | Adapter and orchestration reference. Its README’s Node VM description is insufficient evidence of hardened hostile-code isolation. [Source](https://github.com/universal-tool-calling-protocol/code-mode). |
| **Docker Agent** | `code_mode_tools: true` wraps tools in JavaScript execution through goja. | An existing agent implementation. Its docs say approval covers the script, without another permission check for each inner call. [Docs](https://docs.docker.com/ai/docker-agent/features/code-mode/). |
| **Speakeasy** | Gateway Code Mode executes Python with search, schema lookup, and calls across connected servers. | A managed gateway comparison. [Official changelog](https://www.speakeasy.com/changelog/post/2026-10-28-mcp-gateways-open-up-to-every-organization). |

Klavis Strata is an adjacent reference for progressive tool discovery, but its inspected documentation does not establish a code-execution sandbox. Discovery alone should not be counted as full Code Mode. [Source](https://github.com/Klavis-AI/klavis/blob/main/open-strata/README.md).

## Architecture map: choose the layer

<!-- DIAGRAM:layers -->

**Provider Code Mode:** the provider owns a code runtime around its API. Example: correlate Datadog logs and traces.

**Gateway Code Mode:** your runtime connects several providers through one MCP endpoint. Example: join billing totals and acquisition data, then return a report. This is the most useful initial target for a reusable ZeroSum integration service.

**Harness Code Mode:** the agent’s own shell, files, tools, and subagents become callable functions inside its execution environment. This requires control over the agent loop. An ordinary MCP gateway cannot automatically intercept every native tool in Claude Code or Codex.

## Build map: the practical path

The following is an engineering proposal, not a benchmarked implementation or vendor delivery estimate.

### A. Prove the gateway with existing software

Start with Executor locally. The inspected self-host guide specifies the following pinned beta image, with one container and embedded PGlite. Review the chosen release before installing; these commands are provided for the build, not executed during this research. [Self-host guide](https://executor.sh/docs/run/self-host).

```bash
docker pull ghcr.io/usefulsoftwareco/executor-selfhost:2.0.0-beta.58
docker run -d --name executor-v2 --init --restart unless-stopped \
  -p 127.0.0.1:4400:4400 \
  -v executor-v2-data:/app/data \
  ghcr.io/usefulsoftwareco/executor-selfhost:2.0.0-beta.58
curl --fail http://127.0.0.1:4400/health
```

Complete first-run setup, add two synthetic or read-only accounts/apps, and create a scoped connection. Point one MCP client at the local `/mcp` endpoint using the documented client authentication flow. Back up the data volume and generated encryption/session keys before upgrades.

**First proof:** combine invoice totals and acquisition events using a shared synthetic customer ID. Return totals and unmatched-ID counts. Keep currencies separate, use integer minor units for money, account for refunds, and paginate the source data. This proves composition, filtering, and error handling without requiring customer writes.

For a separate interactive Claude Code trial, the current public command is below. It needs native terminal Claude Code **v2.1.323 or later [PUBLISHED]** and remains experimental. It does not enable Code Mode in `claude -p`, the Agent SDK, the VS Code panel, the Desktop app, or cloud sessions. Preserve existing hooks when checking compatibility. [Claude Code docs](https://code.claude.com/docs/en/code-mode).

```bash
claude --version
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```

### B. Build your own gateway when the pilot justifies it

<!-- DIAGRAM:runtime -->

| Component | Responsibility | Observable done check |
|---|---|---|
| MCP endpoint | Accept sessions and expose a small discovery/execution interface. | A normal MCP client lists and calls it successfully. |
| Catalog + schema adapter | Discover upstream tools, namespace them, preserve descriptions, input schemas, and output schemas where supplied. | Colliding names remain distinct; catalog refresh removes stale methods. |
| Search / describe | Return relevant names first, exact signatures on request. | A task finds the right method without loading the whole catalog. |
| Execution runtime | Run generated JavaScript or restricted Python with explicit capabilities. | Loops and joins work; ambient host access is absent as configured. |
| Capability broker | Validate every inner call, enforce identity/scope, resolve credentials, dispatch to MCP or API. | Denied and cross-tenant calls cannot reach the upstream service. |
| Session / job store | Keep result handles, cursors, run status, and cancellation state. | A long run can be polled; cancellation stops new dispatches. |
| Output / trace layer | Return bounded results and artifact references; record inner operations. | Large raw payloads stay outside model context; failures identify completed calls. |

Use the existing [MCP tools interface](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) for upstream discovery and calls. Do not invent a proprietary replacement for MCP where an adapter suffices.

**TypeScript route:** Cloudflare’s `openApiMcpServer()` provides search/execute for an OpenAPI catalog. `codeMcpServer()` wraps existing MCP tools in one code tool, but includes their signatures in its description, so it does not automatically solve catalog bloat. The publisher wrappers currently return MCP SDK v1 servers; the guide serves them with `createLegacyMcpHandler`. [Build guide](https://developers.cloudflare.com/agents/model-context-protocol/guides/build-codemode-mcp-server/).

For several external MCP servers, study `McpConnector` and `createCodemodeRuntime`. That runtime is a separate composition path with durable approval support. Keep credentials and authorization in host callbacks. Set execution limits explicitly and pin compatible packages. [External MCP connectors](https://developers.cloudflare.com/agents/tools/codemode/mcp/), [SDK source](https://github.com/cloudflare/agents/tree/main/packages/codemode).

**Python route:** use Pydantic AI Harness `CodeMode()` and Monty rather than writing a Python interpreter. Attach the selected tools/MCP toolsets and bound host dispatch. [Current guide](https://pydantic.dev/docs/ai/harness/code-mode/).

Suggested module layout:

```text
gateway/
  catalog/       # upstream discovery, names, schemas, refresh
  discovery/     # search and exact method descriptions
  runtime/       # sandbox adapter, execution lifecycle
  broker/        # validation, identity, scope, credential resolution
  adapters/      # MCP clients and selected direct APIs
  sessions/      # user-scoped handles, jobs, expiry, cancellation
  traces/        # per-call receipts and bounded output
  evals/         # fixtures, direct-call baseline, failure cases
```

This illustrative program describes the desired behavior. Method names are **proposed adapter contracts**, not actual Stripe or PostHog SDK names:

```javascript
// Fixture has one acquisition record per customer.
// listAll must handle upstream pagination; money uses integer minor units.
const [invoices, events] = await Promise.all([
  tools.billing.listAllInvoices({ status: "paid" }),
  tools.analytics.listAllAcquisitions({})
]);
const acquisition = new Map(events.map(e => [e.customerId, e.channel]));
const totals = new Map();
let unmatched = 0;
for (const invoice of invoices) {
  const channel = acquisition.get(invoice.customerId);
  if (!channel) unmatched++;
  const key = `${channel ?? "unknown"}:${invoice.currency}`;
  totals.set(key, (totals.get(key) ?? 0) + invoice.netAmountMinor);
}
return { totals: Object.fromEntries(totals), unmatched };
```

The broker must normalize errors, including upstream `isError` responses that do not throw. It should record partial completion. Execution code is not a distributed transaction; after an interrupted write, replay only operations proven safe to repeat. Use upstream idempotency keys where supported, otherwise reconcile before retrying. Executor documents the same restart/replay issue. [Executor behavior](https://executor.sh/docs/mcp).

### C. Add persistent sessions and agent orchestration

<!-- DIAGRAM:roadmap -->

Add a session-scoped state API such as `store`, `load`, and `release`, with owner checks, expiry, size limits, and recovery behavior. Choose explicitly whether state means serialized JSON/artifacts or a live interpreter. A live process retaining variables does not guarantee those variables survive a restart.

For long jobs, return a run ID and provide `poll` and `cancel`. Enforce a total deadline and stop dispatching after cancellation; aborting local execution cannot undo a completed remote action.

Then add **your own** documented `spawn`, `status`, `message`, and `release` agent interfaces. Give children scoped capabilities, a shared call budget, bounded concurrency, and explicit recursion limits. Use isolated workspaces if children edit code. Return artifact handles and evidence to the coordinator. These are proposed interfaces, not the unreleased Claude functions shown in the video.

For the RLM experiment, keep a large document or prompt in external state and give the model its metadata plus `peek`, `slice`, and search operations. Permit bounded recursive analysis over selected slices. This follows the [RLM paper’s design](https://arxiv.org/html/2512.24601v1); it does not establish that Claude Code already implements the full approach.

Context editing is a separate concern. Anthropic’s documented clearing can invalidate prompt-cache prefixes. Meta’s [Context Language Models paper](https://arxiv.org/html/2609.37725) studies cache reuse for edited histories; replicating that serving method requires control of the model-serving stack. A gateway alone cannot add it to a hosted model API. [Anthropic context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing).

## Evaluation and release gates

Run direct MCP and Code Mode against the same model, fixtures, task wording, and tool permissions. Include successful and failing tasks. Measure correct answers, complete pagination, model input/output/cache tokens where observable, elapsed time, upstream call counts, retries, execution cost, and what data reaches the model. Under subscription access, report observable usage and runtime rather than inventing per-task dollar charges.

The release check should prove: correct results on the fixture; bounded output; blocked forbidden calls; handled rate limits and expired auth; no cross-session state leakage; cancellation; and safe treatment of partial completion. Start with read-only operations. Add mutations after per-inner-call policy and replay handling work. A single approval of a generated script does not establish authorization for every operation inside it.

For a planning allowance only, expect a working pilot before a custom production gateway. Tool quality, auth differences, and restart semantics determine the effort. This research does not support a reliable calendar or cost estimate without inspecting the selected connectors and deployment target.

## Reuse, limits, and remaining gaps

Executor’s inspected repository license is MIT; Cloudflare’s package and open-source Monty are also MIT. UTCP Code Mode uses MPL-2.0. Verify the exact tag and preserve applicable notices before packaging. Hosted service terms and paid enterprise editions are separate from source licenses. [Executor license](https://github.com/UsefulSoftwareCo/executor/blob/main/LICENSE), [Cloudflare license](https://github.com/cloudflare/agents/blob/main/LICENSE), [Monty source](https://github.com/pydantic/monty), [UTCP source](https://github.com/universal-tool-calling-protocol/code-mode).

Runtime boundaries vary. Executor describes cooperative interpreter limits rather than process isolation; Browser Use explicitly runs with its worker’s user privileges; UTCP’s Node VM claim does not establish hostile-code containment. Choose isolation for the actual deployment and threat model instead of assuming every “REPL” has the same properties.

**Confirmed:** the named public products implement related execution patterns, and current docs provide viable replication components. **Unconfirmed:** the video’s future Claude context APIs, portable savings percentages, universal Codex rollout, and production behavior of any proposed build. No deployment or local comparison benchmark ran during this research.

To verify the remaining practical questions, run the synthetic pilot, check the chosen release’s license and limits, inspect each connector’s auth and pagination behavior, and compare measured task outcomes. No private pricing figures are needed to choose the first prototype.

Research used parallel primary-source lanes, local crawl4ai harvesting, the video’s full automatic captions and sampled frames, and an independent evidence review. No paid Firecrawl calls were used. The linked primary documents are the source pack; company claims describe documentation, not independently reproduced product performance.
