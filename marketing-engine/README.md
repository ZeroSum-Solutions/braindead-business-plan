# ZS Agent Business: marketing engine

The marketing and video-production system for ZAB (anchor ticket ZAB-68). It takes ideas and footage
and turns them into approved posts, videos, AEO pages and emails. A person approves every public
post, every send to a real person and every new spend (BRIEF.md §6).

Started 2026-11-19. Spec: `01-plan/SPEC.md`. Done check: `01-plan/RUBRIC.md` (pass mark 98/100).

| Folder | What |
|---|---|
| `00-research/` | Video briefs (`video-briefs/`) and tool research: Mousebot, video stack, distribution, intel, local inventory |
| `01-plan/` | Planner briefs and specs (Fable 5.2, GPT-6.2 Astra), merged `SPEC.md`, `RUBRIC.md`, `WORKLIST.json` |
| `02-stack/` | Tool decisions, model routing per step, install and config notes |
| `03-pipelines/` | Runnable pipelines (scripts and CLIs): research, script, cut, render, package, approve, publish, learn |
| `04-agents/` | Agent roles, prompts, skills and schedules |
| `05-brand/` | Voice, visual system, motion tokens, caption styles |
| `06-templates/` | HyperFrames compositions, cover and carousel templates, email and AEO page templates |
| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
| `08-audit/` | Multi-model audits, rubric scores, fixes |
| `assets/` | Large media (git-ignored): `raw/`, `generated/`, `renders/`, `stills/`, `audio/`. Index: `assets/INDEX.json` |

Large media stays out of git (ZAB-97 decision: raw footage lives on Devin's drive). Every asset in
`07-outputs/` and `assets/` has an entry in an index with its source, licence and job IDs.
