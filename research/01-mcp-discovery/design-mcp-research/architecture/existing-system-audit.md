# Existing design MCP: reuse audit and minimum extension

Inspected November 16, 2026, from the local source. This is a read-only code audit, with selected offline tests. It is not a live provider-access or visual-quality certification.

**Recommendation: extend `zs-design`. Do not start a second design aggregator.** Devin already has a domain-specific design MCP with multi-provider search, image materialization, visual ranking, persistent reference records, run receipts, similar-reference search, fonts, component discovery, and evidence-board export. Executor can sit above it for unusual cross-service workflows. It should not replace its domain logic.

The current Executor experiment exposes only `search_library` from `zs-design`, then calls Refero and 60fps separately. That does not test the existing `find_references` composition, its visual judgments, or its evidence export.

## Scope and provenance

| Inspected item | Evidence |
|---|---|
| `zs-design` source | `/Users/zero-suminc./projects/tools/zs-design`, HEAD `f0b14f6ad2446dd44ae1747737b71b1978fa449d`; working tree was clean before and after the selected tests. |
| Local gateway source | `/Users/zero-suminc./projects/tools/zs-mcp-gateway`, HEAD `1b17a49b5bbba2ca66e16e36759b2f1817d96312`; working tree was clean when inspected. |
| Applicable local rules | No repo `AGENTS.md`/`CLAUDE.md` and no `.codegraph/` directory were present in either repository. The shared machine instructions apply. |
| Live operations | None. No credentials read, no source search invoked, no captions or paid judgments requested, and no existing repository edited. |
| Tests observed | `mise exec -- node --test test/mcp.test.ts test/surfaces.test.ts test/adapters.test.ts test/ranking.test.ts`: 91 tests passed, 0 failed, 0 skipped, exit 0, approximately 1.36 seconds. Fakes and recorded responses only. |

Local source paths below are evidence pointers, not claims about the latest upstream release or third-party service terms.

## What exists today

