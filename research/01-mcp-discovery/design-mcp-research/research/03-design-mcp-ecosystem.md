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
