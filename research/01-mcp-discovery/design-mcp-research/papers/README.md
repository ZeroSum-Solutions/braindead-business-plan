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
