# digest

The weekly digest: 5 outliers (hook and why), 5 signals, 5 rising keywords, 3 AEO changes and 10 ranked ideas,
as markdown and HTML, plus a card in #agent-inbox (P03, SPEC C4).

## Commands

    bin/engine digest build [--out DIR] [--now ISO] [--rehearsal] [--from-rehearsal] [--skip-models] [--reuse-ideas] [--post] [--repost]
    bin/engine digest post [--out DIR] [--repost]     # post the card for the digest already built

Output folder defaults to `07-outputs/acceptance-01/intel/`: `digest.md`, `digest.html`, `digest.json`, `ideas.json`,
`digest-rights.json`, `digest-manifest.json`, `slack-receipt.json`.

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 read | `_lib.data.Store` | live intel tables | candidate outliers, signals, keywords, checks | digest | none |
| 2 relevance | Jev | titles | core, adjacent or off per item | digest | none |
| 3 select | `digest/choose.py` (pure code) | candidates and relevance | one outlier per creator with a why; promoted trends first; rising keywords | digest | none |
| 4 aeo | Claude Sonnet | AEO headlines and site facts | 3 changes with what it means for us | digest | none |
| 5 ideas | Claude Opus generates, code vets, Jev gates | evidence block | 10 ranked ideas, at most 3 per pillar, each citing evidence keys | digest | none |
| 6 write | `digest/render.py` | the chosen sets | `digest.md`, escaped self-contained `digest.html` | digest | none |
| 7 post | `~/bin/zs-slack inbox` | the digest | `slack-receipt.json` with `posted ts=` | digest | none (internal channel) |

## Rules

- A hook is 7 words or fewer; no exclamation marks, hype words, emoji, or price and income claims (`05-brand/voice.md`).
- Every number in the prose must appear in the facts. A line that invents one is replaced by the plain template line.
- Only https links; every link is listed in `digest.json` for `engine links check`.
- Posting is idempotent on the sha256 of `digest.md`; `--repost` forces another post.
- Ideas rows are written with status `judged` and a key, so a rerun adds no duplicates.

## Done check

`bin/engine digest build --post` exits 0 with counts 5/5/5/3/10, `slack-receipt.json` has `ok: true` and a `ts`, and
`bin/engine links check` reports zero dead links.
