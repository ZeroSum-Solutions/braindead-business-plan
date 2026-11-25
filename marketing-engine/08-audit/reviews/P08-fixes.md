# P08 fixes: product sales film, after the GPT-6.1 Sol review

Reviewer: GPT-6.1 Sol, 8 BLOCK and 8 WARN. Every finding was checked against the code. All 16 were real; none was false.
Package state after the fixes: `engine product check` reports `OK: 123 of 123 checks pass; 2 human item(s) open (187.6 s)`.
`engine test --only product`: 98 tests pass (39 before, 59 new in `03-pipelines/product/tests/test_gates.py`).
`pipelines lint` ok, `scan secrets` clean, `assets verify` ok (4), `manifest verify` ok for v1 (16 files) and v2 (18 files).
All paths below are under `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/product/` unless a full path is given.

## BLOCK

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| 1 | `claims.py:75` The human tick came from free fields in `claims-tick.json`; v2 reused v1's tick, not bound to the revised bytes. | Real. | New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The `- [ ]` box is never read. Any film or claim byte change voids it. v2 has its own request and digest. | `TickGate` tests: bot, app, edited, unknown user, wrong digest, free text, revoke, TTL, film byte change, claim change, v1 tick for v2, forged file, ticked box, unreadable thread. Check rows `claims.tick` and `v2.claims.tick` show HUMAN open. |
| 2 | `qc.py:100` Claims validation was a text search; "evidence ok" and any `- [x]` passed; an unknown claim ID passed. | Real. | `claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `\|` in a line, before any render. | `ClaimsGate` tests: fragment rejected, changed line ("double your bookings") rejected, `C99` rejected, no-claim scene rejected, failing evidence rejected. Checks `claims.table`, `v2.claims.table` pass. |
| 3 | `qc.py:95` Jev validation trusted `passed` and a public film hash; zero pairs passed; only v1 16:9 covered; no provenance. | Real. | `jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks, exact coverage, and film, scenes.json and receipts digests. | `JevEvidence` tests: wrong schema, zero pairs with `passed: true`, dropped pairs, changed film, other receipts, run-log filter, prompt-hash binding. 24 of 24 consistent. |
| 4 | `qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation. | Real. | `qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims. | Check output: `v2.*.hg7-frames`, `v2.*.safezone`, `v2.claims.table`, `v2.broll.job` all PASS. |
| 5 | `checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4). | Real. | All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`. | `Procs.test_billed_keys_never_reach_a_child`; `test_hg7_ocr_and_ffmpeg_go_through_procs` (no `subprocess.run(` in `checks.py`). |
| 6 | `capture.py:131` Capture accepted any URL and clicked Save draft and Approve and queue. | Real. | `check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID. | `CaptureDestination` tests: live origin, bad scheme, look-alike host, no tenant (no click, `ab` patched to fail), redirect. |
| 7 | `capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`). | Real. | `safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`. | `MirrorTraversal` tests, including a mirror run that proves no file lands outside. |
| 8 | `fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9). | Real. | The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted. | `FidelityDenominator.test_removing_receipts_cannot_raise_the_score`: total unchanged, ok lower. |

## WARN

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| 1 | `capture.py:76` Build provenance came from the local checkout; toast evidence read current source. | Real. | Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch. | `build_problems` and `source_has` tests; check `fidelity.build`. |
| 2 | `plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length. | Real. | `scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length. | `CacheKeys` tests. Check `build.fresh`. |
| 3 | `checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived. | Real. | `timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans. | `Timelines` tests, including a real truncated clip. |
| 4 | `v2/identity.json:14` Saved identity contradicted the films. | Real; cause: a forced re-render is not bit-deterministic. | Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films. | Check: `*.v2-timeline`, `*.v2-identical`, `*.v2-changed`, `identity-record` PASS. |
| 5 | `checks.py:153` Safe-zone QC skipped hook scenes. | Real. | OCR word-box geometry of the hook caption at four moments (`hook_geometry`). | `test_the_safe_zone_check_looks_at_hook_scenes`; `parse_tsv_words` and `box_violations` tests. |
| 6 | `build.py:134` After a footage swap, rights and manifest still named broll-01. | Real. | Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say "NOT cleared"; a consent item H2 opens. `media_checks` compares declarations with the actual media. | `MediaDeclarations` tests (swap with old declarations fails). Check `broll.job`. |
| 7 | `procs.py:15` A timeout killed only the immediate child. | Real. | Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap. | `Procs.test_a_timeout_kills_the_descendants_too`. |
| 8 | `tests/test_product.py:361` Tests were string checks with no negative test per gate. | Real. | New `tests/test_gates.py`: one failing input per gate above. | 98 tests pass. |

## Two bugs found while re-running the check (not in the Sol list)
1. `claims.lines_of` de-duplicated lines across formats and depended on dict order, so `claims.table` failed on v1 when the plan was rebuilt in another order. It now lists every line of every format, sorted by format. `hook_media_record` is sorted the same way. Both caused a false failure only, never a pass.
2. Two checks ran at once and shared one work folder. One was stopped by PID.

## Limits to know
- Jev provenance is bound, not cryptographic. The run log and `jev.json` are local files; someone with write access to both could forge them. The check proves the images, prompt hashes and a logged call agree.
- The E2 human tick is open for v1 and v2 by design. No Slack card was posted: posting reaches real people. `engine product tick request --version v1|v2`, a person's `approve <digest>` reply, then `tick apply`.
- After a template change run: `build`, `revise` (no `--force`), `jev`, `check`. `revise --force` is safe now (only changed scenes re-render), but forcing a full re-render breaks v1/v2 frame identity.
- Large films (about 60-80 MB each) still need `.gitignore` lines before any commit. Nothing was committed.
