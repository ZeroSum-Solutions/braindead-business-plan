# P11 review fixes (measure, learn, dashboard)

Reviewer note: the GPT-6.1 Sol run (`P11-sol.md`) ended with a transcript only: no findings and no exit file. So the findings
below come from an independent audit of the code against the review checklist in `P11-brief.md`. Each defect was first
reproduced with a probe (a crash or a wrong result), then fixed, then covered by a test. Evidence is in the test names.

Root: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| F1 | `business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as "1"; no staleness | Real (BLOCK) | `03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises | `BusinessExport` tests (5), `test_malformed_export_does_not_break_the_build` |
| F2 | Timezone only checked for non-empty | Real (WARN) | `parsers._tz` requires an IANA name (`zoneinfo`) | `test_timezone_must_be_a_real_iana_name` |
| F3 | TikTok CSV with no capture time or timezone raised an uncaught `ParseError` | Real (BLOCK) | `parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get` | `test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash` |
| F4 | Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref` | Real (WARN) | `parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only) | `test_confirmation_needs_a_reference` |
| F5 | `store.ingest` crashed on a post with a naive `posted_at` | Real (BLOCK) | wrapped into an `orphans` entry with a reason; `check_windows` also guards it | `test_naive_post_time_is_an_orphan_not_a_crash` |
| F6 | `--now` with a naive time crashed with a traceback (both CLIs) | Real (WARN) | both `_now` use `windows.parse_ts` and exit with one clear line | `test_bad_now_is_a_clean_message` |
| F7 | H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass | Real (BLOCK) | `demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live | `test_h1_on_an_empty_live_store_does_not_demand_demo_anomalies` |
| F8 | The experiment hypothesis always said "3-second-hold lift" and the stop rule named no metric | Real (WARN) | `experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped | `Experiments.test_metric_follows_the_variable_and_the_stop_rule_names_it` |
| F9 | Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording | Real (WARN) | key now holds a hash of `monday.md` (without its "computed at" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over | `test_a_changed_proposal_supersedes...`, `test_review_row_carries_the_content_hash...` |
| F10 | Markdown table cells did not escape `\|` or line breaks | Real (WARN) | `review._cell` | `test_pipes_in_values_do_not_break_the_table` |
| F11 | `dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice | Real (WARN) | `BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match | `test_dashboard_json_leads_with_the_brief_measures` |
| F12 | SQL strings in `dashboard.json` interpolated the engine name unescaped | Real (WARN) | `_q()` doubles single quotes | `test_sql_in_dashboard_json_escapes_quotes` |
| F13 | No-network check only matched `https?://` and `<script` | Real (WARN) | `network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it | `test_the_network_check_catches_every_way_to_load_something` |
| F14 | Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely | Real | 12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails | `bin/engine test --only measure`, `--only learn` |
| F15 | Dashboard is dark only | False | Brand template is dark; the approved design is kept unchanged | `06-templates/dashboard/dashboard.template.html` |
| F16 | Business export path is fixed, not an argument | False (by design) | A fixed path means no caller can point the engine at another file; read-only | `business.export_path` |
| F17 | Small-n winners and losers are proposed with 2 posts | False | The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays "not tuned" under 30 | `monday.md` calibration and note |
| F18 | `decided_by` is not gated by the learn code | False | A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty | `experiment and review rows stored, nothing applied` |
| F19 | The orphan side effect (a post with no metrics) fails more than the join check in H1 | False | Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it | `test_orphan_post_fails_h1` |

Housekeeping: the rehearsal `reviews` and `experiments` files held rows written before F8 and F9 (an experiment with the old
wording, three review rows in one week). They were synthetic and were backed up to the session scratchpad, emptied and
rewritten by `bin/engine learn build --rehearsal`. They now hold 1 experiment and 1 review row, both `proposed`.

## Re-run evidence

- `ZS_RAW_TESTS=1 bin/engine test --only measure`: 32 tests, OK. `--only learn`: 29 tests, OK.
- `bin/engine measure import --replay` (second run): written 0, deduped 79, no orphans, no parse errors.
- `bin/engine measure verify --rehearsal`: all 8 checks PASS, `H1 PASS`.
- `bin/engine learn build --rehearsal`: H1 true, H2 CMD true. `bin/engine learn verify`: 12 checks PASS, `H2 CMD PASS`;
  109 figures checked, 0 mismatches, sample of 10 all match; lift recomputed independently from SQLite.
- `bin/engine doctor`: PASS. `bin/engine scan secrets`: no hits.
- Full `bin/engine test`: 759 tests, 2 failures, both outside P11 (`engine cut run --new-only` parser refusal in the ops
  test; `product` has no PIPELINE.md). They fail the same on the base.

## Still open

- H2 HUMAN half: the Monday read-through. `07-outputs/acceptance-01/learning/human-H2.md` stays unfilled; only a person may fill it.
- The business export (`data/business_export.json`) does not exist yet; the four business tiles read "unavailable" until zs-business publishes it.
