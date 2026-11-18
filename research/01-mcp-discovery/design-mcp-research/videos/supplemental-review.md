# Supplemental saved videos

All five saved English caption files and descriptions were reviewed in full. This is a caption review, **not visual playback or a reproduced demo**. Automatic captions can corrupt product names and numerical values. The exact description links are preserved in `supplemental-evidence.json`; useful links below were mechanically reconciled to the source ledger.

The strongest additions are a **schema-constrained component/layout contract**, **explicit direction/variant approvals**, and **canonical design-system plus visual-reference synchronization**. Runtime visitor personalization and a sandbox cloud are separate possible products. Neither is a prerequisite for the first design MCP.

## 1. The End of the Static Screen: Architecting Intent-Driven UX — Gus Iwanaga, commercetools

[AI Engineer](https://www.youtube.com/watch?v=QrMcNe2jjt8) · agentic UI runtime and design-system contract; distinct from reference retrieval

**Review:** full saved captions and description. Full captions describe failed early report generation, a later guided campaign experience and architectural mitigations. No visual playback, deployment or code audit was performed here. The speaker disowns the sweeping session title at the start.

**Timestamped mechanisms:**
- [06:09](https://www.youtube.com/watch?v=QrMcNe2jjt8&t=369s): The same sales-report intent produces inconsistent layouts, component choices and even date-range copy. The speaker explicitly rejects those early results as unshippable.
- [14:19](https://www.youtube.com/watch?v=QrMcNe2jjt8&t=859s): Chooses a declarative middle between fixed opinionated widgets and arbitrary generated HTML: classify intent, fetch data, map eligible components, emit a schema-validated UI description and render native components.
- [18:28](https://www.youtube.com/watch?v=QrMcNe2jjt8&t=1108s): Use curated layout → slot → subslot → component hierarchy to constrain information architecture, with component eligibility and property schemas treated as the agent/UI contract.

**Design-MCP contract/evals:**
- Separate content/data invariants from permissible visual arrangement. Repeating the same request must preserve date ranges, business facts and intended action.
- A design MCP can return a versioned component catalog, schema and layout/slot eligibility; an agentic renderer is a separate client/runtime capability.
- Evaluate invalid component props, out-of-slot placement, inconsistent copy, unsupported data and repeated-intent stability rather than trusting valid JSON alone.

**Limits and validation needed:**
- This is a narrated team experience and pre-production demo, not an independently reproduced product benchmark.
- Automatic captions confuse at least one Google protocol name; verify names and current protocol implementations from primary sources.
- Schema validity and design-token consistency do not guarantee usable information architecture; the speaker explicitly describes that as an ongoing challenge.

**Named tools/projects:** commercetools, MCP, React, Zod, json-render, OpenUI, Google UI protocol (caption name ambiguous).

**Exact useful description links:**
- [https://ai.engineer/talks/QrMcNe2jjt8-youtube-d397c38d2128f5f8c0d7](https://ai.engineer/talks/QrMcNe2jjt8-youtube-d397c38d2128f5f8c0d7)

## 2. Agentic Sites: Building Hyper Personalized Websites — Carlos Sanchez, Adobe

[AI Engineer](https://www.youtube.com/watch?v=jebp4V0vh30) · runtime website personalization; optional future lane

**Review:** full saved captions and description. Full captions describe a generated coffee-site example, debugging controls and a conference comparison. This is a runtime composition/personalization demonstration, not evidence that a design-reference MCP needs to own a personalization engine.

**Timestamped mechanisms:**
- [02:33](https://www.youtube.com/watch?v=jebp4V0vh30&t=153s): Ground generation in the existing site corpus and restrict mutation to selected page blocks, leaving brand guidelines and much of the site fixed.
- [04:37](https://www.youtube.com/watch?v=jebp4V0vh30&t=277s): Evaluate prompts across models/providers per site, measuring both accuracy and latency with Promptfoo; the speaker says the best choice depends on the site and task.
- [13:50](https://www.youtube.com/watch?v=jebp4V0vh30&t=830s): The narrated coffee-site demo uses browsing/query signals to generate a “for you” page and a camping-oriented product page; recommendations may be prefetched, with extra generation cost explicitly noted.

**Design-MCP contract/evals:**
- If personalization is later added, declare which components/copy may vary and which brand/business facts are immutable.
- Keep reference/design research separate from live visitor-personalization data. The latter needs its own data policy, consent/retention design and tenant boundaries.
- Test factual grounding, invalid recommendations, latency distribution, model failures, stale prefetched content and incremental inference cost; do not optimize only a fast average.

**Limits and validation needed:**
- The talk’s latency/model-throughput figures are not this pilot’s measurements; an automatic caption appears to lose a decimal in one page-generation time.
- Improved engagement/conversion is a stated goal, not a controlled uplift established by this demo.
- “Any URL in under an hour,” future TV/voice personalization and constantly improving price/speed are claims or forecasts, not a build contract.

**Named tools/projects:** Adobe Experience Manager / Edge Delivery Services, Cerebras, Amazon Bedrock, Promptfoo, Cloudflare, Google Cloud, retrieval-augmented generation, Gemma (version is a narrated claim), OfOneLabs (caption spelling).

**Exact useful description links:**
- [https://csanchez.org/](https://csanchez.org/)
- [https://ai.engineer/talks/jebp4V0vh30-youtube-76887db4d455a40ac4c7](https://ai.engineer/talks/jebp4V0vh30-youtube-76887db4d455a40ac4c7)

## 3. The #1 Claude Code Design Skill Just Got a HUGE Upgrade

[Chase AI](https://www.youtube.com/watch?v=RVeCbPg0liw) · visual direction selection and scoped iteration

**Review:** full saved captions and description. Full captions describe an Impeccable prototype, visual choices, live variants and a reference-driven style pivot. No visual playback or current Impeccable implementation audit was done; the description provides a site URL, not an exact source repository.

**Timestamped mechanisms:**
- [05:05](https://www.youtube.com/watch?v=RVeCbPg0liw&t=305s): Initialize a project through brief/stack/evidence questions, generate contrasting visual directions, choose one visually, then refine variants within that selected direction.
- [09:37](https://www.youtube.com/watch?v=RVeCbPg0liw&t=577s): Live mode selects a specific element, requests scoped variants, supports tunable micro-adjustments and accepts one choice back into the coding session.
- [12:38](https://www.youtube.com/watch?v=RVeCbPg0liw&t=758s): Treat a large layout/style pivot separately from local edits: supply a new reference, create another variation, retain an explicit design document and run a fresh finish-review pass.

**Design-MCP contract/evals:**
- A direction/variant object should record parent reference, selected concept, changed scope, approval and resulting token/component changes.
- Element-scoped operations should preserve unaffected layout/content; broad restyling should create an explicit new direction/version.
- Use rendered options and independent finish checks, and label fabricated demo data as fixtures so it cannot become production facts.

**Limits and validation needed:**
- Version, command/world counts, adoption, GitHub stars and anti-pattern claims need current repository verification.
- The creator calls the tool the best and quality-checks the result informally; no controlled comparison proves a universal winner.
- The narrated example explicitly invents business information and omits a real CTA; it is a prototype, not a production page or conversion benchmark.

**Named tools/projects:** Impeccable, Claude Code, Higgsfield MCP, DESIGN.md, Google Stitch (comparison only), Claude Design (comparison only).

**Exact useful description links:**
- [https://impeccable.style/](https://impeccable.style/)
- [https://higgsfield.ai/s/chase-h-ai-tgvvbT](https://higgsfield.ai/s/chase-h-ai-tgvvbT)

## 4. I Built My Entire Design System in Minutes With Claude Fable 5. Full Tutorial (Claude Code)

[Build Great Products](https://www.youtube.com/watch?v=SrI1XTC7CNc) · portable canonical design system and drift control

**Review:** full saved captions and description. Full captions describe an image-led design-system build and paired-file rules. This is directly relevant to a design MCP; the narrated iDropper concept should be checked as a reuse/competitor lead, not assumed available software.

**Timestamped mechanisms:**
- [01:33](https://www.youtube.com/watch?v=SrI1XTC7CNc&t=93s): Extract a design language from an image, URL or Figma reference into paired design.md and design.html files: a machine-readable narrative contract plus a visible component/style reference.
- [06:08](https://www.youtube.com/watch?v=SrI1XTC7CNc&t=368s): Resolve real decisions before the app build: light/dark scope, semantic color/emphasis, typography and explicit anti-patterns. The narrated example selects fonts and inspects them instead of accepting a generic pairing.
- [12:15](https://www.youtube.com/watch?v=SrI1XTC7CNc&t=735s): Declare design.md canonical and design.html its mirror. Read the contract before UI changes, reuse tokens/components, update both in the same commit and verify that they still agree.

**Design-MCP contract/evals:**
- Expose canonical design-system versions through MCP with source references, tokens, components, allowed patterns and explicit constraints.
- Generate the visual reference from the canonical representation where possible; tests should detect disagreement and undocumented hard-coded values.
- Design updates need a change proposal/version and synchronized artifacts, rather than silently changing approved brand decisions.

**Limits and validation needed:**
- The claimed Google design.md format, BuilderOS implementation/license and design-system skill behavior need primary-source inspection.
- Prompt rules alone do not prove drift prevention; semantic comparison, token checks and rendered review are still needed.
- Time-to-build, model effort advice, revenue promises and claims of bug reduction are creator statements, not measurements from this review.

**Named tools/projects:** BuilderOS, design-system skill, Claude Code, Fable, Codex, Figma, Fontshare, Archivo, JetBrains Mono, Panchang, iDropper (narrated MCP product concept), CLAUDE.md.

**Exact useful description links:**
- [https://www.buildgreatproducts.com/product-studio](https://www.buildgreatproducts.com/product-studio)
- [https://youtu.be/_0E-dzhjCoY?si=P8wW_byqWR1ykTP-](https://youtu.be/_0E-dzhjCoY?si=P8wW_byqWR1ykTP-)

**Additional unverified source leads from captions:**
- builder-os.dev: Spoken in captions; not a direct technical/source link in the saved description.
- iDropper: Narrated dashboard/MCP concept for sharing design systems with coding agents; no exact product/repository URL supplied.

## 5. From fork() to Fleet: Designing an Agent Sandbox Cloud — Abhishek Bhardwaj, OpenAI

[AI Engineer](https://www.youtube.com/watch?v=OqM67QG_Ikk) · sandbox infrastructure; not a visual design workflow

**Review:** full saved captions and description. Full captions explain architecture and conceptual API/diagram flows. No sandbox was provisioned or tested here, and the talk does not establish pixel quality, design judgment or MCP data-model requirements.

**Timestamped mechanisms:**
- [12:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=733s): Compares fork/exec, container namespace/cgroup isolation, gVisor and hardware-backed microVMs through security, compatibility and performance tradeoffs; later acknowledges that microVM escapes remain possible.
- [30:18](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1818s): Separates durable disk/artifact state from memory persistence. Incremental snapshots support failure recovery and branching without repeatedly copying an entire environment.
- [41:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2502s): Discusses fleet scheduling, warm pools versus memory-snapshot startup, and placing work near cached snapshot layers to reduce restoration latency.

**Design-MCP contract/evals:**
- For any future untrusted renderer/code-execution service, explicitly define capabilities, isolation boundary, CPU/memory/deadline/network constraints and tenant separation.
- Persist source artifacts and job metadata independently of an execution process; distinguish resumable disk state from a live REPL or restored memory snapshot.
- Test crash/restart recovery, snapshot consistency, cancellation and permitted exports before considering fleet-scale orchestration.

**Limits and validation needed:**
- This is a first-principles infrastructure talk, not a security audit of Executor, a container escape test or a recommendation to rebuild cloud infrastructure for this local pilot.
- The speaker’s preference to start with microVMs is contextual advice for a broad Linux sandbox cloud; a bounded local capability broker is a different deployment/problem.
- Historical timelines, performance statements and broad filesystem/GPU claims need current primary documentation before implementation.
- Descriptions of research breakthroughs enabled by long-running agents are aspirations, not demonstrated scientific outcomes in this talk.

**Named tools/projects:** Linux namespaces, cgroups, seccomp, gVisor, KVM, QEMU, crosvm, Firecracker, Cloud Hypervisor, virtio, vsock, XFS copy-on-write, FIEMAP, NBD, S3, GCS.

**Exact useful description links:**
- [https://ai.engineer/talks/OqM67QG_Ikk-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek-bhardwaj-openai](https://ai.engineer/talks/OqM67QG_Ikk-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek-bhardwaj-openai)

## Synthesis boundaries

Gus’s report drift is an argument for constrained composition and semantic invariants, not simply adding more reference images. Adobe’s personalization example is an argument for bounded mutable blocks and task-specific evals, not proof of conversion lift. Impeccable contributes an interaction pattern for choosing and approving variants; its changing feature counts should not be copied into a stable MCP contract. BuilderOS contributes canonical artifact and drift rules, with iDropper as a source lead to inspect. The sandbox talk contributes execution/recovery boundaries only if the product later accepts arbitrary untrusted code. Preserve these distinctions in the final architecture.