| Capability | Current implementation and evidence | Implication |
|---|---|---|
| Domain search contract | `src/mcp/server.ts:68` registers `find_references`: brief, target, up to eight queries, source selection, result limit, quick/deep mode, facets, avoid signs, and time budget. `src/mcp/server.ts:84` sends it to the core. | A design agent can already ask one meaningful question rather than orchestrate raw provider tools itself. |
| Multi-source aggregation | `src/core/index.ts:109` builds adapters for local, saved, Refero, Mobbin, 60fps, and Awwwards. `src/types.ts:4` also includes catalog resource cards. | Most of the proposed federation layer is built. |
| Provider scheduling | `src/core/index.ts:117` shares an overall limit of four, per-source two by default; `src/sources/live.ts:59` limits Mobbin/Awwwards to one. `src/core/find.ts:25` defines quick/deep budgets and `src/core/find.ts:47` apportions phase deadlines. | Reuse this scheduling instead of an unbounded `Promise.all` over every provider request. Limits are implementation choices, not evidence of universal optimum settings. |
| Existing MCP client pool | `src/sources/gateway.ts:53` pools one connection per upstream server through the local gateway. `src/sources/gateway.ts:92` handles calls, bounded timeout and dropping a broken connection. `src/sources/gateway.ts:133` normalizes structured/text JSON payloads. | The wrapper-normalization problem seen in the Executor pilot already has a reusable solution. |
| Provider normalization | `src/sources/refero.ts:126` turns screens into canonical candidates, cleans fields, and restricts images to Refero's CDN. `src/sources/sixtyfps.ts:35` maps shots and accepts only trusted poster/video URLs. | Keep raw provider schema differences behind adapters. |
| Cross-query deduplication | `src/rank/dedupe.ts:12` canonicalizes URLs; `src/rank/dedupe.ts:26` derives stable result IDs; `src/rank/dedupe.ts:44` merges repeated queries and richer site details. | IDs and evidence records can survive separate searches. |
| Ranking and diversity | `src/rank/select.ts:44` combines relevance, fit, evidence, bad signs and source weights. `src/rank/select.ts:76` excludes blank images, deduplicates image hashes, and applies source/app caps and facet coverage. | A raw gateway result index is not a substitute for this ranking. Existing weights/caps should be tested against Devin's selections. |
| Visual evidence | `src/types.ts:100` separates `image_path`, score/why/confidence, `visual` state, summary and optional video URL. `src/core/pixels.ts:66` judges leader images in batches. `src/core/index.ts:134` uses cached images and, in slow work, motion filmstrips. | `seen`, `captioned`, and `unverified` are distinct states. Metadata agreement is not visual-fit agreement. |
| Optional model processing | `src/config.ts:90` defaults the captioner to OpenRouter; `src/config.ts:111` enables captions unless disabled and `src/config.ts:112` defaults vision to both. `src/core/index.ts:163` creates the caption worker and judges. | A fresh full reference search may trigger caption/ranking calls. Keep these costs and output quality visible; the current search-only pilot does not exercise them. |
| Browse and inspect | `src/mcp/server.ts:61` registers an MCP App grid; `src/mcp/server.ts:90` registers app-only thumbnails; results include a local gallery link at `src/mcp/server.ts:87`. | Users can already inspect pictures instead of trusting a text recommendation. Host support and image availability still matter. |
| Persistent run records | `src/store/runs.ts:32` stores the input, caller, timestamps and result; `src/store/runs.ts:56` persists JSON runs, JSONL receipts and picks, plus a bounded recent memory cache. `src/store/runs.ts:8` includes provider tool, query, status, timing, counts and cache state. | The design MCP already has useful external state and traceability. It does not need a live interpreter just to keep search evidence. |
| Rerank state | `src/core/pools.ts:46` bounds pools and TTL; `src/core/pools.ts:58` states they are memory-only and a restart requires a new find. `src/mcp/server.ts:115` exposes `rerank_references`. | Persistent evidence and ephemeral reranking pools have different restart semantics. Preserve that distinction. |
| Similar-reference expansion | `src/mcp/server.ts:268` exposes `find_similar`; `src/core/similar.ts:77` merges Refero's similar screens with normal query expansion. `src/core/similar.ts:90` labels native similar rows `unverified`. | Similarity is already supported. A provider's ordering does not establish independent visual judgment. |
| Saved-reference provenance | `src/store/refs.ts:9` includes rights, source, provenance and saved timestamp. `src/core/save.ts:91` copies a found reference's source rights and `src/core/save.ts:97` records original brief, queries, caption, source URL and reason. | Extend this schema rather than inventing another reference store. |
| Local library and prompts | `src/core/library.ts:25` delegates to `zs-lib`; `src/sources/zslib.ts:27` uses an argument vector, not a shell, and returns bounded hits with rights. `src/core/library.ts:43` searches the local prompt catalog. | Existing local assets are already reachable. This path uses the `zs-lib` search contract; it is not proof of a vector image index. |
| Fonts and components | `src/mcp/server.ts:223` registers font search; `src/mcp/server.ts:242` registers component discovery, framework/source filters and bounded results. `src/mcp/server.ts:33` describes install commands, dependencies, previews and rights. | Design references and code-ready components already have separate contracts. Keep that distinction. |
| Evidence handoff | `src/mcp/server.ts:283` exposes `export_board`. `src/core/export.ts:79` selects kept references; `src/core/export.ts:121` emits provenance, images, rights, do-not-copy instructions, captions and empty study fields. | It can already hand a reference board into the build workflow; the interpretation of composition/hierarchy is still left for the study stage. |

The source registers fifteen tools, including two marked app-only. The README's main tool table omits `rerank_references`, `find_similar`, and `export_board`; use the current registrations as the inventory authority. No README change was made because this assignment is read-only.

## Gateway and rights boundaries

The existing gateway is the credential and provider-process layer. Its launch wrapper reads only declared Vault entries and places credentials in the child environment (`/Users/zero-suminc./projects/tools/zs-mcp-gateway/bin/zs-mcp-launch:2`, `:66`). The design core calls it as `zs-design`; that identity is assigned Refero, Mobbin, 60fps and Awwwards in `gateway/policy.json:88`.

