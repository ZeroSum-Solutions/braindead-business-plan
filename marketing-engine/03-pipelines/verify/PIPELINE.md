# verify

`engine verify` scores the rubric (`01-plan/RUBRIC.md`) from bytes. It runs one check file per rubric row and hard gate
(`08-audit/checks/<ID>.py`), adds the points all or nothing, and writes `A/score.json` and `A/scorecard.md`
(`A` = `08-audit/acceptance-01`). It exits 0 only at 98 points or more, with all nine hard gates green and no open BLOCK
finding. It never writes engine data tables, never posts, and never sends.

## Commands

    bin/engine verify --run acceptance-01 --all      the acceptance run (starts from empty outputs)
    bin/engine verify --all                          the nightly run (launchd job `verify`): dated copy + #agent-alerts on a drop
    bin/engine verify B2 HG4                         named checks only (writes their records, not the score)
    bin/engine verify decisions [--ingest|--post-card]   the human records still outstanding
    bin/engine verify findings [--compile]           08-audit/findings.jsonl from the package review files
    bin/engine verify index [--check]                O/review.html and O/manifest.json (offline, relative path + SHA-256)
    bin/engine verify astra [--only SECTION]         Astra, the independent scorer (rubric I4)
    bin/engine verify status | rubric

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 rubric | `vrubric.py` | `01-plan/RUBRIC.md` | rows and gates; stops unless the weights sum to 100 and HG1 to HG9 exist | verify | none |
| 2 code gate | `codegate.py` | check files, core files, `08-audit/checks/reviews/*.json` | a changed file with no Sol review record scores 0 | verify | none |
| 3 clear | `runner.py` | `A/checks`, score, scorecard, `O/review.html`, `O/manifest.json` | deleted before the run, so nothing carries over | verify | none |
| 4 index | `index.py` | every file in `O` | `O/manifest.json`, `O/review.html` | verify | none |
| 5 checks | `08-audit/checks/<ID>.py` | the pipelines' own commands, plus independent recomputation | `A/checks/<ID>.json` | verify | none |
| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |
| 7 score | `runner.py` | the check records | `A/score.json`, `A/scorecard.md` | verify | none |
| 8 Astra | `astra.py` | the evidence files (not the score) | `A/astra-scorecard.md` | verify | none |

## Rules

- A row is all or nothing. A check that raises, times out or has no Sol review record scores 0.
- A HUMAN row stays at 0 and reads "waiting on a person" until the signed record exists. It is never marked as failed by the machine.
- Interfaces: a check is `run(ctx) -> dict` with `passed`, `observed`, and `blocker` when it fails (`ctx.py` has the builders).
- The selected `--run` scopes decision storage, bound paths and approval digests. The loader carries that scope through legacy check calls and selects their output prefix.
- I4 uses `astra.authenticate_snapshot` through the loader, so snapshot creation and authentication resolve the registered asset directory consistently. Copied evidence remains link-free; other linked sources are refused.
- Fix dispositions may name a `Fingerprint` column from `findings.finding_fingerprint(severity, reviewer_text)`. Legacy P11R paraphrases are pinned to both reviewer and disposition hashes in `disposition_migrations.py`; the review files stay unchanged.
- Round dispositions require the original severity and cause (or fingerprint); duplicate IDs cannot close findings.
- CODE reviews needing masked output use `codegate.review_prompt(files, masked=True)` and `/usr/bin/python3 -I 03-pipelines/verify/masked_read.py PATH [START END]` in non-login `/bin/sh`. The canonical prompt binds the bundled reader's hash. Each completed read must match its numbered, masked output and full-source digest; chunks must cover every source line. Arbitrary masking scripts prove no read. Existing literal cat/sed review requests remain supported.

## Done check

`bin/engine verify --run acceptance-01 --all` writes `A/score.json` and `A/scorecard.md` with one row per rubric ID and HG1 to HG9, and
exits 0 only at 98 or more with every hard gate green. `bin/engine test --only verify` passes.
