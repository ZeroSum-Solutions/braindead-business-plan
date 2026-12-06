# BrainDead Business Plan

Formerly `zs-agent-business` / ZS Agent Business (renamed 2026-12-02). GitHub redirects the old URL.

AI business models, a dogfooded marketing engine, an agent team of employees, a creative canvas and
the domain MCPs (design, business, marketing) behind them. Extends braindead-app, Mish and zs-design.

Tracker: ZS LazyGurl project **ZAB**. `zs-plane list --project ZAB`, agents: `zs-plane next --project ZAB`.

| Folder | What |
|---|---|
| `meeting/` | Meeting briefs, `decisions.md` (log via `plane/decide.sh`) |
| `plans/` | **`v3-launch-plan-jan14.md` (current: launch 2027-01-14)**, `v1-original-plan.md` (kept unchanged), `v2-fable-refined-plan.md`, `audit/` (Sol 6.1 + Carbon audits, Fable refine) |
| `research/01-mcp-discovery/` | Copy of the Codex MCP discovery of 2026-11-16/17 (original stays in `~/Documents/Codex/2026-11-16/can-x20-2/outputs/`). Start at `design-mcp-research/START-HERE.md` |
| `research/02-meeting-questions/` | Sourced answers to the team's 7 questions |
| `plane/` | `tickets.json` + `setup_zab.py` (idempotent board loader), `decide.sh`, `open-q.sh` |
| `canvas/` | Canvas spikes (Paper test, Savee import, storyboard) |

Agents: every ticket has a "Done when" line; claim with `zs-plane claim --as <name> ZAB-n`, finish with
`zs-plane review|finish`. Writes to real people, money or publishing need a human approval.
