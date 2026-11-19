# Candidate: Code Tycoon (silverbronze/code-tycoon), a map and cost view for Claude Code sessions

Source: Video 2 at 07:00-08:00 and 10:30. The host compares it to RollerCoaster Tycoon for coding agents.
Date checked: 2026-11-19. Evidence: `.../sources/video2-evidence/github-repo-health-2026-11-19.txt`; a shallow clone in the scratchpad (`a temporary scratchpad clone, deleted after the check; repo facts are in the health file`), not installed or run.
Category: internal tool. Not a product for us.

## What it is
`npx code-tycoon` runs a local app that reads your code, git history and Claude Code transcripts in `~/.claude/projects`. It draws a domain map, a drift view (old assumptions the code still carries), flows, a sessions panel (needs you, stuck, working), alerts when two sessions edit the same file, a task log with test results and cost, and a digest. README: "runs on your machine · free and open source". https://github.com/silverbronze/code-tycoon

## License and repo health (gh API, 2026-11-19)
- AGPL-3.0 (LICENSE file present). 17 stars, created 2026-11-02, last push 2026-11-19, 0 open issues. Version 0.3.2, Node 22.13 or newer (package.json).
- Very young, one author. Active.
- Static check of `server/`: I found no outbound network calls or telemetry (grep only; I did not run it).
- AGPL matters if we offer it as a hosted service: network use triggers the duty to publish our changes. Running it on our own machine for our own work has no such duty.

## What it does for an SMB
Nothing directly. It is for people who run many Claude Code sessions.

## How Zero Sum could use or sell it
- Internal tool: Devin runs many parallel sessions and subagents. It could show which session needs input, colliding edits and cost per task. Our setup already has hooks and a token filter, so first check whether it adds anything new before adopting.
- Selling it: not recommended. AGPL, a young solo-maintainer project, and the buyers are developers, not our solo-operator customers.

## Price model
- Internal: $0 cash; install about 30 minutes.
- Hosted resale: not recommended; I give no price.

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 1 | Our customers are not Claude Code users; AGPL limits resale. |
| Demand | 2 | 17 stars; the host showed it, but no demand data. |
| Build cost | 5 | Nothing to build for internal use. |
| Run cost | 5 | Runs locally, free. |
| Time to first $ | 1 | No path to revenue. |
| ZS fit | 3 | Useful to Devin's own workflow, not the product line. |
| Moat | 1 | Open source. |
| Risk | 3 | Reads all session transcripts, which can hold secrets, so run it only on the local machine with no network. AGPL for any hosting. |
Total 21 of 40, but as an internal tool the value is time saved, not revenue.

## Quick test
On a spare machine or in a throwaway user, run `npx code-tycoon` against a sample project with no secrets. Check it makes no outbound calls (`lsof -i` while running). Compare against our existing cost and session tools. Pass: it shows a stuck or colliding session we would not otherwise see. Do not run it against `~/.claude/projects` on the main machine until the network check passes.

## Risks
- It reads transcripts that may hold secrets or client data.
- Young code; breaking changes likely.
- AGPL.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Code Tycoon agent dashboard (rank 33 of 41, internal)
- Scores: S 1, D 2, B 5, R 5, T 1, F 3, M 1, K 3. Weighted 24.5 of 52.5 (47 of 100).
- Setup: none. Monthly: none. Our cost: $0; 30 min install.
- Changes: kept (internal; total overstates value)
