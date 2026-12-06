# aeo

`engine aeo` tracks whether AI answer engines name us, picks the prompts where we are missing, builds answer pages that
each carry their own evidence, and checks them. It publishes nothing. A person ticks every claim and approves publishing
(ZAB-69, Meagan).

## Commands

    bin/engine aeo track --replay-baseline [--drop perplexity]     # re-score the 2026-11-19 raw captures
    bin/engine aeo track --engines chatgpt,claude,gemini,google_ai_mode [--ui ENGINE=FILE] [--record]
    bin/engine aeo track --record --google-queue                   # Google AI Mode from the newest sealed own-site run (7 days); never waits
    bin/engine aeo own-site-enqueue [--dry-run]                     # one own_site job (20 prompts, AI Mode) when the gate file allows it
    bin/engine aeo gaps [--count 3]                                 # prompt 17 first, then the next two gaps
    bin/engine aeo build                                            # index.html, schema.jsonld, local preview site
    bin/engine aeo lint [--require-tick]                            # question headings, 40-60 word answers, JSON-LD, claims, banned words
    bin/engine aeo evidence-check                                   # every quote is in its dated snapshot, SHA-256 matches
    bin/engine aeo claim-check [--sol] [--jev-file F]               # Sol verdicts plus Jev p(supported); unsourced if Sol no or Jev < 0.5
    bin/engine aeo preview-check                                    # npx aeo.js@latest check on the local preview
    bin/engine aeo site-fixes                                       # llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD
    bin/engine aeo package                                          # review.json, rights.json, HUMAN-needed.json, manifest.json

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 replay | `aeo/tracker.py replay_baseline` | `research/07-aeo-baseline` raw captures | `replay-baseline.json`: Google AI Mode 5/16 and 9/20, Perplexity 0/16 and 1/20; an engine not run stays `missing`, never 0 | engine | none |
| 2 observe | `aeo/tracker.py` over `claude -p`, `agy`, `codex exec` | the 20 prompts, `--ui` browser captures | `observations.jsonl`, `track-summary.json`, `aeo_checks` rows | engine | none |
| 2b own-site queue | `aeo/tracker.py own_site_enqueue` into the `zs_aeo` queue | gate file `<evidence root>/config/own-site-queue.json` (`{"enabled": true, "not_before": "YYYY-MM-DD"}`), the 20 prompts | one `own_site` job (Google AI Mode, 20 queries); no file or gate off: nothing queued; step 2 imports the sealed run with `--google-queue` | engine | zab-master turns it on (creates the gate file) |
| 3 gaps | `aeo/gaps.py` | observations, `evidence-map.json` | `gaps.json`: prompt 17 and two more, each with public evidence | engine | none |
| 4 write | aeo-writer role (Sonnet 5.5) | gap, evidence snapshots, `05-brand` | `pages/<slug>/page.md`, `evidence.md`, `claims.md` | agent | none |
| 5 build | `aeo/pagebuild.py`, `aeo/build.py` | `page.md`, `06-templates/aeo` | `index.html`, `schema.jsonld` (FAQPage, Organization), `preview/` | engine | none |
| 6 lint | `aeo/lint.py` | the page folder | `lint.json` | engine | none |
| 7 evidence | `aeo/evidence` check in `zsaeo.py` | `evidence.md`, `evidence/snapshots` | pass or the quote that is missing | engine | none |
| 8 claim check | `aeo/claimcheck.py`: Sol (`codex exec`) and Jev (`jev_evaluate`) | `claims.md` | `claim-check.json`; an unsourced claim blocks | judge | none |
| 9 aeo.js | `aeo/previewcheck.py` | the local preview | `aeojs-check.json` | engine | none |
| 10 tick | a person | `claims.md`, the snapshots | `[x] <name> <date>` per claim | Meagan (ZAB-69) | a person's own tick |
| 11 publish | a person | `site-fixes/APPLY.txt`, `pages/` | the live site | Meagan (ZAB-69) | a person approves the exact files |

## Hard rules

- A fact on a page is a claim with a quote from a dated snapshot. A claim without one is cut, not softened.
- A missing engine is `missing`. A ratio is over observed answers only. Never write 0 for "not run".
- The signed decision for the claims (`G1-claims-aeo`, `I3-aeo` in `03-pipelines/verify/decisions.py`) binds each `claims.md` with its last (tick) column blank: the claim text, evidence ids and agent verdict are bound, so Meagan's ticks written after her `approve <digest>` reply do not void it, and a changed claim does. G1 accepts only ticks that name Meagan.
- The engine has no publish path. Lint warns, and `--require-tick` fails, until a person has ticked.

## Done check

`bin/engine aeo track --replay-baseline` prints Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 1/20 and exits 0;
with `--drop perplexity` Perplexity prints `missing` and the run exits 1. `bin/engine aeo lint` exits 0 and
`bin/engine aeo preview-check` reports a score of 90 or more.
