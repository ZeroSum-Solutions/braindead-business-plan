# agents/

Role profiles for the first three agents of the agent-run business (ZAB-18, slice ZAB-18a). `agents/` holds profiles and fixtures only. It runs no code, holds no run output from a real run, and registers no agent in any runtime (Claude, T3, herdr). The engine roles these profiles build on live in `marketing-engine/04-agents/roles/`; a profile adds the lane, tools, exact file shapes, check and gates, and links the engine role instead of restating it.

Order of roles (ZAB-5): SEO/AEO writer first, then content writer, then sales-ops. The UGC/video role waits for the canvas and is not here.

| Role | Profile | Builds on (engine role) | Lane (draft model) | Check command | Status |
|---|---|---|---|---|---|
| SEO/AEO writer | `agents/seo-aeo-writer.md` | `marketing-engine/04-agents/roles/aeo-writer.md` | Sonnet 5.5 `claude-sonnet-5-5` | `bin/engine aeo build --out <out> --org <org.json>`, then `bin/engine aeo lint --out <out> --org <org.json> <out>/pages/<slug>` exits 0 | fixture run done, waits for Devin's approval |
| Content writer | `agents/content-writer.md` | `marketing-engine/04-agents/roles/scriptwriter.md` | Sonnet 5.5 `claude-sonnet-5-5`, final pass Opus 5.5 | `bin/engine script lint --no-critique --no-events <day-NN.md>` exits 0 | fixture run done, waits for Devin's approval |
| Sales-ops | `agents/sales-ops.md` | `marketing-engine/04-agents/roles/email-writer.md` | Sonnet 5.5 `claude-sonnet-5-5` | `bin/engine email build --src <src> --out <dir>`, then `bin/engine email lint <dir>/*.eml` exits 0 | fixture run done, waits for Devin's approval |

Every profile has the same headings, in this order: Lane, Tools, Inputs, Outputs, Check, Gates, Fixture run. The fixtures and the run record for each role are in `agents/fixtures/` (see `agents/fixtures/README.md`).

What is settled and what is not:

- Lane ids come from the machine AGENTS.md "Model lanes" table, which wins over the engine's `04-agents/ROUTING.md`. Second-model review is GPT-6.2 Sol (`gpt-6.2-sol`) through `codex exec`; typed checks are TypeSafe Jev (`jev-latest`).
- The profiles follow the hard gates of `BRIEF.md` section 6. A person approves every send, every public post and every new spend. Agents read client data and never write it.
- ZAB-18 stays open. Its done-when needs Devin to approve a fixture run for each role (wave plan, Devin item 16).

Drift found while writing the profiles (listed, not fixed; the engine is not edited from this slice, follow-up for zab-master):

- The engine names GPT-6.1 Sol (`gpt-6.1-sol`) in `04-agents/ROUTING.md`, `04-agents/routing.json`, `aeo-writer.md`, `writer.md`, `email-writer.md`, `03-pipelines/script/rules.json` and the AEO, email and script pipelines. The machine table says GPT-6.2 Sol (`gpt-6.2-sol`).
- The engine names Gemini 4 Neon as `gemini-4-neon-medium` (`routing.json`, `03-pipelines/script/rules.json`). The machine table says `gemini-4-neon-high`.
- `engine aeo claim-check`, `engine email review` and `engine script week` call the model ids above, so changing the lane is an engine change with its own review.
- `06-templates/email/draft-skeleton.json` gives the draft id as `warm-<segment>-<n>`, and warm segments already start with `warm-`, so ids read `warm-warm-referral-1`. Valid, ugly; the sales-ops profile copies the skeleton.
- `claims.json` for email drafts needs an `eml_sha256` that exists only after `engine email build`. A single-call fixture run cannot write it, so the sales-ops profile leaves it to the later review step.
