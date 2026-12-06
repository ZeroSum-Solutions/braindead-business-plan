# Social engine research: Kallaway short-form teardown

> Moved into the marketing engine on 2026-11-29: `marketing-engine/research/kallaway/`. Media, frames and signed-in scrapes are local only (see `.gitignore`); the library of all research is `../LIBRARY.md`.

Research project, started 2026-11-29. Goal: learn why Kane Kallaway's short-form videos
win, from his own accounts and from Joseph's video "I Trained Claude on the Most Addictive
Editing Style" (https://www.youtube.com/watch?v=TxiP5B4TzTU), then reverse engineer his
top videos shot by shot with rea-video (rea-video).

Feeds later into the social media engine for **zs-business** and **apeship-os** (APE SHIP).
Scope here is open on purpose: findings first, no product constraints.

| Folder | Holds |
|---|---|
| `sources/` | Joseph's video, transcript, frames, notes |
| `accounts/` | Per-platform catalogues and rankings (TikTok, YouTube, Instagram, X, LinkedIn) |
| `top-videos/` | Selected top videos (media gitignored) |
| `breakdowns/` | rea-video VIDEO.md + report.html per video |
| `findings/` | Synthesis: hooks, pacing, scene types, playbook |

Handles (from his YouTube About links): YouTube @kallaway, Instagram @kallaway / @kanekallaway,
TikTok @kanekallaway, X @kanekallaway, LinkedIn in/kanekallaway, Skool wavyworld, beacons.ai/kallaway.

Media is gitignored: re-download with the ids in `accounts/*-ranked.csv`.

## Results (2026-11-29)
- `findings/PLAYBOOK.md`: the playbook (Fable 5.2), revised after the GPT-6.2 Sol audit in `findings/SOL-AUDIT.md`.
- `report/index.html`: visual report (open in a browser).
- `scripts/`: every number in the playbook comes from these; `compile_variables.py` rebuilds `findings/variables.csv`.
