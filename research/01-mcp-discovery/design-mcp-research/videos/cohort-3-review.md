# Saved design videos — cohort 3

Reviewed all eleven assigned English caption transcripts and their public descriptions. This is a content review, not a claim that the demonstrations were visually inspected or reproduced. Timestamps support what each creator describes. Proposals below are our engineering interpretations. Comparative performance, revenue and model-quality claims remain unverified.

The strongest patterns are a bounded evidence packet, a personal taste collection, explicit direction selection, motion represented over time, and a render/inspect loop. Inspo is the most directly relevant MCP implementation in this cohort. Existing `zs-design` should be compared against those contracts before adding another aggregator.

## 1. How I Build Insane Three.js Websites With Claude Opus 5

[Video](https://www.youtube.com/watch?v=G-F5Qvy-7KM) · DesignCode · **Reviewed: full captions + description.**

Reference study, transformation and reusable visual mechanisms.

- [11:59](https://www.youtube.com/watch?v=G-F5Qvy-7KM&t=719s): Treats live browser references, video motion and Mobbin MCP as different evidence inputs; the browser adds interactions that a static screenshot misses.
- [19:27](https://www.youtube.com/watch?v=G-F5Qvy-7KM&t=1167s): Describes inspecting scroll behavior and recording frames before implementing a reference study; notes greater time and token use.
- [30:13](https://www.youtube.com/watch?v=G-F5Qvy-7KM&t=1813s): Turns successful texture, weather, orbit and capture decisions into reusable skills; later offers visible typography, layout and color controls at 35:39.

**Named tools:** Three.js, Mobbin MCP, CollectUI, Canvas UI, Higgsfield CLI/MCP, Playwright, skills.sh.

**Design MCP implication:** A design MCP should return motion/interaction evidence and a reference-to-build decision trail, not only screenshots. Keep reference capture, extraction, transformation and rendering as distinct capabilities.

**Evaluation to add:** Test that a recorded scroll mechanism can be retrieved by interaction intent, reproduced across viewports, and evaluated for timing, performance and reduced-motion behavior. Save approved reusable mechanisms with provenance.

**Limits:** The creator’s model rankings, sub-megabyte examples and claims of perfect reference reconstruction were not independently reproduced. An open-source repository still needs its actual license checked; screenshots and other assets have separate rights.

**Description resources:** [kage](https://github.com/MengTo/kage), [towers](https://github.com/MengTo/towers), [sketchbook](https://github.com/MengTo/sketchbook), [https://collectui.com/](https://collectui.com/), [https://canvasui.dev/](https://canvasui.dev/).

## 2. Turn Claude Into A Design GENIUS In 3 Simple Steps

[Video](https://www.youtube.com/watch?v=7FU98O0JLHs) · Chase AI · **Reviewed: full captions + description.**

Personal taste library and visible option selection.

- [02:38](https://www.youtube.com/watch?v=7FU98O0JLHs&t=158s): Collects screenshots and URLs into a local inspiration web app, groups them by design family and attaches vocabulary, image prompts and briefs.
- [10:07](https://www.youtube.com/watch?v=7FU98O0JLHs&t=607s): Builds several distinct aesthetic directions side by side, then narrows to variants of the chosen direction instead of relying on one output.
- [19:53](https://www.youtube.com/watch?v=7FU98O0JLHs&t=1193s): Adds a local adjustment panel for type, size, accent, imagery and motion; uses body-layout references as well as hero references.

**Named tools:** Impeccable, Taste Skill, Higgsfield MCP/CLI, 21st.dev, Dribbble, Pinterest.

**Design MCP implication:** Use a personal collection with semantic design vocabulary and explicit aesthetic/intent/guardrail fields. Expose references for whole pages and sections. A comparison board and persisted choice matter as much as search.

**Evaluation to add:** Evaluate diversity among proposed directions, whether the selected reference actually influences the build, and whether approved choices persist after later edits. Interactive controls should update tokens without consuming a model turn for every value.

**Limits:** Star counts and claims that particular skills or models are best are creator opinions or time-sensitive claims. The specific taste-library code is not linked in the public description. Its results were described in captions, not visually verified here.

**Description resources:** [mcp-chase-h-ai-ohgbot](https://higgsfield.ai/s/mcp-chase-h-ai-ohgbot).

## 3. I Built The Ultimate Claude Website Design Skill (steal this)

[Video](https://www.youtube.com/watch?v=QUI6Ug4cHnE) · Nate Herk | AI Automation · **Reviewed: full captions + description.**

ScrollCraft: journey interview, asset inventory and keyframe checks.

- [05:27](https://www.youtube.com/watch?v=QUI6Ug4cHnE&t=327s): Interviews for the scroll journey, what the visitor must believe, available real assets and a signature interaction; distinguishes generating missing assets from reusing supplied material.
- [08:38](https://www.youtube.com/watch?v=QUI6Ug4cHnE&t=518s): Reports screenshot/keyframe inspection during build verification, then reviews the first result against the intended brand and journey.
- [12:16](https://www.youtube.com/watch?v=QUI6Ug4cHnE&t=736s): Gives concrete feedback on hero depth, scroll pacing, captions and destination links; the revised version still has a reload-related animation bug noted at 16:17.

**Named tools:** ScrollCraft skill, Claude Code Desktop, Kie.ai.

**Design MCP implication:** Represent the visitor journey and asset inventory in the design brief. Store scroll states, evidence-backed copy and links as testable contracts. A skill is workflow guidance, not an MCP data transport.

**Evaluation to add:** Validate claims and image captions against their source, check every CTA destination, inspect motion at defined scroll positions, and test refresh/back-scroll behavior. Include pacing and readability, not only screenshot similarity.

**Limits:** The skill download is routed through a community resource, not a public repository in the description. The live-number sourcing and general premium/unique-design claims were not independently verified. The demonstrated caption/link corrections show why evidence checks remain necessary.

**Description resources:** [about?el=scroll-craft&hcategory=youtube-videos&utm_campaign=free-group](https://www.skool.com/ai-automation-society/about?el=scroll-craft&hcategory=youtube-videos&utm_campaign=free-group).

## 4. 7 Free Repos That Make Claude So Good It Feels Illegal

[Video](https://www.youtube.com/watch?v=nkg3cquwKiw) · Jack Roberts · **Reviewed: full captions + description.**

Reusable libraries for motion, diagrams and workflow guidance.

- [02:09](https://www.youtube.com/watch?v=nkg3cquwKiw&t=129s): Uses HyperFrames with supplied brand guidance, fonts and logos, then exposes an editable video project rather than treating the render as the only output.
- [11:27](https://www.youtube.com/watch?v=nkg3cquwKiw&t=687s): Presents shader effects as reusable website mechanisms; next discusses Rea for understanding software behavior.
- [13:55](https://www.youtube.com/watch?v=nkg3cquwKiw&t=835s): Uses Diagram Design for flows, explanatory diagrams and interactive presentations; earlier distinguishes local Laya classification from Jev and admits weaker untrained performance.

**Named tools:** HyperFrames, Matt Pocock skills, Laya, Shaders, Rea, Diagram Design, VoiceStudio.

**Design MCP implication:** Resolve a named visual mechanism to a versioned package or editable source, with the required assets, license and export format. Keep content generation, classification and design-reference retrieval as separate services.

**Evaluation to add:** Test brand-token fidelity and editability after export; validate diagrams against source facts and shader performance/accessibility. Any local classifier replacement needs its own representative evaluation.

**Limits:** The speed, accuracy, star-count, cost and superiority numbers are unverified video claims. The video includes a paid Viktor segment. No listed repository was installed or run as part of this caption review.

**Description resources:** [hyperframes](https://github.com/heygen-com/hyperframes), [skills](https://github.com/mattpocock/skills), [laya](https://github.com/NandhaKishorM/laya), [shaders](https://github.com/shader-effects-inc/shaders), [rea](https://github.com/morluto/rea), [diagram-design](https://github.com/cathrynlavery/diagram-design), [VoiceStudio](https://github.com/debpalash/VoiceStudio).

## 5. Claude Opus 5.5: How To Make Motion Graphics

[Video](https://www.youtube.com/watch?v=cDb-wPq0Iyk) · Rourke · **Reviewed: full captions + description.**

Brand assets, numbered storyboards and product fidelity.

- [02:35](https://www.youtube.com/watch?v=cDb-wPq0Iyk&t=155s): Starts with a folder containing the animation skill, high-resolution logo, real UI screenshots and other brand assets to avoid fabricated product interfaces.
- [03:54](https://www.youtube.com/watch?v=cDb-wPq0Iyk&t=234s): Creates a numbered storyboard before animation and defines how each shot transforms into the next; adds sound after the visuals are settled at 08:28.
- [15:26](https://www.youtube.com/watch?v=cDb-wPq0Iyk&t=926s): Specifies a target final reference frame for an animation-to-footage handoff; at 16:18 acknowledges malformed product geometry and asks for comparison against the physical product.

**Named tools:** Claude Code, Blender, ElevenLabs connector, Suno, Ocular Sounds, Artlist.

**Design MCP implication:** Add asset identity/role metadata, storyboard beats, transition constraints and explicit endpoint frames. The MCP should return owned asset handles and shot references; a renderer handles execution.

**Evaluation to add:** Check logos against official assets, actual product geometry, frame continuity, timing, audio alignment and export duration. Require a render/inspect loop instead of assuming a finished-looking storyboard proves correctness.

**Limits:** The stated cost/time and broad quality claims were not reproduced. Specific advice such as always centering action or always keeping motion is a creator style preference, not a universal UX requirement. Third-party brand assets and audio packs need appropriate rights.

**Description resources:** [claude-opus-motion-graphics](https://rourkeideas.com/downloads/claude-opus-motion-graphics), [https://www.blender.org/download/](https://www.blender.org/download/), [elevenlabs.io](https://elevenlabs.io), [suno.com](https://suno.com).

## 6. The Dark Arts of Web Automation: Teaching Agents to Use Websites Like Humans — Corey Gallon, Rexmore

[Video](https://www.youtube.com/watch?v=26RtyAm9y_Q) · AI Engineer · **Reviewed: full captions + description.**

Adjacent: batch deterministic work and verify through another channel.

- [02:43](https://www.youtube.com/watch?v=26RtyAm9y_Q&t=163s): Argues that reusable code can remove model round trips from repetitive browser work; cites external speed/cost studies without enough detail here to validate them.
- [05:47](https://www.youtube.com/watch?v=26RtyAm9y_Q&t=347s): Explains a sense–act–verify loop; recommends verifying a UI action through screen or network evidence rather than trusting the action’s return value.
- [19:47](https://www.youtube.com/watch?v=26RtyAm9y_Q&t=1187s): Summarizes recording a successful sequence as code or a skill so later work reuses the procedure; examples throughout include restricted anti-bot challenges, which are outside this design-MCP proposal.

**Named tools:** Chrome Agent, Chrome DevTools Protocol.

**Design MCP implication:** For authorized design QA, keep deterministic capture/replay in code and use a model only for visual judgments. Expose compact receipts after a batch instead of every low-level step.

**Evaluation to add:** Compare batched versus stepwise capture on the same authorized pages, using an independent screenshot/DOM check to prove actions landed. Respect login, site and automation boundaries; do not adopt the anti-bot circumvention demonstrations.

**Limits:** The premise that MCP intrinsically requires a model turn per operation is too broad: code-mode orchestration can batch MCP calls. Claimed study ratios and universal indistinguishability of automation were not independently verified.

**Description resources:** [chrome-agent](https://github.com/captivus/chrome-agent), [26RtyAm9y_Q-the-dark-arts-of-web-automation-teaching-agents-to-use-websites-like-humans](https://ai.engineer/talks/26RtyAm9y_Q-the-dark-arts-of-web-automation-teaching-agents-to-use-websites-like-humans).

## 7. The NEW Fable 5.2 Design Workflow Everyone Is Stealing

[Video](https://www.youtube.com/watch?v=lAE78Iorby0) · Chase AI · **Reviewed: full captions + description.**

Taste, tools, direction and a parameter panel.

- [02:54](https://www.youtube.com/watch?v=lAE78Iorby0&t=174s): Builds a taste collection from screenshots and URLs, then organizes it so an agent can browse references programmatically.
- [09:03](https://www.youtube.com/watch?v=lAE78Iorby0&t=543s): Uses three visibly different directions for a camping-product landing page; selects a diorama direction before micro-adjustments.
- [12:55](https://www.youtube.com/watch?v=lAE78Iorby0&t=775s): Adds a control panel for typography, animation, shadows, palette and hero position, rather than repeatedly requesting isolated edits in chat.

**Named tools:** Taste Skill, Impeccable, Higgsfield MCP, 21st.dev, Pinterest, Dribbble.

**Design MCP implication:** Treat direction selection as a stored decision attached to reference handles. Offer a small vocabulary of inspectable design parameters and presets, while preserving the chosen direction.

**Evaluation to add:** Evaluate whether directions are meaningfully distinct, reference matches are relevant, changes remain within agreed tokens, and layout does not overlap at multiple viewports. Compare with and without a skill on owned fixtures.

**Limits:** This is an updated instance of the same creator’s taste-library workflow, not independent evidence that the model or skill universally improves design. The claimed number of controls is not a recommended default. Captions appear automatically translated; wording should not be treated as verbatim technical terminology.

**Description resources:** [chase-h-ai-VpRogK](https://higgsfield.ai/s/chase-h-ai-VpRogK).

## 8. How To Create Stunning Motion Graphics With Claude Design (Dead Simple Animations)

[Video](https://www.youtube.com/watch?v=lxmrK4RCWQQ) · Paul J Lipsky · **Reviewed: full captions + description.**

Template/code plus start/end frames and temporal feedback.

- [01:27](https://www.youtube.com/watch?v=lxmrK4RCWQQ&t=87s): Uses existing animation-template code as a concrete starting reference and combines templates into a sequence.
- [04:02](https://www.youtube.com/watch?v=lxmrK4RCWQQ&t=242s): Supplies start/end screenshots, optional intermediate frames and an explicit animation description; at 06:31 revises a progress bar from stepped motion to continuous progress by describing the temporal behavior precisely.
- [11:26](https://www.youtube.com/watch?v=lxmrK4RCWQQ&t=686s): Combines a UI screenshot with captured element code to animate a website interaction; at 14:00 discusses export workarounds, distinguishing a project archive from a rendered video.

**Named tools:** Claude Design, Gemini transcription, Claude Cowork, QuickTime.

**Design MCP implication:** Store motion evidence as ordered keyframes, timing/continuity constraints and editable source when rights permit. A screenshot alone cannot express whether a value should increase continuously or in steps.

**Evaluation to add:** Test start/end states, intermediate positions and temporal continuity; validate that the deliverable is an actual video with required duration/resolution. A screen recording is not proof of a deterministic render pipeline.

**Limits:** The linked Google Doc was indexed but not fetched or validated in this lane. Claims that templates are free to copy need each template’s license checked. Claude Design availability/export behavior is time-sensitive and was not independently tested.

**Description resources:** [edit?usp=sharing](https://docs.google.com/document/d/13suyqdyQVPxU4YIPttF__YRmHmyUfxPFT_bpg3I5x-g/edit?usp=sharing).

## 9. Github #1 Trending Skill's Author Just Fixed Claude's Design Problem

[Video](https://www.youtube.com/watch?v=Ow_z94c3wKk) · AI LABS · **Reviewed: full captions + description.**

Inspo: domain recommendation packet plus drill-down.

- [03:06](https://www.youtube.com/watch?v=Ow_z94c3wKk&t=186s): Introduces an MCP containing real site captures, desktop/mobile examples, component references and DOM-derived DESIGN.md information.
- [04:39](https://www.youtube.com/watch?v=Ow_z94c3wKk&t=279s): Describes a recommend call that selects a macrostructure, bounded exemplars, components, palette and screenshots, followed by targeted detail requests.
- [11:08](https://www.youtube.com/watch?v=Ow_z94c3wKk&t=668s): Reports off-topic references corrected by an industry filter and screenshots obscured by privacy dialogs; these are retrieval/capture defects rather than rendering defects.

**Named tools:** Inspo MCP, Hallmark, UI Skills MCP, Emil Kowalski animation skill, Meng To scroll animation skill.

**Design MCP implication:** This is the closest direct reference for a domain-specific design MCP: a compact evidence packet followed by drill-down, with mobile pairs, component handles and explicit design tokens. Current source is verified separately in repository/inspo-review.md.

**Evaluation to add:** Evaluate intent/industry precision, capture occlusion, desktop/mobile pairing, token extraction accuracy, bounded response size and whether selected evidence is actually used. Avoid copying popularity-count claims into acceptance criteria.

**Limits:** The video’s exact archive counts, free-access claims and design wins are not independent outcome evidence. Source inspection confirms the present software interface, not design quality or rights to all captured screenshots. The sponsored API aggregator claims are outside this review.

**Description resources:** [inspo](https://github.com/Nutlope/inspo), [skills](https://www.ui-skills.com/skills).

## 10. Stop Selling BORING Websites — Sell AI Talking Websites

[Video](https://www.youtube.com/watch?v=zVlqXgQLcag) · Anthony Shoosh · **Reviewed: full captions + description.**

Adjacent: site facts, voice widget and booking integration.

- [02:15](https://www.youtube.com/watch?v=zVlqXgQLcag&t=135s): Combines business information retrieval, image generation, a Retell voice agent and Cal.com booking into a site-building prompt.
- [08:38](https://www.youtube.com/watch?v=zVlqXgQLcag&t=518s): Reviews the generated site and voice widget, then applies a concrete visual template at 09:12 instead of relying on a vague request for an attractive site.
- [10:37](https://www.youtube.com/watch?v=zVlqXgQLcag&t=637s): Claims that a conversational booking agent increases business value, but offers no controlled conversion measurement.

**Named tools:** Retell AI, Google Gemini, Cal.com, Claude Code, v0 template.

**Design MCP implication:** A design MCP can supply a visual reference and verified business facts, but booking and voice actions belong in separately authorized integration tools. Keep public design tokens away from service credentials.

**Evaluation to add:** Test factual accuracy, actual booking state, timezone handling, widget accessibility, consent and failure recovery. Conversion claims need a separate business experiment.

**Limits:** The video copies API keys into a prompt/document; do not adopt that credential-handling pattern. Claims of free services, one-shot completion, passive revenue and a wide-open market were not validated. No business was scraped or contacted here.

**Description resources:** [https://www.retellai.com/](https://www.retellai.com/), [claude-code](https://claude.com/claude-code).

## 11. Open Design: The FREE Open-Source Claude Design Alternative

[Video](https://www.youtube.com/watch?v=2AdKzkQyKkg) · Code A Program · **Reviewed: full captions + description.**

Open Design: editable design workbench around coding agents.

- [01:25](https://www.youtube.com/watch?v=2AdKzkQyKkg&t=85s): Attaches references and selects an agent/provider; the demonstration uses a constrained brief and discusses built-in design systems and plugins.
- [02:44](https://www.youtube.com/watch?v=2AdKzkQyKkg&t=164s): Separates an initial page from subsequent self-checking, then reviews desktop, tablet and mobile previews.
- [04:19](https://www.youtube.com/watch?v=2AdKzkQyKkg&t=259s): Uses element comments and direct style editing; at 05:16 exports editable project formats, templates and handoffs to coding tools.

**Named tools:** Open Design, OpenCode, GLM 5.2, Gemini, Vercel, Cloudflare.

**Design MCP implication:** Separate the design MCP evidence layer from the workbench: comments, direct token controls, preview states, editable source and export/handoff are client/editor capabilities that can consume MCP results.

**Evaluation to add:** Check responsive states, comment-to-element targeting, persistence of direct edits and completeness of exports. Evaluate provider substitution on the same fixture rather than assuming agent support implies equivalent quality.

**Limits:** Repository license, provider/plugin counts and star counts were creator claims here, not primary-verified. The narration first says OpenCode/GLM was selected and later attributes the finished site to Gemini; the build’s actual model is ambiguous from captions alone.

**Description resources:** [open-design](https://github.com/nexu-io/open-design), [https://open-design.ai/](https://open-design.ai/), [https://withdraft.vercel.app/](https://withdraft.vercel.app/).

## What to reuse across this cohort

- **Evidence before generation:** references need actual images/code/tokens and provenance, not a larger list of aesthetic adjectives. Use a compact recommendation result and explicit detail fetches.
- **Collections and decisions:** store the user’s reference collection, chosen direction and approved variants. Do not infer stable preferences from one creator’s style.
- **Motion as a contract:** collect start/end/intermediate frames, interaction trigger, duration, easing, replay and scroll behavior; test the rendered behavior.
- **Asset truth:** official logos, real UI, product geometry, sourced copy and licensed audio need identity and rights metadata. A polished result can still be factually wrong.
- **Separate layers:** MCP retrieves evidence; skills guide workflow; code batches deterministic work; editors support visual choices; renderers create artifacts. One new MCP does not need to absorb all five.
- **Bounded useful output:** return only enough images, tokens and components to support a decision. Full source/large captures should remain addressable by handle.
- **Measure craft as well as transport:** a fast search is not proof of visual fit. Evaluate retrieval relevance, capture quality, responsive behavior, factual fidelity, editability and performance on owned/permitted fixtures.

See [Inspo source review](../repository/inspo-review.md) for the current repository interface and license distinction.