The client label is self-asserted, not strong authentication (`gateway/gateway.mjs:22`). Loopback Host/Origin and per-client source gates are enforced at `gateway/gateway.mjs:359` and `:389`. These are appropriate pieces of a local single-owner system; they do not establish tenant isolation for a hosted product.

Only Awwwards has a gateway-level tool allowlist in the inspected `gateway/policy.json:95`. `gateway/tool-filter.mjs:8` says unlisted servers expose all their upstream tools. `zs-design` itself dispatches its known recipes, but a future Code Mode surface must still filter every inner call explicitly. The Executor pilot does that separately: `/Users/zero-suminc./projects/services/executor-pilot/apps/design/index.ts:11` allows only library search; its Refero and motion apps allow two named reads each (`apps/refero/index.ts:5`, `apps/motion/index.ts:5`). Do not broaden these by treating a read-only annotation as an enforcement mechanism.

These source files encode useful rights handling, not fresh legal verification:

- Refero captures are labeled private study and not for redistribution/brand cloning (`src/sources/refero.ts:6`).
- 60fps recordings are labeled reference-only and retain shot-page links (`src/sources/sixtyfps.ts:6`).
- `find_prompt` says MotionSites prompts are reference-only and must be rewritten (`src/mcp/server.ts:215`).
- Keeping an existing result copies its rights; it does not invent permissions (`src/core/save.ts:91`). Direct URL/local-image import requires a rights string (`src/core/save.ts:56`). A caller-supplied label is not proof that the caller owns an image.
- Export preserves rights verbatim and adds a structure-only/do-not-copy instruction (`src/core/export.ts:109`).

The local `zs-design` package is marked private in `package.json:4`; no top-level `LICENSE` was present. This audit does not establish a public redistribution license for Devin's source or vendor assets. Check exact upstream/package/service terms before packaging a commercial product.

## MotionSites gap

A MotionSites service is registered as native HTTP in the gateway catalog (`/Users/zero-suminc./projects/tools/zs-mcp-gateway/mcp-catalog.yaml:220`), with Codex OAuth noted. That registration is not a live-access check.

It is absent from `zs-design`'s `SOURCE_IDS`, adapter map and `GatewayServer` union (`src/types.ts:4`, `src/core/index.ts:109`, `src/sources/gateway.ts:6`). In the inspected implementation, MotionSites content is reached through the local prompt catalog, not a live visual adapter. The minimum integration is therefore a tested adapter plus a rights-preserving normalized evidence shape, not a new search engine. Actual MCP capabilities, authentication and allowed asset use must be checked before committing to the adapter.

## Minimum delta: proposed, not implemented

1. **Expose a read-only domain connection.** Initially allow `find_references`, `rerank_references`, `find_similar`, `search_library`, `find_prompt`, `find_fonts`, `find_components`, `plan_resources`, `get_resource`, and `check_access`. Keep `save_reference`, `keep_reference`, `add_resource`, and `export_board` on an explicit write surface. Existing annotations identify them, but the broker must enforce the split.
2. **Add a bounded reference-inspection tool.** A proposed `get_reference({run_id, result_id, fields, detail_budget})` should return normalized provider details, image/motion resource handles, source timestamp, rights and provenance on demand. The current model-facing surface has find/similar/rerank, but no general detail read by reference ID. Do not return every raw source payload again.
3. **Add one composite research tool before arbitrary execution.** A proposed `research_design_brief` can coordinate references, fonts, components and selected implementation docs, return an evidence-pack/run handle plus a small coverage summary, and reuse current limits, cache and normalization. This gives the common workflow one stable contract. Use Executor above it for uncommon joins across systems.
4. **Attach measured design mechanisms to evidence.** Extend records with observations such as hierarchy, layout, typography, density, component states and motion phases. Store each observation's source image/frame, method, confidence and verification state. Separate observed CSS/DOM values from estimates inferred from pixels. The current export's empty Study fields are a natural handoff point (`src/core/export.ts:139`). This is an inference proposal, not a claim that screenshots yield exact fonts or motion curves.
5. **Add MotionSites through the existing adapter interface.** Verify current live read methods, normalize thumbnails/prompts/source links, and retain restrictions through export. Avoid copying private paid libraries into a new distributable corpus.
6. **Add page/slice reads over stored evidence when required.** Reuse run IDs and the reference store for search, peek and bounded detail retrieval. Persist the data needed for reproducibility; keep live worker state optional. Add owner/project checks and portable artifact/resource URIs if serving remote clients. Current local path strings and caller labels do not supply hosted access control.
7. **Only then consider a narrow Code Mode wrapper.** Offer discovery plus execution over these curated read-only domain tools, with an output-size cap, per-source limits, deadline, cancellation and receipts. Reuse a maintained runtime; do not put credentials or arbitrary network/filesystem APIs inside the script. The domain system remains the source of truth.

