# learn

Turns stored numbers into a decision for Monday. Everything here is deterministic code: no model writes a figure,
a rank, a winner or a loser. A model may later help word a proposal; the analyst never changes a judge, a prompt or a
threshold. It proposes, a person decides. Role: `04-agents/roles/analyst.md` (`analyst-v1.0.0`).

## Commands

    bin/engine learn review --rehearsal [--out DIR] [--now T]   # monday.md + review.facts.json; writes experiments and reviews rows
    bin/engine learn dashboard [--out DIR]                       # dashboard.html + dashboard.json
    bin/engine learn spotcheck [--out DIR]                       # rebuild engine.sqlite, compare every figure with its SQL
    bin/engine learn verify [--out DIR] [--json]                 # the H2 checks (CMD half); exit 1 on any failure
    bin/engine learn build --rehearsal                           # all of the above, plus checks/H1.json, checks/H2.json, rights.json, manifest.json

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 join | `learn/join.py` | posts, specs, scripts, metrics | each post with its spec and snapshots; an orphan is reported, never guessed | engine | none |
| 2 lift | `learn/lift.py` | step 1 | lift = value / median of the trailing 10 comparable earlier posts (same platform, format, length band, window); needs 3; else "unavailable" | engine | none |
| 3 classify | `learn/lift.py classify` | step 2 | winner at 1.5 or more on hold or watch, loser at 0.6 or less, mixed if both | engine | none |
| 4 review | `learn/review.py` | steps 1 to 3, `learn/experiments.py` | `monday.md`: winners and losers with their shared spec fields, one experiment with a stop rule, exactly three proposed changes | engine | a person says yes or no to each |
| 5 calibrate | `learn/calibrate.py` | judge scores, lift | Spearman rank correlation; below 30 posts the line reads "not tuned" and nothing changes | engine | a person approves any threshold change |
| 6 dashboard | `learn/dashboard.py` | the data files, `06-templates/dashboard` | `dashboard.html` (business measures first, rehearsal view labelled, production counts last) and `dashboard.json` (each figure with its SQL) | engine | none |
| 7 spot check | `learn/spotcheck.py` | `data/engine.sqlite` rebuilt from JSONL | every figure compared with its SQL; lift recomputed a second time from SQLite rows | engine | none |
| 8 verify | `learn/verify.py run_h2` | step 4 to 7 outputs | H2 checks | engine | none |

## Rules

- Business measures (paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts) lead the page. Asset counts come last.
- A figure the engine does not know reads "unavailable", never 0. The business tiles read `data/business_export.json`; without it they say so.
- Rehearsal data sits in its own boxed view labelled `internal_rehearsal`. It is never added to a live figure.
- Lift is never computed from a disputed window, a missed window, a stray read or a post with fewer than 3 comparables.
- The review proposes. It applies nothing: the experiment row has status `proposed` and the reviews row waits for `decided_by`.
- The experiment names the metric it is judged on (`METRIC_FOR`: hook, first frame and template on 3-second-hold lift; ending and caption on average-watch lift). A changed proposal in the same week supersedes the undecided one; a week a person has decided is left alone. The review row is keyed by a hash of monday.md without its "computed at" time.
- The "loads nothing from the network" check refuses any URL, script, `src`/`href`/`action` that is not `#` or `data:`, `@import`, `url()` that is not `data:`, link, form, iframe and meta refresh.
- Organic social does not prove cause. The review says so, and attribution counts stay apart from the business counts.

## Done check

`bin/engine learn verify` prints `H2 CMD PASS`; `bin/engine learn spotcheck` shows 10 sampled figures matching their SQL.
