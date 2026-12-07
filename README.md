# BrainDead Business Plan

Formerly `zs-agent-business` / ZS Agent Business (renamed 2026-12-02). GitHub redirects the old URL.

AI business models, a dogfooded marketing engine, an agent team of employees, a creative canvas and
the domain MCPs (design, business, marketing) behind them. Extends braindead-app, Mish and zs-design.

Tracker: ZS LazyGurl project **ZAB**. `zs-plane list --project ZAB`, agents: `zs-plane next --project ZAB`.

| Folder | What |
|---|---|
| `BRIEF.md`, `AGENTS.md` | The anchor brief (it wins over any plan or ticket) and the rules for agents in this repo |
| `meeting/` | Meeting briefs, grill transcripts, `decisions.md` (log via `plane/decide.sh`) |
| `plans/` | **`v3-launch-plan-jan14.md` (current: launch 2027-01-14)**, `v1-original-plan.md` (kept unchanged), `v2-fable-refined-plan.md`, `audit/` (Sol 6.1 + Carbon audits, Fable refine), `ape-ship-mobile/` (APE SHIP iPhone app plan, design and prototype), `social-studio-mobile/` (Social Studio mobile prototype plan and research; waits on a Social Studio decision) |
| `research/01-mcp-discovery/` | Copy of the Codex MCP discovery of 2026-11-16/17 (the original is in `~/Documents/Codex/2026-11-16/can-x20-2/outputs/` on the MacBook, not on the Studio). Start at `design-mcp-research/START-HERE.md` |
| `research/02-meeting-questions/` | Sourced answers to the team's 7 questions |
| `research/03-niche/` to `research/09-opportunity-scan/` | Niche scores (03), solo-starter segment scores (04), GitHub stack list (05), AEO tool tests (06), AEO baseline for zerosumsolutions.com (07), AI-recommendation data set (08), opportunity scan and test plan (09) |
| `plane/` | `tickets.json` + `setup_zab.py` (idempotent board loader), `decide.sh`, `open-q.sh`; `zab-keys.json` (ticket key map), `setup-2026-11-17.*` (board setup plan, dry run and receipt) and the helper scripts `apply_setup.py`, `enable_modules.py`, `restore_agent_ready.py` |
| `canvas/connectors/` | Reference connectors for the canvas: Savee (ZAB-10) and Rebrand Gallery (ZAB-11), plain Node, no UI |
| `marketing-engine/` | The marketing and video-production engine (ZAB-68): research, plan, pipelines, agents, brand, templates, outputs, audit and the MausBot team. Start at its `README.md`; test with `bin/engine test` |
| `tools/aeo/` | Site audit and AI answer tracking (ZAB-109), Python standard library only |
| `tools/aeo-fix/` | Fix sprint tooling (ZAB-113): reads what `tools/aeo` writes and plans the fix work |
| `docs/` | `brief.html` (HTML render of `BRIEF.md`; `BRIEF.md` wins) and `grill/` (the live grill page and its answers) |
| `sell/` | Draft offer brief and leads brief (ZAB-7) |
| `market/` | Draft first scripts and filming beats (ZAB-66) |
| `.github/workflows/` | `aeo-tests.yml`: runs the AEO tool tests on every pull request and push to `main` |

Agents: every ticket has a "Done when" line; claim with `zs-plane claim --as <name> ZAB-n`, finish with
`zs-plane review|finish`. Writes to real people, money or publishing need a human approval.