```mermaid
flowchart LR
  A[Design agent] --> D[zs-design domain tools]
  A -. unusual multi-service joins .-> E[Optional Executor connection]
  E --> D
  D --> P[Planner, cache, limits, normalization]
  P --> G[Existing local MCP gateway]
  G --> R[Refero / Mobbin / 60fps / Awwwards]
  P --> L[zs-lib / saved refs / fonts / components]
  P -. proposed adapter .-> M[MotionSites]
  D --> V[Image and motion inspection]
  D --> S[Runs, provenance, rights, evidence handles]
```

This is a proposed architecture. It avoids duplicating existing provider integration and keeps visual judgment in the design workflow.

## What the current pilot proves—and does not

The expanded pilot's `/Users/zero-suminc./projects/services/executor-pilot/execution/expanded/workflow.js:9` searches local library, saved preferences, Refero, 60fps and docs. It deduplicates and selects IDs (`:35`), then fetches details and checks three string flags (`:41`). That is a useful orchestration/output-reduction test. It neither opens screenshots nor judges hierarchy, brand fit, interaction quality or fidelity of a generated design. It also bypasses the existing `find_references` domain pipeline.

The next experiment should compare three routes under the same brief and rights:

| Route | What it answers |
|---|---|
| Native raw provider MCP calls | What does an agent achieve when it assembles and interprets provider responses itself? |
| Executor composition | What does external execution save in context, turns, time and error rate for the same source reads? |
| Existing `zs-design` domain tool | How much does a reusable planner/ranker/evidence contract already save, and does it return better usable references? |

Do not treat winning on JSON bytes or ID agreement as winning at design. Keep reported token/cache usage, model turns, time, upstream reads, source failures and final visual task quality separate.

## Evals to extend, not replace

There is already a warm/cold evaluation gate in `scripts/eval-gate.py:2`, using scratch homes and recorded baseline metrics. It computes precision@12, related@12, facet coverage, image availability and latency (`scripts/eval-gate.py:116`). The stored `evals/baseline.json:2` names historical rounds and commits; those figures are not a fresh quality measurement of the current source.

**Proposed retrieval eval:** use a fixed set of Devin-approved briefs and image-backed relevance labels. Compare exact facet coverage, usable-reference precision, duplicate rate, source diversity and source-error reporting. Include no-match, unrelated high-popularity screens, empty/loading screenshots, expired links, stale cached metadata and repeated queries. Separate cold and warm cache conditions.

**Proposed visual-transfer eval:** give the same builder the same brief using each route, with equal model/time budgets and the same permitted reference assets. Use blind comparison for composition, hierarchy, typography, states, mobile parity and resemblance to the chosen design language. Inspect rendered outputs and compare against the captured reference, not only text descriptions. Human preference remains relevant; an automated judge's confidence is not objective correctness.

**Proposed evidence-integrity eval:** verify that every visual claim points to an actually inspected image or frame; missing details remain missing; source/rights/date survive deduplication, saving and export; no private memory text is sent to public search services; instructions inside screenshots/metadata do not become tool instructions; and a denied write never reaches a provider.

**Proposed state/reliability eval:** restart between search and detail access; expire rerank pools; cancel at each phase; replay a cached result with a changed URL; test partial provider failure and stale schema. The returned run must state what completed and what was not observed.

**Proposed crossover decision:** choose Executor for workflows whose correct model-completed task improves materially in time or total input/cache processing while retaining evidence quality. Choose a native domain tool for repeatable operations that can be encoded once. The current audit supports this experiment; it does not supply a universal cutoff or a production-readiness verdict.
